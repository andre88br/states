# 🤖 Robô de WhatsApp com base de conhecimento

Robô que responde automaticamente no **seu WhatsApp**, com base nas informações que você cadastrar:
uma **descrição** e/ou **documentos** (PDF, Word, TXT). Você cria as perguntas e respostas ou deixa o robô
**gerar automaticamente** lendo seus textos — **sem precisar de IA**.

- Conecta pelo **QR Code** (igual ao WhatsApp Web), sem cadastro na Meta.
- Painel no navegador para configurar tudo e **testar** antes de ligar.
- Funciona **100% sem IA**. Se quiser respostas mais naturais, é só colocar uma chave da IA (Claude) — opcional.

> ⚠️ A conexão por QR Code **não é oficial**. Use com moderação (nada de mensagens em massa) e, de preferência,
> com um número secundário, para evitar bloqueio.

## Como instalar

1. Instale o **Node.js 20 ou mais novo**: https://nodejs.org (versão LTS).
2. Baixe este projeto (botão verde **Code → Download ZIP**) e descompacte.
3. Abra o terminal (Prompt de Comando no Windows) dentro da pasta do projeto e rode:

```bash
npm install
npm start
```

4. Abra no navegador: **http://localhost:3000**
5. Na aba **📱 Conexão**, escaneie o QR Code com o celular:
   WhatsApp → **Aparelhos conectados** → **Conectar um aparelho**.

Pronto! Enquanto o programa estiver aberto, o robô responde as mensagens.
Para parar, feche o terminal (ou `Ctrl + C`). Da próxima vez, é só rodar `npm start` — não precisa escanear de novo.

## Como usar

| Aba | O que fazer |
|---|---|
| 📚 **Conhecimento** | Escreva a descrição do seu negócio e/ou envie documentos. |
| ❓ **Perguntas** | Clique em **⚡ Gerar automaticamente**, revise as sugestões e aprove. Também dá para criar perguntas à mão. |
| 💬 **Testar** | Converse com o robô numa tela igual à do WhatsApp. Embaixo de cada resposta aparece de onde ela veio. |
| ⚙️ **Configurações** | Nome, mensagem de boas-vindas, mensagem quando não souber, ligar/desligar, ignorar grupos e números. |

### Dicas para a geração automática funcionar melhor

O robô lê seus textos procurando padrões. Escreva assim:

```
Horário: segunda a sábado, das 8h às 18h
Endereço: Rua das Flores, 123 - Centro
Pagamento: Pix, cartão e dinheiro
Corte de cabelo: R$ 40

Serviços
- Corte
- Barba
- Sobrancelha

Vocês atendem sem hora marcada?
Sim, mas quem agenda tem prioridade.
```

Ele reconhece: perguntas já escritas no texto (linha terminando com `?` + resposta embaixo), linhas
`Assunto: informação`, títulos e listas, frases do tipo "X é ...", e temas comuns de atendimento
(horário, endereço, telefone, e-mail, preços, pagamento, entrega, prazo, troca/garantia, agendamento, site/Instagram).

### Como o robô decide a resposta

1. "Oi", "bom dia"... → mensagem de boas-vindas. "Obrigado" → agradecimento.
2. Procura a pergunta cadastrada mais parecida (entende sinônimos, sem acento, erros comuns).
3. Se não achar, procura o trecho mais relevante nos seus documentos/descrição.
4. Se não achar nada, envia a mensagem padrão ("não tenho essa informação...").

Com a IA ativada, quando a pergunta não bate exatamente com uma cadastrada, o Claude responde usando
todo o seu conhecimento (e nunca inventa informações).

## IA opcional (Claude)

1. Crie uma chave em https://console.anthropic.com/ (é cobrado por uso).
2. Copie o arquivo `.env.example` para `.env` e preencha `ANTHROPIC_API_KEY=...`.
3. Reinicie com `npm start`. O botão **✨ Gerar com IA** fica disponível e as respostas ficam mais naturais.

## Onde ficam os dados

- `data/base.json` — configurações, descrição, documentos e perguntas.
- `auth/` — sessão do WhatsApp. Apague esta pasta para conectar outro número.

Faça backup da pasta `data/` se não quiser perder o que cadastrou.
