"""Shared authoring templates. Displayed text uses (Korean, English) pairs."""

HOURS = ('15:00–16:00', '16:00–17:00', '17:00–18:00')


def points(*pairs, start=1):
    """An ordered explanation with a bilingual heading and body for each point."""
    block = dict(kind='steps', items=[dict(title=heading, body=body) for heading, body in pairs])
    if start != 1:
        block['start'] = start
    return block


def comparison(head, *rows):
    return dict(kind='table', head=head, rows=rows)


def artwork(filename, alt, caption=None, *, links=None, grid=None):
    item = dict(kind='figure', src=f'materials/images/{filename}', alt=alt, caption=caption)
    if links:
        item['links'] = links
        if grid:
            item['grid'] = grid
    return item


def lecture_slide(ident, title, lead, body, note, *, sources=(), review='', image=None, code=None, layout=None):
    assert image is None or code is None
    body_col = body if isinstance(body, list) else ([body] if body is not None else None)
    if code is not None:
        columns, default_layout = [[code], body_col], 'code'
    elif image is not None and body_col is None:
        columns, default_layout = [[image]], 'single'
    elif image is not None:
        columns, default_layout = [[image], body_col], 'split'
    else:
        columns, default_layout = [body_col], 'single'
    return dict(id=ident, title=title, lead=lead, columns=columns, layout=layout or default_layout, note=note,
                status='verified' if sources else 'curriculum', source_ids=sources, review_note=review)


def chapter(number, title, summary=()):
    hour = HOURS[number - 1]
    slide = dict(
        id=f'chapter-{number:02}', kind='chapter', title=title,
        lead=(hour, hour), status='curriculum',
    )
    if summary:
        slide['summary'] = list(summary)
    return slide


def draft(ident, title, lead, *columns):
    return dict(
        id=ident, title=title, lead=lead, status='draft',
        layout='single' if len(columns) == 1 else 'split',
        columns=columns,
        note='작성 자리. 기술 본문을 작성한 뒤 공식 원문과 대조하고 출처를 기록한다.',
    )


def section_template(number, title, summary=()):
    prefix = f'chapter-{number:02}'
    return [
        chapter(number, title, summary),
        draft(
            f'{prefix}-goals', ('학습 목표', 'Learning Goals'),
            ('[이 시간에 할 수 있게 될 일]', '[What learners will be able to do]'),
            [dict(kind='table', head=[('작성 항목', 'Field'), ('채울 내용', 'Details')], rows=[
                [('개인 수행', 'Individual Task'), ('[각자 직접 조작하거나 수정할 대상]', '[What each learner edits or operates]')],
                [('완료 증거', 'Evidence'), ('[관찰할 결과와 확인 기준]', '[Observable result and success criterion]')],
                [('팀 프로젝트 연결', 'Team Project'), ('[팀 제작에서 적용할 작업]', '[A task that transfers to team production]')],
            ])],
        ),
        draft(
            f'{prefix}-concept', ('핵심 개념과 시연', 'Core Concept and Demo'),
            ('[이번 챕터에서 다룰 질문]', '[Question for this chapter]'),
            [dict(kind='concepts', items=[dict(
                term=('[핵심 개념] - [한 문장 정의]', '[Core concept] - [One-sentence definition]'),
                details=[
                    ('[구성 요소의 역할과 관계]', '[Roles and relationships]'),
                    ('[시연에서 관찰할 변화]', '[What to watch for in the demo]'),
                ],
            )])],
            [dict(kind='placeholder', label=('[시연 화면 또는 예시]', '[Demo image or example]'))],
        ),
        draft(
            f'{prefix}-practice', ('실습과 확인', 'Practice and Check'),
            ('[실습의 최종 결과물]', '[Practice deliverable]'),
            [dict(kind='steps', items=[
                dict(title=('준비', 'Setup'), body=('[시작 파일과 준비 상태]', '[Starter file and initial state]')),
                dict(title=('직접 수행', 'Hands-on Task'), body=('[각자 바꿀 대상과 변형 조건]', '[What each learner changes and how]')),
                dict(title=('결과 확인', 'Check Results'), body=('[예상과 실제를 비교하고 결과를 공유하는 방법]', '[How to compare and share expected and actual results]')),
            ])],
        ),
    ]
