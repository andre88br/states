// Busca sem IA: encontra a pergunta cadastrada ou o trecho de documento mais parecido.
import { palavrasChave, frases, limitar, normalizar } from "./texto.js";
import type { Pergunta } from "./store.js";

interface Indice {
  idf: Map<string, number>;
  total: number;
}

function criarIndice(textos: string[][]): Indice {
  const df = new Map<string, number>();
  for (const t of textos) for (const p of new Set(t)) df.set(p, (df.get(p) ?? 0) + 1);
  const idf = new Map<string, number>();
  const n = Math.max(textos.length, 1);
  for (const [p, f] of df) idf.set(p, Math.log(1 + (n - f + 0.5) / (f + 0.5)) + 0.2);
  return { idf, total: n };
}

// Palavras muito gerais (ex.: nome do negócio) quase não contam na comparação.
let termosGerais = new Set<string>();
export function definirTermosGerais(textos: string[]) {
  termosGerais = new Set(textos.flatMap(palavrasChave));
}

const peso = (ind: Indice, p: string) =>
  termosGerais.has(p) ? 0.15 : ind.idf.get(p) ?? Math.log(1 + ind.total) + 0.2;

/** Duas palavras "batem" se forem iguais ou uma for prefixo da outra (com tamanho mínimo). */
function bate(a: string, b: string): number {
  if (a === b) return 1;
  if (a.length >= 4 && b.length >= 4 && (a.startsWith(b) || b.startsWith(a))) return 0.8;
  return 0;
}

/** Quanto de `de` (ponderado por importância) aparece em `em` (e, com crédito parcial, em `extra`). */
function cobertura(ind: Indice, de: string[], em: string[], extra: string[] = []): number {
  const unicos = [...new Set(de)];
  if (!unicos.length) return 0;
  let soma = 0, totalPeso = 0;
  for (const p of unicos) {
    const w = peso(ind, p);
    totalPeso += w;
    let melhor = 0;
    for (const q of em) { melhor = Math.max(melhor, bate(p, q)); if (melhor === 1) break; }
    if (melhor < 0.7) for (const q of extra) melhor = Math.max(melhor, 0.7 * bate(p, q));
    soma += w * melhor;
  }
  return soma / totalPeso;
}

export interface ResultadoPergunta {
  pergunta: Pergunta;
  pontuacao: number;
}

/** Pontua cada pergunta cadastrada e devolve a melhor. */
export function melhorPergunta(mensagem: string, perguntas: Pergunta[]): ResultadoPergunta | null {
  if (!perguntas.length) return null;
  // Igual (ignorando acentos e pontuação) a uma pergunta ou variação: acerto direto
  const exata = normalizar(mensagem);
  const igual = perguntas.find((p) => [p.pergunta, ...p.variacoes].some((v) => normalizar(v) === exata));
  if (igual) return { pergunta: igual, pontuacao: 1 };

  const consulta = palavrasChave(mensagem);
  if (!consulta.length) return null;

  const variantesPorPergunta = perguntas.map((p) => [p.pergunta, ...p.variacoes].map(palavrasChave));
  const respostas = perguntas.map((p) => palavrasChave(p.resposta));
  const ind = criarIndice(variantesPorPergunta.map((vs, i) => [...vs.flat(), ...respostas[i]]));

  let melhor: ResultadoPergunta | null = null;
  perguntas.forEach((p, i) => {
    for (const v of variantesPorPergunta[i]) {
      if (!v.length) continue;
      const r = cobertura(ind, consulta, v, respostas[i]); // quanto da mensagem está na pergunta (ou na resposta)
      const pr = cobertura(ind, v, consulta); // quanto da pergunta está na mensagem
      if (!r || !pr) continue;
      // F-beta com beta=2: valoriza mais cobrir a mensagem do cliente
      const f = (5 * r * pr) / (4 * pr + r);
      if (!melhor || f > melhor.pontuacao) melhor = { pergunta: p, pontuacao: f };
    }
  });
  return melhor;
}

export interface ResultadoTrecho {
  texto: string;
  fonte: string;
  pontuacao: number;
}

/** Divide os textos em trechos (parágrafos) para busca. */
function trechos(textos: { fonte: string; texto: string }[]) {
  const out: { fonte: string; texto: string }[] = [];
  for (const { fonte, texto } of textos) {
    const blocos = texto.split(/\n\s*\n/).map((b) => b.trim()).filter(Boolean);
    for (const b of blocos) {
      if (b.length <= 900) { out.push({ fonte, texto: b }); continue; }
      // parágrafo grande: agrupa de 3 em 3 frases
      const fs = frases(b);
      for (let i = 0; i < fs.length; i += 3) out.push({ fonte, texto: fs.slice(i, i + 3).join(" ") });
    }
  }
  return out;
}

/** Procura o trecho dos documentos/descrição que melhor responde à mensagem. */
export function melhorTrecho(mensagem: string, textos: { fonte: string; texto: string }[]): ResultadoTrecho | null {
  const consulta = palavrasChave(mensagem);
  if (!consulta.length) return null;
  const lista = trechos(textos);
  if (!lista.length) return null;
  const tokens = lista.map((t) => palavrasChave(t.texto));
  const ind = criarIndice(tokens);

  let melhor: ResultadoTrecho | null = null;
  lista.forEach((t, i) => {
    const c = cobertura(ind, consulta, tokens[i]);
    // pequeno bônus para trechos mais curtos (respostas mais diretas)
    const pont = c - Math.min(tokens[i].length, 200) / 4000;
    if (!melhor || pont > melhor.pontuacao) melhor = { texto: t.texto, fonte: t.fonte, pontuacao: pont };
  });
  if (!melhor) return null;
  const m = melhor as ResultadoTrecho;

  // Se o trecho for grande, mantém só as frases que têm relação com a pergunta.
  if (m.texto.length > 400 || frases(m.texto).length > 2) {
    const pontuadas = frases(m.texto).map((f) => ({ f, c: cobertura(ind, consulta, palavrasChave(f)) }));
    const maior = Math.max(...pontuadas.map((x) => x.c));
    const relevantes = pontuadas.filter((x) => x.c > 0 && x.c >= maior * 0.6).slice(0, 3);
    if (relevantes.length) m.texto = relevantes.map((x) => x.f.replace(/^\s*[-*•]\s+/, "")).join("\n");
  }
  m.texto = limitar(m.texto, 600);
  return m;
}
