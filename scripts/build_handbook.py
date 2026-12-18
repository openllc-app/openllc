"""Build the standalone reading edition from this repository only, without network access."""
import argparse
import base64
import json
import posixpath
import re
from html import escape
from pathlib import Path
from string import Template
from urllib.parse import urlsplit

from lxml import html
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
ASSETS = ROOT / 'scripts/reader'
DEST = ROOT / 'openllc-handbook.html'
CHAPTERS = json.loads((DOCS / 'handbook.json').read_text(encoding='utf8'))['chapters']
MD = MarkdownIt('commonmark', {'html': False}).enable('table')
ARROW = '<span class="arrow" aria-hidden="true">→</span>'
TARGETS = {'README.md': 'start', 'docs/README.md': 'contents', 'CONTRIBUTING.md': 'contribute',
           'LICENSE': 'license', 'docs/checklists.md': 'checklists', 'docs/glossary.md': 'glossary',
           'docs/sources.md': 'sources', 'docs/answers': 'questions', 'docs/reference': 'references'}
for chapter in CHAPTERS:
    chapter['anchor'] = {'assess': 'choose', 'register': 'wyoming'}.get(chapter['id'], chapter['id'])
    TARGETS['docs/' + chapter['file']] = chapter['anchor']
    for key in chapter['articles']:
        TARGETS['docs/answers/' + key + '.md'] = 'answer-' + key
for path in (DOCS / 'reference').glob('*.md'):
    TARGETS['docs/reference/' + path.name] = 'ref-' + path.stem


def raw(name):
    return (ROOT / name).read_text(encoding='utf8').strip()


def markup(node):
    return html.tostring(node, encoding='unicode', method='html')


def embed_figures(root, name):
    """A figure is a local PNG followed by one caption. No remote resources or scripts."""
    for image in root.xpath('.//img'):
        src = image.get('src', '')
        filename = posixpath.normpath(posixpath.join(posixpath.dirname(name), src))
        if not re.fullmatch(r'docs/figures/[a-z0-9-]+\.png', filename):
            raise ValueError('Unsupported figure in ' + name + ': ' + src)
        path = ROOT / filename
        if path.resolve() != path or not path.is_file() or path.stat().st_size > 1024 * 1024:
            raise ValueError('Missing, linked or oversized figure: ' + filename)
        data = path.read_bytes()
        if not data.startswith(b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR') or not image.get('alt', '').strip():
            raise ValueError('PNG and alt text required: ' + filename)
        wrapper = image.getparent()
        caption = wrapper.getnext()
        if (wrapper.tag != 'p' or len(wrapper) != 1 or wrapper.text_content().strip()
                or caption is None or caption.tag != 'p' or len(caption) != 1 or caption[0].tag != 'em'):
            raise ValueError('Put the image and its italic caption in separate paragraphs: ' + filename)
        key = path.stem
        image.set('src', 'data:image/png;base64,' + base64.b64encode(data).decode())
        image.set('width', str(int.from_bytes(data[16:20], 'big')))
        image.set('height', str(int.from_bytes(data[20:24], 'big')))
        wrapper.tag = 'figure'
        wrapper.set('class', 'example')
        wrapper.set('id', 'fig-' + key)
        panel = html.Element('div', {'class': 'sheet', 'id': 'zoom-' + key, 'tabindex': '0',
                                     'role': 'region', 'aria-label': image.get('alt')})
        link = html.Element('a', {'href': '#zoom-' + key, 'title': '放大图片'})
        link.append(image)
        panel.append(link)
        wrapper.append(panel)
        caption.tag = 'figcaption'
        caption[0].tag = 'span'
        for action, prefix, label in [('zoom', 'zoom-', '放大图片'), ('shrink', 'fig-', '恢复原图')]:
            control = html.Element('a', {'class': action, 'href': '#' + prefix + key})
            control.text = label
            caption.append(control)
        wrapper.append(caption)


def render(source, name, level=3):
    source = re.sub(r'<!-- [a-z0-9-]+ -->', '', source)
    source = re.sub(r'^<a id="[A-F]"></a>\s*', '', source, flags=re.M)
    root = html.fragment_fromstring(MD.render(source), create_parent='div')
    for el in root.iterdescendants():
        if el.tag in ('h2', 'h3', 'h4'):
            el.tag = 'h' + str(min(6, int(el.tag[1]) + level - 2))
        if el.tag == 'li' and (el.text or '').startswith('[ ] '):
            el.set('class', 'tick')
            el.text = el.text[4:]
        if el.tag != 'a':
            continue
        href = el.get('href')
        u = urlsplit(href)
        if u.scheme in ('https', 'mailto'):
            el.set('rel', 'noreferrer')
            continue
        target = posixpath.normpath(posixpath.join(posixpath.dirname(name), u.path)) if u.path else name
        if u.scheme or u.netloc or target not in TARGETS:
            raise ValueError(f'Unknown link in {name}: {href}')
        el.set('href', '#' + (u.fragment or TARGETS[target]))
    embed_figures(root, name)
    for table in root.xpath('.//table'):
        headers = table.xpath('thead/tr/th')
        for th in headers:
            th.set('scope', 'col')
        for tr in table.xpath('tbody/tr'):
            if len(tr) != len(headers):
                raise ValueError("Mismatched column count in " + name)
            for cell, th in zip(tr, headers):
                cell.set('data-field', th.text_content())
                if not cell.text_content().strip():
                    cell.set('class', 'blank')
        box = html.Element('div', {'class': 'table'})
        table.getparent().replace(table, box)
        box.append(table)
    return '\n'.join(map(markup, root))


def strip_title(value):
    value = re.sub(r'^---\n.*?\n---\n+', '', value, flags=re.S)
    heading, body = value.split('\n', 1)
    if not heading.startswith('# '):
        raise ValueError(heading)
    return heading[2:].strip(), body.strip()


def turn(prev, nxt):
    return (f'<nav class="turn" aria-label="章节翻页"><a href="#{prev[0]}"><small>← 上一节</small>{escape(prev[1])}</a>'
            f'<a href="#toc">目录 ↑</a><a href="#{nxt[0]}"><small>下一节 →</small>{escape(nxt[1])}</a></nav>')


def article(anchor, title, subtitle, body, css=''):
    return (f'<article id="{anchor}" class="{css}"><div class="kicker">{escape(subtitle)}</div>'
            f'<h2>{escape(title)}</h2>\n{body}\n</article>')


def topic(name, back):
    source = raw(name)
    title, body = strip_title(source)
    key = TARGETS[name]
    context = ''
    if name.startswith('docs/answers/'):
        meta = {k: json.loads(v) for k, v in re.findall(r'^(scope|revision): (.+)$', source, re.M)}
        context = f'<small class="scope">{escape(meta["scope"])} · 修订 {escape(meta["revision"])}</small>'
    # Place the anchor inside the disclosure so browser navigation opens it.
    return (f'<details class="topic"><summary>{escape(title)}</summary>'
            f'<section id="{key}"><h3>{escape(title)}</h3>{context}{render(body, name, 4)}'
            f'<a class="jump" href="#{back}">回到{("章末，继续阅读" if back != "references" else "补充参考目录")} ↑</a></section></details>')


def chapters():
    route, menu, chapters_html, topics = [], [], [], []
    steps = [('contents', '阅读路线')] + [(c['anchor'], c['short']) for c in CHAPTERS] + [('checklists', '核对表')]
    for i, ch in enumerate(CHAPTERS, 1):
        num, anchor = f'{i:02}', ch['anchor']
        file = 'docs/' + ch['file']
        title, body = strip_title(raw(file))
        title = title.removeprefix(num + ' · ')
        core, extra = body.split('\n## 按需查阅\n')
        core, nav = core.rstrip().rsplit('\n\n', 1)
        if '[目录](README.md)' not in nav:
            raise ValueError('Expected chapter navigation before the optional reading in ' + file)
        if '## 本章完成清单' not in core or '- [ ]' not in core:
            raise ValueError('Missing completion list in ' + file)
        if re.findall(r'\]\(answers/([a-z0-9-]+)\.md\)', extra) != ch['articles']:
            raise ValueError('Catalog/links differ in ' + file)
        online = extra.rstrip().split('\n')[-1]
        menu.append(f'<a href="#{anchor}"><i>{num}</i>{escape(ch["short"])}</a>')
        route.append(f'<a href="#{anchor}"><i>{num}</i><span><b>{escape(title)}</b><small>{escape(ch["summary"])}</small></span>{ARROW}</a>')
        topics.append(f'<h3>{num}　{escape(ch["short"])}</h3>')
        links = []
        for key in ch['articles']:
            src = 'docs/answers/' + key + '.md'
            q, _ = strip_title(raw(src))
            links.append(f'<a href="#answer-{key}">{escape(q)}</a>')
            topics.append(topic(src, 'end-' + anchor))
        body = render(core, file)
        body += f'<div class="end-chapter" id="end-{anchor}">' + turn(steps[i - 1], steps[i + 1])
        body += '<details class="further"><summary>按需查阅 · ' + str(len(links)) + ' 篇问答</summary>'
        body += '<nav>' + ''.join(links) + '</nav>' + render(online, file) + '</details></div>'
        chapters_html.append(article(anchor, title, f'第 {num} 章　/　{ch["short"]}', body, 'chapter'))
    return dict(routes='\n'.join(route), menu='\n'.join(menu), chapters='\n'.join(chapters_html),
                answers='\n'.join(topics), topics=sum(len(c['articles']) for c in CHAPTERS))


def worksheets():
    name = 'docs/checklists.md'
    _, body = strip_title(raw(name))
    intro, *sheets = body.split('\n## ')
    blocks = []
    for i, sheet in enumerate(sheets):
        title, rest = sheet.split('\n', 1)
        key = chr(65+i)
        if not title.startswith(key + ' · '):
            raise ValueError(title)
        blocks.append(f'<section id="{key}"><h3>{escape(title)}</h3>{render(rest, name)}</section>')
    if len(blocks) != 6:
        raise ValueError('Expected six checklists')
    links = ''.join(f'<a href="#{key}">{key} · {label}</a>' for key, label in zip('ABCDEF', ('业务','报价','跟进','对账','收付','年度')))
    return article('checklists', '空白核对表', '附录 01', render(intro, name) + f'<nav class="sheet-links">{links}</nav>' + '\n'.join(blocks) +
                   turn(('exit','退出与归档'), ('glossary','术语速查')), 'sheets')


def build():
    data = chapters()
    for i, name in enumerate(('glossary','sources'), 2):
        file = f'docs/{name}.md'
        title, body = strip_title(raw(file))
        appendix = render(body, file)
        if name == 'glossary':
            appendix += '<details class="further"><summary>术语对应的专题与解释</summary><dl>'
            for term in json.loads(raw('docs/terms.json')):
                appendix += (f'<dt><a href="#answer-{escape(term["article"])}">{escape(term["en"])} · {escape(term["cn"])}</a></dt>'
                             f'<dd>{escape(term["meaning"])}</dd>')
            appendix += '</dl></details>' + turn(('checklists','核对表'), ('sources','来源'))
        else:
            appendix += turn(('glossary','术语速查'), ('questions','专题问答'))
        data[name] = article(name, title, f'附录 {i:02}', appendix)
    _, contribute = strip_title(raw('CONTRIBUTING.md'))
    data.update(worksheets=worksheets(), style=raw('scripts/reader/style.css'),
                logo=raw('scripts/reader/wordmark.svg'), license=escape(raw('LICENSE')),
                contribute=render(contribute, 'CONTRIBUTING.md'),
                art=base64.b64encode((ASSETS/'cover.webp').read_bytes()).decode(),
                refs='\n'.join(topic(name, 'references') for name in sorted(TARGETS) if name.startswith('docs/reference/')))
    # Reuse visible captions so the index stays in chapter order.
    figures = html.fragment_fromstring(data['chapters'], create_parent='div').xpath('.//figure')
    data['illustration_count'] = len(figures)
    data['illustrations'] = ''.join(
        f'<a href="#{fig.get("id")}">{escape(fig.xpath("figcaption/span")[0].text_content())}</a>'
        for fig in figures
    )
    result = Template(raw('scripts/reader/template.html')).substitute(data) + '\n'
    doc = html.fromstring(result)
    ids = doc.xpath('//@id')
    if len(ids) != len(set(ids)) or set(TARGETS.values()) - set(ids):
        raise ValueError('Missing or duplicate document anchors')
    for href in doc.xpath('//a/@href'):
        if not (href.startswith(('https://', 'mailto:')) or href.startswith('#') and href[1:] in ids):
            raise ValueError('Broken link: ' + href)
    if doc.xpath('//script|//iframe|//link|//object|//form') or any(
        not src.startswith(('data:image/webp;base64,', 'data:image/png;base64,')) for src in doc.xpath('//img/@src')
    ):
        raise ValueError('Offline document may not load active or remote content')
    for n in doc.xpath('//a[@href]'):
        if n.get('href').startswith('https://') and not urlsplit(n.get('href')).hostname:
            raise ValueError('Missing link host')
    examples = {node.get('id') for node in doc.xpath('//figure[@class="example"]')}
    if examples != {'fig-' + path.stem for path in (DOCS / 'figures').glob('*.png')}:
        raise ValueError('A figure is missing from the handbook')
    if len(doc.xpath('//section[starts-with(@id, "answer-")]')) != len(list((DOCS/'answers').glob('*.md'))):
        raise ValueError('Orphaned answers')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    result = build()
    if parser.parse_args().check:
        if result != DEST.read_text(encoding='utf8'):
            raise SystemExit('Run python3 scripts/build_handbook.py')
    else:
        DEST.write_text(result, encoding='utf8')
    print(f'Checked {len(CHAPTERS)} chapters, {len(list((DOCS/"answers").glob("*.md")))} answers and internal links.')
