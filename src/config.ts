import "dotenv/config";
import path from "node:path";

export const config = {
  porta: Number(process.env.PORTA || 3000),
  chaveIA: (process.env.ANTHROPIC_API_KEY || "").trim(),
  modelo: (process.env.MODELO || "claude-opus-5-5").trim(),
  pastaDados: path.resolve("data"),
  pastaAuth: path.resolve("auth"),
};

export const temIA = () => config.chaveIA.length > 0;
