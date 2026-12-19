---
name: uilook-marca
description: Regras de identidade visual e de texto da UiLook (estúdio de design UX/UI e IA sob demanda), tiradas do site uilook.com.br. Use sempre que for criar ou revisar qualquer material da marca UiLook, como apresentações, slides, posts e carrosséis de Instagram ou LinkedIn, stories, capas, banners, e-mails, propostas, one-pagers, landing pages, anúncios ou imagens de compartilhamento, mesmo que o pedido diga só "faz um post da UiLook" ou "monta uma apresentação".
---

# UiLook: regras da marca

A UiLook é um estúdio de design sob demanda para pequenas e médias empresas: designer UX/UI, product
designer com IA e time de design terceirizado, contratado por projeto ou por pacote de horas.
O fundador é Bruno Bernardes. Todo material deve parecer que saiu do mesmo lugar que o site.

**Essência visual: "letras com textura humana".** É uma tela branca e arejada, com títulos em sans fina
em que algumas letras viram serifa itálica. A cor fica dentro de objetos contidos, como palcos pastel
lavanda e menta. A ação principal é uma pílula preta, e fragmentos brancos de interface flutuam com
sombra macia.

Antes de criar, leia o arquivo de referência que corresponde ao trabalho:
- `references/tokens.md`: cores, tipografia, espaçamento, raios, sombras e movimento. Inclui o bloco CSS pronto. **Leia sempre.**
- `references/componentes.md`: como desenhar botões, chips, cartões, palcos, números, ícones e fotos.
- `references/formatos.md`: medidas e grades para slides, posts, carrosséis, stories, LinkedIn, OG e e-mail.
- `references/voz.md`: tom de voz, vocabulário, dados que podem ser usados e o que nunca escrever.
- `templates/slide-16x9.html` e `templates/post-1080x1350.html`: pontos de partida em HTML. Copie, ajuste e exporte.
- `assets/logo-uilook.png` (logo, 220×75, fundo transparente) e `assets/simbolo-uilook.svg` (símbolo/favicon).

## As 10 regras que não podem faltar

1. **Fundo branco (#fff) como padrão.** A cor entra em painéis e palcos, nunca como fundo chapado da peça
   inteira. As exceções são uma peça escura por série (preto #000 com texto branco), para dar ritmo, e o
   palco lavanda ou menta ocupando o quadro inteiro em capas.
2. **Títulos em Instrument Sans 400 com 1 a 3 letras trocadas por Instrument Serif itálico**, no mesmo
   tamanho, de preferência no meio de palavras-chave: `Prec<i>i</i>sa de UX/UI?`,
   `des<i>i</i>gn`, `<i>I</i>A`, `pr<i>o</i>jeto`. Nunca use a palavra inteira em itálico, nunca use
   negrito no título e nunca troque mais de uma letra por palavra.
3. **Tracking negativo:** -0.02em em títulos e no corpo. Entrelinha 1.12 no display, 1.2 nos títulos e 1.5 no texto.
4. **Só três pesos de cinza:** preto #000 para o texto principal, #999 para o texto de apoio e #f2f2f2 para
   painéis. Linhas e contornos em rgba(0,0,0,.1).
5. **Cor de destaque com moderação:** lavanda (#e5d7ff / #f7f3ff) e menta (#b3e2cf / #ecf7f1) em palcos;
   roxo #7c4dff e verde #2f9d6e só em pontos pequenos, como bolinhas de status, um número, uma barra ou um cursor.
   Use **no máximo um** acento forte por peça.
6. **Ação principal = pílula preta** (altura de 48px, raio de 80px, texto branco 400). As secundárias usam
   contorno fino em pílula. Nunca use botão quadrado nem gradiente no botão.
7. **Raios generosos e consistentes:** 24px em cartões e palcos, 80px em pílulas, 12px em fotos soltas e
   14px em quadrados de ícone. Nunca use cantos retos em blocos.
8. **Sombras macias e sem cor** (veja os tokens). Nunca use sombra dura, glow neon nem borda colorida grossa.
9. **Tom humano e direto em português do Brasil:** o texto fala com quem decide na empresa, sem jargão
   desnecessário. Use apenas os números oficiais (lista em `references/voz.md`). Nunca invente
   clientes, depoimentos, preços ou métricas.
10. **Muito respiro:** margens de pelo menos 6% do lado menor da peça, uma ideia por slide ou post e no
    máximo de 3 a 4 blocos de texto por tela.

## Logo

- Arquivo: `assets/logo-uilook.png`. O wordmark "uilook" é cinza grafite (#505050) e o "oo" tem um gradiente rosé (#dcc8be) → sálvia (#ccd2a4).
- Use o logo **sempre sobre fundo claro** (branco, #f2f2f2, lavanda-claro ou menta-claro). Em fundo preto ou foto escura,
  coloque o logo dentro de uma pílula branca (padding de 10px por 18px, raio 80px). Nunca recolora, distorça, gire, aplique sombra ou contorno.
- Proporção 220:75 (≈2,93:1). Altura de referência: 30px na web, de 36 a 48px em post 1080px e de 40 a 56px em slide 1920px.
- Área de respiro: no mínimo a altura do "k" em volta. Posição padrão: canto superior esquerdo, ou centralizado na base em capas.
- O símbolo (`simbolo-uilook.svg`: quadrado branco arredondado com um círculo em contorno e um ponto preto) serve como
  avatar, favicon e marca-d'água pequena, nunca no lugar do logo em peças principais.

## Fluxo de trabalho recomendado

1. Entenda o formato e o objetivo da peça: vender um serviço, educar, mostrar um caso ou anunciar.
2. Leia `references/tokens.md` e `references/formatos.md`. Para o texto, leia `references/voz.md`.
3. Comece de um template (`templates/`) ou monte em HTML/CSS com os tokens. Isso também vale quando o destino é PPTX ou imagem.
   - **Imagem (post, story, banner):** renderize o HTML com Playwright/Chromium no tamanho exato e `deviceScaleFactor: 2`, e exporte em PNG.
   - **Apresentação:** um `<section>` por slide em 1920×1080, ou siga a estrutura do formato pedido (PPTX/Slides), aplicando as mesmas cores, fontes e raios.
   - **Fontes:** Google Fonts `Instrument Sans` (400, 500) e `Instrument Serif` (itálico). Se não estiverem disponíveis no destino, use Arial e Georgia itálico como substitutas.
4. Revise com o checklist abaixo antes de entregar.

## Checklist final

- [ ] O fundo é branco ou claro, com cor só em palcos ou pontos pequenos.
- [ ] O título está em sans 400 com 1 a 3 letras em serif itálico, sem negrito.
- [ ] Há só um acento forte (roxo ou verde) na peça.
- [ ] Os raios são de 24px, 80px ou 12px, e as sombras são macias.
- [ ] O logo original está sobre fundo claro, com respiro e sem distorção.
- [ ] O texto está em PT-BR, direto, sem números inventados, e com um CTA claro, como "Conversar agora", "Pedir proposta" ou "Fale com a UiLook".
- [ ] O contraste é AA: o texto #999 aparece só em tamanho ≥ 16px sobre branco, e o texto longo fica em preto.
- [ ] Nada copia nomes, logos, pessoas, números ou textos de outras marcas ou sites de referência.
