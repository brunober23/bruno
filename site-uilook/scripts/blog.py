#!/usr/bin/env python3
"""Gerador do blog da UiLook (sem dependências).

Lê os artigos em blog/_posts/AAAA-MM-DD-slug.md e gera páginas estáticas:
  blog/index.html, blog/pagina/N.html, blog/categoria/<cat>/index.html (e /pagina/N),
  blog/<slug>.html, blog/rss.xml, e atualiza sitemap.xml e llms.txt.

Uso:
  python3 scripts/blog.py           # valida e gera tudo
  python3 scripts/blog.py --check   # só valida (não grava nada)

Formato de um artigo (cabeçalho entre ---):
  ---
  titulo: "Design system: o que é e quando sua empresa prec{i}sa de um"
  descricao: "Resumo de 70 a 160 caracteres para o Google e para os cards."
  categoria: ui            # ux | ui | ia | negocios
  data: 2026-12-19 09:00   # horário de Brasília (a hora é opcional)
  resumo:                  # opcional: 2 a 4 pontos do quadro "Em resumo"
    - Primeiro ponto
    - Segundo ponto
  capa: system             # opcional: journey | wireframe | chat | chart | system | check
  imagem: /assets/blog/arquivo.jpg   # opcional: foto no lugar da capa ilustrada
  imagem_alt: "Descrição da foto"
  ---
  Corpo em Markdown (## e ### para seções, listas, **negrito**, [links](/ux-design), > citação, tabelas).
  Letras entre chaves no título, como des{i}gn, ficam em serifa itálica (regra da marca: 1 a 3 letras).
  Uma seção "## Perguntas frequentes" com perguntas em ### vira dados estruturados (FAQPage).
"""
import datetime as dt
import hashlib
import html
import json
import os
import re
import shutil
import sys
import unicodedata
from email.utils import format_datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLOG = os.path.join(ROOT, 'blog')
POSTS_DIR = os.path.join(BLOG, '_posts')
SITE = 'https://www.uilook.com.br'
TZ = dt.timezone(dt.timedelta(hours=-3))
PER_PAGE = 12
AUTHOR = 'Equipe UiLook'
WA_HELLO = 'https://wa.me/5541998073814?text=' + 'Ol%C3%A1%21%20Vim%20pelo%20blog%20da%20UiLook%20e%20gostaria%20de%20conversar.'
RESERVED = {'pagina', 'categoria', 'rss', 'index', 'feed', '_posts'}
MESES = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto',
         'setembro', 'outubro', 'novembro', 'dezembro']

CATS = {
    'ux': dict(name='UX design', slug='ux-design', theme='t-ux', page='/ux-design', page_label='UX design',
               og='og-ux-design.jpg', motifs=['journey', 'wireframe', 'check', 'chart'],
               h1='Artigos sobre UX des{i}gn', interest='UX design',
               lead='Jornada do usuário, pesquisa, wireframes e testes para o seu cliente chegar até o fim.',
               cta='Precisa de UX para o seu pr{o}jeto?'),
    'ui': dict(name='UI design', slug='ui-design', theme='t-ui', page='/ui-design', page_label='UI design',
               og='og-ui-design.jpg', motifs=['system', 'wireframe', 'chart', 'check'],
               h1='Artigos sobre UI des{i}gn', interest='UI design',
               lead='Interface intuitiva, design system e telas consistentes para o seu produto vender mais.',
               cta='Precisa de UI para o seu pr{o}jeto?'),
    'ia': dict(name='Design com IA', slug='design-com-ia', theme='t-ia', page='/product-design-ia',
               page_label='product design com IA', og='og-product-design-ia.jpg',
               motifs=['chat', 'chart', 'check', 'system'], h1='Artigos sobre des{i}gn com {I}A',
               interest='Product design com IA',
               lead='Inteligência artificial aplicada ao produto: personalização, integração e microsaas.',
               cta='Quer colocar {I}A no seu produto?'),
    'negocios': dict(name='Produto e negócio', slug='produto-e-negocio', theme='t-neg', page='/',
                     page_label='serviços da UiLook', og='og-uilook.jpg',
                     motifs=['chart', 'check', 'journey', 'wireframe'], h1='Artigos sobre produto e neg{ó}cio',
                     interest='Blog', lead='Como planejar, contratar e medir o design de um produto digital.',
                     cta='Precisa de des{i}gn para o seu projeto?'),
}

MOTIFS = {
    'journey': '<div class="cv-f f1"><span class="cv-tag"><i></i>Jornada</span><div class="cv-flow"><b>Busca</b><s></s><b>Compara</b><s></s><b class="on">Paga</b></div></div>'
               '<div class="cv-f f2"><span class="cv-bar" style="--w:86%"></span><span class="cv-bar" style="--w:62%"></span><span class="cv-bar ac" style="--w:74%"></span></div>',
    'wireframe': '<div class="cv-f f1"><span class="cv-img"></span><span class="cv-bar" style="--w:80%"></span><span class="cv-bar" style="--w:56%"></span><span class="cv-btn"></span></div>'
                 '<div class="cv-f f2"><span class="cv-dots"><i></i><i></i><i></i></span><span class="cv-bar" style="--w:90%"></span><span class="cv-bar" style="--w:70%"></span><span class="cv-bar ac" style="--w:50%"></span></div>',
    'chat': '<div class="cv-f f1"><span class="cv-msg me"><span class="cv-bar" style="--w:100%"></span></span><span class="cv-msg ai"><span class="cv-tag"><i></i>IA</span><span class="cv-bar" style="--w:92%"></span><span class="cv-bar" style="--w:70%"></span></span><span class="cv-input"><i></i></span></div>'
            '<div class="cv-f f2 cv-pill"><i></i>Resposta pronta</div>',
    'chart': '<div class="cv-f f1"><span class="cv-bar" style="--w:40%"></span><span class="cv-chart"><i style="--h:38%"></i><i style="--h:52%"></i><i style="--h:46%"></i><i style="--h:68%"></i><i style="--h:74%"></i><i class="ac" style="--h:94%"></i></span></div>'
             '<div class="cv-f f2"><span class="cv-ring"></span><span class="cv-bar" style="--w:80%"></span></div>',
    'system': '<div class="cv-f f1"><span class="cv-aa">Aa</span><span class="cv-sw"><i></i><i></i><i></i><i></i></span></div>'
              '<div class="cv-f f2"><span class="cv-btn dark"></span><span class="cv-btn line"></span><span class="cv-bar" style="--w:76%"></span></div>',
    'check': '<div class="cv-f f1"><span class="cv-row"><i></i><span class="cv-bar" style="--w:78%"></span></span><span class="cv-row"><i></i><span class="cv-bar" style="--w:64%"></span></span><span class="cv-row"><i class="off"></i><span class="cv-bar" style="--w:70%"></span></span></div>'
             '<div class="cv-f f2 cv-pill"><i></i>Feito</div>',
}


class PostError(Exception):
    pass


def esc(s):
    return html.escape(str(s), quote=True)


def slugify(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = re.sub(r'[^a-zA-Z0-9]+', '-', s).strip('-').lower()
    return s or 'secao'


def title_html(t):
    return re.sub(r'\{([^{}]{1,2})\}', r'<i class="s">\1</i>', html.escape(t, quote=False))


def title_plain(t):
    return re.sub(r'\{([^{}]{1,2})\}', r'\1', t)


def strip_tags(s):
    return html.unescape(re.sub(r'<[^>]+>', ' ', s))


def fmt_date(d):
    return f'{d.day} de {MESES[d.month - 1]} de {d.year}'


def fmt_short(d):
    return f'{d.day} {MESES[d.month - 1][:3]} {d.year}'


def iso(d):
    return d.strftime('%Y-%m-%dT%H:%M:%S') + '-03:00'


def asset_v(rel):
    with open(os.path.join(ROOT, rel), 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()[:8]


# ------------------------------------------------------------------ Markdown

def inline(t):
    codes = []

    def keep(m):
        codes.append(html.escape(m.group(1), quote=False))
        return '\x00%d\x00' % (len(codes) - 1)

    t = re.sub(r'`([^`]+)`', keep, t)
    t = html.escape(t, quote=False)
    t = re.sub(r'!\[([^\]]*)\]\(([^)\s]+)\)',
               lambda m: f'<img src="{m.group(2)}" alt="{m.group(1)}" loading="lazy" decoding="async">', t)

    def link(m):
        text, url = m.group(1), m.group(2)
        ext = url.startswith('http') and 'uilook.com.br' not in url
        return f'<a href="{url}"' + (' target="_blank" rel="noopener"' if ext else '') + f'>{text}</a>'

    t = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![*\w])\*(?![\s*])(.+?)(?<![\s*])\*(?![*\w])', r'<em>\1</em>', t)
    t = re.sub(r'(?<![\w])_(?![\s_])(.+?)(?<![\s_])_(?![\w])', r'<em>\1</em>', t)
    return re.sub(r'\x00(\d+)\x00', lambda m: '<code>' + codes[int(m.group(1))] + '</code>', t)


def markdown(src):
    """Converte o Markdown do artigo. Devolve (html, títulos, perguntas frequentes)."""
    lines = src.replace('\r', '').split('\n')
    out, heads, faq, para = [], [], [], []
    ids = set()
    state = {'faq': False, 'q': None}

    def add_answer(text):
        if state['faq'] and state['q'] is not None:
            faq[-1]['a'] = (faq[-1]['a'] + ' ' + text).strip()

    def flush():
        if para:
            text = ' '.join(para)
            out.append('<p>' + inline(text) + '</p>')
            add_answer(strip_tags(inline(text)))
            para.clear()

    i = 0
    while i < len(lines):
        raw = lines[i]
        s = raw.strip()
        if not s:
            flush(); i += 1; continue
        if s.startswith('```'):
            flush(); j = i + 1; buf = []
            while j < len(lines) and not lines[j].strip().startswith('```'):
                buf.append(lines[j]); j += 1
            out.append('<pre><code>' + html.escape('\n'.join(buf), quote=False) + '</code></pre>')
            i = j + 1; continue
        m = re.match(r'^(#{1,4})\s+(.+?)\s*#*$', s)
        if m:
            flush()
            level = max(2, len(m.group(1)))
            text = m.group(2)
            hid = base = slugify(title_plain(text))[:60]
            n = 2
            while hid in ids:
                hid = f'{base}-{n}'; n += 1
            ids.add(hid)
            out.append(f'<h{level} id="{hid}">{inline(title_plain(text))}</h{level}>')
            if level == 2:
                heads.append((hid, title_plain(text)))
                state['faq'] = bool(re.search(r'perguntas frequentes|dúvidas frequentes|^faq', text, re.I))
                state['q'] = None
            elif level == 3 and state['faq']:
                faq.append({'q': strip_tags(inline(title_plain(text))).strip(), 'a': ''})
                state['q'] = len(faq) - 1
            i += 1; continue
        if re.match(r'^(-{3,}|\*{3,}|_{3,})$', s):
            flush(); out.append('<hr>'); i += 1; continue
        if s.startswith('>'):
            flush(); buf = []
            while i < len(lines) and lines[i].strip().startswith('>'):
                buf.append(lines[i].strip()[1:].strip()); i += 1
            blocks = [b for b in '\n'.join(buf).split('\n\n') if b.strip()]
            inner = ''.join('<p>' + inline(' '.join(b.split('\n'))) + '</p>' for b in blocks)
            out.append('<blockquote>' + inner + '</blockquote>')
            add_answer(strip_tags(inner))
            continue
        if s.startswith('|') and i + 1 < len(lines) and re.match(r'^\|?\s*:?-{2,}', lines[i + 1].strip()):
            flush()

            def cells(row):
                return [c.strip() for c in row.strip().strip('|').split('|')]

            head = cells(s); i += 2; rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append(cells(lines[i])); i += 1
            t = '<div class="tbl"><table><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in head) + '</tr></thead><tbody>'
            t += ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows)
            out.append(t + '</tbody></table></div>')
            continue
        ordered = re.match(r'^\d+[.)]\s+', s)
        if ordered or re.match(r'^[-*+]\s+', s):
            flush()
            pat = r'^\d+[.)]\s+' if ordered else r'^[-*+]\s+'
            items = []
            while i < len(lines):
                t = lines[i].strip()
                if re.match(pat, t):
                    items.append(re.sub(pat, '', t))
                elif t and items and lines[i][:1] in (' ', '\t'):
                    items[-1] += ' ' + t
                else:
                    break
                i += 1
            tag = 'ol' if ordered else 'ul'
            out.append(f'<{tag}>' + ''.join(f'<li>{inline(x)}</li>' for x in items) + f'</{tag}>')
            add_answer(' '.join(strip_tags(inline(x)) for x in items))
            continue
        para.append(s); i += 1
    flush()
    return '\n'.join(out), heads, [f for f in faq if f['a']]


# ------------------------------------------------------------------ leitura dos artigos

def parse_front(text, path):
    if not text.startswith('---'):
        raise PostError(f'{path}: o arquivo precisa começar com o cabeçalho entre ---')
    end = text.find('\n---', 3)
    if end < 0:
        raise PostError(f'{path}: falta fechar o cabeçalho com ---')
    data, key = {}, None
    for line in text[3:end].split('\n'):
        if not line.strip() or line.strip().startswith('#'):
            continue
        m = re.match(r'^([a-z_]+):\s*(.*)$', line)
        if m and line[:1] not in (' ', '\t', '-'):
            key, v = m.group(1), m.group(2).strip()
            data[key] = unquote(v) if v else []
        elif line.strip().startswith('- ') and key and isinstance(data.get(key), list):
            data[key].append(unquote(line.strip()[2:].strip()))
        else:
            raise PostError(f'{path}: linha inválida no cabeçalho: {line!r}')
    body = text[end + 4:]
    return data, body.lstrip('-').lstrip('\n')


def unquote(v):
    if len(v) >= 2 and v[0] == v[-1] and v[0] in '"\'':
        return v[1:-1]
    return v


def number_warnings(text):
    """Avisa sobre números que podem ter sido inventados (a marca só usa os números oficiais)."""
    out = []
    for m in re.finditer(r'\d[\d.,]*\s?%', text):
        ctx = text[max(0, m.start() - 40):m.end() + 40]
        if m.group(0).replace(' ', '') == '100%' and 'satisfação' in ctx:
            continue
        out.append(f'porcentagem "{m.group(0)}" em: …{ctx.strip()}…')
    for m in re.finditer(r'R\$\s?\d[\d.]*(?:,\d{2})?', text):
        if m.group(0).replace(' ', '') != 'R$129,90':
            out.append(f'valor "{m.group(0)}"')
    return out


def load_posts():
    posts, errors, warnings = [], [], []
    if not os.path.isdir(POSTS_DIR):
        return posts, errors, warnings
    for fn in sorted(os.listdir(POSTS_DIR)):
        if not fn.endswith('.md') or fn.startswith('_'):
            continue
        path = os.path.join('blog/_posts', fn)
        try:
            with open(os.path.join(POSTS_DIR, fn), encoding='utf-8') as f:
                data, body = parse_front(f.read(), path)
            m = re.match(r'^(\d{4}-\d{2}-\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)\.md$', fn)
            if not m:
                raise PostError(f'{path}: o nome deve ser AAAA-MM-DD-slug.md (slug só com letras minúsculas, números e hífens)')
            slug = data.get('slug') or m.group(2)
            if slug in RESERVED:
                raise PostError(f'{path}: o slug "{slug}" é reservado')
            for k in ('titulo', 'descricao', 'categoria', 'data'):
                if not data.get(k):
                    raise PostError(f'{path}: falta o campo "{k}" no cabeçalho')
            cat = data['categoria'].strip().lower()
            if cat not in CATS:
                raise PostError(f'{path}: categoria "{cat}" inválida (use: {", ".join(CATS)})')
            try:
                ds = data['data'].strip()
                d = dt.datetime.strptime(ds, '%Y-%m-%d %H:%M' if ' ' in ds else '%Y-%m-%d')
                if ' ' not in ds:
                    d = d.replace(hour=9)
            except ValueError:
                raise PostError(f'{path}: data inválida "{data["data"]}" (use AAAA-MM-DD ou AAAA-MM-DD HH:MM)')
            upd = d
            if data.get('atualizado'):
                try:
                    upd = dt.datetime.strptime(data['atualizado'].strip()[:10], '%Y-%m-%d').replace(hour=9)
                except ValueError:
                    raise PostError(f'{path}: data "atualizado" inválida')
            marks = re.findall(r'\{[^{}]{1,2}\}', data['titulo'])
            if len(marks) > 3:
                raise PostError(f'{path}: use no máximo 3 letras em serifa no título (encontrei {len(marks)})')
            html_body, heads, faq = markdown(body)
            words = len(re.findall(r'\w+', strip_tags(html_body)))
            desc = data['descricao'].strip()
            plain = title_plain(data['titulo']).strip()
            if not 70 <= len(desc) <= 170:
                warnings.append(f'{path}: a descrição tem {len(desc)} caracteres (ideal: 70 a 160)')
            if len(plain) > 70:
                warnings.append(f'{path}: o título tem {len(plain)} caracteres (ideal: até 65)')
            if words < 500:
                warnings.append(f'{path}: o artigo tem só {words} palavras (ideal: 800 a 1.500)')
            for w in number_warnings(plain + ' ' + desc + ' ' + strip_tags(html_body)):
                warnings.append(f'{path}: confira o número, a marca só usa dados oficiais: {w}')
            resumo = data.get('resumo') or []
            if isinstance(resumo, str):
                resumo = [resumo]
            c = CATS[cat]
            motif = data.get('capa') or c['motifs'][int(hashlib.md5(slug.encode()).hexdigest(), 16) % len(c['motifs'])]
            if motif not in MOTIFS:
                raise PostError(f'{path}: capa "{motif}" inválida (use: {", ".join(MOTIFS)})')
            posts.append(dict(slug=slug, file=path, title=data['titulo'].strip(), plain=plain, desc=desc, cat=cat,
                              date=d, updated=upd, body=html_body, heads=heads, faq=faq, words=words,
                              minutes=max(1, round(words / 200)), resumo=resumo, motif=motif,
                              image=data.get('imagem') or '', image_alt=data.get('imagem_alt') or '',
                              url=f'{SITE}/blog/{slug}', path=f'/blog/{slug}'))
        except PostError as e:
            errors.append(str(e))
    seen = {}
    for p in posts:
        if p['slug'] in seen:
            errors.append(f'{p["file"]}: o slug "{p["slug"]}" já é usado por {seen[p["slug"]]}')
        seen[p['slug']] = p['file']
    now = dt.datetime.now(TZ).replace(tzinfo=None)
    for p in posts:
        if p['date'] > now + dt.timedelta(days=1):
            warnings.append(f'{p["file"]}: a data está no futuro ({p["date"]:%d/%m/%Y})')
    posts.sort(key=lambda p: (p['date'], p['slug']), reverse=True)
    return posts, errors, warnings


# ------------------------------------------------------------------ partes do HTML

def head(title, desc, canonical, og_image, ld, og_type='website', prev=None, nxt=None, v=None):
    links = ''
    if prev:
        links += f'\n<link rel="prev" href="{SITE}{prev}">'
    if nxt:
        links += f'\n<link rel="next" href="{SITE}{nxt}">'
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<script>document.documentElement.classList.add('js')</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">{links}
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#ffffff">
<meta name="author" content="UiLook">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="UiLook">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/assets/img/{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{SITE}/assets/img/{og_image}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/favicon.svg">
<link rel="manifest" href="/site.webmanifest">
<link rel="alternate" type="application/rss+xml" title="Blog da UiLook" href="/blog/rss.xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500&family=Instrument+Serif:ital@1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css?v={v['style']}">
<link rel="stylesheet" href="/css/blog.css?v={v['blog_css']}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(',', ':'))}</script>
</head>
'''


def header(current):
    cur = ' class="is-active" aria-current="page"' if current == 'index' else ' class="is-active"'
    return f'''<body class="page-blog">
<a class="skip" href="#conteudo">Pular para o conteúdo</a>

<header class="nav" id="topo">
  <div class="nav-in">
    <a class="brand" href="/" aria-label="UiLook, voltar para a página inicial" title="UiLook"><picture><source srcset="/assets/img/logo-uilook-v2.webp" type="image/webp"><img class="brand-logo" src="/assets/img/logo-uilook-v2.png" width="88" height="30" alt="UiLook"></picture></a>
    <span class="nav-div" aria-hidden="true"></span>
    <nav class="nav-links" aria-label="Principal">
      <a href="/">Início</a>
      <a href="/blog"{cur}>Blog</a>
    </nav>
    <a class="btn-outline nav-cta" href="{WA_HELLO}" target="_blank" rel="noopener">Conversar agora</a>
    <button class="menu-btn" id="menu-btn" type="button" aria-expanded="false" aria-controls="menu-panel" aria-label="Abrir menu"><i aria-hidden="true"></i></button>
  </div>
  <div class="menu-panel" id="menu-panel" hidden>
    <nav aria-label="Menu móvel">
      <a href="/">Início</a>
      <a href="/blog">Blog</a>
      <a href="/#como-contratar">Como contratar</a>
      <a href="/#contato">Contato</a>
    </nav>
    <a class="btn" href="{WA_HELLO}" target="_blank" rel="noopener">Conversar agora</a>
  </div>
</header>

<main id="conteudo">
'''


def footer(v):
    return f'''</main>

<footer class="footer" id="rodape">
  <div class="container">
    <div class="f-main">
      <div class="f-brand">
        <a class="brand" href="/" aria-label="UiLook, voltar para a página inicial"><picture><source srcset="/assets/img/logo-uilook-v2.webp" type="image/webp"><img class="brand-logo" src="/assets/img/logo-uilook-v2.png" width="88" height="30" alt="UiLook" loading="lazy"></picture></a>
        <p>Designer UX/UI e product design com IA, sob demanda, para pequenas e médias empresas de todo o Brasil.</p>
      </div>
      <div class="f-cols">
        <nav aria-label="Mapa do site"><p class="f-h">Navegação</p><a href="/">Início</a><a href="/ux-design">UX design</a><a href="/ui-design">UI design</a><a href="/product-design-ia">Product design com IA</a><a href="/blog">Blog</a><a href="/#contato">Contato</a></nav>
        <nav aria-label="Contato"><p class="f-h">Contato</p><a href="{WA_HELLO}" target="_blank" rel="noopener">WhatsApp</a><a href="https://www.linkedin.com/company/uilook/" target="_blank" rel="noopener">LinkedIn</a><a href="https://www.instagram.com/uilook.digital" target="_blank" rel="noopener">Instagram</a></nav>
        <nav aria-label="Categorias do blog"><p class="f-h">Blog</p>{''.join(f'<a href="/blog/categoria/{c["slug"]}">{c["name"]}</a>' for c in CATS.values())}<a href="/blog/rss.xml">RSS</a></nav>
      </div>
    </div>
    <div class="f-bottom">
      <p>© 2020–{dt.date.today().year} UiLook. Todos os direitos reservados.</p>
      <p class="f-social">Siga a UiLook <a class="soc" href="https://www.instagram.com/uilook.digital" target="_blank" rel="noopener" aria-label="Instagram da UiLook"><svg viewBox="0 0 20 20" aria-hidden="true"><rect x="3" y="3" width="14" height="14" rx="4" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="10" cy="10" r="3.2" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="14.2" cy="5.8" r="1" fill="currentColor"/></svg></a></p>
    </div>
  </div>
</footer>

<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js"></script>
<script src="/assets/vendor/lenis.min.js"></script>
<script>window.UILOOK_WA="https://wa.me/5541998073814"</script>
<script src="/js/main.js?v={v['main']}"></script>
<script src="/js/blog.js?v={v['blog_js']}"></script>
</body>
</html>
'''


def cover(p, cls='', eager=False):
    c = CATS[p['cat']]
    if p['image']:
        load = 'eager" fetchpriority="high' if eager else 'lazy'
        return f'<div class="cover has-img {cls}"><img src="{esc(p["image"])}" alt="{esc(p["image_alt"])}" loading="{load}" decoding="async"></div>'
    return f'<div class="cover m-{p["motif"]} {cls}" aria-hidden="true">{MOTIFS[p["motif"]]}</div>'


def meta_line(p, with_cat=True):
    c = CATS[p['cat']]
    cat = f'<span class="p-cat"><i aria-hidden="true"></i>{c["name"]}</span>' if with_cat else ''
    return (f'<div class="p-meta">{cat}<time datetime="{iso(p["date"])}">{fmt_short(p["date"])}</time>'
            f'<span class="p-rt">{p["minutes"]} min de leitura</span></div>')


def card(p, level=3):
    c = CATS[p['cat']]
    return (f'<article class="pcard {c["theme"]}">{cover(p)}{meta_line(p)}'
            f'<h{level} class="pcard-t"><a href="{p["path"]}">{esc(p["plain"])}</a></h{level}>'
            f'<p>{esc(p["desc"])}</p></article>')


def featured(p):
    c = CATS[p['cat']]
    return f'''<article class="feat {c['theme']}" data-up>
      <div class="feat-media">{cover(p, eager=True)}</div>
      <div class="feat-copy">
        <span class="feat-k">Mais recente</span>
        {meta_line(p)}
        <h2 class="feat-t"><a href="{p['path']}">{title_html(p['title'])}</a></h2>
        <p>{esc(p['desc'])}</p>
        <span class="feat-more" aria-hidden="true">Ler artigo <span class="arr">→</span></span>
      </div>
    </article>'''


def cat_chips(active, counts, total):
    out = [f'<a class="cat" href="/blog"' + (' aria-current="page"' if active is None else '') + f'>Todos <small>{total}</small></a>']
    for k, c in CATS.items():
        cur = ' aria-current="page"' if active == k else ''
        out.append(f'<a class="cat {c["theme"]}" href="/blog/categoria/{c["slug"]}"{cur}><i aria-hidden="true"></i>{c["name"]} <small>{counts.get(k, 0)}</small></a>')
    return '<nav class="cats" aria-label="Categorias do blog">' + ''.join(out) + '</nav>'


def pager(base, page, pages):
    if pages <= 1:
        return ''

    def url(n):
        return base if n == 1 else f'{base}/pagina/{n}'

    items = []
    items.append(f'<a class="pg-arrow" href="{url(page - 1)}" rel="prev">← Anterior</a>' if page > 1
                 else '<span class="pg-arrow dis" aria-hidden="true">← Anterior</span>')
    for n in range(1, pages + 1):
        if n == page:
            items.append(f'<span aria-current="page">{n}</span>')
        elif n in (1, pages) or abs(n - page) <= 1:
            items.append(f'<a href="{url(n)}" aria-label="Página {n}">{n}</a>')
        elif items[-1] != '<span class="gap">…</span>':
            items.append('<span class="gap">…</span>')
    items.append(f'<a class="pg-arrow" href="{url(page + 1)}" rel="next">Próxima →</a>' if page < pages
                 else '<span class="pg-arrow dis" aria-hidden="true">Próxima →</span>')
    return '<nav class="pager" aria-label="Páginas do blog">' + ''.join(items) + '</nav>'


def closing(form_id):
    tiles = [('t1', '0.6', 'photo-1581291518857-4e27b48ff24e', 248, 124, ''), ('t2 dim', '0.3', 'photo-1531403009284-440f080d1e12', 160, 80, ''),
             ('t3', '0.8', 'photo-1544005313-94ddf0286df2', 160, 80, '&crop=faces'), ('t4 dim', '0.4', 'photo-1586717791821-3f44a563fa4c', 160, 80, ''),
             ('t5', '0.7', 'photo-1580489944761-15a19d654956', 248, 124, '&crop=faces'), ('t6', '0.5', 'photo-1552664730-d307ca884978', 160, 80, '')]
    imgs = ''.join(f'\n    <img class="tile {c}" data-depth="{d}" src="https://images.unsplash.com/{ph}?auto=format&fit=crop{x}&w={w}&h={w}&q=70" alt="" width="{s}" height="{s}" loading="lazy">'
                   for c, d, ph, w, s, x in tiles)
    return f'''<section class="sec closing" aria-labelledby="h-final">
  <div class="tiles" aria-hidden="true">{imgs}
  </div>
  <div class="container center-head closing-in">
    <span class="emblem" data-up aria-hidden="true"><img src="/assets/img/logo-uilook-v2.png" alt="" width="59" height="20"></span>
    <h2 class="heading" id="h-final" data-up>Precisa de UX/UI? Vamos conve<i class="s">r</i>sar</h2>
    <p class="lead" data-up>Deixe seu contato e enviamos uma proposta pelo WhatsApp, com escopo, prazo e valor.</p>
    <form class="signup center" data-wa-form="{form_id}" novalidate aria-label="Pedir proposta da UiLook" data-up>
      <label class="sr-only" for="{form_id}-contato">Seu e-mail ou WhatsApp</label>
      <input class="pill-input" id="{form_id}-contato" name="E-mail ou WhatsApp" type="text" autocomplete="email" placeholder="Seu e-mail ou WhatsApp" required>
      <input type="hidden" name="Origem" value="Blog">
      <button class="btn btn-arrow" type="submit">Pedir proposta <span class="arr" aria-hidden="true">→</span></button>
      <p class="err" aria-live="polite"></p>
    </form>
    <p class="form-ok" role="status" hidden></p>
    <p class="back-home" data-up>Conheça os serviços de <a href="/ux-design">UX design</a>, <a href="/ui-design">UI design</a> e <a href="/product-design-ia">product design com IA</a></p>
  </div>
</section>
'''


def breadcrumb_ld(items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(items)]}


# ------------------------------------------------------------------ páginas

def listing(posts, all_posts, page, pages, cat, v):
    c = CATS.get(cat)
    base = f'/blog/categoria/{c["slug"]}' if c else '/blog'
    path = base if page == 1 else f'{base}/pagina/{page}'
    suffix = f' · Página {page}' if page > 1 else ''
    if c:
        title = f'{c["name"]}: artigos do blog da UiLook{suffix}'
        desc = f'Artigos de {c["name"]} da UiLook. {c["lead"]}'
        h1, lead = c['h1'], c['lead']
        crumbs = f'<a href="/">Início</a><span aria-hidden="true">/</span><a href="/blog">Blog</a><span aria-hidden="true">/</span><span aria-current="page">{c["name"]}</span>'
        bc = [('Início', '/'), ('Blog', '/blog'), (c['name'], base)]
    else:
        title = f'Blog da UiLook: UX, UI e design com IA para empresas{suffix}'
        desc = 'Artigos práticos de UX design, UI design e design com IA para pequenas e médias empresas que querem criar sites, apps e sistemas que o cliente entende.'
        h1 = 'Blog de UX, UI e des{i}gn com {I}A'
        lead = 'Artigos práticos para pequenas e médias empresas que querem criar sites, apps e sistemas que o cliente entende e que vendem mais.'
        crumbs = '<a href="/">Início</a><span aria-hidden="true">/</span><span aria-current="page">Blog</span>'
        bc = [('Início', '/'), ('Blog', '/blog')]
    if page > 1:
        bc.append((f'Página {page}', path))
    counts = {}
    for p in all_posts:
        counts[p['cat']] = counts.get(p['cat'], 0) + 1
    total = len(all_posts)
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Blog' if not c else 'CollectionPage', '@id': SITE + path + '#blog', 'url': SITE + path, 'name': title,
         'description': desc, 'inLanguage': 'pt-BR',
         'publisher': {'@type': 'Organization', '@id': SITE + '/#organization', 'name': 'UiLook'},
         ('blogPost' if not c else 'hasPart'): [{'@type': 'BlogPosting', 'headline': p['plain'], 'url': p['url'],
                                                 'datePublished': iso(p['date'])} for p in posts]},
        breadcrumb_ld(bc)]}
    prev = (base if page == 2 else f'{base}/pagina/{page - 1}') if page > 1 else None
    nxt = f'{base}/pagina/{page + 1}' if page < pages else None
    out = head(title, desc, SITE + path, c['og'] if c else 'og-uilook.jpg', ld, prev=prev, nxt=nxt, v=v)
    out += header('index' if (not c and page == 1) else 'sub')
    badge = (f'<span class="live-dot" aria-hidden="true"></span>{total} artigo{"s" if total != 1 else ""} publicado{"s" if total != 1 else ""}'
             if not c else f'<span class="live-dot {c["theme"]}" aria-hidden="true"></span>{counts.get(cat, 0)} artigo{"s" if counts.get(cat, 0) != 1 else ""} em {c["name"]}')
    out += f'''
<section class="blog-hero" aria-labelledby="h1">
  <div class="container">
    <nav class="crumbs" aria-label="Você está em" data-intro>{crumbs}</nav>
    <div class="blog-hero-in">
      <div>
        <p class="badge" data-intro>{badge}</p>
        <h1 class="display" id="h1" data-intro>{title_html(h1)}{f' <span class="pg-n">· Página {page}</span>' if page > 1 else ''}</h1>
      </div>
      <p class="lead" data-intro>{esc(lead)}</p>
    </div>
    <div data-intro>{cat_chips(cat, counts, total)}</div>
  </div>
</section>

<section class="sec blog-list" aria-label="Artigos">
  <div class="container">
'''
    items = list(posts)
    if not items:
        out += '    <div class="empty"><p class="empty-t">Ainda não há artigos aqui.</p><p>Os primeiros textos estão chegando. Enquanto isso, <a href="/blog">veja todos os artigos</a> ou <a href="/">conheça a UiLook</a>.</p></div>\n'
    else:
        if not c and page == 1:
            out += '    ' + featured(items[0]) + '\n'
            items = items[1:]
        if items:
            out += '    <div class="posts" data-stagger>\n      ' + '\n      '.join(card(p, 2 if c else 3) for p in items) + '\n    </div>\n'
    out += '    ' + pager(base, page, pages) + '\n  </div>\n</section>\n\n'
    out += closing('blog-final')
    out += footer(v)
    return path, out


def post_page(p, related, v):
    c = CATS[p['cat']]
    cat_url = f'/blog/categoria/{c["slug"]}'
    toc = ''
    if len(p['heads']) >= 2:
        toc = ('<nav class="toc" aria-label="Neste artigo"><p class="toc-t">Neste artigo</p><ol>'
               + ''.join(f'<li><a href="#{h}">{esc(t)}</a></li>' for h, t in p['heads']) + '</ol></nav>')
    resumo = ''
    if p['resumo']:
        resumo = ('<aside class="resumo" aria-label="Em resumo"><p class="resumo-t">Em resumo</p><ul>'
                  + ''.join(f'<li>{inline(x)}</li>' for x in p['resumo']) + '</ul></aside>\n')
    share_url = p['url']
    share = f'''<div class="share"><span class="share-t">Compartilhe</span>
          <a class="sh" href="https://wa.me/?text={esc(_q(p['plain'] + ' ' + share_url))}" target="_blank" rel="noopener" aria-label="Compartilhar no WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.5 19.5l1.1-3.6A8 8 0 1 1 8.3 18.6z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><path d="M9.2 8.6c.2-.5.5-.5.8-.5h.5c.2 0 .4.1.5.4l.6 1.5c.1.2 0 .4-.1.6l-.5.6c.6 1.2 1.5 2.1 2.7 2.7l.6-.5c.2-.2.4-.2.6-.1l1.5.6c.3.1.4.3.4.5v.5c0 .3 0 .6-.5.8-1.6.8-6.8-2.6-7.1-7.1z" fill="currentColor"/></svg></a>
          <a class="sh" href="https://www.linkedin.com/sharing/share-offsite/?url={esc(_q(share_url))}" target="_blank" rel="noopener" aria-label="Compartilhar no LinkedIn"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="4" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M8 10.5V16M8 7.8v.1M11.5 16v-5.5M11.5 13c0-1.6 1-2.6 2.3-2.6s2.2.9 2.2 2.6V16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg></a>
          <button class="sh" type="button" data-copy="{esc(share_url)}" aria-label="Copiar link do artigo"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg></button>
          <span class="copied" role="status" aria-live="polite"></span>
        </div>'''
    graph = [{
        '@type': 'BlogPosting', '@id': p['url'] + '#artigo', 'url': p['url'], 'mainEntityOfPage': p['url'],
        'headline': p['plain'], 'description': p['desc'], 'inLanguage': 'pt-BR',
        'datePublished': iso(p['date']), 'dateModified': iso(p['updated']),
        'articleSection': c['name'], 'wordCount': p['words'],
        'image': p['image'] if p['image'].startswith('http') else (SITE + p['image'] if p['image'] else f'{SITE}/assets/img/{c["og"]}'),
        'author': {'@type': 'Organization', 'name': 'UiLook', 'url': SITE + '/'},
        'publisher': {'@type': 'Organization', '@id': SITE + '/#organization', 'name': 'UiLook',
                      'logo': {'@type': 'ImageObject', 'url': SITE + '/assets/img/logo-uilook-v2.png'}},
        'isPartOf': {'@type': 'Blog', '@id': SITE + '/blog#blog', 'name': 'Blog da UiLook'}},
        breadcrumb_ld([('Início', '/'), ('Blog', '/blog'), (c['name'], cat_url), (p['plain'], p['path'])])]
    if p['faq']:
        graph.append({'@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': f['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': f['a']}} for f in p['faq']]})
    out = head(f'{p["plain"]} | Blog da UiLook', p['desc'], p['url'], c['og'],
               {'@context': 'https://schema.org', '@graph': graph}, og_type='article', v=v)
    out = out.replace('<meta name="twitter:card"',
                      f'<meta property="article:published_time" content="{iso(p["date"])}">\n'
                      f'<meta property="article:section" content="{esc(c["name"])}">\n<meta name="twitter:card"', 1)
    out += header('post')
    rel = ''
    if related:
        rel = f'''
<section class="sec related" aria-labelledby="h-rel">
  <div class="container">
    <div class="related-head"><h2 class="heading" id="h-rel" data-up>Continue l<i class="s">e</i>ndo</h2><a class="btn-outline" href="/blog" data-up>Ver todos os artigos</a></div>
    <div class="posts" data-stagger>
      {''.join(card(r) for r in related)}
    </div>
  </div>
</section>
'''
    out += f'''
<article class="post {c['theme']}" aria-labelledby="h1">
  <header class="post-head">
    <div class="container">
      <nav class="crumbs" aria-label="Você está em" data-intro><a href="/">Início</a><span aria-hidden="true">/</span><a href="/blog">Blog</a><span aria-hidden="true">/</span><a href="{cat_url}">{c['name']}</a></nav>
      <div class="post-head-in">
        <div data-intro><a class="p-cat" href="{cat_url}"><i aria-hidden="true"></i>{c['name']}</a></div>
        <h1 class="post-title" id="h1" data-intro>{title_html(p['title'])}</h1>
        <p class="post-dek" data-intro>{esc(p['desc'])}</p>
        <div class="byline" data-intro><span class="av" aria-hidden="true"><img src="/favicon.svg" alt="" width="28" height="28"></span><span><b>{AUTHOR}</b><time datetime="{iso(p['date'])}">{fmt_date(p['date'])}</time> · {p['minutes']} min de leitura</span></div>
      </div>
    </div>
  </header>
  <div class="container">
    <div class="post-cover-wrap" data-intro-media>{cover(p, 'post-cover', eager=True)}</div>
    <div class="post-body">
      <div class="post-main">
        {resumo}<div class="prose">
{p['body']}
        </div>
        <div class="post-end">
        {share}
        </div>
        <aside class="post-cta" aria-labelledby="cta-t">
          <h2 class="cta-t" id="cta-t">{title_html(c['cta'])}</h2>
          <p>A UiLook é o seu time de design sob demanda. Conte o projeto e receba escopo, prazo e valor pelo WhatsApp.</p>
          <form class="signup" data-wa-form="blog-post" novalidate aria-label="Pedir proposta da UiLook">
            <label class="sr-only" for="post-contato">Seu e-mail ou WhatsApp</label>
            <input class="pill-input" id="post-contato" name="E-mail ou WhatsApp" type="text" autocomplete="email" placeholder="Seu e-mail ou WhatsApp" required>
            <input type="hidden" name="Interesse" value="{esc(c['interest'])}">
            <input type="hidden" name="Artigo" value="{esc(p['plain'])}">
            <button class="btn btn-arrow" type="submit">Pedir proposta <span class="arr" aria-hidden="true">→</span></button>
            <p class="err" aria-live="polite"></p>
          </form>
          <p class="form-ok" role="status" hidden></p>
          <p class="cta-more">Ou conheça a página de <a href="{c['page']}">{c['page_label']}</a>.</p>
        </aside>
      </div>
      <aside class="post-aside" aria-label="Sobre o artigo">
        {toc}
        <div class="aside-share">{share.replace('class="copied"', 'class="copied copied-2"')}</div>
        <div class="aside-cta"><p>Precisa de des<i class="s">i</i>gn para um projeto?</p><a class="btn" href="{WA_HELLO}" target="_blank" rel="noopener">Conversar agora</a></div>
      </aside>
    </div>
  </div>
</article>
{rel}'''
    out += footer(v)
    return p['path'], out


def _q(s):
    from urllib.parse import quote
    return quote(s, safe='')


def rss(posts):
    items = ''
    for p in posts[:30]:
        d = p['date'].replace(tzinfo=TZ)
        items += (f'\n    <item>\n      <title>{esc(p["plain"])}</title>\n      <link>{p["url"]}</link>\n'
                  f'      <guid isPermaLink="true">{p["url"]}</guid>\n      <pubDate>{format_datetime(d)}</pubDate>\n'
                  f'      <category>{esc(CATS[p["cat"]]["name"])}</category>\n      <description>{esc(p["desc"])}</description>\n    </item>')
    last = format_datetime((posts[0]['date'] if posts else dt.datetime.now()).replace(tzinfo=TZ))
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>Blog da UiLook</title>
    <link>{SITE}/blog</link>
    <description>Artigos de UX design, UI design e design com IA para pequenas e médias empresas.</description>
    <language>pt-BR</language>
    <lastBuildDate>{last}</lastBuildDate>
    <atom:link href="{SITE}/blog/rss.xml" rel="self" type="application/rss+xml"/>{items}
  </channel>
</rss>
'''


def update_sitemap(posts):
    path = os.path.join(ROOT, 'sitemap.xml')
    with open(path, encoding='utf-8') as f:
        s = f.read()
    s = re.sub(r'\s*<url>\s*<loc>[^<]*/blog[^<]*</loc>.*?</url>', '', s, flags=re.S)
    today = (posts[0]['updated'] if posts else dt.datetime.now()).strftime('%Y-%m-%d')
    urls = [(SITE + '/blog', today, 'daily', '0.8')]
    for k, c in CATS.items():
        cp = [p for p in posts if p['cat'] == k]
        if cp:
            urls.append((f'{SITE}/blog/categoria/{c["slug"]}', cp[0]['updated'].strftime('%Y-%m-%d'), 'weekly', '0.6'))
    urls += [(p['url'], p['updated'].strftime('%Y-%m-%d'), 'monthly', '0.7') for p in posts]
    block = ''.join(f'\n  <url>\n    <loc>{u}</loc>\n    <lastmod>{d}</lastmod>\n    <changefreq>{cf}</changefreq>\n    <priority>{pr}</priority>\n  </url>'
                    for u, d, cf, pr in urls)
    s = s.replace('\n</urlset>', block + '\n</urlset>')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(s)


def update_llms(posts):
    path = os.path.join(ROOT, 'llms.txt')
    with open(path, encoding='utf-8') as f:
        s = f.read()
    s = re.sub(r'\n*<!-- blog:inicio -->.*?<!-- blog:fim -->\n?', '\n', s, flags=re.S).rstrip('\n') + '\n'
    lines = ['', '<!-- blog:inicio -->', '## Blog', f'- Página: {SITE}/blog (artigos de UX, UI e design com IA)',
             f'- RSS: {SITE}/blog/rss.xml']
    lines += [f'- [{p["plain"]}]({p["url"]}): {p["desc"]}' for p in posts[:20]]
    lines += ['<!-- blog:fim -->', '']
    with open(path, 'w', encoding='utf-8') as f:
        f.write(s + '\n'.join(lines))


def related_for(p, posts):
    same = [q for q in posts if q['cat'] == p['cat'] and q['slug'] != p['slug']]
    other = [q for q in posts if q['cat'] != p['cat'] and q['slug'] != p['slug']]
    return (same + other)[:3]


def write(rel_path, content):
    full = os.path.join(ROOT, rel_path.lstrip('/'))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(content)


def clean_output():
    for fn in os.listdir(BLOG):
        full = os.path.join(BLOG, fn)
        if fn in ('pagina', 'categoria') and os.path.isdir(full):
            shutil.rmtree(full)
        elif fn.endswith('.html') or fn == 'rss.xml':
            os.remove(full)


def pages_of(items, first):
    if not items:
        return [[]]
    out = [items[:first]]
    rest = items[first:]
    while rest:
        out.append(rest[:PER_PAGE]); rest = rest[PER_PAGE:]
    return out


def main():
    check_only = '--check' in sys.argv
    posts, errors, warnings = load_posts()
    for w in warnings:
        print('AVISO  ', w)
    for e in errors:
        print('ERRO   ', e)
    if errors:
        print(f'\n{len(errors)} erro(s). Nada foi gerado.')
        sys.exit(1)
    print(f'{len(posts)} artigo(s) válidos.')
    if check_only:
        return
    v = {'style': asset_v('css/style.css'), 'blog_css': asset_v('css/blog.css'),
         'main': asset_v('js/main.js'), 'blog_js': asset_v('js/blog.js')}
    os.makedirs(BLOG, exist_ok=True)
    clean_output()
    files = []
    groups = [(None, posts)] + [(k, [p for p in posts if p['cat'] == k]) for k in CATS]
    for cat, items in groups:
        pages = pages_of(items, PER_PAGE + 1 if cat is None else PER_PAGE)
        for n, chunk in enumerate(pages, 1):
            path, out = listing(chunk, posts, n, len(pages), cat, v)
            rel = (path + '/index.html') if n == 1 else (path + '.html')
            write(rel, out); files.append(rel)
    for p in posts:
        path, out = post_page(p, related_for(p, posts), v)
        write(path + '.html', out); files.append(path + '.html')
    write('/blog/rss.xml', rss(posts)); files.append('/blog/rss.xml')
    update_sitemap(posts)
    update_llms(posts)
    print(f'{len(files)} arquivo(s) gerados em blog/, sitemap.xml e llms.txt atualizados.')
    for p in posts[:5]:
        print(f'  {p["date"]:%d/%m/%Y}  {p["path"]}  ({p["words"]} palavras, capa {p["motif"]})')


if __name__ == '__main__':
    main()
