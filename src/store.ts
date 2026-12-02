import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { config } from "./config.js";

export interface Configuracao {
  nome: string;
  instrucoes: string;
  mensagemBoasVindas: string;
  mensagemPadrao: string;
  ativo: boolean;
  ignorarGrupos: boolean;
  numerosIgnorados: string[];
  usarIA: boolean;
  atrasoSegundos: number;
}

export interface Documento {
  id: string;
  nome: string;
  texto: string;
  criadoEm: string;
}

export type Origem = "manual" | "automatica" | "ia";

export interface Pergunta {
  id: string;
  pergunta: string;
  variacoes: string[];
  resposta: string;
  origem: Origem;
  criadoEm: string;
}

export interface Base {
  configuracao: Configuracao;
  descricao: string;
  documentos: Documento[];
  perguntas: Pergunta[];
}

const ARQUIVO = path.join(config.pastaDados, "base.json");

const PADRAO: Base = {
  configuracao: {
    nome: "Assistente",
    instrucoes: "Seja educado, simpático e objetivo. Responda em mensagens curtas.",
    mensagemBoasVindas: "Olá! 👋 Sou o assistente virtual. Como posso ajudar?",
    mensagemPadrao: "Desculpe, não tenho essa informação. Um atendente vai te responder em breve. 🙏",
    ativo: true,
    ignorarGrupos: true,
    numerosIgnorados: [],
    usarIA: true,
    atrasoSegundos: 2,
  },
  descricao: "",
  documentos: [],
  perguntas: [],
};

let base: Base = carregar();

function carregar(): Base {
  try {
    const dados = JSON.parse(fs.readFileSync(ARQUIVO, "utf8")) as Partial<Base>;
    return {
      ...PADRAO,
      ...dados,
      configuracao: { ...PADRAO.configuracao, ...(dados.configuracao ?? {}) },
    };
  } catch {
    return structuredClone(PADRAO);
  }
}

function salvar() {
  fs.mkdirSync(config.pastaDados, { recursive: true });
  const tmp = ARQUIVO + ".tmp";
  fs.writeFileSync(tmp, JSON.stringify(base, null, 2));
  fs.renameSync(tmp, ARQUIVO);
}

export const novoId = () => crypto.randomUUID();
const agora = () => new Date().toISOString();

export const store = {
  obter: (): Base => base,

  atualizarConfiguracao(parcial: Partial<Configuracao>) {
    base.configuracao = { ...base.configuracao, ...parcial };
    salvar();
    return base.configuracao;
  },

  definirDescricao(texto: string) {
    base.descricao = texto;
    salvar();
  },

  adicionarDocumento(nome: string, texto: string): Documento {
    const doc = { id: novoId(), nome, texto, criadoEm: agora() };
    base.documentos.push(doc);
    salvar();
    return doc;
  },

  removerDocumento(id: string) {
    base.documentos = base.documentos.filter((d) => d.id !== id);
    salvar();
  },

  adicionarPerguntas(itens: { pergunta: string; variacoes?: string[]; resposta: string; origem?: Origem }[]): Pergunta[] {
    const novas = itens
      .filter((i) => i.pergunta?.trim() && i.resposta?.trim())
      .map((i) => ({
        id: novoId(),
        pergunta: i.pergunta.trim(),
        variacoes: (i.variacoes ?? []).map((v) => v.trim()).filter(Boolean),
        resposta: i.resposta.trim(),
        origem: i.origem ?? "manual",
        criadoEm: agora(),
      }));
    base.perguntas.push(...novas);
    salvar();
    return novas;
  },

  atualizarPergunta(id: string, parcial: Partial<Pick<Pergunta, "pergunta" | "variacoes" | "resposta">>) {
    const p = base.perguntas.find((x) => x.id === id);
    if (!p) return null;
    Object.assign(p, parcial);
    salvar();
    return p;
  },

  removerPergunta(id: string) {
    base.perguntas = base.perguntas.filter((p) => p.id !== id);
    salvar();
  },

  removerTodasPerguntas() {
    base.perguntas = [];
    salvar();
  },
};

/** Todo o conhecimento em texto (descrição + documentos). */
export function textosConhecimento(): { fonte: string; texto: string }[] {
  const out: { fonte: string; texto: string }[] = [];
  if (base.descricao.trim()) out.push({ fonte: "Descrição", texto: base.descricao });
  for (const d of base.documentos) out.push({ fonte: d.nome, texto: d.texto });
  return out;
}
