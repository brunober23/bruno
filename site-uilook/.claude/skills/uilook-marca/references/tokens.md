# Tokens de design da UiLook

Valores tirados de `css/style.css`, `css/ux.css` e `css/home-hero.css` do site uilook.com.br.

## Cores

| Token | Valor | Uso |
|---|---|---|
| `--ink` | `#000000` | Títulos, texto principal, pílula de ação, ícones |
| `--q-ink` | `#222222` | Texto escuro secundário (perguntas, listas) |
| `--choice` | `#808080` | Rótulos de opções e legendas pequenas |
| `--muted` | `#999999` | Textos de apoio, subtítulos, navegação (só ≥16px) |
| `--rule-q` | `#cccccc` | Fios de separação fortes |
| `--silver` | `#dcdcdc` | Borda de emblemas e selos |
| `--edge` | `#e6e6e6` | Contornos, divisórias e rodapé |
| `--panel` | `#f2f2f2` | Painéis, campos, chips e palco neutro |
| `--canvas` | `#ffffff` | Fundo das peças e dos cartões |
| `--lav-l` → `--lav` | `#f7f3ff` → `#e5d7ff` | Palco lavanda (gradiente vertical, claro em cima) |
| `--mint-l` → `--mint` | `#ecf7f1` → `#b3e2cf` | Palco menta (gradiente 170°) |
| Roxo de acento | `#7c4dff` | Ponto, barra, cursor e destaque de UI (tema UI design) |
| Roxo profundo | `#2d0567` e `#5b2fc4` | Cartão escuro de identidade (tema UI e IA) |
| Índigo IA | `#5b3dd6` | Acento do tema Product design com IA |
| Verde de acento | `#2f9d6e` (escuro `#1f7a53`) | Ponto de status, sucesso, tema UX design |
| Coral | `#ff5a4e` (fundo `#fff0ef`) | Alerta ou "problema" em diagramas antes/depois |
| Erro | `#c0362c` | Mensagens de erro |
| Logo (texto) | `#505050` | Só no arquivo do logo, não use como cor de texto |
| Logo (oo) | `#dcc8be` → `#ccd2a4` | Gradiente do "oo". Pode inspirar detalhes sutis, mas não vira uma paleta nova |

**Cada serviço tem sua cor.** Em materiais por serviço, use um acento por tema:
- **UX design:** menta e verde #2f9d6e (jornada, fluxo, sem atrito).
- **UI design:** lavanda e roxo #7c4dff (interface, design system).
- **Product design com IA:** lavanda e índigo #5b3dd6 (inteligência artificial).
- **Institucional:** preto e branco com lavanda ou menta em palcos.

Halos de cor atrás de objetos: o halo é a cor do tema com alpha de .3 e `filter: blur(60px)`, posicionado
abaixo do objeto e com ~42% da altura dele.

## Tipografia

- **Instrument Sans** 400 e 500 em todo o texto. O peso 500 aparece só em subtítulos de cartão, números de passos, chips e rótulos.
- **Instrument Serif itálico 400** só em letras dentro de títulos e em números de destaque (por exemplo, `+<i>6</i>0`).
- Substitutas: Arial para o texto e Georgia itálico para a serifa.
- Import: `https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500&family=Instrument+Serif:ital@1&display=swap`

| Estilo | Web (base 16px) | Slide 1920×1080 | Post 1080×1350 | Peso / entrelinha / tracking |
|---|---|---|---|---|
| Display | 60px | 120–140px | 96–112px | 400 / 1.12 / -0.02em |
| Heading | 48px | 88–96px | 72–80px | 400 / 1.2 / -0.01em |
| Feature title | 28px | 48px | 44px | 500 / 1.3 / -0.016em |
| Card title | 20px | 36px | 34px | 500 / 1.35 / -0.016em |
| Lead | 18px (#999) | 34px | 32px | 400 / 1.5 / -0.02em |
| Body | 16px | 28px | 28px | 400 / 1.5 / -0.02em |
| Eyebrow | 15px (#999, traço de 18px antes) | 26px | 26px | 500 / 1.2 / -0.01em |
| Chip | 13px | 22px | 22px | 500 |
| Número grande | 48px | 120px | 120px | 400 / 1.1 / -0.02em |

Use `text-wrap: balance` nos títulos e `pretty` nos parágrafos.

## Espaço e grade

- Grid web: container de 1328px com margem lateral de 56px (32px em tablet e 20px no celular), e seções com 72px de respiro.
- Grades de cartões: 3 colunas com gap de 20px. Palcos alternam 7/5 e 5/7 colunas.
- Ritmo vertical: múltiplos de 8px (8, 16, 24, 32, 48, 72).

## Raios

| Elemento | Raio |
|---|---|
| Botões, campos, chips, pílulas | 80px (totalmente arredondado) |
| Ação secundária ou abas | 160px |
| Cartões, palcos, painéis, cartão de identidade | 24px |
| Aro do formulário | 40px (32px em telas pequenas) |
| Cartão interno pequeno, fragmento de UI | 14–20px |
| Quadrado de ícone | 14px |
| Fotos soltas, miniaturas | 12px |
| Emblema/selo | 16px |

## Sombras

```css
--sh-tile:   4px 12px 12px 0 rgba(0,0,0,.09), 1px 3px 7px 0 rgba(0,0,0,.1);      /* fotos soltas */
--sh-tab:    0 1px 1px 0 rgba(0,0,0,.08), 0 2px 4px 0 rgba(0,0,0,.12), 0 0 0 .5px rgba(0,0,0,.04); /* aba ativa, chip elevado */
--sh-emblem: 0 1px 4px 0 rgba(0,0,0,.07), 0 1px 2px 0 rgba(0,0,0,.13);          /* selo */
--sh-frag:   0 12px 32px -8px rgba(0,0,0,.14), 0 2px 6px rgba(0,0,0,.06);        /* cartões flutuantes de UI */
```

## Movimento (vídeo, motion e web)

- Curva padrão: `cubic-bezier(.22,1,.36,1)` (ease-out suave). Para entradas com mola: `cubic-bezier(.34,1.56,.64,1)`.
- Entradas: o texto sobe 32px com fade de 0.8s, e os cartões sobem em cascata com 0.08s entre eles.
- Hover em cartões: sobe 4px e mostra um brilho radial lavanda que segue o cursor
  (`radial-gradient(240px circle at x y, rgba(229,215,255,.9), transparent 70%)`). O ícone vira preto e gira -8° com escala de 1.06.
- Troca de cenas: revelação em círculo a partir do ponto de interação (clip-path circle).
- Nunca use movimento brusco, piscante ou em loop rápido. Respeite `prefers-reduced-motion`.

## Bloco CSS pronto

```css
@import url('https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500&family=Instrument+Serif:ital@1&display=swap');
:root{
  --ink:#000; --q-ink:#222; --choice:#808080; --muted:#999; --rule-q:#ccc;
  --silver:#dcdcdc; --edge:#e6e6e6; --panel:#f2f2f2; --canvas:#fff;
  --mint:#b3e2cf; --mint-l:#ecf7f1; --lav:#e5d7ff; --lav-l:#f7f3ff;
  --purple:#7c4dff; --indigo:#5b3dd6; --green:#2f9d6e; --coral:#ff5a4e;
  --sans:"Instrument Sans",Arial,sans-serif; --serif:"Instrument Serif",Georgia,serif;
  --r-card:24px; --r-pill:80px; --r-photo:12px; --r-ico:14px;
  --sh-tile:4px 12px 12px 0 rgba(0,0,0,.09),1px 3px 7px 0 rgba(0,0,0,.1);
  --sh-frag:0 12px 32px -8px rgba(0,0,0,.14),0 2px 6px rgba(0,0,0,.06);
  --ease:cubic-bezier(.22,1,.36,1);
}
body{margin:0;background:var(--canvas);color:var(--ink);font-family:var(--sans);letter-spacing:-.02em;line-height:1.5;-webkit-font-smoothing:antialiased}
.s{font-family:var(--serif);font-style:italic;font-weight:400;letter-spacing:inherit}
.display{font-weight:400;line-height:1.12;letter-spacing:-.02em;text-wrap:balance}
.heading{font-weight:400;line-height:1.2;letter-spacing:-.01em;text-wrap:balance}
.lead{color:var(--muted);line-height:1.5;text-wrap:pretty}
.btn{display:inline-flex;align-items:center;height:48px;padding:0 20px;border-radius:80px;background:#000;color:#fff;font-weight:400}
.btn-outline{display:inline-flex;align-items:center;min-height:40px;padding:10px 16px;border-radius:160px;outline:1px solid rgba(0,0,0,.1);outline-offset:-1px;font-weight:500}
.chip{display:inline-flex;padding:6px 12px;border-radius:80px;background:var(--panel);font-weight:500;font-size:.8125em}
.card{padding:2rem;border:1px solid rgba(0,0,0,.1);border-radius:24px;background:#fff}
.stage{border-radius:24px;overflow:hidden;background:var(--panel)}
.stage.lav{background:linear-gradient(180deg,var(--lav-l),var(--lav))}
.stage.mint{background:linear-gradient(170deg,var(--mint-l),var(--mint))}
.frag{background:#fff;border-radius:20px;box-shadow:var(--sh-frag)}
.eyebrow{display:inline-flex;align-items:center;gap:8px;font-weight:500;color:var(--muted)}
.eyebrow::before{content:"";width:18px;height:1.5px;background:currentColor}
```
