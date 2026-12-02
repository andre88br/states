import { config, temIA } from "./config.js";
import { criarServidor } from "./server.js";
import { iniciarWhatsApp } from "./whatsapp.js";

criarServidor().listen(config.porta, () => {
  console.log("==============================================");
  console.log(`  Painel do robô: http://localhost:${config.porta}`);
  console.log(`  Modo: ${temIA() ? `com IA (${config.modelo})` : "sem IA"}`);
  console.log("==============================================");
});

if (process.env.SEM_WHATSAPP !== "1") {
  iniciarWhatsApp().catch((e) => console.error("[WhatsApp] Não foi possível iniciar:", e));
}
