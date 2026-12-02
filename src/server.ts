// Painel web (API + arquivos da pasta public).
import path from "node:path";
import express, { type NextFunction, type Request, type Response } from "express";
import multer from "multer";
import { config, temIA } from "./config.js";
import { store, textosConhecimento, type Configuracao } from "./store.js";
import { extrairTexto, EXTENSOES_ACEITAS } from "./documents.js";
import { gerarSugestoes } from "./generator.js";
import { gerarComIA } from "./ai.js";
import { responder, limparHistorico } from "./responder.js";
import { desconectarWhatsApp, estadoWhatsApp } from "./whatsapp.js";

const upload = multer({ storage: multer.memoryStorage(), limits: { fileSize: 25 * 1024 * 1024 } });

type Rota = (req: Request, res: Response) => unknown;
const seguro = (fn: Rota) => (req: Request, res: Response, next: NextFunction) =>
  Promise.resolve(fn(req, res)).catch(next);

export function criarServidor() {
  const app = express();
  app.use(express.json({ limit: "5mb" }));
  app.use(express.static(path.resolve("public")));

  app.get("/api/estado", (_req, res) => {
    const b = store.obter();
    res.json({
      whatsapp: estadoWhatsApp(),
      temIA: temIA(),
      modelo: config.modelo,
      totais: { documentos: b.documentos.length, perguntas: b.perguntas.length },
    });
  });

  app.post("/api/whatsapp/desconectar", seguro(async (_req, res) => {
    await desconectarWhatsApp();
    res.json({ ok: true });
  }));

  // ----- Configuração -----
  app.get("/api/configuracao", (_req, res) => res.json(store.obter().configuracao));
  app.put("/api/configuracao", (req, res) => {
    const b = req.body as Partial<Configuracao>;
    const permitido: Partial<Configuracao> = {};
    for (const k of ["nome", "instrucoes", "mensagemBoasVindas", "mensagemPadrao"] as const) {
      if (typeof b[k] === "string") permitido[k] = b[k];
    }
    for (const k of ["ativo", "ignorarGrupos", "usarIA"] as const) {
      if (typeof b[k] === "boolean") permitido[k] = b[k];
    }
    if (Array.isArray(b.numerosIgnorados)) permitido.numerosIgnorados = b.numerosIgnorados.map(String);
    if (typeof b.atrasoSegundos === "number") permitido.atrasoSegundos = Math.min(30, Math.max(0, b.atrasoSegundos));
    res.json(store.atualizarConfiguracao(permitido));
  });

  // ----- Conhecimento -----
  app.get("/api/descricao", (_req, res) => res.json({ texto: store.obter().descricao }));
  app.put("/api/descricao", (req, res) => {
    store.definirDescricao(String(req.body?.texto ?? ""));
    res.json({ ok: true });
  });

  app.get("/api/documentos", (_req, res) => {
    res.json(store.obter().documentos.map((d) => ({
      id: d.id, nome: d.nome, criadoEm: d.criadoEm, caracteres: d.texto.length, previa: d.texto.slice(0, 300),
    })));
  });
  app.get("/api/documentos/:id", (req, res) => {
    const d = store.obter().documentos.find((x) => x.id === req.params.id);
    if (!d) return res.status(404).json({ erro: "Documento não encontrado" });
    res.json(d);
  });
  app.post("/api/documentos", upload.array("arquivos", 20), seguro(async (req, res) => {
    const arquivos = (req.files as Express.Multer.File[]) ?? [];
    const resultado: { nome: string; ok: boolean; erro?: string; caracteres?: number }[] = [];
    for (const a of arquivos) {
      const nome = Buffer.from(a.originalname, "latin1").toString("utf8");
      try {
        const texto = await extrairTexto(nome, a.buffer);
        if (!texto) throw new Error("Não encontrei texto no arquivo (PDF escaneado como imagem?)");
        store.adicionarDocumento(nome, texto);
        resultado.push({ nome, ok: true, caracteres: texto.length });
      } catch (e) {
        resultado.push({ nome, ok: false, erro: (e as Error).message });
      }
    }
    res.json({ resultado, aceitos: EXTENSOES_ACEITAS });
  }));
  app.delete("/api/documentos/:id", (req, res) => {
    store.removerDocumento(String(req.params.id));
    res.json({ ok: true });
  });

  // ----- Perguntas e respostas -----
  app.get("/api/perguntas", (_req, res) => res.json(store.obter().perguntas));
  app.post("/api/perguntas", (req, res) => {
    const itens = Array.isArray(req.body) ? req.body : [req.body];
    res.json(store.adicionarPerguntas(itens));
  });
  app.put("/api/perguntas/:id", (req, res) => {
    const { pergunta, variacoes, resposta } = req.body ?? {};
    const p = store.atualizarPergunta(String(req.params.id), {
      ...(typeof pergunta === "string" && { pergunta }),
      ...(Array.isArray(variacoes) && { variacoes: variacoes.map(String).filter(Boolean) }),
      ...(typeof resposta === "string" && { resposta }),
    });
    if (!p) return res.status(404).json({ erro: "Pergunta não encontrada" });
    res.json(p);
  });
  app.delete("/api/perguntas", (_req, res) => {
    store.removerTodasPerguntas();
    res.json({ ok: true });
  });
  app.delete("/api/perguntas/:id", (req, res) => {
    store.removerPergunta(String(req.params.id));
    res.json({ ok: true });
  });

  app.post("/api/perguntas/gerar", seguro(async (req, res) => {
    const base = store.obter();
    const textos = textosConhecimento();
    if (!textos.length) return res.status(400).json({ erro: "Adicione uma descrição ou documentos primeiro." });
    if (req.body?.modo === "ia") {
      if (!temIA()) return res.status(400).json({ erro: "Configure a chave da IA no arquivo .env para usar este modo." });
      return res.json(await gerarComIA(base));
    }
    res.json(gerarSugestoes(textos, base.perguntas));
  }));

  // ----- Teste -----
  app.post("/api/testar", seguro(async (req, res) => {
    const mensagem = String(req.body?.mensagem ?? "").trim();
    if (!mensagem) return res.status(400).json({ erro: "Mensagem vazia" });
    res.json(await responder("teste-painel", mensagem));
  }));
  app.post("/api/testar/limpar", (_req, res) => {
    limparHistorico("teste-painel");
    res.json({ ok: true });
  });

  app.use((err: Error, _req: Request, res: Response, _next: NextFunction) => {
    console.error("[Painel]", err);
    res.status(500).json({ erro: err.message || "Erro interno" });
  });

  return app;
}
