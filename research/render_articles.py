"""Render locally authored Markdown articles using the site's shared header/footer.

Requires: python -m pip install -r research/requirements-articles.txt
Invoked by update-schema.py so article URLs also follow --base-url.
"""
from datetime import date
from html import escape, unescape
from pathlib import Path
from urllib.parse import urljoin
import json
import math
import re
import markdown

DIST = Path(__file__).resolve().parent.parent / 'dist'


def render_articles(base='https://urbanojunior.com/'):
    base = base.rstrip('/') + '/'
    template = (DIST / 'servicos.html').read_text(encoding='utf-8')
    icons = re.search(r'<svg\b[^>]*class="icon-library".*?</svg>', template, re.S)[0]
    header = re.search(r'<header\b.*?</header>', template, re.S)[0]
    header = header.replace(' aria-current="page"', '').replace('href="#contato"', 'href="index.html#contato"')
    footer = re.search(r'<footer\b.*?</footer>', template, re.S)[0]
    footer = footer.replace('href="#contato"', 'href="index.html#contato"')
    articles = json.loads((DIST / 'content/blog.json').read_text(encoding='utf-8'))['articles']
    for article in articles:
        if not article.get('source'):
            continue
        source = (DIST / article['source']).read_text(encoding='utf-8')
        if not source.startswith('# ' + article['title'] + '\n'):
            raise ValueError('Article H1 must match its registered title')
        body = markdown.markdown(source.split('\n', 1)[1], extensions=['tables', 'toc'])
        # Tables can scroll independently without widening the mobile page.
        table_label = escape(article.get('tableLabel', 'Comparação entre roupa pronta, ajuste e criação sob medida'), quote=True)
        body = body.replace('<table>', f'<div class="article-table" role="region" aria-label="{table_label}" tabindex="0"><table>').replace('</table>', '</table></div>')
        # Images already exist in the local acervo; preserve their native aspect ratio.
        from PIL import Image
        def image_attributes(match):
            tag = match[0]
            src = unescape(re.search(r'src="([^"]+)"', tag)[1])
            image_path = DIST / src
            with Image.open(image_path) as image:
                width, height = image.size
            return tag.replace('<img ', f'<img width="{width}" height="{height}" loading="lazy" decoding="async" ', 1)
        body = re.sub(r'<img\b[^>]*>', image_attributes, body)
        headings = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
        toc = ''.join(f'<li><a href="#{escape(identifier, quote=True)}">{label}</a></li>' for identifier, label in headings)
        plain = unescape(re.sub(r'<[^>]+>', ' ', body))
        word_count = len(re.findall(r'\b[\wÀ-ÿ]+\b', plain))
        reading = math.ceil(word_count / 200)
        published = date.fromisoformat(article['date'])
        url = urljoin(base, article['href'].removesuffix('.html'))
        image_url = urljoin(base, article['image'])
        title = article.get('seoTitle', article['title'])
        description = article['description']
        crumbs = {'@type': 'BreadcrumbList', '@id': url + '#caminho', 'itemListElement': [
            {'@type': 'ListItem', 'position': i, 'name': name, 'item': item}
            for i, (name, item) in enumerate([('Início', base), ('Blog', base + 'blog'), (article['title'], url)], 1)
        ]}
        posting = {'@type': 'BlogPosting', '@id': url + '#artigo', 'url': url,
                   'headline': article['title'], 'description': description, 'inLanguage': 'pt-BR',
                   'image': {'@type': 'ImageObject', 'url': image_url, 'width': article['width'], 'height': article['height']},
                   'mainEntityOfPage': {'@id': url + '#pagina'}, 'isPartOf': {'@id': base + 'blog#pagina'},
                   'publisher': {'@type': 'Organization', '@id': base + '#atelie', 'name': 'Urbano Junior Estilista',
                                 'url': base, 'logo': {'@type': 'ImageObject', 'url': base + 'assets/urbano-junior-logo-3.webp'}},
                   'wordCount': word_count}
        # Do not invent personal authorship, technical review or a public publication date.
        page = {'@type': 'WebPage', '@id': url + '#pagina', 'url': url, 'name': title,
                'inLanguage': 'pt-BR', 'breadcrumb': {'@id': crumbs['@id']}, 'mainEntity': {'@id': posting['@id']}}
        schema = json.dumps({'@context': 'https://schema.org', '@graph': [page, posting, crumbs]}, ensure_ascii=False, indent=2)
        html = f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(description, quote=True)}"><meta name="theme-color" content="#f5f2ec">
<link rel="canonical" href="{escape(url, quote=True)}">
<meta property="og:type" content="article"><meta property="og:locale" content="pt_BR"><meta property="og:title" content="{escape(title, quote=True)}"><meta property="og:description" content="{escape(description, quote=True)}"><meta property="og:url" content="{escape(url, quote=True)}"><meta property="og:image" content="{escape(image_url, quote=True)}"><meta property="og:image:alt" content="{escape(article['imageAlt'], quote=True)}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/urbano-junior-logo-3.webp" type="image/webp"><link rel="preload" href="assets/local-font-3.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/fonts.css"><link rel="stylesheet" href="styles.css"><link rel="stylesheet" href="services.css"><link rel="stylesheet" href="article.css">
<script src="script.js" defer></script><script src="services.js" defer></script>
<script type="application/ld+json">{schema}</script>
<link rel="alternate" type="text/plain" href="/llms.txt" title="Resumo do site para assistentes de IA">
</head><body class="article-page">{icons}<a class="skip-link" href="#conteudo">Pular para o conteúdo</a>{header}
<main id="conteudo"><div class="container"><nav class="breadcrumbs" aria-label="Caminho de navegação"><a href="index.html">Início</a><span aria-hidden="true">/</span><a href="blog.html">Blog</a><span aria-hidden="true">/</span><span aria-current="page">{escape(article['categoryLabel'])}</span></nav>
<article aria-labelledby="article-title"><header class="article-hero"><div class="article-intro"><p class="eyebrow">BLOG · {escape(article['categoryLabel'].upper())}</p><h1 id="article-title">{escape(article['title'])}</h1><p class="article-deck">{escape(article['excerpt'])}</p><p class="article-meta"><time datetime="{article['date']}">{published.strftime('%d/%m/%Y')}</time><span aria-hidden="true">·</span>{reading} min de leitura</p><a class="text-link" href="#leitura">Começar a leitura <svg class="icon" aria-hidden="true"><use href="#arrow"/></svg></a></div>
<figure class="article-cover"><img src="{escape(article['image'], quote=True)}" alt="{escape(article['imageAlt'], quote=True)}" width="{article['width']}" height="{article['height']}" fetchpriority="high"><figcaption>{escape(article.get('coverCaption', 'Criação e modelagem · Acervo Urbano Junior'))}</figcaption></figure></header>
<div class="article-layout" id="leitura"><aside class="article-aside"><nav class="article-toc" aria-label="Neste artigo"><p class="eyebrow">NESTE ARTIGO</p><ol>{toc}</ol></nav></aside><div class="article-prose">{body}<div class="article-end"><p>Uma leitura do blog Urbano Junior sobre criação e o vestir.</p><a class="text-link" href="blog.html">Voltar ao blog <svg class="icon" aria-hidden="true"><use href="#arrow"/></svg></a></div></div></div></article></div></main>
{footer}</body></html>
'''
        (DIST / article['href']).write_text(html, encoding='utf-8')
        print(f"Rendered {article['href']}: {word_count} words")


if __name__ == '__main__':
    render_articles()
