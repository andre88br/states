// Painel do robô (JavaScript puro, sem bibliotecas).
const $ = (s) => document.querySelector(s);

async function api(url, opcoes = {}) {
  const cfg = { ...opcoes };
  if (cfg.body && !(cfg.body instanceof FormData)) {
    cfg.headers = { "Content-Type": "application/json" };
    cfg.body = JSON.stringify(cfg.body);
  }
  const r = await fetch(url, cfg);
  const dados = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(dados.erro || "Erro " + r.status);
  return dados;
}

function aviso(el, texto, erro = false) {
  el.textContent = texto;
  el.className = erro ? "erro" : "ok";
  if (!erro) setTimeout(() => (el.textContent = ""), 3000);
}

const escapar = (t) => String(t).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const separar = (t) => t.split(";").map((x) => x.trim()).filter(Boolean);

// ---------- Abas ----------
document.querySelectorAll("nav button").forEach((b) =>
  b.addEventListener("click", () => {
    document.querySelectorAll("nav button, .aba").forEach((x) => x.classList.remove("ativa"));
    b.classList.add("ativa");
    $("#aba-" + b.dataset.aba).classList.add("ativa");
    if (b.dataset.aba === "testar") $("#mensagem").focus();
  }),
);

// ---------- Estado / conexão ----------
let temIA = false;
let ultimoStatus = "";

async function atualizarEstado() {
  try {
    const e = await api("/api/estado");
    temIA = e.temIA;
    const w = e.whatsapp;
    const nomes = { iniciando: "iniciando...", aguardando_qr: "aguardando QR Code", conectado: "conectado ✅", desconectado: "desconectado" };
    $("#selo-whatsapp").textContent = "WhatsApp: " + nomes[w.status];
    $("#selo-ia").textContent = e.temIA ? "IA: ativa" : "IA: desligada (modo sem IA)";
    $("#gerar-ia").disabled = !e.temIA;

    const chave = w.status + (w.qr || "");
    if (chave === ultimoStatus) return;
    ultimoStatus = chave;
    const el = $("#conexao-conteudo");
    if (w.status === "conectado") {
      el.innerHTML = `<p class="status-grande">✅ Conectado ao número <b>+${escapar(w.numero || "")}</b></p>
        <p class="dica">O robô já está respondendo as mensagens que chegam.</p>
        <button id="desconectar" class="perigo">Desconectar este número</button>`;
      $("#desconectar").onclick = async () => {
        if (!confirm("Desconectar o WhatsApp? Será preciso escanear o QR Code de novo.")) return;
        await api("/api/whatsapp/desconectar", { method: "POST" });
      };
    } else if (w.qr) {
      el.innerHTML = `<p>Escaneie com o WhatsApp do celular:</p><div class="qr"><img src="${w.qr}" alt="QR Code" /></div>
        <p class="dica">O QR Code muda a cada poucos segundos — esta tela atualiza sozinha.</p>`;
    } else {
      el.innerHTML = `<p class="status-grande">⏳ Conectando ao WhatsApp...</p>`;
    }
  } catch {
    $("#selo-whatsapp").textContent = "Painel sem conexão com o programa";
  }
}
setInterval(atualizarEstado, 3000);
atualizarEstado();

// ---------- Configurações ----------
async function carregarConfig() {
  const c = await api("/api/configuracao");
  $("#cfg-ativo").checked = c.ativo;
  $("#cfg-nome").value = c.nome;
  $("#cfg-boasvindas").value = c.mensagemBoasVindas;
  $("#cfg-padrao").value = c.mensagemPadrao;
  $("#cfg-instrucoes").value = c.instrucoes;
  $("#cfg-atraso").value = c.atrasoSegundos;
  $("#cfg-grupos").checked = c.ignorarGrupos;
  $("#cfg-ia").checked = c.usarIA;
  $("#cfg-ignorados").value = c.numerosIgnorados.join("\n");
  $("#whats-nome").textContent = c.nome;
  $("#titulo-robo").textContent = c.nome + " — Robô de WhatsApp";
}

$("#salvar-config").onclick = async () => {
  try {
    await api("/api/configuracao", {
      method: "PUT",
      body: {
        ativo: $("#cfg-ativo").checked,
        nome: $("#cfg-nome").value,
        mensagemBoasVindas: $("#cfg-boasvindas").value,
        mensagemPadrao: $("#cfg-padrao").value,
        instrucoes: $("#cfg-instrucoes").value,
        atrasoSegundos: Number($("#cfg-atraso").value) || 0,
        ignorarGrupos: $("#cfg-grupos").checked,
        usarIA: $("#cfg-ia").checked,
        numerosIgnorados: $("#cfg-ignorados").value.split("\n").map((x) => x.trim()).filter(Boolean),
      },
    });
    await carregarConfig();
    aviso($("#msg-config"), "Salvo!");
  } catch (e) {
    aviso($("#msg-config"), e.message, true);
  }
};

// ---------- Conhecimento ----------
async function carregarDescricao() {
  $("#descricao").value = (await api("/api/descricao")).texto;
}

$("#salvar-descricao").onclick = async () => {
  await api("/api/descricao", { method: "PUT", body: { texto: $("#descricao").value } });
  aviso($("#msg-descricao"), "Descrição salva!");
};

async function carregarDocumentos() {
  const docs = await api("/api/documentos");
  const ul = $("#lista-documentos");
  ul.innerHTML = docs.length ? "" : '<li class="dica">Nenhum documento enviado.</li>';
  for (const d of docs) {
    const li = document.createElement("li");
    li.innerHTML = `<div>📄 <b>${escapar(d.nome)}</b><br><small>${d.caracteres.toLocaleString("pt-BR")} caracteres — ${escapar(d.previa.slice(0, 120))}...</small></div>`;
    const b = document.createElement("button");
    b.className = "perigo pequeno";
    b.textContent = "Remover";
    b.onclick = async () => {
      if (!confirm(`Remover "${d.nome}"?`)) return;
      await api("/api/documentos/" + d.id, { method: "DELETE" });
      carregarDocumentos();
    };
    li.appendChild(b);
    ul.appendChild(li);
  }
}

$("#arquivos").onchange = async (ev) => {
  const arquivos = [...ev.target.files];
  if (!arquivos.length) return;
  const fd = new FormData();
  arquivos.forEach((a) => fd.append("arquivos", a));
  const msg = $("#msg-upload");
  msg.className = "dica";
  msg.textContent = "Lendo arquivos...";
  try {
    const r = await api("/api/documentos", { method: "POST", body: fd });
    msg.innerHTML = r.resultado
      .map((x) => (x.ok ? `<div class="ok">✅ ${escapar(x.nome)}</div>` : `<div class="erro">❌ ${escapar(x.nome)}: ${escapar(x.erro)}</div>`))
      .join("");
  } catch (e) {
    aviso(msg, e.message, true);
  }
  ev.target.value = "";
  carregarDocumentos();
};

// ---------- Perguntas ----------
const ORIGENS = { manual: "manual", automatica: "automática", ia: "IA" };
let perguntas = [];

function cartaoPergunta(p, { etiqueta, sugestao }) {
  const el = $("#tpl-pergunta").content.firstElementChild.cloneNode(true);
  if (sugestao) el.classList.add("sugestao");
  el.querySelector(".p-pergunta").value = p.pergunta;
  el.querySelector(".p-variacoes").value = (p.variacoes || []).join("; ");
  el.querySelector(".p-resposta").value = p.resposta;
  el.querySelector(".etiqueta").textContent = etiqueta;
  el.ler = () => ({
    pergunta: el.querySelector(".p-pergunta").value,
    variacoes: separar(el.querySelector(".p-variacoes").value),
    resposta: el.querySelector(".p-resposta").value,
  });
  return el;
}

function botao(texto, classe, acao) {
  const b = document.createElement("button");
  b.textContent = texto;
  b.className = classe + " pequeno";
  b.onclick = acao;
  return b;
}

async function carregarPerguntas() {
  perguntas = await api("/api/perguntas");
  $("#total-perguntas").textContent = perguntas.length;
  desenharPerguntas();
}

function desenharPerguntas() {
  const filtro = $("#filtro-perguntas").value.toLowerCase();
  const lista = $("#lista-perguntas");
  lista.innerHTML = "";
  const visiveis = perguntas.filter((p) => !filtro || (p.pergunta + p.resposta + p.variacoes.join(" ")).toLowerCase().includes(filtro));
  if (!visiveis.length) lista.innerHTML = '<p class="dica">Nenhuma pergunta ainda. Crie acima ou gere automaticamente.</p>';
  for (const p of [...visiveis].reverse()) {
    const el = cartaoPergunta(p, { etiqueta: ORIGENS[p.origem] || p.origem });
    const acoes = el.querySelector(".acoes");
    acoes.append(
      botao("Salvar", "secundario", async (ev) => {
        await api("/api/perguntas/" + p.id, { method: "PUT", body: el.ler() });
        ev.target.textContent = "Salvo ✓";
        setTimeout(() => (ev.target.textContent = "Salvar"), 1500);
      }),
      botao("Excluir", "perigo", async () => {
        if (!confirm("Excluir esta pergunta?")) return;
        await api("/api/perguntas/" + p.id, { method: "DELETE" });
        carregarPerguntas();
      }),
    );
    lista.appendChild(el);
  }
}

$("#filtro-perguntas").oninput = desenharPerguntas;

$("#apagar-todas").onclick = async () => {
  if (!perguntas.length || !confirm(`Apagar TODAS as ${perguntas.length} perguntas?`)) return;
  await api("/api/perguntas", { method: "DELETE" });
  carregarPerguntas();
};

$("#adicionar-pergunta").onclick = async () => {
  const item = {
    pergunta: $("#nova-pergunta").value,
    variacoes: separar($("#nova-variacoes").value),
    resposta: $("#nova-resposta").value,
    origem: "manual",
  };
  if (!item.pergunta.trim() || !item.resposta.trim()) return alert("Preencha a pergunta e a resposta.");
  await api("/api/perguntas", { method: "POST", body: item });
  $("#nova-pergunta").value = $("#nova-variacoes").value = $("#nova-resposta").value = "";
  carregarPerguntas();
};

async function gerar(modo) {
  const caixa = $("#sugestoes");
  caixa.innerHTML = `<p class="dica">${modo === "ia" ? "A IA está lendo seus textos, aguarde..." : "Gerando..."}</p>`;
  let sugestoes;
  try {
    sugestoes = await api("/api/perguntas/gerar", { method: "POST", body: { modo } });
  } catch (e) {
    caixa.innerHTML = `<p class="erro">${escapar(e.message)}</p>`;
    return;
  }
  if (!sugestoes.length) {
    caixa.innerHTML = '<p class="dica">Nenhuma pergunta nova encontrada. Tente adicionar mais informações (ex.: "Horário: ...", "Endereço: ...", títulos e listas).</p>';
    return;
  }
  const origem = modo === "ia" ? "ia" : "automatica";
  caixa.innerHTML = `<div class="linha entre"><p><b>${sugestoes.length}</b> sugestões. Revise, edite e aprove:</p></div>`;
  const aprovarTodas = botao("✅ Aprovar todas", "principal", async () => {
    const itens = [...caixa.querySelectorAll(".pergunta")].map((el) => ({ ...el.ler(), origem }));
    await api("/api/perguntas", { method: "POST", body: itens });
    caixa.innerHTML = `<p class="ok">${itens.length} perguntas adicionadas!</p>`;
    carregarPerguntas();
  });
  const descartar = botao("Descartar todas", "perigo", () => (caixa.innerHTML = ""));
  caixa.firstElementChild.append(aprovarTodas, descartar);

  for (const s of sugestoes) {
    const el = cartaoPergunta(s, { etiqueta: `${s.regra} · ${s.fonte}`, sugestao: true });
    el.querySelector(".acoes").append(
      botao("Aprovar", "secundario", async () => {
        await api("/api/perguntas", { method: "POST", body: { ...el.ler(), origem } });
        el.remove();
        carregarPerguntas();
      }),
      botao("Descartar", "perigo", () => el.remove()),
    );
    caixa.appendChild(el);
  }
}
$("#gerar-regras").onclick = () => gerar("regras");
$("#gerar-ia").onclick = () => gerar("ia");

// ---------- Testar ----------
const FONTES = {
  pergunta: (d) => `📌 Pergunta cadastrada: "${d}"`,
  documento: (d) => `📄 Trecho de: ${d}`,
  ia: () => "✨ Resposta da IA",
  saudacao: () => "👋 Mensagem de boas-vindas",
  agradecimento: () => "🙏 Agradecimento",
  padrao: () => "❔ Não encontrou — mensagem padrão",
};

function balao(texto, quem, origem) {
  const div = document.createElement("div");
  div.className = "balao " + quem;
  const hora = new Date().toLocaleTimeString("pt-BR", { hour: "2-digit", minute: "2-digit" });
  const negrito = escapar(texto).replace(/\*([^*\n]+)\*/g, "<b>$1</b>");
  div.innerHTML = negrito + `<span class="hora">${hora}</span>` + (origem ? `<span class="origem">${escapar(origem)}</span>` : "");
  $("#chat").appendChild(div);
  $("#chat").scrollTop = 1e9;
  return div;
}

$("#form-chat").onsubmit = async (ev) => {
  ev.preventDefault();
  const texto = $("#mensagem").value.trim();
  if (!texto) return;
  $("#mensagem").value = "";
  balao(texto, "eu");
  const dig = balao("digitando...", "robo");
  dig.classList.add("digitando");
  try {
    const r = await api("/api/testar", { method: "POST", body: { mensagem: texto } });
    dig.remove();
    balao(r.texto, "robo", FONTES[r.fonte]?.(r.detalhe) ?? r.fonte);
  } catch (e) {
    dig.remove();
    balao("Erro: " + e.message, "robo");
  }
};

$("#limpar-chat").onclick = async () => {
  await api("/api/testar/limpar", { method: "POST" });
  $("#chat").innerHTML = "";
};

// ---------- Início ----------
carregarConfig();
carregarDescricao();
carregarDocumentos();
carregarPerguntas();
