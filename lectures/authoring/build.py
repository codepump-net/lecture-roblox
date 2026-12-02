"""Build all four decks and the archive. No third-party Python packages required."""
import argparse
import html
import importlib.util
import json
from pathlib import Path

from deck_builder import build

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = json.loads((Path(__file__).parent / 'official-sources.json').read_text())
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--check', action='store_true', help='Fail if generated files are stale')
parser.add_argument('--ready', action='store_true', help='Also fail if any draft content remains')
args = parser.parse_args()
lessons = []
for number in range(1, 5):
    directory = ROOT / 'lectures' / f'{number:02}'
    spec = importlib.util.spec_from_file_location(f'lesson_{number}', directory / 'lesson.py')
    lesson = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lesson)
    assert lesson.SESSION == number
    build(directory, number, lesson.TITLE, lesson.SUBTITLE, lesson.SLIDES,
          date=lesson.DATE, topics=lesson.TOPICS, check=args.check, ready=args.ready, stylesheets=('../shared/lecture.css',))
    page_by_id = {slide['id']: page for page, slide in enumerate(lesson.SLIDES, start=2)}
    for filename, title, timing, slides in getattr(lesson, 'NOTE_GROUPS', ()):
        notes_path = directory / 'materials' / filename
        notes = [f'# {title}', '', f'{timing} · [강의 슬라이드](../index.html)', '']
        for slide in slides:
            page = page_by_id[slide['id']]
            notes.extend([f"## [{page}장](../index.html#/{page}) · {slide['title'][0]}", '', slide['note'], ''])
            sids = slide.get('source_ids', [])
            if sids:
                notes.append('### 참고 자료')
                for sid in sids:
                    ev = REGISTRY[sid]
                    notes.append(f"- [{sid} · {ev['title']}]({ev['url']}) *(확인일: {ev['checked_on']} · {ev['section']})*")
                notes.append('')
        script = '\n'.join(notes)
        if args.check:
            assert notes_path.read_text() == script, f'Stale generated file: {notes_path}'
        else:
            notes_path.write_text(script)
    lessons.append(lesson)

cards = []
for lesson in lessons:
    n = f'{lesson.SESSION:02}'
    cards.append(f'''<li data-lecture="{n}"><a href="lectures/{n}/index.html"><b>{n}</b>
<span>{lesson.DATE.replace('-', '.')} · 15:00–18:00</span>
<strong>{html.escape(lesson.TITLE[0])}</strong></a></li>''')
links = ''.join(f'<li><a href="docs/phase-1/{x.CURRICULUM}/README.md">{x.SESSION}일차 강의 설계</a> · <a href="lectures/{x.SESSION:02}/materials/verification.md">슬라이드 검증 기록</a></li>' for x in lessons)
markup = '''<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="data:,"><title>로블록스 크리에이터 양성 기술교육</title>
<link rel="stylesheet" href="packages/web-deck/fonts/noto-sans-kr.css">
<link rel="stylesheet" href="assets/styles.css"><link rel="stylesheet" href="assets/roblox.css">
</head><body><header class="site-header"><a class="brand" href="./">ROBLOX CREATOR TRAINING</a><span>2026 / 4 SESSIONS</span></header>
<main><section class="hero"><p class="eyebrow">경희대 미래기술학교</p>
<h1>로블록스 크리에이터<br>양성 기술교육</h1>
<p>2026.12.08–12.11 · 매일 15:00–18:00 · 1단계 기술교육</p></section>
<section class="schedule" aria-labelledby="schedule-title"><div class="section-heading"><p class="eyebrow">LECTURES</p><h2 id="schedule-title">4일 강의</h2></div>
<ol class="lecture-grid">''' + '\n'.join(cards) + '''</ol></section>
<section class="notice" aria-label="자료 작성 상태"><p><b>회차별 슬라이드 템플릿</b> · 매일 3개 챕터에 학습 목표, 핵심 개념과 시연, 실습과 확인을 작성할 수 있습니다.</p></section>
<section class="schedule" aria-labelledby="resources-title"><div class="section-heading"><h2 id="resources-title">강의 준비 자료</h2></div>
<ul class="resource-list">''' + links + '''</ul><p><a href="lectures/authoring/README.md">슬라이드 작성 안내</a> · <a href="docs/phase-1/README.md">전체 교육과정</a></p></section>
</main><footer><span>KYUNG HEE UNIVERSITY · 2026</span><span>← → 이동 · F 전체화면 · KO / EN · PDF 인쇄</span></footer></body></html>
'''
target = ROOT / 'index.html'
if args.check:
    assert target.read_text() == markup, 'Stale generated index.html'
else:
    target.write_text(markup)
print('index.html: ' + ('checked' if args.check else 'built'))
