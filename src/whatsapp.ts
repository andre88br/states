// Conexão com o WhatsApp via QR Code (WhatsApp Web), usando a biblioteca Baileys.
import fs from "node:fs";
import makeWASocket, {
  Browsers,
  DisconnectReason,
  fetchLatestBaileysVersion,
  useMultiFileAuthState,
  type WAMessage,
  type WASocket,
} from "baileys";
import pino from "pino";
import QRCode from "qrcode";
import { config } from "./config.js";
import { store } from "./store.js";
import { responder } from "./responder.js";

export type StatusWhatsApp = "iniciando" | "aguardando_qr" | "conectado" | "desconectado";

const estado = {
  status: "iniciando" as StatusWhatsApp,
  qr: null as string | null, // imagem (data URL) do QR Code
  numero: null as string | null,
};

let sock: WASocket | null = null;
let tentativas = 0;

export const estadoWhatsApp = () => ({ ...estado });

const espera = (ms: number) => new Promise((r) => setTimeout(r, ms));
const digitos = (t?: string | null) => (t ?? "").split("@")[0].split(":")[0].replace(/\D/g, "");

function textoDaMensagem(m: WAMessage): string {
  const msg = m.message;
  if (!msg) return "";
  return (
    msg.conversation ||
    msg.extendedTextMessage?.text ||
    msg.imageMessage?.caption ||
    msg.videoMessage?.caption ||
    msg.ephemeralMessage?.message?.conversation ||
    msg.ephemeralMessage?.message?.extendedTextMessage?.text ||
    ""
  ).trim();
}

async function tratarMensagem(m: WAMessage) {
  const c = store.obter().configuracao;
  const jid = m.key.remoteJid;
  if (!sock || !jid || m.key.fromMe || !c.ativo) return;
  if (jid === "status@broadcast" || jid.endsWith("@newsletter") || jid.endsWith("@broadcast")) return;
  if (c.ignorarGrupos && jid.endsWith("@g.us")) return;

  const ignorados = c.numerosIgnorados.map(digitos).filter(Boolean);
  const numeros = [digitos(jid), digitos(m.key.remoteJidAlt), digitos(m.key.participant)].filter(Boolean);
  if (numeros.some((n) => ignorados.some((i) => n.endsWith(i) || i.endsWith(n)))) return;

  const texto = textoDaMensagem(m);
  if (!texto) return; // áudios, figurinhas etc. são ignorados

  console.log(`[WhatsApp] ${m.pushName ?? jid}: ${texto}`);
  try {
    await sock.readMessages([m.key]);
    await sock.sendPresenceUpdate("composing", jid);
    const [resposta] = await Promise.all([responder(jid, texto), espera(Math.max(0, c.atrasoSegundos) * 1000)]);
    await sock.sendPresenceUpdate("paused", jid);
    await sock.sendMessage(jid, { text: resposta.texto });
    console.log(`[Robô -> ${m.pushName ?? jid}] (${resposta.fonte}) ${resposta.texto}`);
  } catch (e) {
    console.error("[WhatsApp] Erro ao responder:", (e as Error).message);
  }
}

export async function iniciarWhatsApp(): Promise<void> {
  const { state, saveCreds } = await useMultiFileAuthState(config.pastaAuth);
  let version: [number, number, number] | undefined;
  try {
    version = (await fetchLatestBaileysVersion()).version;
  } catch {
    /* usa a versão padrão da biblioteca */
  }

  sock = makeWASocket({
    auth: state,
    version,
    logger: pino({ level: "silent" }),
    browser: Browsers.appropriate("Robô de Atendimento"),
    markOnlineOnConnect: false,
    syncFullHistory: false,
  });

  sock.ev.on("creds.update", saveCreds);

  sock.ev.on("connection.update", async (u) => {
    if (u.qr) {
      estado.status = "aguardando_qr";
      estado.qr = await QRCode.toDataURL(u.qr, { margin: 1, width: 300 });
      console.log(`[WhatsApp] Escaneie o QR Code no painel: http://localhost:${config.porta}`);
    }
    if (u.connection === "open") {
      tentativas = 0;
      estado.status = "conectado";
      estado.qr = null;
      estado.numero = digitos(sock?.user?.id) || null;
      console.log(`[WhatsApp] Conectado! Número: ${estado.numero}`);
    }
    if (u.connection === "close") {
      const codigo = (u.lastDisconnect?.error as { output?: { statusCode?: number } } | undefined)?.output?.statusCode;
      estado.status = "desconectado";
      estado.numero = null;
      if (codigo === DisconnectReason.loggedOut) {
        console.log("[WhatsApp] Sessão encerrada no celular. Gerando novo QR Code...");
        fs.rmSync(config.pastaAuth, { recursive: true, force: true });
        await espera(1000);
      } else {
        tentativas++;
        const atraso = Math.min(30, 2 ** Math.min(tentativas, 5));
        console.log(`[WhatsApp] Conexão caiu (código ${codigo ?? "?"}). Reconectando em ${atraso}s...`);
        await espera(atraso * 1000);
      }
      iniciarWhatsApp().catch((e) => console.error("[WhatsApp] Falha ao reconectar:", e));
    }
  });

  sock.ev.on("messages.upsert", ({ messages, type }) => {
    if (type !== "notify") return;
    for (const m of messages) void tratarMensagem(m);
  });
}

/** Desconecta o número atual e gera um novo QR Code. */
export async function desconectarWhatsApp() {
  try {
    await sock?.logout();
  } catch {
    // se já estava desconectado, apaga a sessão manualmente e reinicia
    fs.rmSync(config.pastaAuth, { recursive: true, force: true });
    sock?.end(undefined);
  }
}
