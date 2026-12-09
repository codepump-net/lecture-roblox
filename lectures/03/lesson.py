"""3회차 웹 강의. 1주차와 동일한 새 슬라이드 작성 지침(명사구 제목·개조식 본문·강사 노트 맥락 및 출처 분리)을 적용한다."""
from blocks import artwork, chapter, lecture_slide, points

SESSION = 3
DATE = '2026-12-10'
TITLE = ('타워 게임 완성하기', 'Completing the Tower Game')
SUBTITLE = (
    '진행·보상·업그레이드·연출을 결합한 하나의 게임 완성',
    'Complete a game by combining progression, rewards, upgrades, and polish',
)
CURRICULUM = 'session-03-gameplay-logic'
TOPICS = [
    ('게임 루프와 진행 시스템', 'Game Loop and Progression'),
    ('통신과 능력 업그레이드', 'Networking and Ability Upgrades'),
    ('사운드·연출과 게임 완성', 'Sound, Polish, and Game Completion'),
]

FIRST_HOUR = [
    dict(
        chapter(
            1,
            TOPICS[0],
            [
                ('코어 게임 루프와 leaderstats · GameConfig 구성',
                 'Core game loop, leaderstats, and GameConfig setup'),
                ('체크포인트·부활과 정상 완주 중복 보상 방지',
                 'Stage checkpoints, respawn, and single-payout finish checks'),
                ('HUD 실시간 연동 검증과 MyTowerDay3.rbxl 저장',
                 'Live HUD updates and saving MyTowerDay3.rbxl'),
            ],
        ),
        note=(
            '[맥락] 1교시에서는 2일차에 만든 타워 맵(MyTowerDay2.rbxl)에 리더보드·체크포인트·완주 보상을 더해, '
            '시작부터 완주와 재도전까지 하나로 이어지는 게임 루프를 완성합니다.\n\n'
            '15:00~15:02 · 1교시 도입. 2일차에는 80×80 타워 맵에 킬파트·사라지는 발판·부스트 패드와 화면 HUD를 붙였다. '
            '3일차 1교시에서는 이 타워에 진행 단계·정상 완주·보상 규칙을 더해 실제 게임으로 완성하는 첫 단계를 밟는다.\n\n'
            '참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md'
        ),
    ),
    lecture_slide(
        'chapter-01-core-loop',
        ('코어 게임 루프', 'Core Game Loop'),
        ('도전·진행·완주·보상·재도전이 순환하는 게임의 기본 구조',
         'Repeating cycle of challenge, progress, reward, and retry'),
        None,
        (
            '[맥락] 기믹과 HUD만 있는 맵은 아직 놀이터에 가깝지만, 도전·진행·완주·보상·재도전이 자연스럽게 순환하는 '
            '코어 게임 루프가 갖춰져야 비로소 하나의 게임이 됩니다.\n\n'
            '15:02~15:05 · 개념 강의. 2일차 결과물은 뛰고 반응하는 기믹과 화면 표시가 있어 재미있는 놀이터 단계다. '
            '여기에 "어디까지 올랐는가(진행)", "정상에 서면 무엇을 얻는가(보상)", "얻은 보상으로 무엇을 할까(성장·재도전)"가 '
            '순환 구조로 이어질 때 비로소 플레이어가 반복해서 도전하는 게임이 된다.\n\n'
            '이미지 출처: 5단계 코어 게임 루프와 2일차·3일차 상태를 비교한 교육용 와이드 도식\n'
            '참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md'
        ),
        image=artwork(
            'p1-core-loop.jpg',
            ('도전 시작, 단계 진행, 정상 완주, 보상 지급, 성장·재도전 5단계가 순환하는 코어 게임 루프 도식',
             'Five-step core game loop diagram cycling through start, checkpoints, finish, reward, and upgrade-retry'),
        ),
    ),
    lecture_slide(
        'chapter-01-leaderstats',
        ('leaderstats 구조', 'leaderstats Structure'),
        ('PlayerAdded로 만드는 스테이지·코인·완주 리더보드',
         'Auto-synced Stage, Coins, and Clears board via PlayerAdded'),
        points(
            (('소문자 폴더명 필수', 'Lowercase folder name'),
             ('Player 아래 Folder 이름을 반드시 leaderstats로 지정',
              'Name the Folder under Player strictly leaderstats')),
            (('IntValue 3종 구성', 'Three IntValue stats'),
             ('Stage(층) · Coins(코인) · Clears(완주) 열 자동 표시',
              'Auto-display Stage, Coins, and Clears columns')),
            (('서버 생성과 동기화', 'Server-side creation'),
             ('ServerScriptService Script에서 PlayerAdded 시 생성',
              'Create in a ServerScriptService Script on PlayerAdded')),
        ),
        (
            '[맥락] 이 진행 기록을 관리하기 위해 Roblox에서는 Players.PlayerAdded 시점에 leaderstats 폴더와 IntValue 값 객체를 만들어, '
            '우측 상단 기본 리더보드에 스테이지·코인·완주 횟수가 자동으로 표시되게 합니다.\n\n'
            '15:05~15:08 · 개념 설명. Roblox는 플레이어 아래에 정확히 소문자 leaderstats 폴더가 있으면 '
            '별도 UI 코딩 없이 우측 상단 기본 플레이어 목록에 자동으로 열을 띄워 준다. '
            '대소문자가 틀리면(예: LeaderStats) 표시되지 않으며, 반드시 서버 Script에서 생성해야 모든 클라이언트에 안전하게 복제된다.\n\n'
            '이미지 출처: Roblox 공식 In-experience leaderboards 문서 기반 Explorer 계층 및 리더보드 UI 교육용 도식'
        ),
        image=artwork(
            'p1-leaderstats.jpg',
            ('Explorer의 Players 아래 leaderstats 폴더와 Stage·Coins·Clears IntValue가 우측 상단 리더보드에 연동되는 도식',
             'Diagram mapping Player leaderstats IntValues in Explorer to the top-right Roblox leaderboard'),
            ('leaderstats 계층 · 공식 Leaderboards 문서 기준',
             'leaderstats hierarchy · Roblox Leaderboards docs'),
        ),
        sources=['R-SESSION-STATS', 'R-INTVALUE-CHANGED', 'R-PLAYER-FROM-CHARACTER'],
        review='소문자 leaderstats 폴더, IntValue 열 표시, ServerScriptService의 Players.PlayerAdded 생성 규칙을 공식 Leaderboards·IntValue·Players 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-gameconfig',
        ('GameConfig 모듈', 'GameConfig Module'),
        ('여러 스크립트가 공유하는 보상·설정 값의 단일 관리 구조',
         'Single ModuleScript source for shared rewards and settings'),
        points(
            (('공용 컨테이너 배치', 'Shared storage container'),
             ('ReplicatedStorage에 두어 서버·클라이언트 모두 require',
              'Place in ReplicatedStorage for both server and client')),
            (('최초 1회 실행·캐시', 'Cached on first require'),
             ('테이블을 한 번 반환해 공유 · 서버·클라이언트 메모리는 분리',
              'Returns a cached table once per runtime environment')),
            (('밸런스 수정 일원화', 'Single tuning point'),
             ('보상·구간 수를 한곳에서 변경 · 2교시 업그레이드 표 확장',
              'Tune rewards in one place and extend for Period 2 shop')),
        ),
        (
            '[맥락] 이때 완주 보상이나 구간 수처럼 여러 스크립트가 함께 쓰는 수치는 ReplicatedStorage의 ModuleScript(GameConfig) 한곳에 '
            '모아 두어야 나중에 밸런스를 수정하기 쉽습니다.\n\n'
            '15:08~15:11 · 개념 회수. 2일차에 개념만 다룬 ModuleScript를 실전에서 회수하는 장면이다. '
            '완주 보상을 서버 스크립트와 클라이언트 UI에 따로 숫자 10으로 적어 두면 나중에 20으로 바꿀 때 불일치가 생긴다. '
            'GameConfig 한곳에서 숫자를 관리하면 2교시 상점 가격표도 같은 파일에 깔끔하게 확장할 수 있다.\n\n'
            '참고: 코드는 ReplicatedStorage.GameConfig(ModuleScript) 수업용 기준 발췌.'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=36,
            label=('ReplicatedStorage → GameConfig (ModuleScript)', 'ReplicatedStorage → GameConfig (ModuleScript)'),
            text=(
                'local GameConfig = {\n'
                '    FinishReward = 10,\n'
                '    TotalStages = 3,\n'
                '    RespawnOffset = Vector3.new(0, 4, 0),\n'
                '}\n\n'
                'return GameConfig',
                'local GameConfig = {\n'
                '    FinishReward = 10,\n'
                '    TotalStages = 3,\n'
                '    RespawnOffset = Vector3.new(0, 4, 0),\n'
                '}\n\n'
                'return GameConfig',
            ),
        ),
        sources=['R-MODULE-SCRIPT', 'R-LUAU-TABLES', 'R-CLIENT-SERVER'],
        review='ReplicatedStorage 배치, require() 최초 1회 캐시, 서버·클라이언트 메모리 독립성을 공식 ModuleScript·Client-server 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-checkpoint',
        ('체크포인트와 리스폰', 'Checkpoints and Respawn'),
        ('상위 층 도달 시 진행도 갱신과 CharacterAdded 복귀',
         'Advancing Stage on touch and returning via CharacterAdded'),
        points(
            (('상위 층만 갱신', 'Advance upward only'),
             ('stageNum > Stage.Value 조건으로 이전 발판 재접촉 무시',
              'Update only when stageNum exceeds current Stage.Value')),
            (('부활 이벤트 연결', 'Respawn event hook'),
             ('Player.CharacterAdded에서 HumanoidRootPart 로드 대기',
              'Wait for HumanoidRootPart inside Player.CharacterAdded')),
            (('PivotTo 안전 이동', 'Safe PivotTo teleport'),
             ('체크포인트 CFrame 위 +4 스터드로 캐릭터 전체 일괄 이동',
              'Move full character 4 studs above checkpoint CFrame')),
        ),
        (
            '[맥락] 진행 단계가 준비되면 타워 층별 체크포인트에 닿았을 때(Touched) 현재 Stage보다 높은 번호인 경우에만 기록을 올리고, '
            '캐릭터가 떨어져 부활(CharacterAdded)할 때 마지막 체크포인트 위치로 돌아오게 만듭니다.\n\n'
            '15:11~15:14 · 개념 설명. 체크포인트가 없으면 3층에서 떨어질 때마다 바닥부터 다시 올라가야 해 플레이어가 쉽게 지친다. '
            '부활 직후에는 캐릭터 부품이 아직 다 생성되지 않았을 수 있으므로 WaitForChild("HumanoidRootPart") 뒤 '
            'character:PivotTo(cp.CFrame + GameConfig.RespawnOffset)으로 살짝 띄워 이동시키는 것이 안정적이다.\n\n'
            '이미지 출처: Touched 진행 갱신과 CharacterAdded·PivotTo 부활 복귀를 정리한 교육용 흐름 도식'
        ),
        image=artwork(
            'p1-checkpoint-respawn.jpg',
            ('상위 체크포인트 접촉 시 Stage 갱신과 CharacterAdded 시 PivotTo로 복귀하는 2단 흐름 도식',
             'Two-row diagram showing upward Stage updates on Touched and respawn teleport via CharacterAdded and PivotTo'),
            ('체크포인트·부활 흐름 · 공식 API 기준',
             'Checkpoint and respawn flow · official APIs'),
        ),
        sources=['R-PART-TOUCHED', 'R-CHARACTER-RESPAWN', 'R-MODEL-PIVOTTO', 'R-PLAYER-FROM-CHARACTER'],
        review='BasePart.Touched, Player.CharacterAdded, PVInstance:PivotTo와 HumanoidRootPart 대기 패턴을 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-finish',
        ('정상 완주와 중복 방지', 'Finish Check and Anti-Repeat'),
        ('debounce·상태 확인으로 1회 지급 후 출발점 귀환',
         'Single payout with debounce and state check, then return'),
        points(
            (('플레이어별 debounce', 'Per-player debounce'),
             ('clearing[player] 테이블로 동시·연속 접촉 신호 차단',
              'Block rapid repeat touches with clearing[player] flag')),
            (('1회 지급 후 초기화', 'Award once then reset'),
             ('Coins += 보상 · Clears += 1 · Stage = 0 순서 처리',
              'Add Coins and Clears, then reset Stage to 0')),
            (('출발점 귀환 재도전', 'Return to start'),
             ('SpawnLocation으로 PivotTo 이동해 다음 도전 시작',
              'PivotTo back to SpawnLocation to begin the next run')),
        ),
        (
            '[맥락] 이어서 정상 완주 패드(Finish)에서는 debounce와 완주 상태를 함께 확인해 한 번의 완주에 보상이 중복 지급되지 않도록 막고, '
            '코인과 완주 횟수를 올린 뒤 출발점으로 돌려보내 다음 도전으로 이어지게 합니다.\n\n'
            '15:14~15:17 · 개념 설명. Touched는 캐릭터의 양발과 다리가 닿으며 0.1초 안에 여러 번 발생할 수 있다. '
            '단일 boolean 변수를 쓰면 한 명이 완주할 때 다른 플레이어까지 막히므로 clearing[player]처럼 플레이어별 테이블로 잠그고, '
            '출발점으로 되돌린 뒤 task.wait()를 거쳐 잠금을 해제한다.\n\n'
            '참고: 코드는 서버 정상 완주 처리 스크립트의 핵심 발췌.'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=38,
            label=('Finish.Touched · 중복 방지 및 보상 지급', 'Finish.Touched · anti-repeat payout'),
            text=(
                'if clearing[player] then return end\n'
                'clearing[player] = true\n\n'
                'stats.Coins.Value += GameConfig.FinishReward\n'
                'stats.Clears.Value += 1\n'
                'stats.Stage.Value = 0\n'
                'character:PivotTo(spawnPart.CFrame + offset)\n'
                'task.wait(2)\n'
                'clearing[player] = nil',
                'if clearing[player] then return end\n'
                'clearing[player] = true\n\n'
                'stats.Coins.Value += GameConfig.FinishReward\n'
                'stats.Clears.Value += 1\n'
                'stats.Stage.Value = 0\n'
                'character:PivotTo(spawnPart.CFrame + offset)\n'
                'task.wait(2)\n'
                'clearing[player] = nil',
            ),
        ),
        sources=['R-PART-TOUCHED', 'R-DEBOUNCE', 'R-TASK-LIB', 'R-MODEL-PIVOTTO'],
        review='Touched 반복 발생 방지용 debounce 패턴, task.wait() 지연, PivotTo 이동을 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-practice-1',
        ('실습 ① 설정과 리더보드', 'Practice ① Config & Board'),
        ('12분 · GameConfig와 leaderstats 생성 확인',
         '12 min · Create GameConfig and verify leaderstats in Test'),
        points(
            (('파일 열기와 GameConfig', 'Open file & GameConfig'),
             ('MyTowerDay2.rbxl 열기 · ReplicatedStorage에 GameConfig 생성',
              'Open MyTowerDay2.rbxl and add GameConfig in ReplicatedStorage')),
            (('LeaderstatsSetup 작성', 'Write LeaderstatsSetup'),
             ('ServerScriptService Script에서 Stage · Coins · Clears 생성',
              'Create Stage, Coins, and Clears in ServerScriptService')),
            (('Test 실행 및 확인', 'Verify in Test Play'),
             ('우측 상단 리더보드 3개 열 표시 · Output 오류 0건 확인',
              'Check three columns on top-right board and zero Output errors')),
        ),
        (
            '[맥락] 이제 직접 MyTowerDay2.rbxl을 열어 GameConfig와 PlayerAdded 스크립트를 작성하고, '
            '플레이 테스트에서 우측 상단 리더보드에 Stage · Coins · Clears가 정상적으로 뜨는지 확인합니다.\n\n'
            '15:17~15:29 · 개인 실습 ① (12분). 2일차 저장본이 없는 수강생은 기준 파일을 열어 합류한다. '
            '가장 흔한 실수는 leaderstats 대소문자 오타와 LocalScript에 작성하는 경우이므로, '
            '리더보드가 안 뜨면 Explorer에서 Players → 내 이름 아래 폴더 이름과 Script 위치를 먼저 확인하게 한다.\n\n'
            '이미지 출처: 실습 ① Explorer 배치 위치와 Test 실행 시 리더보드 기대 결과를 정리한 교육용 안내 도식'
        ),
        image=artwork(
            'p1-practice-setup.jpg',
            ('ReplicatedStorage의 GameConfig, ServerScriptService의 LeaderstatsSetup 배치와 Test 시 우측 상단 리더보드 확인 화면',
             'Guide diagram showing GameConfig and LeaderstatsSetup placement in Explorer and expected leaderboard in Test'),
            ('실습 ① 구성도 · 12분 개인 실습',
             'Practice ① layout · 12-min hands-on'),
        ),
        sources=['R-SESSION-STATS', 'R-MODULE-SCRIPT', 'R-TEST-MODE', 'R-STUDIO-OUTPUT'],
        review='leaderstats 생성, ModuleScript 배치, Test → Play와 Output 확인 절차를 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-practice-2',
        ('실습 ② 체크포인트와 완주', 'Practice ② Stages & Finish'),
        ('15분 · 층별 부활 복귀와 정상 보상·출발점 귀환 연결',
         '15 min · Wire stage respawn, summit reward, and return'),
        points(
            (('파트 배치와 이름 정리', 'Place and name parts'),
             ('TowerCheckpoints 폴더에 CP1~CP3 · 정상에 Finish 배치',
              'Put CP1–CP3 inside TowerCheckpoints and Finish at summit')),
            (('진행·완주 스크립트 연결', 'Connect server script'),
             ('ServerScriptService에서 체크포인트·CharacterAdded·Finish 연결',
              'Wire checkpoints, CharacterAdded respawn, and Finish handler')),
            (('낙하·완주 2종 테스트', 'Test fall and finish'),
             ('CP2 통과 후 낙하 시 CP2 부활 · 정상 도달 시 +10·귀환 확인',
              'Verify respawn at CP2 after fall and +10 payout at Finish')),
        ),
        (
            '[맥락] 다음으로 타워 층별 체크포인트와 정상 Finish 파트를 배치해 서버 스크립트를 연결하고, '
            '떨어졌을 때 마지막 체크포인트에서 부활하는지와 정상 도착 시 보상 지급·출발점 귀환이 잘 동작하는지 검증합니다.\n\n'
            '15:29~15:44 · 개인 실습 ② (15분). 모든 체크포인트와 Finish 파트는 Anchored=true, CanTouch=true 상태여야 한다. '
            'CP2를 밟은 뒤 일부러 2일차 킬파트에 닿거나 떨어져 CP2 위로 정확히 복귀하는지 확인하고, '
            '정상 Finish에 닿았을 때 Coins +10, Clears +1, Stage 0 초기화와 출발점 귀환을 모두 관찰한다.\n\n'
            '이미지 출처: 80×80 타워의 TowerCheckpoints(CP1~CP3)와 정상 Finish 배치 및 검증 동선 도식'
        ),
        image=artwork(
            'p1-practice-tower.jpg',
            ('80×80 타워 바닥 SpawnLocation에서 CP1, CP2, CP3를 거쳐 정상 Finish로 이어지는 배치와 폴더 구조 도식',
             'Tower layout diagram from SpawnLocation through CP1–CP3 to summit Finish with Workspace folder tree'),
            ('실습 ② 타워 배치도 · 15분 개인 실습',
             'Practice ② tower layout · 15-min hands-on'),
        ),
        sources=['R-PART-TOUCHED', 'R-CHARACTER-RESPAWN', 'R-MODEL-PIVOTTO', 'R-TEST-MODE'],
        review='체크포인트 접촉, CharacterAdded 부활, PivotTo 이동과 Test 검증 절차를 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-practice-3',
        ('실습 ③ HUD 연동과 검증', 'Practice ③ Live HUD & Check'),
        ('8분 · .Changed 실시간 HUD 반영과 정상 재접촉 검증',
         '8 min · Live HUD via .Changed and repeat-touch check'),
        points(
            (('leaderstats 대기 연결', 'Wait for leaderstats'),
             ('2일차 HUD LocalScript에서 WaitForChild로 값 참조',
              'Reference Stage and Coins via WaitForChild in HUD LocalScript')),
            (('.Changed 실시간 갱신', 'Live .Changed updates'),
             ('값 변경 시 전달되는 새 숫자로 TextLabel 즉시 갱신',
              'Update TextLabel immediately using the new value argument')),
            (('중복 지급 예외 검증', 'Verify anti-repeat'),
             ('Finish 재접촉 시 코인·완주가 1회만 증가하는지 확인',
              'Confirm Finish repeat touch adds coins and clears only once')),
        ),
        (
            '[맥락] 마지막으로 2일차 ScreenGui HUD가 leaderstats의 .Changed 이벤트를 받아 코인과 스테이지를 실시간으로 갱신하게 연결하고, '
            '정상 패드를 다시 밟아도 보상이 중복 지급되지 않는지 확인합니다.\n\n'
            '15:44~15:52 · 개인 실습 ③ (8분). IntValue.Changed는 바뀐 새 숫자 값을 콜백 인수로 바로 넘겨주므로 '
            '매 프레임 반복문 없이도 HUD가 깔끔하게 갱신된다. 초기 표시(0)를 먼저 한 번 반영한 뒤 .Changed를 연결하는 습관을 강조한다.\n\n'
            '참고: 코드는 StarterGui HUD LocalScript의 실시간 갱신 핵심 발췌.'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=38,
            label=('HUD LocalScript · IntValue.Changed 연동', 'HUD LocalScript · IntValue.Changed binding'),
            text=(
                'local stats = player:WaitForChild("leaderstats")\n'
                'local stage = stats:WaitForChild("Stage")\n'
                'local coins = stats:WaitForChild("Coins")\n\n'
                'stage.Changed:Connect(function(val)\n'
                '    stageLabel.Text = "STAGE " .. val\n'
                'end)\n'
                'coins.Changed:Connect(function(val)\n'
                '    coinLabel.Text = "COINS " .. val\n'
                'end)',
                'local stats = player:WaitForChild("leaderstats")\n'
                'local stage = stats:WaitForChild("Stage")\n'
                'local coins = stats:WaitForChild("Coins")\n\n'
                'stage.Changed:Connect(function(val)\n'
                '    stageLabel.Text = "STAGE " .. val\n'
                'end)\n'
                'coins.Changed:Connect(function(val)\n'
                '    coinLabel.Text = "COINS " .. val\n'
                'end)',
            ),
        ),
        sources=['R-INTVALUE-CHANGED', 'R-UI-SCREENGUI', 'R-UI-LABELS', 'R-DEBOUNCE'],
        review='IntValue.Changed의 새 숫자 인수 전달, ScreenGui LocalScript 참조, TextLabel 갱신을 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-handoff',
        ('1교시 정리와 저장', 'Period 1 Wrap-Up'),
        ('5분 · MyTowerDay3.rbxl 중간 저장과 2교시 상점 예고',
         '5 min · Save MyTowerDay3.rbxl and preview Period 2 shop'),
        points(
            (('핵심 동작 3종 점검', 'Check three core loops'),
             ('리더보드 표시 · 체크포인트 부활 · 정상 1회 보상 및 HUD 연동',
              'Leaderboard, checkpoint respawn, single payout, and live HUD')),
            (('MyTowerDay3.rbxl 저장', 'Save MyTowerDay3.rbxl'),
             ('Stop 후 File → Save to File로 3일차 작업본 저장',
              'Press Stop, then File → Save to File as MyTowerDay3.rbxl')),
            (('2교시 핵심 질문', 'Question for Period 2'),
             ('모은 코인으로 점프·스피드를 올리는 상점은 어떻게 연결할까?',
              'How do we connect a shop to spend coins on jump and speed?')),
        ),
        (
            '[맥락] 이렇게 체크포인트·완주·HUD 연동까지 마친 프로젝트를 MyTowerDay3.rbxl로 중간 저장하고, '
            '모은 코인을 어디에 쓸지 고민하며 2교시 상점·능력 업그레이드로 넘어갑니다.\n\n'
            '15:52~15:55 · 정리 및 저장. 반드시 Stop 상태에서 저장하도록 안내한다. '
            '15:55~16:00 · 5분 휴식 후 2교시 RemoteEvent와 능력 업그레이드 상점으로 이어간다.\n\n'
            '이미지 출처: 1교시 완성 항목과 2교시 확장 계획을 연결한 교육용 로드맵 도식\n'
            '참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md'
        ),
        image=artwork(
            'p1-handoff-p2.jpg',
            ('1교시 완성 항목(leaderstats, GameConfig, 체크포인트, HUD)에서 2교시 예고(RemoteEvent, 서버 검증, 능력 강화, 상점 UI)로 이어지는 도식',
             'Roadmap diagram connecting Period 1 milestones to Period 2 shop and RemoteEvent upgrades'),
            ('1교시 완성 → 2교시 확장 로드맵',
             'Period 1 complete → Period 2 roadmap'),
        ),
        sources=['R-PLACE-FILE', 'R-TEST-MODE'],
        review='Stop 후 File → Save to File 로컬 저장 절차를 공식 Place files·Studio testing modes 문서와 대조했다.',
    ),
]

SECOND_HOUR = [
    dict(
        chapter(
            2,
            TOPICS[1],
            [
                ('RemoteEvent 양방향 통신(FireServer · FireClient)',
                 'Two-way RemoteEvent communication (FireServer and FireClient)'),
                ('서버 권한 검증과 점프·스피드 강화 유지',
                 'Server-authoritative checks and persistent jump/speed upgrades'),
                ('상점 UI·알림 배너 연결과 성장 루프 검증',
                 'Shop UI, result banners, and full growth-loop checks'),
            ],
        ),
        note=(
            '[맥락] 2교시에서는 RemoteEvent로 클라이언트 UI와 서버 로직을 연결해, '
            '코인으로 점프력과 이동속도를 강화하는 상점·업그레이드 시스템을 만듭니다.\n\n'
            '16:00~16:02 · 2교시 도입. 1교시에서 정상 완주로 코인이 쌓이기 시작했다. '
            '이제 모은 코인을 점프와 스피드 강화에 쓰도록 클라이언트 상점 UI와 서버 검증 로직을 연결한다.\n\n'
            '참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md'
        ),
    ),
    lecture_slide(
        'chapter-02-remote-flow',
        ('RemoteEvent 통신', 'RemoteEvent Networking'),
        ('FireServer 요청과 FireClient 알림 양방향 구조',
         'Two-way flow with FireServer and FireClient'),
        None,
        (
            '[맥락] 2일차에 만든 LocalScript의 UI 버튼 클릭만으로는 서버의 코인이나 캐릭터 능력을 안전하게 바꿀 수 없기 때문에, '
            'ReplicatedStorage에 둔 RemoteEvent로 클라이언트는 요청(FireServer)을 보내고 서버는 처리 결과(FireClient)를 돌려줍니다.\n\n'
            '16:02~16:06 · 개념 강의. RemoteEvent는 클라이언트와 서버 경계를 넘는 단방향 통신 채널이다. '
            '양쪽에서 모두 접근할 수 있는 ReplicatedStorage에 배치하며, 클라이언트가 FireServer("Jump")를 호출하면 '
            '서버의 OnServerEvent 첫 번째 인수로 요청한 player가 엔진에 의해 자동 전달된다는 점을 강조한다.\n\n'
            '이미지 출처: Roblox 공식 RemoteEvent 문서 기반 Client↔Server 양방향 통신 교육용 와이드 도식'
        ),
        image=artwork(
            'p2-remote-flow.jpg',
            ('클라이언트 LocalScript에서 BuyUpgrade:FireServer로 요청하고 서버가 NotifyClient:FireClient로 응답하는 양방향 통신 도식',
             'Wide diagram showing Client FireServer purchase request and Server FireClient notification response via RemoteEvent'),
        ),
        sources=['R-REMOTE-FINISH', 'R-REMOTE-FIRE-SERVER', 'R-CLIENT-SERVER'],
        review='ReplicatedStorage 배치, FireServer/OnServerEvent의 첫 인수 player 자동 전달, FireClient/OnClientEvent 단방향 알림을 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-server-authority',
        ('서버 권한 검증', 'Server Authority'),
        ('클라이언트 조작을 막는 서버 측 가격·잔액·적용 최종 판정',
         'Server-side price, balance, and payout validation'),
        points(
            (('클라이언트는 의도만 전송', 'Send intent only'),
             ('가격이나 잔액 대신 업그레이드 종류("Jump")만 전달',
              'Send only the upgrade key ("Jump"), never price or balance')),
            (('서버 4단계 최종 검증', 'Four-step server check'),
             ('입력 타입 · GameConfig 가격 조회 · 잔액 비교 · 차감',
              'Check input type, read GameConfig price, verify coins, deduct')),
            (('실패 시 즉시 거절 알림', 'Reject with clear feedback'),
             ('최대 단계이거나 코인이 부족하면 변경 없이 거절 알림 전송',
              'Leave stats unchanged and notify client on max level or low coins')),
        ),
        (
            '[맥락] 이때 클라이언트가 보낸 가격이나 잔액을 그대로 믿으면 조작에 취약해지므로, '
            '실제 가격 조회와 잔액 비교(Coins >= Price), 차감, 능력 적용은 반드시 서버가 최종 확인하고 실행해야 합니다.\n\n'
            '16:06~16:10 · 개념 설명. Roblox 보안의 제1원칙은 "클라이언트를 절대 신뢰하지 않는다(Never trust the client)"이다. '
            '클라이언트는 버튼 클릭이라는 의도만 알리고, 실제 가격 조회·잔액 확인·차감과 능력치 변경은 모두 서버가 판단해야 치트를 막을 수 있다.\n\n'
            '이미지 출처: Roblox 공식 Securing the client-server boundary 문서 기반 서버 권한 검증 비교 도식'
        ),
        image=artwork(
            'p2-server-authority.jpg',
            ('클라이언트가 가격을 직접 보내는 잘못된 방식과 서버가 4단계로 최종 검증하는 올바른 Server Authority 비교 도식',
             'Comparison diagram contrasting untrusted client price submission with four-step server-authoritative validation'),
            ('서버 권한 검증 · 공식 보안 문서 기준',
             'Server Authority · Roblox security docs'),
        ),
        sources=['R-CLIENT-SERVER-VALIDATION', 'R-REMOTE-FINISH', 'R-CLIENT-SERVER'],
        review='클라이언트 입력 타입 검증, 서버 기준 가격·잔액 확인, 의도와 결과 분리를 공식 Securing the client-server boundary 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-upgrade-tiers',
        ('능력 강화와 부활 유지', 'Upgrades and Respawn'),
        ('점프·스피드 단계 적용과 부활 시 CharacterAdded 유지',
         'Jump and speed tiers kept across CharacterAdded'),
        points(
            (('JumpHeight · WalkSpeed', 'JumpHeight and WalkSpeed'),
             ('UseJumpPower = false 설정 후 점프 높이·이동 속도 제어',
              'Set UseJumpPower = false to control exact JumpHeight and WalkSpeed')),
            (('단계별 성장 수치 관리', 'Tiered stat progression'),
             ('0~3단계 가격·점프·스피드 표를 GameConfig에서 일괄 관리',
              'Manage 0–3 tier prices, jump heights, and speeds in GameConfig')),
            (('2곳에서 능력 재적용', 'Apply in two places'),
             ('구매 직후 즉시 반영 + CharacterAdded 시 새 캐릭터 재적용',
              'Apply immediately on purchase and reapply on CharacterAdded')),
        ),
        (
            '[맥락] 점프 높이(JumpHeight)와 이동속도(WalkSpeed)의 단계별 가격과 목표 수치는 GameConfig에 정리해 두고, '
            '구매 직후 즉시 반영하는 동시에 CharacterAdded에서도 다시 적용해야 캐릭터가 떨어져 부활한 뒤에도 강화 효과가 그대로 남습니다.\n\n'
            '16:10~16:15 · 개념 설명. 캐릭터가 킬파트에 닿아 부활하면 엔진이 새 Humanoid를 기본값(높이 7.2, 속도 16)으로 생성한다. '
            '따라서 플레이어별 현재 강화 단계를 서버에 기록해 두고, 구매 직후와 CharacterAdded 두 곳에서 같은 applyStats 함수를 호출해야 부활 후에도 강화가 유지된다.\n\n'
            '이미지 출처: Humanoid 공식 속성(UseJumpPower·JumpHeight·WalkSpeed)과 수업용 0~3단계 성장 표 도식'
        ),
        image=artwork(
            'p2-upgrade-tiers.jpg',
            ('점프 높이와 이동 속도 0~3단계 가격·수치 표 및 구매 직후·CharacterAdded 2곳 재적용 구조 도식',
             'Table of jump and speed upgrade tiers (0–3) with immediate apply and CharacterAdded persistence'),
            ('능력 단계 설계 · Humanoid 공식 속성 기준',
             'Upgrade tiers · official Humanoid properties'),
        ),
        sources=['R-HUMANOID-MOVEMENT', 'R-CHARACTER-RESPAWN', 'R-MODULE-SCRIPT'],
        review='Humanoid.WalkSpeed(기본 16), UseJumpPower=false 시 JumpHeight(기본 7.2) 동작과 CharacterAdded 재생성을 공식 문서와 대조했다. 단계별 가격·수치는 수업 설계안이다.',
    ),
    lecture_slide(
        'chapter-02-practice-1',
        ('실습 ① Remotes와 설정', 'Practice ① Remotes & Config'),
        ('8분 · RemoteEvent 2종과 업그레이드 표 추가',
         '8 min · Add two RemoteEvents and upgrade table'),
        points(
            (('Remotes 폴더 구성', 'Create Remotes folder'),
             ('ReplicatedStorage 아래 Remotes → BuyUpgrade · NotifyClient 생성',
              'Add BuyUpgrade and NotifyClient inside ReplicatedStorage.Remotes')),
            (('GameConfig 표 확장', 'Extend GameConfig table'),
             ('Jump · Speed 각 0~3단계 Costs와 Values 배열 추가',
              'Add Costs and Values arrays for Jump and Speed tiers')),
            (('오타·구조 사전 점검', 'Check names and syntax'),
             ('대소문자(BuyUpgrade, NotifyClient)와 쉼표 오류 확인',
              'Verify exact RemoteEvent names and table commas')),
        ),
        (
            '[맥락] 이제 MyTowerDay3.rbxl을 열어 ReplicatedStorage에 Remotes 폴더와 BuyUpgrade·NotifyClient RemoteEvent를 만들고, '
            'GameConfig에 점프·스피드 단계별 가격과 능력치 표를 추가합니다.\n\n'
            '16:15~16:23 · 개인 실습 ① (8분). 1교시에 저장한 MyTowerDay3.rbxl에서 이어간다. '
            'RemoteEvent 이름이 한 글자라도 다르면 서버와 클라이언트가 서로 찾지 못하므로 Explorer에서 정확한 철자를 확인하게 한다.\n\n'
            '참고: 코드는 ReplicatedStorage.GameConfig에 추가하는 업그레이드 표 발췌.'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=38,
            label=('GameConfig · Upgrades 단계 표 추가', 'GameConfig · Upgrades tier table'),
            text=(
                'GameConfig.Upgrades = {\n'
                '    Jump = {\n'
                '        Costs = {10, 20, 40},\n'
                '        Values = {7.2, 9, 11, 13},\n'
                '    },\n'
                '    Speed = {\n'
                '        Costs = {10, 20, 40},\n'
                '        Values = {16, 20, 24, 28},\n'
                '    },\n'
                '}',
                'GameConfig.Upgrades = {\n'
                '    Jump = {\n'
                '        Costs = {10, 20, 40},\n'
                '        Values = {7.2, 9, 11, 13},\n'
                '    },\n'
                '    Speed = {\n'
                '        Costs = {10, 20, 40},\n'
                '        Values = {16, 20, 24, 28},\n'
                '    },\n'
                '}',
            ),
        ),
        sources=['R-REMOTE-FIRE-SERVER', 'R-MODULE-SCRIPT', 'R-LUAU-TABLES'],
        review='ReplicatedStorage 내 RemoteEvent 배치와 Luau 중첩 테이블 구조를 공식 문서와 대조했다. 가격·수치는 수업 설계 기준이다.',
    ),
    lecture_slide(
        'chapter-02-practice-2',
        ('실습 ② 서버 구매 검증', 'Practice ② Server Validation'),
        ('12분 · 잔액 검증·능력 적용·결과 알림 서버 구현',
         '12 min · Server checks, stats apply, and notify'),
        points(
            (('OnServerEvent 연결', 'Bind OnServerEvent'),
             ('ServerScriptService에 UpgradeServer Script 생성·연결',
              'Create UpgradeServer Script and connect OnServerEvent')),
            (('잔액 확인과 차감', 'Verify and deduct coins'),
             ('최대 단계·Coins.Value >= price 확인 후 차감 및 단계 +1',
              'Check max tier and Coins >= price, then deduct and increment tier')),
            (('적용·부활 유지·알림', 'Apply, persist, notify'),
             ('applyStats 즉시·부활 재적용과 FireClient 알림',
              'Call applyStats on buy and respawn, then FireClient')),
        ),
        (
            '[맥락] 다음으로 ServerScriptService에서 BuyUpgrade.OnServerEvent를 받아 최대 단계와 잔액을 확인한 뒤 코인을 차감하고, '
            '캐릭터 능력 적용과 부활 시 재적용, NotifyClient:FireClient 결과 알림까지 연결합니다.\n\n'
            '16:23~16:35 · 개인 실습 ② (12분). 코드의 분기 순서(허용 항목 확인 → 최대 단계 확인 → 잔액 부족 거절 → 차감·단계 갱신·적용·알림)를 '
            '칠판에 짚어 주며 작성하게 한다. 코인이 부족할 때 return으로 함수를 바로 빠져나오는 조기 반환(Early Return) 패턴을 강조한다.\n\n'
            '참고: 코드는 ServerScriptService.UpgradeServer 핵심 검증 발췌.'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=40,
            label=('UpgradeServer · OnServerEvent 검증 핵심', 'UpgradeServer · OnServerEvent validation'),
            text=(
                'buyEvent.OnServerEvent:Connect(function(player, kind)\n'
                '    local cfg = GameConfig.Upgrades[kind]\n'
                '    if not cfg then return end\n'
                '    local lv = levels[player][kind]\n'
                '    local price = cfg.Costs[lv + 1]\n'
                '    if not price then\n'
                '        return notify(player, false, "최대 단계")\n'
                '    end\n'
                '    local coins = player.leaderstats.Coins\n'
                '    if coins.Value < price then\n'
                '        return notify(player, false, "코인 부족")\n'
                '    end\n'
                '    coins.Value -= price\n'
                '    levels[player][kind] = lv + 1\n'
                '    applyStats(player, player.Character)\n'
                '    notify(player, true, kind .. " Lv." .. (lv + 1))\n'
                'end)',
                'buyEvent.OnServerEvent:Connect(function(player, kind)\n'
                '    local cfg = GameConfig.Upgrades[kind]\n'
                '    if not cfg then return end\n'
                '    local lv = levels[player][kind]\n'
                '    local price = cfg.Costs[lv + 1]\n'
                '    if not price then\n'
                '        return notify(player, false, "Max tier")\n'
                '    end\n'
                '    local coins = player.leaderstats.Coins\n'
                '    if coins.Value < price then\n'
                '        return notify(player, false, "Low coins")\n'
                '    end\n'
                '    coins.Value -= price\n'
                '    levels[player][kind] = lv + 1\n'
                '    applyStats(player, player.Character)\n'
                '    notify(player, true, kind .. " Lv." .. (lv + 1))\n'
                'end)',
            ),
        ),
        sources=['R-REMOTE-FIRE-SERVER', 'R-CLIENT-SERVER-VALIDATION', 'R-HUMANOID-MOVEMENT', 'R-CHARACTER-RESPAWN'],
        review='OnServerEvent의 첫 인수 player, 서버 측 조건 검증, FireClient 응답과 Humanoid 적용 패턴을 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-practice-3',
        ('실습 ③ 상점 UI와 배너', 'Practice ③ Shop UI & Banner'),
        ('12분 · 상점 구매 버튼과 결과 알림 배너 연결',
         '12 min · Wire shop buttons and result banner'),
        points(
            (('상점 패널·버튼 배치', 'Build shop frame & buttons'),
             ('2일차 ScreenGui에 ShopBtn · ShopFrame · 점프/스피드 버튼 추가',
              'Add ShopBtn, ShopFrame, and Jump/Speed buttons to ScreenGui')),
            (('클릭 시 FireServer 전송', 'Send FireServer on click'),
             ('각 버튼 Activated에서 BuyUpgrade:FireServer("Jump"|"Speed")',
              'Fire BuyUpgrade:FireServer("Jump" or "Speed") on Activated')),
            (('OnClientEvent 배너 표시', 'Show OnClientEvent banner'),
             ('서버 결과 수신 시 상단 알림 배너 2초 표시 후 숨김',
              'Display top notification banner for 2 seconds on server reply')),
        ),
        (
            '[맥락] 이어서 2일차 ScreenGui에 상점 열기·닫기 버튼과 점프·스피드 구매 버튼을 추가하고, '
            'LocalScript에서 FireServer 구매 요청과 NotifyClient.OnClientEvent 결과 배너 표시를 연결합니다.\n\n'
            '16:35~16:47 · 개인 실습 ③ (12분). ShopFrame의 초기 Visible은 false로 두고 ShopBtn.Activated에서 '
            'ShopFrame.Visible = not ShopFrame.Visible로 토글한다. 상단 알림 배너는 성공(초록)과 부족(주황/빨강)의 배경색을 달리하면 피드백이 한눈에 읽힌다.\n\n'
            '이미지 출처: 2일차 HUD 위에 상점 패널(ShopFrame)과 결과 알림 배너를 배치한 실습 ③ UI 구성도'
        ),
        image=artwork(
            'p2-shop-ui.jpg',
            ('상단 HUD, 상점 열기 버튼, 결과 알림 배너와 중앙 점프·스피드 업그레이드 상점 패널이 배치된 화면 구성도',
             'ScreenGui layout showing live HUD, Shop toggle button, top notification banner, and Jump/Speed upgrade cards'),
            ('실습 ③ 상점 UI 구성도 · 12분 개인 실습',
             'Practice ③ shop UI layout · 12-min hands-on'),
        ),
        sources=['R-UI-SCREENGUI', 'R-UI-BUTTONS', 'R-REMOTE-FIRE-SERVER'],
        review='ScreenGui 구성, GuiButton.Activated 크로스플랫폼 입력, RemoteEvent FireServer/OnClientEvent 연동을 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-practice-4',
        ('실습 ④ 성장 루프 검증', 'Practice ④ Growth Loop Check'),
        ('8분 · 부족 거절·완주·구매·체감·사망 유지 5단계 확인',
         '8 min · Verify reject, clear, buy, feel, respawn'),
        points(
            (('부족 거절 → 완주 획득', 'Reject then earn coins'),
             ('0코인 구매 시 거절 배너 확인 · 타워 완주로 10코인 확보',
              'Confirm low-coin rejection at 0, then clear tower for 10 coins')),
            (('구매 적용과 점프 체감', 'Buy and feel the boost'),
             ('점프 1단계 구매(10→0) · 높아진 점프(높이 9) 직접 확인',
              'Buy Jump Lv.1 (10→0) and test the higher jump (height 9)')),
            (('킬파트 사망 후 유지', 'Survive kill-part death'),
             ('2일차 킬파트로 사망·부활 뒤에도 강화 상태 유지 확인',
              'Verify jump upgrade remains active after dying on a kill part')),
        ),
        (
            '[맥락] 모든 연결이 끝나면 한 번의 플레이 테스트 안에서 잔액 부족 거절부터 정상 완주로 코인 모으기, '
            '업그레이드 구매, 점프·스피드 체감, 킬파트 사망 후 능력 유지까지 전 구간을 확인합니다.\n\n'
            '16:47~16:55 · 통합 검증 (8분). 5단계 중 가장 놓치기 쉬운 5번(킬파트 사망 후 강화 유지)을 꼭 확인하게 한다. '
            '부활 후 점프가 7.2로 되돌아갔다면 ServerScript의 CharacterAdded 안에서 applyStats를 호출하고 있는지 점검한다.\n\n'
            '이미지 출처: 한 번의 Test 세션에서 점검할 5단계 성장 루프 검증 시나리오 표'
        ),
        image=artwork(
            'p2-growth-check.jpg',
            ('잔액 부족 거절, 정상 완주 보상, 업그레이드 구매, 강화 효과 체감, 사망 후 유지의 5단계 검증 시나리오 도식',
             'Five-step verification checklist from low-coin rejection through clear, purchase, feel, and post-death persistence'),
            ('실습 ④ 5단계 성장 루프 검증 · 8분',
             'Practice ④ 5-step growth check · 8 min'),
        ),
        sources=['R-TEST-MODE', 'R-HUMANOID-MOVEMENT', 'R-CHARACTER-RESPAWN', 'R-STUDIO-OUTPUT'],
        review='단일 Test 세션에서의 상호작용 검증, Humanoid 속성 변화, CharacterAdded 재적용과 Output 점검을 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-handoff',
        ('2교시 정리와 저장', 'Period 2 Wrap-Up'),
        ('5분 · MyTowerDay3.rbxl 저장과 3교시 폴리싱 예고',
         '5 min · Save MyTowerDay3.rbxl and preview polish'),
        points(
            (('성장 루프 완성 점검', 'Confirm growth loop'),
             ('RemoteEvent 통신 · 서버 검증 · 점프/스피드 강화 유지 완료',
              'RemoteEvent, server checks, and persistent upgrades complete')),
            (('MyTowerDay3.rbxl 저장', 'Save MyTowerDay3.rbxl'),
             ('Stop 후 File → Save to File로 2교시 작업본 덮어쓰기 저장',
              'Press Stop, then File → Save to File to update MyTowerDay3.rbxl')),
            (('3교시 핵심 질문', 'Question for Period 3'),
             ('동작하는 게임에 소리·이펙트·분위기를 더해 완성도를 높이는 법은?',
              'How do sound, VFX, and lighting elevate a working game?')),
        ),
        (
            '[맥락] 이렇게 보상과 성장이 맞물린 결과를 MyTowerDay3.rbxl에 저장하고, '
            '잘 동작하는 시스템을 플레이하고 싶은 게임으로 끌어올릴 3교시 사운드·연출 폴리싱으로 넘어갑니다.\n\n'
            '16:55~16:57 · 정리 및 저장. 16:57~17:00 · 짧은 휴식 후 3교시 사운드·파티클·TweenService·조명·QA로 마무리한다.\n\n'
            '이미지 출처: 2교시 완성 항목과 3교시 폴리싱 계획을 연결한 교육용 로드맵 도식\n'
            '참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md'
        ),
        image=artwork(
            'p2-handoff-p3.jpg',
            ('2교시 완료 항목(RemoteEvent, 서버 검증, 점프/스피드 강화, 상점 UI)에서 3교시 예고(Sound, ParticleEmitter, TweenService, Lighting, 6대 QA)로 이어지는 도식',
             'Roadmap diagram linking Period 2 upgrades to Period 3 sound, VFX, lighting, and QA'),
            ('2교시 완성 → 3교시 폴리싱 로드맵',
             'Period 2 complete → Period 3 roadmap'),
        ),
        sources=['R-PLACE-FILE', 'R-TEST-MODE'],
        review='Stop 후 로컬 저장 절차를 공식 Place files·Studio testing modes 문서와 대조했다.',
    ),
]

THIRD_HOUR = [
    dict(
        chapter(
            3,
            TOPICS[2],
            [
                ('Game Feel 3요소와 사운드·파티클·TweenService 연출',
                 'Game Feel feedback with Sound, ParticleEmitter, and TweenService'),
                ('Lighting · Sky · Atmosphere 타워 테마 분위기 마감',
                 'Finishing tower atmosphere with Lighting, Sky, and Atmosphere'),
                ('6대 QA 체크리스트 검증과 MyTowerDay3.rbxl 완성',
                 'Six-point QA checklist and final MyTowerDay3.rbxl build'),
            ],
        ),
        note=(
            '[맥락] 3교시에서는 사운드·파티클·부드러운 애니메이션·조명 연출로 게임의 손맛(Game Feel)을 높이고, '
            '전체 플레이 QA를 거쳐 완성본 MyTowerDay3.rbxl을 마무리합니다.\n\n'
            '17:00~17:02 · 3교시 도입. 1·2교시로 진행·보상·강화 시스템이 모두 완성되었다. '
            '마지막 교시에서는 소리·이펙트·모션·분위기를 입혀 플레이하고 싶은 게임으로 마감하고 6대 QA로 완성도를 점검한다.\n\n'
            '참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md'
        ),
    ),
    lecture_slide(
        'chapter-03-game-feel',
        ('Game Feel 3요소', 'Three Pillars of Game Feel'),
        ('청각·시각·움직임 피드백이 만드는 게임의 손맛과 몰입감',
         'Audio, visual, and motion feedback that elevate game feel'),
        None,
        (
            '[맥락] 같은 점프와 완주라도 청각(BGM·효과음), 시각(파티클·색 변화), 움직임(TweenService 모션) 피드백이 어우러지면 '
            '플레이어의 몰입감과 성취감이 크게 달라집니다.\n\n'
            '17:02~17:06 · 개념 강의. 게임 개발에서는 시스템이 동작하는 단계에서 한 발 더 나아가 즉각적 감각 피드백을 입히는 과정을 '
            '폴리싱(Polishing) 또는 Game Feel 설계라고 부른다. 체크포인트·상점 구매·정상 완주 세 순간에 소리·이펙트·모션을 짝짓는 것만으로도 '
            '게임의 완성도가 눈에 띄게 달라진다.\n\n'
            '이미지 출처: Game Feel 3요소와 타워 이벤트별 피드백 매핑을 정리한 교육용 와이드 도식\n'
            '참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md'
        ),
        image=artwork(
            'p3-game-feel.jpg',
            ('청각(Sound), 시각(ParticleEmitter), 움직임(TweenService) 3요소와 체크포인트·상점·완주 이벤트 매핑 표',
             'Wide diagram mapping audio, visual, and motion feedback pillars to checkpoint, shop, and summit events'),
        ),
    ),
    lecture_slide(
        'chapter-03-sound-scope',
        ('사운드 배치와 재생 범위', 'Sound Placement and Scope'),
        ('개인·BGM 사운드와 BasePart 3D 공간음의 차이',
         'Personal 2D BGM and UI audio vs 3D positional part audio'),
        points(
            (('2D 개인 · BGM 사운드', '2D personal and BGM'),
             ('SoundService · LocalScript 재생 시 거리 무관 균일 출력',
              'Plays at even volume in SoundService or LocalScript')),
            (('3D 공간음 (BasePart)', '3D positional audio'),
             ('Part 자식으로 배치 시 거리에 따라 볼륨 자동 감쇠',
              'Volume rolls off by distance when parented to a BasePart')),
            (('핵심 속성 4종', 'Four core properties'),
             ('SoundId · Volume · Looped 설정 후 :Play()로 재생',
              'Configure SoundId, Volume, Looped, then call :Play()')),
        ),
        (
            '[맥락] SoundService나 LocalScript에서 재생하는 효과음은 해당 플레이어에게만 깔끔하게 들리고, '
            'Workspace 파트 안에 둔 사운드는 거리에 따라 크기가 달라지는 3D 공간음으로 동작합니다.\n\n'
            '17:06~17:10 · 개념 설명. 상점 구매음이나 체크포인트 알림음을 Workspace에 두면 다른 플레이어가 구매할 때도 소리가 들릴 수 있다. '
            '배경음악과 개인 알림음은 SoundService·LocalScript에서 재생하고, 부스트 패드처럼 현장에서 울리는 소리만 BasePart 자식으로 구분한다.\n\n'
            '이미지 출처: Roblox 공식 Sound 문서 기반 2D 사운드와 3D 위치 기반 오디오 비교 도식'
        ),
        image=artwork(
            'p3-sound-scope.jpg',
            ('SoundService 2D 사운드와 BasePart 3D 공간음 비교 및 SoundId·Volume·Looped·Play 핵심 속성 도식',
             'Comparison of 2D SoundService audio and 3D BasePart positional audio with four core Sound properties'),
            ('사운드 재생 범위 · 공식 Sound 문서 기준',
             'Sound scope · official Sound docs'),
        ),
        sources=['R-SOUND-AUDIO'],
        review='BasePart 자식의 3D 위치 기반 오디오 감쇠, SoundService 전역/2D 재생, SoundId·Volume·Looped·Play를 공식 Sound 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-03-vfx-tween',
        ('파티클과 Tween 연출', 'Particles and Tween Motion'),
        ('ParticleEmitter 폭죽과 TweenService 모션',
         'ParticleEmitter bursts and smooth TweenService motion'),
        points(
            (('Emit(count) 즉시 방출', 'Instant burst with Emit'),
             ('Enabled = false로 두고 완주 순간 Emit(40)으로 폭죽 연출',
              'Keep Enabled false and call Emit(40) on summit clear')),
            (('TweenService 3요소', 'Three TweenService inputs'),
             ('대상 객체 · TweenInfo(시간·곡선) · 목표 속성 테이블',
              'Target instance, TweenInfo timing, and goal properties')),
            (('UI·발판 공통 활용', 'Shared for UI and parts'),
             ('배너 등장·퇴장(Position)과 왕복 발판(CFrame)에 동일 적용',
              'Animate banner Position and moving platform CFrame alike')),
        ),
        (
            '[맥락] ParticleEmitter로 체크포인트와 정상 완주에 축하 폭죽을 터뜨리고, '
            'TweenService를 사용하면 코드 몇 줄만으로 부드럽게 움직이는 발판이나 자연스러운 알림 배너를 만들 수 있습니다.\n\n'
            '17:10~17:14 · 개념 설명. ParticleEmitter의 Enabled를 켜 두면 계속 뿜어져 나오지만, '
            'Enabled=false 상태에서 emitter:Emit(40)을 호출하면 정상 완주 순간에만 딱 40개의 폭죽이 터진다. '
            'TweenService는 반복문으로 좌표를 쪼개 옮길 필요 없이 목표 속성만 넘기면 엔진이 부드럽게 보간해 준다.\n\n'
            '참고: 코드는 TweenService로 발판을 왕복 이동시키는 핵심 발췌.'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=38,
            label=('TweenService · 부드러운 왕복 이동 발판', 'TweenService · smooth moving platform'),
            text=(
                'local TweenService = game:GetService("TweenService")\n'
                'local info = TweenInfo.new(\n'
                '    2,\n'
                '    Enum.EasingStyle.Sine,\n'
                '    Enum.EasingDirection.InOut,\n'
                '    -1,\n'
                '    true\n'
                ')\n'
                'local goal = { Position = pad.Position + Vector3.new(12, 0, 0) }\n'
                'TweenService:Create(pad, info, goal):Play()',
                'local TweenService = game:GetService("TweenService")\n'
                'local info = TweenInfo.new(\n'
                '    2,\n'
                '    Enum.EasingStyle.Sine,\n'
                '    Enum.EasingDirection.InOut,\n'
                '    -1,\n'
                '    true\n'
                ')\n'
                'local goal = { Position = pad.Position + Vector3.new(12, 0, 0) }\n'
                'TweenService:Create(pad, info, goal):Play()',
            ),
        ),
        sources=['R-PARTICLE-EMITTER', 'R-TWEEN-SERVICE'],
        review='ParticleEmitter.Emit과 Enabled 동작, TweenService:Create 및 TweenInfo 매개변수를 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-03-lighting-themes',
        ('조명과 분위기 마감', 'Lighting and Atmosphere'),
        ('Lighting과 Sky · Atmosphere 타워 테마 연출',
         'Crafting tower themes with Lighting, Sky, and Atmosphere'),
        points(
            (('시간대와 밝기 조합', 'Time and brightness'),
             ('ClockTime · Brightness 조정만으로 낮·노을·야경 전환',
              'Switch day, sunset, or night via ClockTime and Brightness')),
            (('Sky · Atmosphere 보강', 'Sky and Atmosphere depth'),
             ('Lighting 아래 Sky(하늘) · Atmosphere(원경 안개) 추가',
              'Add Sky and Atmosphere under Lighting for depth')),
            (('발판 가독성 우선 원칙', 'Prioritize jump readability'),
             ('어두운 테마일수록 발판 경계와 Neon 대비를 반드시 확인',
              'Check pad edges and Neon contrast in darker themes')),
        ),
        (
            '[맥락] Lighting의 ClockTime·Brightness와 Sky·Atmosphere를 타워 테마에 맞게 조정하면, '
            '같은 블록 맵도 낮·노을·야경 등 뚜렷한 개성을 가진 월드로 완성됩니다.\n\n'
            '17:14~17:17 · 개념 설명. 분위기가 멋져도 발판 간격이 어두워 보이지 않으면 플레이가 불편해진다. '
            '맑은 낮·황혼 노을·네온 야경 중 타워 콘셉트에 맞는 테마를 고르되, Play 시점에서 다음 발판이 또렷하게 보이는지 꼭 확인한다.\n\n'
            '이미지 출처: Lighting·Sky·Atmosphere 조합별 3종 타워 테마 프리셋 비교 도식'
        ),
        image=artwork(
            'p3-lighting-themes.jpg',
            ('맑은 낮(ClockTime 13.5), 황혼 노을(17.8), 네온 야경(21.5) 3가지 타워 테마와 핵심 Lighting 속성 비교 도식',
             'Three tower lighting themes comparing daytime, sunset, and neon night with ClockTime and Atmosphere settings'),
            ('타워 테마 프리셋 · 공식 Lighting 문서 기준',
             'Tower lighting presets · official Lighting docs'),
        ),
        sources=['R-GLOBAL-LIGHT', 'R-SKY-ATMOSPHERE'],
        review='Lighting.ClockTime·Brightness와 Sky·Atmosphere 구성 방법을 공식 Global lighting·Atmospheric effects 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-03-practice-1',
        ('실습 ① 사운드와 파티클', 'Practice ① Audio & VFX'),
        ('12분 · BGM·이벤트 효과음과 정상 폭죽 파티클 연결',
         '12 min · Add BGM, event SFX, and summit particle burst'),
        points(
            (('SoundService 오디오 배치', 'Place audio in SoundService'),
             ('BGM(Looped) · CheckpointSFX · BuySFX · ClearSFX 추가',
              'Add looped BGM plus Checkpoint, Buy, and Clear SFX')),
            (('정상 폭죽 파티클 추가', 'Add summit ParticleEmitter'),
             ('Finish 아래 ClearParticles 배치 · Enabled = false 설정',
              'Put ClearParticles under Finish with Enabled set to false')),
            (('이벤트별 재생 연결', 'Trigger on each event'),
             ('입장 BGM · Stage 변경 · 구매 성공 · 완주 Emit(40) 확인',
              'Verify BGM on join, stage/buy SFX, and Emit(40) on clear')),
        ),
        (
            '[맥락] 이제 타워 BGM과 체크포인트·구매 성공·정상 완주 효과음을 연결하고, '
            '정상 패드에 ParticleEmitter 축하 연출을 추가해 이벤트마다 즉각적인 피드백이 오는지 확인합니다.\n\n'
            '17:17~17:29 · 개인 실습 ① (12분). Toolbox의 Audio 탭에서 무료 오디오 Asset ID를 골라 SoundId에 붙여 넣는다. '
            'BGM Volume은 효과음을 가리지 않도록 0.3~0.4 수준으로 낮추고, 정상 Finish 완주 시 ClearSFX:Play()와 ClearParticles:Emit(40)이 '
            '동시에 터지는지 Test로 확인한다.\n\n'
            '이미지 출처: 실습 ① SoundService 오디오 4종 및 Finish ParticleEmitter 배치·트리거 안내 도식'
        ),
        image=artwork(
            'p3-practice-audio-vfx.jpg',
            ('SoundService 아래 BGM·효과음 3종과 Finish 아래 ClearParticles 배치 및 이벤트별 재생 트리거 안내 도식',
             'Guide diagram for SoundService audio objects, Finish ClearParticles, and event playback triggers'),
            ('실습 ① 오디오·파티클 구성도 · 12분',
             'Practice ① audio and VFX map · 12 min'),
        ),
        sources=['R-SOUND-AUDIO', 'R-PARTICLE-EMITTER', 'R-TEST-MODE'],
        review='SoundService 내 Sound 배치, Looped/Volume 설정, ParticleEmitter:Emit(40) 호출을 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-03-practice-2',
        ('실습 ② Tween과 조명 마감', 'Practice ② Tween & Theme'),
        ('10분 · 배너·발판 Tween 연출과 타워 조명 테마 마감',
         '10 min · Tween banner/platform and finish lighting theme'),
        points(
            (('알림 배너 Tween 적용', 'Tween result banner'),
             ('2교시 알림 배너에 부드러운 슬라이드 등장·퇴장 연결',
              'Animate Period 2 result banner with smooth slide in/out')),
            (('선택 · 왕복 발판 1종', 'Optional · moving platform'),
             ('여유 시 TweenInfo(-1, true)로 왕복 발판 1개 추가',
              'Optionally add one looping platform using TweenInfo(-1, true)')),
            (('Lighting 테마 마감', 'Finish Lighting theme'),
             ('ClockTime · Sky · Atmosphere 설정 후 발판 시야 확인',
              'Tune ClockTime, Sky, and Atmosphere, then check view')),
        ),
        (
            '[맥락] 다음으로 알림 배너의 부드러운 등장·퇴장(또는 왕복 이동 발판 1종)에 TweenService를 적용하고, '
            'Lighting과 Sky로 나만의 타워 분위기를 마감합니다.\n\n'
            '17:29~17:39 · 개인 실습 ② (10분). 2교시 알림 배너가 뚝 끊기며 나타나던 부분을 TweenService로 0.25초 만에 '
            '위에서 아래로 내려오게 바꾸면 UI 완성도가 확연히 올라간다. 조명 테마를 바꾼 뒤에는 반드시 Play로 들어가 발판 시야를 확인한다.\n\n'
            '참고: 코드는 알림 배너의 부드러운 등장·퇴장 Tween LocalScript 발췌.'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=38,
            label=('Banner LocalScript · TweenService 등장·퇴장', 'Banner LocalScript · Tween slide in/out'),
            text=(
                'local TS = game:GetService("TweenService")\n'
                'local info = TweenInfo.new(0.25, Enum.EasingStyle.Quad)\n'
                'local showPos = UDim2.new(0.5, 0, 0.06, 0)\n'
                'local hidePos = UDim2.new(0.5, 0, -0.1, 0)\n\n'
                'local function showBanner(msg)\n'
                '    banner.Text = msg\n'
                '    TS:Create(banner, info, { Position = showPos }):Play()\n'
                '    task.wait(2)\n'
                '    TS:Create(banner, info, { Position = hidePos }):Play()\n'
                'end',
                'local TS = game:GetService("TweenService")\n'
                'local info = TweenInfo.new(0.25, Enum.EasingStyle.Quad)\n'
                'local showPos = UDim2.new(0.5, 0, 0.06, 0)\n'
                'local hidePos = UDim2.new(0.5, 0, -0.1, 0)\n\n'
                'local function showBanner(msg)\n'
                '    banner.Text = msg\n'
                '    TS:Create(banner, info, { Position = showPos }):Play()\n'
                '    task.wait(2)\n'
                '    TS:Create(banner, info, { Position = hidePos }):Play()\n'
                'end',
            ),
        ),
        sources=['R-TWEEN-SERVICE', 'R-UI-UDIM2', 'R-GLOBAL-LIGHT', 'R-SKY-ATMOSPHERE'],
        review='TweenService:Create로 UDim2 Position을 보간하는 패턴과 Lighting/Sky 조정 절차를 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-03-practice-3',
        ('실습 ③ 6대 QA 체크리스트', 'Practice ③ Six-Point QA'),
        ('13분 · 입장·기믹·보상·상점·부활·UI 비율 최종 검증',
         '13 min · Final QA for loop, shop, respawn, and UI scale'),
        points(
            (('진행·보상·상점 점검', 'Verify loop and shop'),
             ('입장 초기화 · 체크포인트 부활 · 완주 1회 지급 · 상점 검증',
              'Check join state, respawn, single payout, and shop rules')),
            (('사망 후 강화 유지 확인', 'Check post-death stats'),
             ('강화 후 킬파트 사망·부활해도 점프·스피드 유지 여부 확인',
              'Confirm jump and speed upgrades survive kill-part respawn')),
            (('UI Scale 해상도 점검', 'Inspect UI Scale'),
             ('UDim2 Scale 비율과 Device Emulator 화면 겹침·잘림 수정',
              'Check UDim2 Scale and Device Emulator for UI overlap')),
        ),
        (
            '[맥락] 마지막으로 처음 입장부터 기믹·체크포인트·완주 보상·상점 구매·사망 후 능력 유지·UI 화면 비율(Scale)까지 '
            '6대 QA 항목을 실제 플레이로 점검하고 발견한 오류를 수정합니다.\n\n'
            '17:39~17:52 · 최종 QA 및 버그 수정 (13분). 개발자 본인이 아니라 처음 접속한 플레이어 시선으로 1~6번을 순서대로 밟아 본다. '
            '특히 UI를 Offset 픽셀로만 배치하면 작은 노트북이나 모바일 화면에서 버튼이 화면 밖으로 잘리므로 Scale 비율과 Device Emulator 확인을 강조한다.\n\n'
            '이미지 출처: 완성 게임 품질 점검용 6대 QA 체크리스트 교육용 도식'
        ),
        image=artwork(
            'p3-qa-checklist.jpg',
            ('신규 입장, 기믹·체크포인트, 정상 완주·중복 방지, 상점 검증, 사망 후 유지, UI Scale 대응 6대 QA 체크리스트',
             'Six-point QA checklist covering join state, checkpoints, finish anti-repeat, shop validation, respawn persistence, and UI scale'),
            ('실습 ③ 6대 QA 체크리스트 · 13분',
             'Practice ③ six-point QA · 13 min'),
        ),
        sources=['R-TEST-MODE', 'R-STUDIO-OUTPUT', 'R-UI-UDIM2'],
        review='Studio Test·Output 점검 및 UDim2 Scale 기반 반응형 UI 기준을 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-03-handoff',
        ('3일차 완성과 4일차 로드맵', 'Day 3 Complete & Day 4'),
        ('5분 · MyTowerDay3.rbxl 최종 저장과 4일차 출시 예고',
         '5 min · Save final MyTowerDay3.rbxl and preview Day 4'),
        points(
            (('하나의 게임 완성', 'One complete game'),
             ('진행·보상·통신·강화·사운드·연출·QA까지 타워 게임 완성',
              'Progression, upgrades, audio, VFX, lighting, and QA done')),
            (('MyTowerDay3.rbxl 최종 저장', 'Save final Day 3 file'),
             ('Stop 후 File → Save to File로 최종 완성본 안전 보관',
              'Press Stop, then File → Save to File to keep final build')),
            (('4일차 출시·운영 예고', 'Day 4 launch preview'),
             ('DataStoreService 영구 저장 · 2인 검증 · 게시·수익·운영 연결',
              'Next: DataStore saves, 2-client test, publish, and LiveOps')),
        ),
        (
            '[맥락] 모든 점검을 마친 완성본 MyTowerDay3.rbxl을 저장하고, '
            '4일차에는 DataStoreService 영구 저장·2인 멀티플레이 검증·Roblox 출시와 운영으로 이어짐을 확인합니다.\n\n'
            '17:52~17:56 · 최종 저장 및 회고. 1일차 빈 80×80 타워에서 시작해 3일 만에 하나의 완성된 게임을 만든 성취를 격려한다. '
            '17:56~18:00 · 저장 위치 확인 및 4일차(영구 저장·멀티플레이·대시보드 공개·판매·운영) 안내 후 퇴실.\n\n'
            '이미지 출처: 3일차 완성 항목과 4일차 출시·운영 로드맵을 연결한 교육용 도식\n'
            '참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md'
        ),
        image=artwork(
            'p3-day3-to-day4.jpg',
            ('3일차 완료 항목(1~3교시 및 6대 QA)에서 4일차 출시·운영(DataStore, 2인 검증, 대시보드 공개·판매, Analytics·2단계)으로 이어지는 로드맵 도식',
             'Roadmap connecting Day 3 completed tower game to Day 4 DataStore, multiplayer, publishing, and LiveOps'),
            ('3일차 완성 → 4일차 출시·운영 로드맵',
             'Day 3 complete → Day 4 launch roadmap'),
        ),
        sources=['R-PLACE-FILE', 'R-TEST-MODE'],
        review='Stop 후 최종 로컬 파일 저장 절차를 공식 Place files·Studio testing modes 문서와 대조했다.',
    ),
]

NOTE_GROUPS = [
    ('first-hour-notes.md', '3회차 1교시 강사 노트',
     '15:00~16:00 · 도입 2분 · 핵심 개념 15분 · Studio 실습 35분 · 정리·저장 3분 · 휴식 5분', FIRST_HOUR),
    ('second-hour-notes.md', '3회차 2교시 강사 노트',
     '16:00~17:00 · 도입 2분 · 핵심 개념 13분 · Studio 실습 40분 · 정리·휴식 5분', SECOND_HOUR),
    ('third-hour-notes.md', '3회차 3교시 강사 노트',
     '17:00~18:00 · 도입 2분 · 핵심 개념 15분 · Studio 실습·QA 35분 · 정리·퇴실 8분', THIRD_HOUR),
]

SLIDES = [
    *FIRST_HOUR,
    *SECOND_HOUR,
    *THIRD_HOUR,
]
