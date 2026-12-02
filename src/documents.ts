// Extrai o texto de documentos enviados (PDF, Word, TXT, Markdown, CSV).
import path from "node:path";
import mammoth from "mammoth";
import { PDFParse } from "pdf-parse";

export const EXTENSOES_ACEITAS = [".pdf", ".docx", ".txt", ".md", ".csv"];

function limpar(texto: string): string {
  return texto
    .replace(/\r/g, "")
    .replace(/[ \t]+\n/g, "\n")
    .replace(/\n{3,}/g, "\n\n")
    .replace(/-- \d+ of \d+ --/g, "") // marcador de página do pdf-parse
    .trim();
}

export async function extrairTexto(nome: string, dados: Buffer): Promise<string> {
  const ext = path.extname(nome).toLowerCase();
  switch (ext) {
    case ".pdf": {
      const parser = new PDFParse({ data: new Uint8Array(dados) });
      try {
        const r = await parser.getText();
        return limpar(r.text);
      } finally {
        await parser.destroy();
      }
    }
    case ".docx": {
      const r = await mammoth.extractRawText({ buffer: dados });
      return limpar(r.value);
    }
    case ".txt":
    case ".md":
    case ".csv":
      return limpar(dados.toString("utf8"));
    default:
      throw new Error(`Formato não suportado (${ext || "sem extensão"}). Use: ${EXTENSOES_ACEITAS.join(", ")}`);
  }
}
