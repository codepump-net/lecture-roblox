"""3일차 편집 원본. debounce와 도전당 보상 1회 규칙을 구분한다."""
from blocks import agenda, chapter, draft

SESSION = 3
DATE = '2026-12-10'
SUBTITLE = ('장애물·보상·성장 로직', 'Obstacles, Rewards, and Progression Logic')
CURRICULUM = 'session-03-gameplay-logic'
TOPICS = [('출발·완주와 도전 상태', 'Start, Finish, and Challenge State'),
          ('완주 보상과 성장 연결', 'Connecting Completion Rewards to Progression'),
          ('난이도 조정과 재도전', 'Difficulty Tuning and Retrying')]
SLIDES = [
    agenda(DATE, TOPICS, ('완주·보상·성장이 연결된 플레이 흐름 제작', 'Connect Finishing, Rewards, and Progression')),
    chapter(1, TOPICS[0], ('15:00–16:00 · 접촉 판정과 중복 실행', '15:00–16:00 · Touch Detection and Repeated Execution')),
    dict(id='debounce', title=('접촉 이벤트의 중복 실행', 'Repeated Touch Events'),
         lead=('짧은 시간에 반복되는 실행을 제한하는 debounce', 'Debounce Limits Rapid Repeated Execution'),
         status='verified', source_ids=['R-DEBOUNCE'], layout='split',
         review_note='공식 Detect collisions의 반복 Touched 및 cooldown 예시를 대조했다. 단계는 해당 예시의 요약이다. 이 제한만으로 도전당 보상 1회가 보장된다고 설명하지 않는다.',
         columns=[
             [dict(kind='concepts', items=[dict(
                 term=('Debounce - 과도한 반복 실행을 제한하는 기법', 'Debounce - A Technique for Limiting Repeated Execution'),
                 details=[('Touched는 물리 접촉에 따라 짧은 시간에 여러 번 발생 가능', 'Physical contact can trigger Touched several times in quick succession.'),
                          ('공식 충돌 예시에서는 대기 시간 동안 추가 처리 제한', 'The official collision example blocks additional processing during a cooldown.')])])],
             [dict(kind='steps', items=[
                 dict(title=('처리 가능 여부 확인', 'Check Availability'), body=('제한 중이면 추가 실행 생략', 'Skip additional execution during the cooldown.')),
                 dict(title=('실행과 잠금', 'Execute and Lock'), body=('처리 후 일정 시간 재실행 제한', 'Process the event and temporarily block repeats.')),
                 dict(title=('재실행 허용', 'Allow Execution Again'), body=('대기 시간 뒤 잠금 해제', 'Remove the lock after the cooldown.'))
             ])]
         ]),
    chapter(2, TOPICS[1], ('16:00–17:00 · 보상과 다음 코스', '16:00–17:00 · Rewards and the Next Course')),
    draft('completion-reward', ('완주 보상', 'Completion Reward')),
    chapter(3, TOPICS[2], ('17:00–18:00 · 실패·재시작·균형 조정', '17:00–18:00 · Failure, Restart, and Balance')),
    draft('retry-practice', ('실습: 재도전 검증', 'Practice: Verify Retrying'), practice=True)
]
