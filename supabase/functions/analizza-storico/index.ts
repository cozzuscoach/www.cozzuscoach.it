import { createClient } from "npm:@supabase/supabase-js@2";

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (b: unknown, s = 200) =>
  new Response(JSON.stringify(b), { status: s, headers: { ...CORS, "Content-Type": "application/json" } });

const METRICHE = [
  "passo_medio_s_km", "fc_media", "cadenza_media_spm", "lunghezza_passo_m",
  "oscillazione_verticale_cm", "tempo_contatto_ms", "potenza_media_w",
] as const;

const media = (a: number[]) => a.reduce((s, x) => s + x, 0) / a.length;

// pendenza della regressione lineare sui valori in ordine cronologico
function pendenza(v: number[]): number | null {
  if (v.length < 3) return null;
  const n = v.length, xm = (n - 1) / 2, ym = media(v);
  let num = 0, den = 0;
  v.forEach((y, i) => { num += (i - xm) * (y - ym); den += (i - xm) ** 2; });
  return den ? num / den : null;
}

const arrot = (x: number | null, d = 2) => (x == null ? null : Math.round(x * 10 ** d) / 10 ** d);

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: CORS });
  if (req.method !== "POST") return json({ error: "metodo non ammesso" }, 405);

  const token = (req.headers.get("authorization") || "").replace("Bearer ", "");
  const admin = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);

  const { data: u } = await admin.auth.getUser(token);
  if (!u?.user) return json({ error: "non autenticato" }, 401);

  const { athlete_id } = await req.json();
  const { data: me } = await admin.from("profiles").select("role").eq("id", u.user.id).single();
  const { data: ath } = await admin.from("profiles").select("coach_id").eq("id", athlete_id).single();
  if (me?.role !== "coach" || ath?.coach_id !== u.user.id) return json({ error: "non autorizzato" }, 403);

  // 1. sedute confermate, raggruppate per tipo dichiarato
  const { data: rows } = await admin.from("workouts")
    .select("day,tipo_dichiarato,raw_extracted")
    .eq("athlete_id", athlete_id).eq("estrazione_confermata", true).order("day");
  const valide = (rows || []).filter((r) => r.raw_extracted && r.tipo_dichiarato);
  if (!valide.length) return json({ error: "nessuno screenshot confermato" }, 400);

  const perTipo = new Map<string, typeof valide>();
  for (const r of valide) perTipo.set(r.tipo_dichiarato, [...(perTipo.get(r.tipo_dichiarato) || []), r]);

  // 2. confronti calcolati nel codice, mai dall'AI
  const riepilogo = [...perTipo].map(([tipo, seq]) => {
    const ultima = seq[seq.length - 1];
    const precedenti = seq.slice(0, -1);
    const metriche: Record<string, unknown> = {};
    for (const m of METRICHE) {
      const tutti = seq.map((r) => r.raw_extracted[m]).filter((x) => typeof x === "number") as number[];
      const prec = precedenti.map((r) => r.raw_extracted[m]).filter((x) => typeof x === "number") as number[];
      const ult = ultima.raw_extracted[m];
      if (typeof ult !== "number" || !prec.length) continue;
      const mp = media(prec);
      metriche[m] = {
        ultimo: ult,
        media_precedenti: arrot(mp),
        differenza: arrot(ult - mp),
        tendenza_ultime_8: arrot(pendenza(tutti.slice(-8)), 3),
        n_rilevazioni: tutti.length,
      };
    }
    return { tipo, sedute: seq.length, ultima_seduta: ultima.day, confrontabile: seq.length >= 2, metriche };
  });

  // 3. commento dell'AI sui numeri già calcolati
  const prompt = `Sei un allenatore di corsa esperto. Ti passo confronti già calcolati dal sistema: non rifare i calcoli e non inventare numeri.
Per ogni tipo di seduta: ultimo valore, media delle sedute precedenti dello stesso tipo, differenza e tendenza sulle ultime 8.
Metriche: passo medio in secondi al km (più basso = più veloce); FC media; cadenza in passi al minuto; lunghezza passo in metri; oscillazione verticale in cm (in genere più bassa = meglio); tempo di contatto a terra in ms (in genere più basso = meglio); potenza media in W.
Confronta solo sedute dello stesso tipo. Rispondi in italiano con questo JSON:
{"confronto": "testo breve sull'andamento per tipo di seduta",
 "punti_deboli": ["..."],
 "linee_per_migliorare": ["..."],
 "avvertenze": "testo breve"}
Regole: usa solo i numeri forniti. Se un tipo ha meno di 3 sedute, dillo nelle avvertenze. Le linee per migliorare sono indicazioni generali di allenamento (forza, cadenza, mobilità, carico) collegate ai punti deboli emersi, da validare dal coach. Niente diagnosi mediche. Tono sobrio e concreto.
DATI: ${JSON.stringify(riepilogo)}`;

  const gem = await fetch(
    `https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent?key=${Deno.env.get("GEMINI_API_KEY")}`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        contents: [{ parts: [{ text: prompt }] }],
        generationConfig: { temperature: 0, responseMimeType: "application/json" },
      }),
    },
  );
  if (!gem.ok) return json({ error: "analisi AI non riuscita" }, 502);
  const g = await gem.json();
  let risultato;
  try {
    risultato = JSON.parse(g.candidates[0].content.parts[0].text);
  } catch {
    return json({ error: "risposta AI non leggibile" }, 502);
  }

  // 4. salvataggio: bozza visibile solo al coach
  const ultimaSeduta = valide[valide.length - 1].day;
  const { data: row, error } = await admin.from("analisi_atleta").insert({
    athlete_id, coach_id: u.user.id, ultima_seduta: ultimaSeduta, riepilogo, risultato,
  }).select().single();
  if (error) return json({ error: error.message }, 500);
  return json({ analisi: row });
});
