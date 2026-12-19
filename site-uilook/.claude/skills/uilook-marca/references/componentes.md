# Componentes da UiLook (como aplicar fora do site)

## Títulos com letra serifada
A marca registrada da UiLook é trocar algumas letras do título por Instrument Serif itálico, no mesmo tamanho.
- HTML: `Seu time de des<i class="s">i</i>gn e <i class="s">I</i>A, sob dem<i class="s">a</i>nda.`
- Escolha **1 a 3 letras** por título, de preferência vogais ou o "I" de IA, em palavras importantes (design, projeto, IA, cliente, mais).
- Prefira letras no meio ou no início da palavra. Evite a última letra de uma frase.
- Em PowerPoint/Keynote/Canva, faça o mesmo trocando a fonte só daquele caractere.

## Eyebrow (sobretítulo)
Um traço de 18×1.5px, depois o texto em 500 cinza #999. Exemplos: "UX design", "Para empresas", "Caso".

## Botões e CTAs
- **Primário:** pílula preta de 48px, texto branco 400, padding lateral de 20px. Em peças estáticas, a pílula aparece como elemento gráfico do CTA.
- **Secundário:** pílula com contorno rgba(0,0,0,.1), texto preto 500.
- **Campo + botão:** um campo cinza #f2f2f2 em pílula (placeholder #999) ao lado da pílula preta. É o padrão do "Pedir proposta".
- Textos de CTA usados no site: "Conversar agora", "Pedir proposta", "Continuar no WhatsApp", "Falar sobre UX", "Falar sobre UI", "Falar sobre IA", "Pedir diagnóstico".

## Chips e tags
- Chip neutro: fundo #f2f2f2, texto preto 500 pequeno, raio de 80px.
- Tag com status: pílula branca com sombra `--sh-frag` e uma bolinha de 8px na cor do tema à esquerda (pode ter um pulso suave).

## Cartões
- **Cartão de benefício/sinal:** fundo branco, borda de 1px rgba(0,0,0,.1), raio 24px, padding 32px.
  Por dentro: quadrado de ícone de 48px (fundo #f2f2f2, raio 14px, ícone linear de 1.5px preto), título 500 de 20px e texto #999.
  Em peças estáticas, pode aparecer no estado "ativo": borda transparente, ícone preto com traço branco girado -8° e brilho lavanda radial atrás.
- **Cartão de identidade (destaque):** branco, raio 24px, sombra `--sh-frag`, ícone + rótulo pequeno + frase curta grande.
- **Cartão escuro:** gradiente radial `#5b2fc4` → `#2d0567`, texto branco. Use para um destaque de IA/UI, no máximo um por peça.

## Palcos (stages)
São áreas de raio 24px em que a "prova de produto" acontece:
- **Neutro:** #f2f2f2. **Lavanda:** gradiente vertical #f7f3ff → #e5d7ff. **Menta:** gradiente 170° #ecf7f1 → #b3e2cf.
- Dentro do palco ficam fragmentos brancos de interface (raio 14–20px, sombra `--sh-frag`), levemente sobrepostos e,
  às vezes, girados ±3–12°. Por exemplo: um card de jornada (Busca → Compara → Paga → Volta), um wireframe, uma tela de app ou um chat de IA.
- Os fragmentos são desenhados com formas simples: barras cinza (#e6e6e6) no lugar de texto, círculos, pílulas e um acento colorido.
- Combine com a foto: os palcos convivem bem com uma foto humana grande recortada em raio 24px.

## Números e provas
- Use um número grande em Instrument Sans 400 com o dígito principal em serif itálico (`+<i>6</i>0`), legenda #999 embaixo.
- Organize em linhas de 3 ou 4 números separadas por um fio #e6e6e6 em cima.
- Só use os números oficiais (veja `voz.md`).

## Passos e processo
Use uma numeração "01, 02, 03…" em 500 pequeno cinza, um título de 20px 500 e um texto #999. A grade é de 4 colunas com um fio superior #e6e6e6.

## FAQ e listas
Use linhas com fio inferior rgba(0,0,0,.2), pergunta em 400 de 20px #222 e um ícone "+" fino à direita.

## Ícones
- Lineares, de 24×24, com traço de 1.5px, pontas e junções arredondadas e cor `currentColor`. Sem preenchimento, exceto em pontos pequenos.
- Estilo próximo ao Lucide/Feather. Nunca use ícones 3D, emoji ou ícones coloridos multicor.

## Fotos e imagens
- Use fotos de pessoas reais trabalhando (design, reunião, notebook, post-its), com luz natural e cores neutras e quentes. Nunca use banco de imagem "corporativo posado".
- Recorte com raio de 24px quando a foto for grande e de 12px quando for solta ou pequena (essas podem ser giradas ±4° com `--sh-tile`).
- Pode haver uma foto principal grande e próxima, com 2 ou 3 fragmentos de UI flutuando sobre as bordas.
- Retrato do fundador: `bruno-bernardes.jpg` no site, só em materiais sobre "quem faz".
- Não use ilustrações genéricas de "pessoas flat" nem imagens geradas que imitem marcas reais.

## Aro do formulário (detalhe especial)
O formulário principal fica dentro de um aro multicolorido suave (gradiente pastel lavanda, menta e rosé, com raio de 40px).
Em peças, pode emoldurar o bloco de CTA final, mas use no máximo uma vez por material.
