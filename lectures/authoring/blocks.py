"""Small authoring helpers. Every displayed string is a (Korean, English) pair."""


def chapter(number, title, lead):
    return dict(id=f'chapter-{number:02}', kind='chapter', title=title,
                lead=lead, status='curriculum')


def agenda(date, rows, outcome):
    return dict(id='session-plan', title=('오늘의 제작 목표', 'Today’s Development Goal'),
                lead=outcome, status='curriculum', columns=[[
                    dict(kind='table', head=[('시간', 'Time'), ('학습 주제', 'Topic')],
                         rows=[[(time, time), topic] for time, topic in zip(
                             ['15:00–16:00', '16:00–17:00', '17:00–18:00'], rows)]),
                    dict(kind='concepts', items=[dict(
                        term=('페어 실습 - 두 사람 모두 직접 수행', 'Pair Practice - Hands-on Work for Both Learners'),
                        details=[('조작과 확인 역할 교대, 각자 바꾼 내용과 결과 설명',
                                  'Switch editing and checking roles; explain each person’s changes and results.')])])]],
                note=f'{date} 15:00–18:00. 프로젝트 운영 일정과 교수 설계이며 Roblox 공식 권장 시간표가 아님.')


def draft(ident, title, practice=False):
    if practice:
        columns = [[dict(kind='steps', items=[
            dict(title=('[실습 준비]', '[Setup]'), body=('[시작 파일과 준비 상태]', '[Starting file and required state]')),
            dict(title=('[직접 수행할 작업]', '[Hands-on Task]'), body=('[변경할 대상과 조건]', '[Object and conditions to change]')),
            dict(title=('[결과 확인]', '[Check Results]'), body=('[예상 결과, 실제 결과, 수정 기록]', '[Expected result, actual result, and revisions]')),
        ])]]
        layout = 'single'
    else:
        columns = [
            [dict(kind='concepts', items=[dict(
                term=('[개념] - [짧은 정의]', '[Concept] - [Short Definition]'),
                details=[('[구성 요소의 역할과 관계]', '[Roles and relationships]'),
                         ('[사용 조건과 확인할 결과]', '[Conditions and observable results]')])])],
            [dict(kind='placeholder', label=('[사례 영역]\n코드 · 비교 표 · 공식 화면',
                                             '[Example Area]\nCode · Comparison · Official Screenshot'))]
        ]
        layout = 'split'
    return dict(id=ident, title=title, lead=('본문 작성 예정', 'Content to Be Authored'),
                status='draft', layout=layout, columns=columns,
                note='작성 틀. 기술 설명과 실습 절차를 입력한 뒤 공식 문서의 해당 절과 대조하고 검증 기록을 추가할 것.')
