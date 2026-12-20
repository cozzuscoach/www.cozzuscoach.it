import { createClient } from "npm:@supabase/supabase-js@2";

const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
};
const secretKey = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")
  || Object.values(JSON.parse(Deno.env.get("SUPABASE_SECRET_KEYS") || "{}"))[0] as string;
const sb = createClient(Deno.env.get("SUPABASE_URL")!, secretKey);

const PROMPT = "Nelle immagini c'è lo screenshot di una seduta di corsa da Garmin Connect. " +
  "Può essere composto da più schermate della stessa seduta: unisci i valori senza duplicarli. " +
  "Estrai solo i valori visibili. Non inventare nulla: se un valore non si vede, usa null. " +
  "Ignora nomi, mappe, foto e qualunque dato personale. " +
  "Rispondi SOLO con JSON valido con questi campi: " +
  '{"distanza_km":number|null,"durata_s":number|null,"passo_medio_s_km":number|null,"fc_media":number|null,"fc_max":number|null,"cadenza_media_spm":number|null,"lunghezza_passo_m":number|null,"oscillazione_verticale_cm":number|null,"tempo_contatto_ms":number|null,"potenza_media_w":number|null,"split":[{"km":number,"passo_s_km":number}]|null,"leggibilita":"alta"|"media"|"bassa"}';

const RANGE: Record<string, [number, number]> = {
  cadenza_media_spm: [100, 230],
  lunghezza_passo_m: [0.5, 2.5],
  oscillazione_verticale_cm: [3, 15],
  tempo_contatto_ms: [120, 400],
  passo_medio_s_km: [150, 900],
  fc_media: [60, 230],
  fc_max: [60, 240],
};

function b64(buf: ArrayBuffer): string {
  const bytes = new Uint8Array(buf);
  let s = "";
  for (let i = 0; i < bytes.length; i += 0x8000) s += String.fromCharCode(...bytes.subarray(i, i + 0x8000));
  return btoa(s);
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  const json = (o: any, status = 200) => new Response(JSON.stringify(o), { status, headers: { ...cors, "Content-Type": "application/json" } });

  const token = (req.headers.get("Authorization") || "").replace("Bearer ", "");
  const { data: { user } } = await sb.auth.getUser(token);
  if (!user) return json({ error: "non autenticato" }, 401);

  const body = await req.json().catch(() => ({}));
  const { data: w } = await sb.from("workouts").select("id,athlete_id,screenshot_path,screenshot_paths").eq("id", body.workout_id).single();
  const percorsi: string[] = (w?.screenshot_paths?.length ? w.screenshot_paths : (w?.screenshot_path ? [w.screenshot_path] : [])) as string[];
  if (!w || w.athlete_id !== user.id || !percorsi.length) return json({ error: "seduta non valida" }, 403);
  if (percorsi.length > 12) return json({ error: "troppe immagini" }, 400);

  const parti: any[] = [{ text: PROMPT }];
  for (const p of percorsi) {
    const { data: file, error: dErr } = await sb.storage.from("screenshot-seduta").download(p);
    if (dErr || !file) return json({ error: "immagine non trovata" }, 404);
    parti.push({ inline_data: { mime_type: file.type || "image/jpeg", data: b64(await file.arrayBuffer()) } });
  }

  const key = Deno.env.get("GEMINI_API_KEY");
  if (!key) return json({ error: "servizio non configurato" }, 500);
  const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent?key=${key}`, {
    method: "POST", headers: { "content-type": "application/json" },
    body: JSON.stringify({
      contents: [{ role: "user", parts: parti }],
      generationConfig: { temperature: 0, responseMimeType: "application/json" },
    }),
  });
  if (!r.ok) return json({ error: "estrazione non riuscita" }, 502);
  const d = await r.json();
  const raw = (d?.candidates?.[0]?.content?.parts || []).map((p: any) => p.text || "").join("");
  let est: any;
  try { est = JSON.parse(raw.replace(/```json|```/g, "").trim()); } catch (_) { return json({ error: "risposta non leggibile" }, 502); }

  const anomalie: string[] = [];
  for (const [campo, [min, max]] of Object.entries(RANGE)) {
    const v = est[campo];
    if (v != null && (typeof v !== "number" || v < min || v > max)) { anomalie.push(campo); est[campo] = null; }
  }
  est.anomalie = anomalie;
  await sb.from("workouts").update({ raw_extracted: est }).eq("id", w.id);
  return json({ estrazione: est });
});
