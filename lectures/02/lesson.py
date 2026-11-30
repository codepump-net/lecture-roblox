"""2일차 편집 원본. 코드 사례는 전체 게임 코드와 구분한다."""
from blocks import agenda, chapter, draft

SESSION = 2
DATE = '2026-12-09'
SUBTITLE = ('Luau 기초·증분 시뮬레이터', 'Luau Basics and an Incremental Simulator')
CURRICULUM = 'session-02-luau-growth'
TOPICS = [('변수·연산·조건문', 'Variables, Operators, and Conditions'),
          ('훈련 행동과 자원 획득', 'Training Actions and Resource Rewards'),
          ('업그레이드와 성장 속도', 'Upgrades and Progression')]
CODE = 'local coins = 0\nlocal reward = 5\n\ncoins = coins + reward\nprint(coins) -- 5'
SLIDES = [
    agenda(DATE, TOPICS, ('자원 획득과 업그레이드가 가능한 게임 제작', 'Build Resource Rewards and Upgrades')),
    chapter(1, TOPICS[0], ('15:00–16:00 · 숫자 변경과 실행 결과', '15:00–16:00 · Changing Values and Observing Output')),
    dict(id='variables', title=('변수의 값 변경', 'Changing a Variable’s Value'),
         lead=('계산 결과를 이름이 붙은 값에 다시 저장', 'Store a Calculated Result in a Named Variable'),
         status='verified', source_ids=['R-VARIABLES', 'R-OPERATORS'], layout='code',
         review_note='공식 변수의 생성·재대입 및 덧셈 연산 규칙과 대조했다. 0과 5는 강의용 수치다. 2026-11-13 Studio Edit 환경에서 독립 예제를 실행해 결과 5와 assert 통과를 확인했다. 전체 게임의 자원 저장 기능이 아니다.',
         columns=[
             [dict(kind='concepts', items=[dict(
                 term=('변수 - 값을 보관하는 이름', 'Variable - A Name That Holds a Value'),
                 details=[('local로 지역 변수 선언, =로 값 지정', 'Declare a local variable with local and assign a value with =.'),
                          ('계산한 값을 다시 대입하면 기존 값 갱신', 'Assign a calculated value to update the existing value.')])])],
             [dict(kind='code', label=('독립 Luau 예제 · 출력 5', 'Standalone Luau Example · Output: 5'),
                   language='luau', width=48, text=(CODE, CODE))]
         ]),
    chapter(2, TOPICS[1], ('16:00–17:00 · 함수·이벤트·훈련 입력', '16:00–17:00 · Functions, Events, and Training Input')),
    draft('training-event', ('훈련 이벤트', 'Training Event')),
    chapter(3, TOPICS[2], ('17:00–18:00 · 구매 조건과 점프 성장', '17:00–18:00 · Purchase Conditions and Jump Upgrades')),
    draft('upgrade-practice', ('실습: 업그레이드 규칙', 'Practice: Upgrade Rules'), practice=True)
]
