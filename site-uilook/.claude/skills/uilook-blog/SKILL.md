---
name: uilook-blog
description: Rotina para escrever e publicar um artigo no blog da UiLook (uilook.com.br/blog), do tema ao deploy. Use sempre que for criar, revisar ou publicar um post do blog da UiLook, inclusive na tarefa agendada diária ("publique o artigo de hoje", "escreva um post para o blog", "rode a pauta do blog").
---

# Publicar um artigo no blog da UiLook

O blog é estático. Cada artigo é um arquivo Markdown em `blog/_posts/`, e o script `scripts/blog.py`
gera as páginas (`blog/`), o RSS, o `sitemap.xml` e o `llms.txt`. Um push na `main` do repositório
`brunober23/uilook` publica o site na Vercel automaticamente.

Para o tom de voz, os números permitidos e o visual, siga a skill **uilook-marca**, principalmente `references/voz.md`.

## Rotina diária (siga na ordem)

1. **Atualize o repositório:** `git pull origin main` na pasta do `uilook`.
2. **Escolha a pauta:** abra `blog/_pautas.md` e pegue a primeira linha `- [ ]`. Confira em `blog/_posts/`
   se o tema não foi publicado com outro nome. Se a lista tiver menos de 10 pautas abertas, adicione novas no
   fim, alternando as categorias `ux`, `ui`, `ia` e `negocios`.
3. **Escreva o artigo** em `blog/_posts/AAAA-MM-DD-slug.md`.
   - A data é a de hoje em Brasília: `TZ=America/Sao_Paulo date +%F`.
   - O slug é curto, em minúsculas, sem acentos e separado por hífens, com 3 a 6 palavras-chave.
   - Siga o modelo e as regras de conteúdo abaixo.
4. **Gere o blog:** `python3 scripts/blog.py`.
   - Se aparecer **ERRO**, corrija e rode de novo. Com erro, o script não gera nada.
   - Resolva todo **AVISO**. Um aviso de número quase sempre significa um dado inventado: tire o número ou reescreva a frase.
5. **Confira o resultado:** abra `blog/<slug>.html` e verifique o título, o resumo, as seções e os links. Se tiver
   Playwright, renderize a página em 1440px e 390px e confirme que não há erro no console nem rolagem horizontal.
6. **Marque a pauta:** troque `- [ ]` por `- [x]` e acrescente `→ AAAA-MM-DD slug`. Mova a linha para "Publicadas".
7. **Publique:** faça o commit **só** de `blog/`, `sitemap.xml` e `llms.txt`, com a mensagem `Blog: <título sem as chaves>`,
   e dê `git push origin main`. Se o push for recusado, rode `git pull --rebase origin main` e tente de novo (até 4 vezes).
8. **Relate:** responda com o título, o link `https://www.uilook.com.br/blog/<slug>` e os avisos que tiver resolvido.

Não altere nenhum outro arquivo do site (HTML das páginas, CSS, JS ou imagens) na rotina diária. Se o blog precisar
de uma mudança de layout, avise em vez de fazer.

## Modelo do arquivo

```markdown
---
titulo: "UI x UX: qual é a diferença e por que você prec{i}sa dos dois"
descricao: "Entre 120 e 160 caracteres, com a palavra-chave principal e o benefício para o leitor."
categoria: ui
data: 2026-12-20 09:00
resumo:
  - Primeira ideia central em uma frase.
  - Segunda ideia central em uma frase.
  - Terceira ideia central em uma frase.
---
Primeiro parágrafo: responda a pergunta do título em 2 ou 3 frases, de forma direta.

## Seção com um título claro (de preferência uma pergunta que as pessoas buscam)

Texto, listas e exemplos práticos.

## Perguntas frequentes

### Pergunta curta que alguém faria no Google?

Resposta direta em 2 a 4 frases.
```

Campos opcionais: `capa` (journey, wireframe, chat, chart, system ou check, para escolher a ilustração),
`imagem` e `imagem_alt` (só se houver uma foto própria em `assets/`) e `atualizado` (data da última revisão).

## Regras de conteúdo

- **Título:** até 65 caracteres, com a palavra-chave no início quando possível. Coloque 1 ou 2 letras entre chaves,
  como `des{i}gn`, `pr{o}jeto` ou `{I}A`, para aplicar a serifa itálica da marca. Use no máximo uma letra por palavra.
- **Tamanho:** de 900 a 1.400 palavras, com 4 a 7 seções `##`. Use pelo menos uma lista e, quando ajudar, uma tabela
  comparativa ou um passo a passo numerado.
- **Abertura:** o primeiro parágrafo responde a pergunta do título. Assistentes de IA e o Google usam esse trecho.
- **Resumo:** 3 frases objetivas no campo `resumo`.
- **Perguntas frequentes:** termine com `## Perguntas frequentes` e de 2 a 4 perguntas em `###`. Elas viram dados estruturados.
- **Links internos:** inclua de 1 a 3 links para `/ux-design`, `/ui-design`, `/product-design-ia` ou outros artigos (`/blog/slug`).
- **Fechamento:** um parágrafo curto e natural que conecta o tema aos serviços da UiLook (por projeto ou por pacote de horas,
  ou o Diagnóstico UX/UI). Não transforme o artigo em anúncio.
- **Voz:** português do Brasil, direto, com "você", sem jargão desnecessário e sem superlativos vazios.
  O leitor é dono ou gestor de uma pequena ou média empresa.
- **Números:** use **somente** os números oficiais da marca (R$129,90, 48h, 7 dias, 36 empresas, +60 projetos,
  100% de satisfação, 14 anos). Nunca invente estatísticas, pesquisas, porcentagens, clientes, cases, depoimentos ou citações.
  Se uma ideia depender de um dado, explique o conceito sem número.
- **Originalidade:** escreva com as próprias palavras. Não copie trechos de outros sites nem cite marcas concorrentes.
- **Variedade:** não repita o mesmo ângulo de um artigo recente. Alterne as categorias ao longo da semana.

## Referência rápida do script

- `python3 scripts/blog.py --check` só valida, sem gravar nada.
- O script apaga e recria as páginas geradas em `blog/` (não mexe em `blog/_posts/` nem em `blog/_pautas.md`).
- Categorias: `ux` (UX design), `ui` (UI design), `ia` (Design com IA) e `negocios` (Produto e negócio).
- Páginas geradas: `/blog`, `/blog/pagina/N`, `/blog/categoria/<categoria>`, `/blog/<slug>` e `/blog/rss.xml`.
