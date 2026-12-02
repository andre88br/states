// Gera perguntas e respostas automaticamente a partir dos textos, SEM IA (só regras).
import { frases, limitar, normalizar, palavrasChave, primeiraMaiuscula } from "./texto.js";
import type { Pergunta } from "./store.js";

export interface Sugestao {
  pergunta: string;
  variacoes: string[];
  resposta: string;
  regra: string;
  fonte: string;
}

// ---------- Temas comuns de atendimento ----------
interface Tema {
  id: string;
  pergunta: string;
  variacoes: string[];
  padrao: RegExp;
}

const TEMAS: Tema[] = [
  {
    id: "horario",
    pergunta: "Qual o horário de funcionamento?",
    variacoes: ["Que horas abre?", "Que horas fecha?", "Abre sábado?", "Horário de atendimento"],
    padrao: /hor[aá]rio|funcionamos|funciona de|abrimos|fechamos|aberto|\b\d{1,2}\s?h(\d{2})?\b|\b\d{1,2}:\d{2}\b|segunda|s[aá]bado|domingo|feriado/i,
  },
  {
    id: "endereco",
    pergunta: "Qual o endereço?",
    variacoes: ["Onde fica?", "Onde vocês estão localizados?", "Localização"],
    padrao: /endere[cç]o|\brua\b|\bav\.|avenida|\bbairro\b|localizad|\bcep\b|estamos na|ficamos na/i,
  },
  {
    id: "telefone",
    pergunta: "Qual o telefone de contato?",
    variacoes: ["Tem telefone?", "Qual o número para contato?", "WhatsApp"],
    padrao: /telefone|\(?\d{2}\)?\s?9?\d{4}[-\s]?\d{4}|celular|fone\b/i,
  },
  {
    id: "email",
    pergunta: "Qual o e-mail?",
    variacoes: ["Tem e-mail?", "E-mail para contato"],
    padrao: /[\w.-]+@[\w-]+\.[\w.]+/,
  },
  {
    id: "preco",
    pergunta: "Quais são os preços?",
    variacoes: ["Quanto custa?", "Qual o valor?", "Tabela de preços"],
    padrao: /R\$\s?\d|pre[çc]o|\bvalor(es)?\b|\bcusta\b|mensalidade|a partir de/i,
  },
  {
    id: "pagamento",
    pergunta: "Quais as formas de pagamento?",
    variacoes: ["Aceita Pix?", "Aceita cartão?", "Posso parcelar?", "Como posso pagar?"],
    padrao: /\bpix\b|cart[aã]o|boleto|parcel|forma[s]? de pagamento|pagamento|\bdinheiro\b/i,
  },
  {
    id: "entrega",
    pergunta: "Vocês fazem entrega?",
    variacoes: ["Tem delivery?", "Qual o valor do frete?", "Entregam na minha cidade?", "Posso retirar?"],
    padrao: /entrega|\bfrete\b|\benvio\b|enviamos|delivery|retirada|retirar/i,
  },
  {
    id: "prazo",
    pergunta: "Qual o prazo?",
    variacoes: ["Quanto tempo demora?", "Em quantos dias fica pronto?"],
    padrao: /\bprazo|dias [uú]teis|\d+\s?(dias|horas|semanas)\b|anteced[eê]ncia/i,
  },
  {
    id: "troca",
    pergunta: "Como funciona a troca e a garantia?",
    variacoes: ["Posso trocar?", "Tem garantia?", "Como faço uma devolução?"],
    padrao: /garantia|\btroca|devolu|reembolso/i,
  },
  {
    id: "agendamento",
    pergunta: "Como faço para agendar?",
    variacoes: ["Quero marcar um horário", "Como faço uma reserva?", "Precisa agendar?"],
    padrao: /agend|marcar|reserva/i,
  },
  {
    id: "redes",
    pergunta: "Qual o site ou Instagram?",
    variacoes: ["Tem Instagram?", "Qual o site?", "Redes sociais"],
    padrao: /https?:\/\/|www\.|instagram|facebook|tiktok|\bsite\b/i,
  },
];

// ---------- Estrutura do texto ----------
const RE_ITEM_LISTA = /^\s*(?:[-*•▪◦·–]|\d{1,2}[.)]|[a-z][)])\s+/i;
const RE_PERGUNTA_PREFIXO = /^\s*(?:\d{1,2}[.)]\s*|[-*•]\s*|p(?:ergunta)?\s*[:.-]\s*)/i;
const RE_RESPOSTA_PREFIXO = /^\s*(?:r(?:esposta)?\s*[:.-]\s*)/i;

interface Secao {
  titulo: string;
  linhas: string[];
}

function ehTitulo(linha: string, anterior: string | undefined, proxima: string | undefined): string | null {
  const l = linha.trim();
  const md = l.match(/^#{1,6}\s+(.+)$/);
  if (md) return md[1].replace(/[:#]+$/, "").trim();
  if (l.length < 3 || l.length > 70 || l.endsWith("?") || RE_ITEM_LISTA.test(l)) return null;
  if (/^[^:]{2,60}:$/.test(l)) return l.slice(0, -1).trim(); // "Serviços:"
  const letras = l.replace(/[^A-Za-zÀ-ú]/g, "");
  if (letras.length >= 3 && letras === letras.toUpperCase() && /[A-Z]/.test(letras)) return l; // CAIXA ALTA
  // linha curta, sem pontuação final, entre linha vazia e conteúdo
  const palavras = l.split(/\s+/).length;
  if (palavras <= 6 && !/[.,;!]$/.test(l) && !l.includes(":") && (anterior === undefined || !anterior.trim()) && proxima?.trim()) {
    return l;
  }
  return null;
}

function separarSecoes(texto: string): Secao[] {
  const linhas = texto.replace(/\r/g, "").split("\n");
  const secoes: Secao[] = [{ titulo: "", linhas: [] }];
  linhas.forEach((linha, i) => {
    const t = ehTitulo(linha, linhas[i - 1], linhas.slice(i + 1).find((x) => x.trim()));
    if (t) secoes.push({ titulo: t, linhas: [] });
    else secoes[secoes.length - 1].linhas.push(linha);
  });
  return secoes.filter((s) => s.titulo || s.linhas.some((l) => l.trim()));
}

// ---------- Ajuda com gramática ----------
function artigo(palavra: string): { def: string; plural: boolean } {
  const p = normalizar(palavra.split(/\s+/)[0] || "");
  const plural = /s$/.test(p) && p.length > 3;
  const base = plural ? p.replace(/s$/, "") : p;
  const fem = /(a|cao|dade|gem|tude|ie)$/.test(base) && !/(dia|mapa|sistema|problema|tema|programa|clima)$/.test(base);
  return { def: plural ? (fem ? "as" : "os") : fem ? "a" : "o", plural };
}

const minusculaInicial = (t: string) =>
  /^(O|A|Os|As|Um|Uma)\s/.test(t) || /^[A-ZÀ-Ú][a-zà-ú]/.test(t) ? t.charAt(0).toLowerCase() + t.slice(1) : t;

/** "PADARIA PÃO QUENTE" -> "Padaria Pão Quente" */
function semCaixaAlta(t: string): string {
  const letras = t.replace(/[^A-Za-zÀ-ú]/g, "");
  if (letras !== letras.toUpperCase()) return t;
  return t.toLowerCase().replace(/(^|\s)(\S)/g, (_m, e, c) => e + c.toUpperCase());
}

function perguntaQual(chave: string): string {
  const c = minusculaInicial(chave.trim());
  const { def, plural } = artigo(c);
  return plural ? `Quais são ${def} ${c}?` : `Qual é ${def} ${c}?`;
}

function perguntaLista(titulo: string): string {
  const c = minusculaInicial(titulo.trim());
  const { def } = artigo(c);
  return `Quais são ${def} ${c}?`;
}

// ---------- Regras ----------
function regraFaq(texto: string, fonte: string): Sugestao[] {
  const out: Sugestao[] = [];
  const linhas = texto.replace(/\r/g, "").split("\n");
  for (let i = 0; i < linhas.length; i++) {
    const l = linhas[i].trim();
    if (!l.endsWith("?") || l.length < 8) continue;
    const pergunta = l.replace(RE_PERGUNTA_PREFIXO, "").trim();
    const resposta: string[] = [];
    for (let j = i + 1; j < linhas.length; j++) {
      const r = linhas[j].trim();
      if (!r) { if (resposta.length) break; else continue; }
      if (r.endsWith("?") || /^#{1,6}\s/.test(r)) break;
      resposta.push(r.replace(RE_RESPOSTA_PREFIXO, ""));
    }
    if (resposta.length) out.push({ pergunta, variacoes: [], resposta: limitar(resposta.join("\n")), regra: "Pergunta do documento", fonte });
  }
  return out;
}

function regraChaveValor(texto: string, fonte: string): Sugestao[] {
  const out: Sugestao[] = [];
  for (const linha of texto.split("\n")) {
    const l = linha.replace(RE_ITEM_LISTA, "").trim();
    const m = l.match(/^([A-Za-zÀ-ú][^:?]{1,40}):\s+(.{2,})$/);
    if (!m || /https?$/i.test(m[1]) || m[1].split(/\s+/).length > 5) continue;
    const chave = m[1].trim();
    if (RE_RESPOSTA_PREFIXO.test(chave + ":") || /^p(ergunta)?$/i.test(chave)) continue;
    const valor = m[2].trim();
    const ehPreco = /^(R\$|\$|a partir de R\$)\s?\d/i.test(valor);
    const { def } = artigo(minusculaInicial(chave));
    out.push({
      pergunta: ehPreco ? `Quanto custa ${def} ${minusculaInicial(chave)}?` : perguntaQual(chave),
      variacoes: [chave],
      resposta: `${primeiraMaiuscula(chave)}: ${valor}`,
      regra: "Informação (chave: valor)",
      fonte,
    });
  }
  return out;
}

function regraTemas(texto: string, fonte: string): Sugestao[] {
  const out: Sugestao[] = [];
  const titulos = new Set(separarSecoes(texto).map((s) => s.titulo));
  const fs = frases(texto).filter((f) => !f.endsWith("?") && !titulos.has(f.replace(/^#+\s*/, "").replace(/:$/, "").trim()));
  for (const tema of TEMAS) {
    const achadas = fs.filter((f) => tema.padrao.test(f));
    if (!achadas.length) continue;
    // Prefere frases que citam a palavra principal do tema
    const principal = palavrasChave(tema.pergunta);
    achadas.sort((a, b) => {
      const pa = palavrasChave(a).filter((p) => principal.includes(p)).length;
      const pb = palavrasChave(b).filter((p) => principal.includes(p)).length;
      return pb - pa;
    });
    out.push({
      pergunta: tema.pergunta,
      variacoes: tema.variacoes,
      resposta: limitar([...new Set(achadas.slice(0, 3))].join("\n"), 600),
      regra: "Tema comum de atendimento",
      fonte,
    });
  }
  return out;
}

function regraDefinicoes(texto: string, fonte: string): Sugestao[] {
  const out: Sugestao[] = [];
  const proibidos = /^(isso|isto|ele|ela|eles|elas|este|esta|esse|essa|o que|que|qual|aqui|hoje|tudo|nosso objetivo|o objetivo|o prazo|o valor|o horario|o pagamento|a entrega)\b/i;
  for (const f of frases(texto)) {
    const m = f.match(/^(.{2,60}?)\s+(é|são|significa|consiste em|refere-se a)\s+(.{8,})$/);
    if (!m) continue;
    const sujeito = m[1].replace(RE_ITEM_LISTA, "").trim();
    if (sujeito.split(/\s+/).length > 6 || proibidos.test(normalizar(sujeito)) || /[,;:]/.test(sujeito)) continue;
    const verbo = m[2] === "são" ? "são" : "é";
    out.push({
      pergunta: `O que ${verbo} ${minusculaInicial(sujeito)}?`,
      variacoes: [sujeito],
      resposta: limitar(f, 500),
      regra: "Definição",
      fonte,
    });
  }
  return out;
}

function regraSecoes(texto: string, fonte: string): Sugestao[] {
  const out: Sugestao[] = [];
  const primeiraLinha = texto.split("\n").map((l) => l.trim()).find(Boolean) ?? "";
  for (const s of separarSecoes(texto)) {
    if (!s.titulo || primeiraLinha.replace(/^#+\s*/, "").startsWith(s.titulo)) continue; // título do documento
    if (/perguntas frequentes|\bfaq\b|d[uú]vidas/i.test(s.titulo)) continue; // já tratado pela regra de FAQ
    const conteudo = s.linhas.map((l) => l.trim()).filter(Boolean);
    if (!conteudo.length) continue;
    if (conteudo.filter((l) => l.endsWith("?")).length >= conteudo.length / 3) continue;
    const itens = conteudo.filter((l) => RE_ITEM_LISTA.test(l));
    const titulo = semCaixaAlta(s.titulo.replace(/^sobre\s+/i, "").trim());
    const ehLista = itens.length >= 2 && itens.length >= conteudo.length / 2;
    const pergunta = ehLista ? perguntaLista(titulo) : `O que você pode me dizer sobre ${minusculaInicial(titulo)}?`;
    const resposta = ehLista
      ? conteudo.map((l) => (RE_ITEM_LISTA.test(l) ? "• " + l.replace(RE_ITEM_LISTA, "") : l)).join("\n")
      : conteudo.join("\n");
    out.push({ pergunta, variacoes: [titulo], resposta: limitar(resposta), regra: ehLista ? "Lista" : "Seção do documento", fonte });
  }
  return out;
}

function regraSobre(texto: string, fonte: string): Sugestao[] {
  // Primeiro parágrafo "de verdade" vira "Quem são vocês / O que fazem?"
  const paragrafo = texto
    .split(/\n\s*\n/)
    .map((p) => p.trim())
    .find((p) => p.length > 60 && !p.endsWith("?") && !RE_ITEM_LISTA.test(p));
  if (!paragrafo) return [];
  return [{
    pergunta: "O que vocês fazem?",
    variacoes: ["Quem são vocês?", "Sobre a empresa", "O que é a empresa?", "Me fale sobre vocês"],
    resposta: limitar(paragrafo, 600),
    regra: "Apresentação",
    fonte,
  }];
}

// ---------- Remoção de duplicadas ----------
function parecidas(a: string, b: string): boolean {
  const ta = new Set(palavrasChave(a)), tb = new Set(palavrasChave(b));
  if (!ta.size || !tb.size) return normalizar(a) === normalizar(b);
  let inter = 0;
  for (const t of ta) if (tb.has(t)) inter++;
  return inter / Math.min(ta.size, tb.size) >= 0.8 && inter / Math.max(ta.size, tb.size) >= 0.6;
}

/** Gera sugestões de perguntas e respostas a partir dos textos. */
export function gerarSugestoes(textos: { fonte: string; texto: string }[], existentes: Pergunta[] = []): Sugestao[] {
  const todas: Sugestao[] = [];
  // A ordem define a prioridade quando duas regras geram a mesma pergunta.
  for (const { fonte, texto } of textos) todas.push(...regraFaq(texto, fonte));
  for (const { fonte, texto } of textos) todas.push(...regraTemas(texto, fonte));
  for (const { fonte, texto } of textos) todas.push(...regraChaveValor(texto, fonte));
  if (textos[0]) todas.push(...regraSobre(textos[0].texto, textos[0].fonte));
  for (const { fonte, texto } of textos) todas.push(...regraSecoes(texto, fonte));
  for (const { fonte, texto } of textos) todas.push(...regraDefinicoes(texto, fonte));

  const finais: Sugestao[] = [];
  for (const s of todas) {
    if (!s.pergunta.trim() || !s.resposta.trim()) continue;
    if (existentes.some((e) => parecidas(e.pergunta, s.pergunta))) continue;
    const dup = finais.find((f) => parecidas(f.pergunta, s.pergunta));
    if (dup) {
      // Mesmo tema vindo de outro documento: junta as respostas
      if (dup.regra === s.regra && dup.fonte !== s.fonte && !dup.resposta.includes(s.resposta)) {
        dup.resposta = limitar(dup.resposta + "\n" + s.resposta);
      }
      continue;
    }
    if (finais.some((f) => normalizar(f.resposta) === normalizar(s.resposta) && f.regra !== "Tema comum de atendimento")) continue;
    finais.push(s);
  }
  return finais.slice(0, 150);
}
