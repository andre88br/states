// Decide a resposta para uma mensagem: pergunta cadastrada > IA (opcional) > documentos > mensagem padrão.
import { store, textosConhecimento } from "./store.js";
import { definirTermosGerais, melhorPergunta, melhorTrecho } from "./matcher.js";
import { responderComIA, type MensagemHistorico } from "./ai.js";
import { temIA } from "./config.js";
import { normalizar } from "./texto.js";

export type Fonte = "pergunta" | "ia" | "documento" | "saudacao" | "agradecimento" | "padrao";

export interface Resposta {
  texto: string;
  fonte: Fonte;
  detalhe?: string;
}

const LIMIAR_PERGUNTA_CERTA = 0.85; // responde direto, mesmo com IA ligada
const LIMIAR_PERGUNTA = 0.55; // modo sem IA
const LIMIAR_TRECHO = 0.6;

const RE_SAUDACAO = /^(oi+|ola|ole|opa|e ai|eai|hey|hello|bom dia|boa tarde|boa noite|tudo bem|tudo bom|salve)\b/;
const RE_AGRADECIMENTO = /^(obrigad[oa]|obg|valeu|vlw|agradeco|muito obrigad[oa]|ok obrigad[oa])\b/;

// Histórico curto por conversa (em memória), usado pela IA para entender o contexto.
const historicos = new Map<string, MensagemHistorico[]>();

export function limparHistorico(conversa: string) {
  historicos.delete(conversa);
}

function registrar(conversa: string, papel: MensagemHistorico["papel"], texto: string) {
  const h = historicos.get(conversa) ?? [];
  h.push({ papel, texto });
  historicos.set(conversa, h.slice(-10));
}

function poucasPalavras(t: string, n: number) {
  return normalizar(t).split(" ").filter(Boolean).length <= n;
}

async function decidir(conversa: string, mensagem: string): Promise<Resposta> {
  const base = store.obter();
  const c = base.configuracao;
  const norm = normalizar(mensagem);
  // nome do robô e títulos dos textos (ex.: nome da empresa) pesam pouco na busca
  definirTermosGerais([c.nome, ...textosConhecimento().map((t) => t.texto.split("\n").find((l) => l.trim()) ?? "")]);

  if (RE_SAUDACAO.test(norm) && poucasPalavras(mensagem, 4)) {
    return { texto: c.mensagemBoasVindas, fonte: "saudacao" };
  }
  if (RE_AGRADECIMENTO.test(norm) && poucasPalavras(mensagem, 5)) {
    return { texto: "Por nada! 😊 Se precisar de mais alguma coisa, é só chamar.", fonte: "agradecimento" };
  }

  const achada = melhorPergunta(mensagem, base.perguntas);
  if (achada && achada.pontuacao >= LIMIAR_PERGUNTA_CERTA) {
    return { texto: achada.pergunta.resposta, fonte: "pergunta", detalhe: achada.pergunta.pergunta };
  }

  if (temIA() && c.usarIA) {
    try {
      const texto = await responderComIA(base, historicos.get(conversa) ?? [], mensagem);
      return { texto, fonte: "ia" };
    } catch (e) {
      console.error("[IA] Falhou, usando modo sem IA:", (e as Error).message);
    }
  }

  if (achada && achada.pontuacao >= LIMIAR_PERGUNTA) {
    return { texto: achada.pergunta.resposta, fonte: "pergunta", detalhe: achada.pergunta.pergunta };
  }

  const trecho = melhorTrecho(mensagem, textosConhecimento());
  if (trecho && trecho.pontuacao >= LIMIAR_TRECHO) {
    return { texto: trecho.texto, fonte: "documento", detalhe: trecho.fonte };
  }

  return { texto: c.mensagemPadrao, fonte: "padrao" };
}

/** Gera a resposta e guarda no histórico da conversa. */
export async function responder(conversa: string, mensagem: string): Promise<Resposta> {
  const r = await decidir(conversa, mensagem);
  registrar(conversa, "cliente", mensagem);
  registrar(conversa, "robo", r.texto);
  return r;
}
