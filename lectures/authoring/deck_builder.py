"""Roblox adaptation of the PWD shared source-to-HTML scaffold builder.

The block markup follows Week 6/7 and opts into web-deck/authoring.css.
Run a deck's scripts/build-slides.py; edit scripts/lesson.py, not its outputs.
"""
import html
import json
import os
import re
from pathlib import Path
from urllib.parse import urlparse

from blocks import HOURS


def build(root, week, title, subtitle, slides, *, date, topics, check=False, ready=False, render_extra=None, stylesheets=()):
    repository = Path(__file__).resolve().parents[2]
    messages = {'ko': {}, 'en': {}}
    registry = json.loads((Path(__file__).parent / 'official-sources.json').read_text())

    def relative(target):
        return Path(os.path.relpath(target, root)).as_posix()

    # Logo at the top right of every slide, cover and chapter slides included.
    logo = repository / 'lectures/shared/images/triplen-games-logo.png'
    assert logo.is_file(), logo
    brand_logo = f'<img class="lecture-brand-logo" src="{relative(logo)}" alt="TripleN Games">'

    def tr(key, values, tag='p', cls='', attrs=''):
        assert len(values) == 2 and all(isinstance(v, str) and v.strip() for v in values), key
        messages['ko'][key], messages['en'][key] = values
        classes = f' class="{cls}"' if cls else ''
        return f'<{tag}{classes}{attrs} data-wd-i18n="{key}">{html.escape(values[0])}</{tag}>'

    def block(item, key):
        kind = item['kind']
        if kind == 'concepts':
            parts = ['<dl class="wd-lesson-concepts wd-lesson-concepts--bulleted">']
            for i, concept in enumerate(item['items']):
                assert all(' - ' in value for value in concept['term']), key
                parts.append('<div><dt>' + tr(f'{key}_{i}_term', concept['term'], 'strong') + '</dt>')
                if concept.get('details'):
                    parts.append('<dd><ul>' + ''.join(tr(f'{key}_{i}_detail{j}', detail, 'li') for j, detail in enumerate(concept['details'])) + '</ul></dd>')
                parts.append('</div>')
            return '\n'.join(parts + ['</dl>'])
        if kind == 'placeholder':
            return tr(key, item['label'], 'div', 'wd-lesson-placeholder')
        if kind == 'code':
            language = item['language']
            assert language in ('html', 'css', 'javascript', 'jsx', 'typescript', 'tsx', 'json', 'bash', 'lua', 'luau', 'text')
            width = item.get('width', 64)
            assert 32 <= width <= 80
            attrs = f' data-wd-code="{language}" data-wd-code-width="{width}"'
            emphasis = item.get('emphasis', ())
            if emphasis:
                assert language == 'luau', key
                assert all(isinstance(term, str) and term.strip() and '\n' not in term
                           and all(term in value for value in item['text']) for term in emphasis), key
                attrs += f' data-wd-code-emphasis="{html.escape(json.dumps(emphasis), quote=True)}"'
            return (tr(key + '_label', item['label'], cls='wd-lesson-code-label') +
                    tr(key + '_code', item['text'], 'pre', 'wd-code', attrs))
        if kind == 'table':
            head = ''.join(tr(f'{key}_h{i}', cell, 'th', attrs=' scope="col"') for i, cell in enumerate(item['head']))
            rows = []
            for i, row in enumerate(item['rows']):
                assert len(row) == len(item['head']), key
                rows.append('<tr>' + ''.join(tr(f'{key}_r{i}_{j}', cell, 'th' if j == 0 else 'td', attrs=' scope="row"' if j == 0 else '') for j, cell in enumerate(row)) + '</tr>')
            return '<table class="wd-lesson-table"><thead><tr>' + head + '</tr></thead><tbody>' + ''.join(rows) + '</tbody></table>'
        if kind == 'steps':
            start = item.get('start', 1)
            style = f' style="counter-reset: step {start - 1}"' if start != 1 else ''
            return f'<ol class="wd-lesson-steps"{style}>' + ''.join('<li>' + tr(f'{key}_{i}_title', step['title'], 'strong') + tr(f'{key}_{i}_body', step['body']) + '</li>' for i, step in enumerate(item['items'])) + '</ol>'
        if kind == 'profile':
            src = html.escape(item['src'], quote=True)
            assert (root / item['src']).is_file(), item['src']
            alt_key = key + '_alt'
            messages['ko'][alt_key], messages['en'][alt_key] = item['alt']
            img_tag = '<img class="wd-profile-avatar" src="' + src + '" alt="' + html.escape(item['alt'][0], quote=True) + '" data-wd-i18n-alt="' + alt_key + '">'
            name_tag = tr(key + '_name', item['name'], 'strong', 'wd-profile-name')
            sub_tag = tr(key + '_sub', item['sub'], 'span', 'wd-profile-sub') if item.get('sub') else ''
            return f'<div class="wd-profile">{img_tag}<div class="wd-profile-meta">{name_tag}{sub_tag}</div></div>'
        if kind == 'screenshot-grid':
            assert 1 <= len(item['items']) <= 4, key
            mode = item.get('mode', 'standard')
            assert mode in ('standard', 'detail', 'stacked', 'compact'), key
            tiles = []
            for i, shot in enumerate(item['items']):
                assert (root / shot['src']).is_file(), shot['src']
                src = html.escape(shot['src'], quote=True)
                alt_key = f'{key}_{i}_alt'
                messages['ko'][alt_key], messages['en'][alt_key] = shot['alt']
                alt = html.escape(shot['alt'][0], quote=True)
                label = tr(f'{key}_{i}_caption', shot['caption'], 'span')
                tiles.append(
                    f'<a class="wd-shot-tile" href="{src}" target="_blank" rel="noopener noreferrer">'
                    f'<span class="wd-shot-title"><b>{i + 1:02}</b> {label}</span>'
                    f'<span class="wd-shot-media"><img src="{src}" alt="{alt}" data-wd-i18n-alt="{alt_key}"></span></a>'
                )
            caption = tr(key + '_caption', item['caption'], 'figcaption')
            figure_class = 'wd-shot-grid' if mode == 'standard' else f'wd-shot-grid wd-shot-grid--{mode}'
            tiles_class = 'wd-shot-tiles' if len(tiles) > 1 else 'wd-shot-tiles wd-shot-tiles--single'
            return f'<figure class="{figure_class}"><div class="{tiles_class}">' + ''.join(tiles) + '</div>' + caption + '</figure>'
        if kind == 'scenario-pair':
            assert len(item['items']) == 2, key
            cards = []
            for i, card in enumerate(item['items']):
                card_key = f'{key}_{i}'
                cards.append(
                    '<div class="wd-scenario-card">' +
                    tr(card_key + '_label', card['label'], 'span', 'wd-scenario-label') +
                    tr(card_key + '_title', card['title'], 'strong') +
                    tr(card_key + '_scenario', card['scenario'], 'p') + '</div>'
                )
            return '<figure class="wd-scenario-pair">' + ''.join(cards) + tr(key + '_caption', item['caption'], 'figcaption') + '</figure>'
        if kind == 'figure':
            src = html.escape(item['src'], quote=True)
            assert (root / item['src']).is_file(), item['src']
            alt_key = key + '_alt'
            messages['ko'][alt_key], messages['en'][alt_key] = item['alt']
            caption = tr(key + '_caption', item['caption'], 'figcaption') if item.get('caption') else ''
            img_tag = '<img src="' + src + '" alt="' + html.escape(item['alt'][0], quote=True) + '" data-wd-i18n-alt="' + alt_key + '">'
            if item.get('links'):
                cols, rows = item.get('grid', (len(item['links']), 1))
                anchors = []
                for idx, link in enumerate(item['links']):
                    href = html.escape(link['href'], quote=True)
                    label_key = f'{key}_link_{idx}'
                    label = link['label']
                    assert len(label) == 2 and all(isinstance(v, str) and v.strip() for v in label), label_key
                    messages['ko'][label_key], messages['en'][label_key] = label
                    esc_label = html.escape(label[0], quote=True)
                    anchors.append(
                        f'<a class="wd-figure-link" href="{href}" target="_blank" rel="noopener noreferrer" '
                        f'aria-label="{esc_label}" title="{esc_label}" '
                        f'data-wd-i18n-aria-label="{label_key}" data-wd-i18n-title="{label_key}"></a>'
                    )
                overlay = f'<div class="wd-figure-links" style="grid-template-columns:repeat({cols},1fr);grid-template-rows:repeat({rows},1fr)">' + ''.join(anchors) + '</div>'
                return f'<figure class="wd-lesson-figure wd-lesson-figure--linked"><div class="wd-figure-stage">{img_tag}{overlay}</div>{caption}</figure>'
            return '<figure class="wd-lesson-figure">' + img_tag + caption + '</figure>'
        if render_extra is not None:
            rendered = render_extra(item, key, tr)
            if rendered is not None:
                return rendered
        raise ValueError(f'Unknown block kind: {kind}')

    assert len(topics) == len(HOURS), 'Each teaching hour needs a cover topic'
    cover_schedule = [
        '<div class="cover-schedule">',
        tr('cover_schedule_heading', (f'{date} · 오늘의 시간표', f'{date} · Today’s schedule'), 'h2'),
        '<ol>',
    ]
    for index, (hour, topic) in enumerate(zip(HOURS, topics)):
        label = tr(f'cover_topic_{index}', topic, 'span')
        cover_schedule.append(f'<li><b>{hour}</b>{label}</li>')
    cover_schedule.append('</ol></div>')

    sections = ['<section class="wd-slide wd-lesson-slide wd-lesson-cover is-active" data-wd-slide="cover" data-wd-cover="weekly" role="region">\n<div class="wd-lesson-cover__content">' +
                tr('cover_eyebrow', ('경희대 미래기술학교 · 로블록스 크리에이터 양성 기술교육', 'Kyung Hee Future Technology School · Roblox Creator Training'), cls='wd-lesson-cover__eyebrow') +
                tr('cover_title', title, 'h1', 'wd-lesson-title') +
                tr('cover_subtitle', subtitle, cls='wd-lesson-cover__subtitle') +
                tr('cover_instructor', ('강사 오현석(Jeff@nnngames5)', 'Instructor Hyunseok Oh (Jeff@nnngames5)'), cls='wd-lesson-cover__instructor') +
                '</div>' + ''.join(cover_schedule) +
                f'<p class="wd-lesson-source">LECTURE {week:02}</p>{brand_logo}</section>']
    slide_map = [dict(number=1, id='cover', kind='cover', title=title[0], subtitle=subtitle[0], status='curriculum', sources=[])]
    ids = {'cover'}
    chapter = 0
    for number, slide in enumerate(slides, 2):
        ident = slide['id']
        assert re.fullmatch(r'[a-z][a-z0-9-]*', ident) and ident not in ids, ident
        ids.add(ident)
        key = ident.replace('-', '_')
        kind = slide.get('kind', 'content')
        assert kind in ('chapter', 'content')
        status = slide['status']
        assert status in ('draft', 'verified', 'curriculum'), ident
        if ready:
            assert status != 'draft', f'{ident}: unfinished teaching content'
        source_ids = slide.get('source_ids', [])
        sources = []
        if status == 'verified':
            assert source_ids and slide.get('review_note'), f'{ident}: missing verification evidence'
        for source_id in source_ids:
            evidence = registry[source_id]
            url = urlparse(evidence['url'])
            roblox_site = url.hostname in ('create.roblox.com', 'www.roblox.com', 'en.help.roblox.com',
                                           'about.roblox.com', 'ir.roblox.com')
            ir_document = url.hostname == 's27.q4cdn.com' and url.path.startswith('/984876518/')
            ecosystem_docs = url.hostname == 'rojo.space' or (url.hostname == 'github.com' and url.path.startswith('/rojo-rbx/'))
            assert url.scheme == 'https' and (roblox_site or ir_document or ecosystem_docs), source_id
            assert evidence['checked_on'] and evidence['section'] and evidence['finding'], source_id
            sources.append(evidence['url'])
        cls = 'wd-lesson-chapter' if kind == 'chapter' else 'wd-slide--content'
        concept = f' data-wd-concept="{ident}"' if kind == 'content' else ''
        parts = [f'<section class="wd-slide wd-lesson-slide {cls}" data-wd-slide="{ident}" data-wd-status="{status}"{concept} role="region">']
        if kind == 'chapter':
            chapter += 1
            assert not slide.get('columns'), f'{ident}: no body on chapter covers'
            parts.append(tr(key + '_number', (f'{chapter:02}',) * 2, cls='wd-lesson-eyebrow'))
        parts.append(tr(key + '_title', slide['title'], 'h2', 'wd-slide-heading'))
        if slide.get('lead'):
            parts.append(tr(key + '_lead', slide['lead'], cls='wd-slide-lead'))
        if kind == 'chapter' and slide.get('summary'):
            items = ''.join(tr(f'{key}_summary_{i}', line, 'li') for i, line in enumerate(slide['summary']))
            parts.append(f'<ul class="wd-chapter-summary">{items}</ul>')
        if kind == 'content':
            layout = slide.get('layout', 'single')
            assert layout in ('single', 'split', 'code', 'visual')
            columns = slide['columns']
            assert len(columns) == (1 if layout == 'single' else 2), ident
            parts.append(f'<div class="wd-lesson-body wd-lesson-body--{layout}">')
            for i, column in enumerate(columns):
                parts.append('<div class="wd-lesson-block">' + '\n'.join(block(item, f'{key}_b{i}_{j}') for j, item in enumerate(column)) + '</div>')
            parts.append('</div>')
        note = slide.get('note', '') + '\nStatus: ' + status + '\n' + slide.get('review_note', '')
        for source_id in source_ids:
            evidence = registry[source_id]
            note += f"\n{source_id} · {evidence['checked_on']} · {evidence['section']}\n{evidence['finding']}"
        parts.append('<aside hidden class="wd-lesson-notes">' + html.escape(note + '\n[Sources]\n' + '\n'.join(sources) + '\n[/Sources]') + '</aside>')
        sections.append('\n'.join(parts + [brand_logo, '</section>']))
        slide_map.append(dict(number=number, id=ident, kind=kind, title=slide['title'][0], subtitle=(slide.get('lead') or ('', ''))[0], status=status, source_ids=source_ids, sources=sources, review_note=slide.get('review_note', '')))

    page_title = (f'{week:02} | {title[0]}', f'{week:02} | {title[1]}')
    for key in ('page_title', 'ui_deck_label', 'lecture_title'):
        messages['ko'][key], messages['en'][key] = page_title
    package = relative(repository / 'packages/web-deck')
    shared = relative(repository / 'lectures/shared/lecture-deck.js')
    extra_styles = ''
    for stylesheet in stylesheets:
        assert (root / stylesheet).is_file(), stylesheet
        extra_styles += '\n<link rel="stylesheet" href="' + html.escape(stylesheet, quote=True) + '">'
    markup = f'''<!doctype html>
<html class="wd-page" lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="icon" href="data:,">
<title data-wd-i18n="page_title">{html.escape(page_title[0])}</title>
<link rel="stylesheet" href="{package}/web-deck.css">
<link rel="stylesheet" href="{package}/authoring.css">{extra_styles}
</head>
<body class="wd-page-body" data-lecture="{week:02}">
<main class="wd-deck" data-web-deck data-wd-authoring="v1" data-wd-format="week-05">
<div class="wd-viewport" data-wd-viewport><div class="wd-stage" data-wd-stage>
''' + '\n\n'.join(sections) + f'''
</div></div></main>
<script src="lecture-content.js"></script>
<script src="{shared}"></script>
<script>window.WEB_DECK_CONFIG.homeHref = '{relative(repository)}/';</script>
<script src="{package}/vendor/prism/prism.js" data-manual></script>
<script src="{package}/web-deck.js"></script>
</body>
</html>
'''
    review = [f'# {week}일차 슬라이드 내용 검증', '', '표지의 시간표는 교수 설계이며, 미작성 본문은 draft로 표시한다.', '', '| 화면 | 제목 | 상태 | 공식 근거 |', '|---|---|---|---|']
    for slide in slide_map:
        links = ', '.join(f"[{sid}]({registry[sid]['url']})" for sid in slide.get('source_ids', [])) or '—'
        review.append(f"| {slide['number']} | {slide['title']} | {slide['status']} | {links} |")
    for sid in sorted({sid for slide in slide_map for sid in slide.get('source_ids', [])}):
        evidence = registry[sid]
        review.extend(['', f"## {sid} · {evidence['title']}", f"확인일: {evidence['checked_on']} / 확인 범위: {evidence['section']}", '', evidence['finding'], '', f"[공식 문서]({evidence['url']})"])
    outputs = {'index.html': markup, 'lecture-content.js': 'window.LECTURE_CONTENT = ' + json.dumps(messages, ensure_ascii=False, indent=2) + ';\n',
               'materials/verification.md': '\n'.join(review) + '\n',
               'materials/slide-map.json': json.dumps(slide_map, ensure_ascii=False, indent=2) + '\n'}
    for name, value in outputs.items():
        target = root / name
        if check:
            assert target.read_text() == value, f'Stale generated file: {target}'
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(value)
    print(f'{root.relative_to(repository)}: {len(sections)} slides ' + ('checked' if check else 'built'))
