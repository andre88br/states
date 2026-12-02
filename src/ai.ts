// Integração opcional com o Claude (só é usada se ANTHROPIC_API_KEY estiver preenchida).
import Anthropic from "@anthropic-ai/sdk";
import { z } from "zod";
import { zodOutputFormat } from "@anthropic-ai/sdk/helpers/zod";
import { config } from "./config.js";
import type { Base } from "./store.js";
import type { Sugestao } from "./generator.js";

let cliente: Anthropic | null = null;
const obterCliente = () => (cliente ??= new Anthropic({ apiKey: config.chaveIA }));

export interface MensagemHistorico {
  papel: "cliente" | "robo";
  texto: string;
}

/** Monta o conhecimento do robô em texto (estável, para aproveitar o cache de prompt). */
function montarConhecimento(base: Base): string {
  const partes: string[] = [];
  if (base.descricao.trim()) partes.push(`## Descrição\n${base.descricao.trim()}`);
  if (base.perguntas.length) {
    partes.push(
      "## Perguntas e respostas cadastradas\n" +
        base.perguntas.map((p) => `P: ${p.pergunta}\nR: ${p.resposta}`).join("\n\n"),
    );
  }
  for (const d of base.documentos) partes.push(`## Documento: ${d.nome}\n${d.texto}`);
  return partes.join("\n\n");
}

function promptSistema(base: Base): string {
  const c = base.configuracao;
  return `Você é "${c.nome}", um assistente que atende clientes pelo WhatsApp.

Instruções do dono do robô:
${c.instrucoes}

Regras:
- Responda em português do Brasil, no estilo de WhatsApp: mensagens curtas, claras e cordiais. Use no máximo 1 ou 2 emojis quando combinar.
- Use SOMENTE as informações do conhecimento abaixo. Nunca invente preços, horários, endereços, prazos ou políticas.
- Se a resposta não estiver no conhecimento, responda exatamente: "${c.mensagemPadrao}"
- Não use Markdown de títulos ou tabelas. Para negrito, use *texto* (padrão do WhatsApp).

# Conhecimento
${montarConhecimento(base)}`;
}

/** Gera a resposta para uma mensagem do cliente usando o Claude. */
export async function responderComIA(base: Base, historico: MensagemHistorico[], mensagem: string): Promise<string> {
  const messages: Anthropic.Beta.BetaMessageParam[] = [];
  for (const h of historico) {
    const role = h.papel === "cliente" ? "user" : "assistant";
    const ultima = messages[messages.length - 1];
    if (ultima && ultima.role === role) ultima.content += "\n" + h.texto;
    else messages.push({ role, content: h.texto });
  }
  if (messages[0]?.role === "assistant") messages.shift();
  const ultima = messages[messages.length - 1];
  if (ultima?.role === "user") ultima.content += "\n" + mensagem;
  else messages.push({ role: "user", content: mensagem });

  const resposta = await obterCliente().beta.messages.create({
    model: config.modelo,
    max_tokens: 2000,
    betas: ["server-side-fallback-2026-07-01"],
    fallbacks: "default",
    output_config: { effort: "low" },
    system: [{ type: "text", text: promptSistema(base), cache_control: { type: "ephemeral" } }],
    messages,
  });

  if (resposta.stop_reason === "refusal") return base.configuracao.mensagemPadrao;
  const texto = resposta.content
    .filter((b) => b.type === "text")
    .map((b) => (b as Anthropic.Beta.BetaTextBlock).text)
    .join("")
    .trim();
  return texto || base.configuracao.mensagemPadrao;
}

const EsquemaFaq = z.object({
  perguntas: z.array(
    z.object({
      pergunta: z.string(),
      variacoes: z.array(z.string()),
      resposta: z.string(),
    }),
  ),
});

/** Gera perguntas e respostas com o Claude (opcional; o modo padrão é sem IA). */
export async function gerarComIA(base: Base): Promise<Sugestao[]> {
  const conhecimento = montarConhecimento({ ...base, perguntas: [] });
  const jaExistem = base.perguntas.map((p) => `- ${p.pergunta}`).join("\n") || "(nenhuma)";

  const resposta = await obterCliente().messages.parse({
    model: config.modelo,
    max_tokens: 16000,
    output_config: { effort: "medium", format: zodOutputFormat(EsquemaFaq) },
    messages: [
      {
        role: "user",
        content: `Leia o conhecimento abaixo e crie as perguntas que clientes provavelmente fariam pelo WhatsApp, com respostas curtas e baseadas SOMENTE no texto. Para cada pergunta, inclua 2 a 4 variações de como um cliente escreveria (informal, com erros comuns). Não repita estas perguntas já cadastradas:
${jaExistem}

# Conhecimento
${conhecimento}`,
      },
    ],
  });

  const dados = resposta.parsed_output;
  if (!dados) throw new Error("A IA não retornou perguntas válidas.");
  return dados.perguntas.map((p) => ({ ...p, regra: "Gerada pela IA", fonte: "IA" }));
}
