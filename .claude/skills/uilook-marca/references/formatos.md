# Formatos de material

Em todos os formatos: fundo branco por padrão, logo no canto superior esquerdo (ou centralizado na base em capas),
margem mínima de 6% do lado menor e uma ideia por tela.

## Apresentação (16:9, 1920×1080)
- Margens de 120px nas laterais e de 96px em cima e embaixo. Grid de 12 colunas com gap de 32px.
- Rodapé discreto em todos os slides de conteúdo: o logo com 40px de altura à esquerda e "uilook.com.br · 0X" em #999 26px à direita.
- Tipos de slide:
  1. **Capa:** título display (120–140px) com letras serifadas, lead #999 abaixo e um palco lavanda ou menta à direita (40–45% da largura) com fragmentos de UI ou foto.
  2. **Divisor de seção:** fundo preto, título heading branco (as letras serifadas continuam), eyebrow #999.
  3. **Conteúdo de 1 ideia:** eyebrow, heading de até 2 linhas e lead. Visual à direita (palco 5/12 ou 7/12).
  4. **3 cartões:** heading em cima e 3 cartões de benefício lado a lado (gap de 32px).
  5. **Números:** heading à esquerda (1/3) e 3 ou 4 números grandes à direita com um fio superior.
  6. **Processo:** 4 a 6 passos em grade com numeração 01–06.
  7. **Caso/antes-depois:** dois palcos lado a lado, neutro (antes, com um detalhe coral) e menta/lavanda (depois).
  8. **CTA final:** título centralizado, pílula preta "Conversar agora" e contato (WhatsApp/site), opcionalmente dentro do aro pastel.
- Máximo de 40 palavras por slide de conteúdo. Nada de bullets longos, prefira cartões.

## Post de feed (Instagram/LinkedIn): 1080×1350 (4:5) ou 1080×1080
- Margens de 80px. O logo com 40px de altura fica em cima à esquerda, e "@uilook.digital" ou "uilook.com.br" em #999 24px embaixo.
- Estrutura: eyebrow, título de 72–96px com letras serifadas, uma linha de apoio #999 e um visual (palco com fragmento) ocupando ~45% da altura.
- **Carrossel:** a capa tem o título forte e "Arraste →" em chip. O miolo tem 1 ideia por card, com numeração "02/07" em chip no canto. O último card é o CTA com pílula preta "Fale com a UiLook" e o link.
- Mantenha a mesma posição de logo, margem e paginação em todos os cards.

## Story / Reels capa: 1080×1920
- Zonas seguras: 250px livres em cima e 340px embaixo (interface do app).
- O título fica no terço médio (88–110px). Use um palco ou foto grande e um CTA em pílula preta acima da zona inferior.

## LinkedIn
- Post imagem: 1200×627 (link) ou 1080×1350. Banner de perfil: 1584×396, com o logo à esquerda, o título curto ("Seu time de design e IA, sob demanda") e um palco lavanda à direita.

## Imagem de compartilhamento (OG): 1200×630
- Fundo branco, título heading de 64–72px à esquerda (até 2 linhas), o logo em cima e um palco com foto/UI à direita (~40%).

## E-mail e proposta (A4 ou web 600px)
- E-mail: largura de 600px, fundo branco, título de 32px com uma letra serifada, corpo de 16px #222, botão em pílula preta e assinatura com o logo de 28px de altura.
- Proposta/one-pager A4: margens de 20mm, capa com título display e palco, seções com eyebrow, cartões de escopo com raio 24px e uma tabela com fios #e6e6e6 (sem zebra colorida).

## Exportação
- Renderize o HTML com Playwright/Chromium no tamanho exato, usando `deviceScaleFactor: 2`, e exporte em PNG (ou PDF para apresentações).
- Espere as fontes carregarem (`await page.evaluate(() => document.fonts.ready)`) antes do screenshot.
- Confira na imagem final que as letras serifadas apareceram (se faltar a Instrument Serif, elas viram sans e a marca perde a assinatura).
