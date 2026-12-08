# Sistema de design — UiLook (linguagem "letras com textura humana")

> Atualizado em 08/12/2026. Substitui o sistema anterior (catálogo editorial em creme com serifado fino e
> acento roxo). A nova linguagem segue o estilo de referência indicado pelo cliente (isomeet.com), **sem**
> reutilizar nomes, logos, pessoas, imagens, números ou textos de lá. Todo o conteúdo e as provas são da UiLook.

## Essência
- Página predominantemente **branca e arejada**. A cor mora em objetos contidos: painéis `#f2f2f2`,
  palcos pastel lavanda e menta e um aro multicolorido suave em volta do formulário principal.
- **Títulos com "gagueira editorial"**: Instrument Sans 400 com algumas letras trocadas por Instrument Serif
  itálico, no mesmo tamanho e peso. 60px/1.12 (−0.02em) na abertura e 48px/1.2 (−0.01em) nas seções.
- **Ação mais forte = pílula preta** (48px de altura, raio 80px) ao lado de um campo cinza em pílula.
- **Motivo humano** em várias escalas: retrato/foto de trabalho grande e próximo no hero, fotos pequenas
  inclinadas nas faixas de categorias e fotos soltas de 80–124px em volta do convite final.
- **Prova de interface** leve e dimensional: celulares e fragmentos brancos de UI flutuando em palcos de raio 24px.

## Cores
| Token | Valor | Uso |
|---|---|---|
| `--ink` | `#000000` | Títulos, ações primárias, ícones |
| `--q-ink` | `#222222` | Perguntas do acordeão |
| `--muted` | `#999999` | Textos de apoio e navegação |
| `--choice` | `#808080` | Rótulos de opções |
| `--rule-q` | `#cccccc` | Fios das perguntas |
| `--edge` | `#e6e6e6` | Contornos, divisórias e rodapé |
| `--panel` | `#f2f2f2` | Campos, opções, selo, trilho do seletor, palco neutro |
| `--canvas` | `#ffffff` | Fundo da página e cartões |
| `--lav-l` → `--lav` | `#f7f3ff` → `#e5d7ff` | Palco lavanda (gradiente vertical) |
| `--mint-l` → `--mint` | `#ecf7f1` → `#b3e2cf` | Palco menta (gradiente 170°) |
| `--silver` | `#dcdcdc` | Borda radial do emblema final |

## Tipografia
- **Instrument Sans** (400 e 500) para todo o texto; **Instrument Serif** itálico só em letras dentro de títulos
  e em números de destaque (cartão de identidade, resultados).
- Escala: display 60 · heading 48 · feature-title 28/500 · benefit-title 20/500 · question 20 · lead 18 · body 16.
- Raiz fluida: `html{font-size:calc(0.599109rem + 0.445434vw)}` (16px em 1440px).

## Layout e forma
- Container de 1328px com 56px de margem lateral; seções com 72px de respiro (120px na abertura).
- Raios: pílulas 80px, abas e ação do topo 160px, selo 48px, cartões e palcos 24px, aro 40px/32px,
  fotos soltas 12px, emblema 16px, ícone de benefício 14px.
- Grades: benefícios em 3 colunas (gap 20px); palcos em 12 colunas alternando 7/5 e 5/7 com 480px de altura.

## Movimento (biblioteca de animações)
- **Lenis** (lerp 0.1, wheelMultiplier 0.7) para a rolagem suave, integrado ao **GSAP ScrollTrigger**.
- **Swiper 11** no hero: carrossel de fotos com autoplay de 2,5s (velocidade 600ms) sincronizado com um
  cartão de identidade que troca na vertical (efeito "creative"); cinco pontos abaixo.
- **Revelações**: títulos e textos sobem 32px; cartões de benefício sobem 5rem em cascata; palcos de produto
  deslizam de lados opostos ligados à rolagem; formulário e dúvidas aparecem com opacidade.
- **Faixas de categorias**: duas pistas com foto + rótulo, 30s lineares em sentidos opostos, bordas esmaecidas.
- **Convite final**: fotos soltas em parallax suave. Fragmentos de interface flutuam devagar.
- Com `prefers-reduced-motion`, nada se move e tudo fica visível.
