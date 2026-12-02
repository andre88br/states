// Utilitários de texto em português: normalização, palavras-chave e frases.

const STOPWORDS = new Set(
  `a o as os um uma uns umas de da do das dos em na no nas nos num numa por pela pelo pelas pelos
  para pra pro com sem sob sobre ate e ou mas se que qual quais quanto quantos quanta quantas como
  onde quando porque pois ja nao sim eu tu ele ela nos vos eles elas voce voces vc vcs me te lhe
  meu minha meus minhas seu sua seus suas teu tua nosso nossa dele dela isso isto aquilo esse essa
  este esta aquele aquela ser estar ter haver e sao foi era sera esta estao tem tinha ha havia
  fazer faz faco fazem fazemos pode posso podem gostaria queria quero saber dizer fala falar informar informacao
  ai la aqui ali tambem muito mais menos bem entao so ainda tudo todo toda todos todas algum alguma
  oi ola favor obrigado obrigada por favor qualquer cada outro outra vai vou ao aos`
    .split(/\s+/)
    .filter(Boolean),
);

// Grupos de sinônimos: todas as palavras do grupo viram a primeira.
const SINONIMOS: string[][] = [
  ["preco", "precos", "valor", "valores", "custo", "custa", "custam", "cobram", "cobra", "quanto", "tabela", "orcamento"],
  ["horario", "horarios", "hora", "horas", "funciona", "funcionam", "funcionamento", "abre", "abrem", "fecha", "fecham", "aberto", "aberta", "expediente", "atendimento"],
  ["endereco", "localizacao", "local", "localizado", "localizada", "localiza", "fica", "ficam", "chegar"],
  ["telefone", "contato", "contatos", "celular", "ligar", "fone", "whatsapp", "zap"],
  ["email", "e-mail"],
  ["pagamento", "pagamentos", "pagar", "pago", "pix", "cartao", "cartoes", "boleto", "credito", "debito", "parcelar", "parcela", "parcelas", "parcelamento", "dinheiro"],
  ["entrega", "entregas", "entregar", "entregam", "frete", "envio", "enviar", "enviam", "delivery", "manda", "mandam", "retirada", "retirar"],
  ["prazo", "prazos", "demora", "demoram", "tempo", "leva", "dias"],
  ["troca", "trocas", "trocar", "devolucao", "devolver", "garantia", "reembolso", "defeito"],
  ["agendar", "agendamento", "marcar", "marcacao", "reserva", "reservar", "agenda", "consulta"],
  ["site", "instagram", "insta", "facebook", "redes", "rede", "pagina"],
  ["produto", "produtos", "item", "itens", "vende", "vendem", "vendas"],
  ["servico", "servicos", "oferece", "oferecem"],
];

const MAPA_SINONIMOS = new Map<string, string>();
for (const grupo of SINONIMOS) for (const p of grupo) MAPA_SINONIMOS.set(p, grupo[0]);

export function semAcento(t: string): string {
  return t.normalize("NFD").replace(/[̀-ͯ]/g, "");
}

export function normalizar(t: string): string {
  return semAcento(t.toLowerCase())
    .replace(/[^a-z0-9@\s-]/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

// Radical simples para português (remove plurais e terminações comuns).
function radical(p: string): string {
  if (p.length <= 3) return p;
  const regras: [RegExp, string][] = [
    [/coes$/, "cao"], [/oes$/, "ao"], [/aes$/, "ao"], [/ais$/, "al"], [/eis$/, "el"],
    [/mente$/, ""], [/(ando|endo|indo)$/, ""], [/(ados|idos|adas|idas)$/, ""],
    [/(ado|ido|ada|ida)$/, ""], [/res$/, "r"], [/s$/, ""],
  ];
  for (const [re, sub] of regras) {
    if (re.test(p)) {
      const r = p.replace(re, sub);
      if (r.length >= 3) return r;
    }
  }
  return p;
}

/** Palavras-chave (sem stopwords, com sinônimos e radical). */
export function palavrasChave(t: string): string[] {
  const out: string[] = [];
  for (const p of normalizar(t).split(" ")) {
    if (!p || p.length < 2 && !/\d/.test(p)) continue;
    const sin = MAPA_SINONIMOS.get(p);
    if (sin) { out.push(sin); continue; }
    if (STOPWORDS.has(p)) continue;
    out.push(radical(p));
  }
  return out;
}

/** Divide um texto em frases. */
export function frases(t: string): string[] {
  return t
    .split(/\n+/)
    .flatMap((linha) => linha.split(/(?<=[.!?])\s+(?=[A-ZÀ-Ú0-9"“(])/))
    .map((f) => f.trim())
    .filter((f) => f.length > 2);
}

/** Corta um texto no limite, preferindo terminar no fim de uma frase. */
export function limitar(t: string, max = 700): string {
  t = t.trim();
  if (t.length <= max) return t;
  const corte = t.slice(0, max);
  const fim = Math.max(corte.lastIndexOf(". "), corte.lastIndexOf("\n"), corte.lastIndexOf("! "), corte.lastIndexOf("? "));
  return (fim > max * 0.5 ? corte.slice(0, fim + 1) : corte.replace(/\s+\S*$/, "") + "...").trim();
}

export function primeiraMaiuscula(t: string): string {
  return t.charAt(0).toUpperCase() + t.slice(1);
}
