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
    ('상점과 능력 강화 구현을 위한 원격 통신', 'Remote Networking for Shop and Upgrades'),
    ('사운드·연출', 'Sound and Polish'),
]

FIRST_HOUR = [
    dict(
        chapter(
            1,
            TOPICS[0],
            [
                ('코어 게임 루프와 leaderstats · GameConfig 구성',
                 'Core game loop, leaderstats, and GameConfig setup'),
                ('CFrame·Vector3 이해, 체크포인트·정상 완주 구현',
                 'CFrame/Vector3 basics, checkpoints, and summit finish'),
                ('HUD 실시간 연동 검증과 MyTowerDay3.rbxl 저장',
                 'Live HUD updates and saving MyTowerDay3.rbxl'),
            ],
        ),
        note=(
            '[맥락] 1교시에서는 2일차 타워 맵에 코어 게임 루프의 뼈대인 진행 기록(leaderstats), 체크포인트, '
            '정상 완주 보상을 구현해, 도전·진행·완주·재도전이 자연스럽게 이어지는 게임 구조를 완성합니다.\n\n'
            '15:00~15:02 · 1교시 도입. 2일차에는 80×80 타워 맵에 킬파트·사라지는 발판·부스트 패드와 화면 HUD를 붙였다. '
            '3일차 1교시에서는 이 타워에 진행 기록·체크포인트·정상 완주 보상을 연결해 실제 게임의 뼈대를 완성한다.\n\n'
            '참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md'
        ),
    ),
    lecture_slide(
        'chapter-01-core-loop',
        ('코어 게임 루프', 'Core Game Loop'),
        ('상호작용·반복 행동·진행 엔진이 순환하는 게임의 기본 구조',
         'Repeating cycle of interaction, core actions, and progression'),
        points(
            (('분 단위 상호작용 (Explore)', 'Minute-to-minute (Explore)'),
             ('장르의 기본 플레이 · 타워 발판 점프와 체크포인트 진행',
              'Genre baseline play · jumping pads and reaching checkpoints')),
            (('핵심 반복 행동 (Fight)', 'Repeated actions (Fight)'),
             ('게임을 정의하는 행동 · 기믹 극복과 정상 완주·코인 획득',
              'Defining core mechanic · beating gimmicks and summit clear')),
            (('진행 엔진 (Upgrade)', 'Progression engine (Upgrade)'),
             ('반복 동기를 만드는 성장 · 점프·스피드 강화 후 재도전',
              'System driving players forward · upgrade stats and retry')),
        ),
        (
            '[맥락] 2일차에 기믹과 HUD를 붙여 타워가 살아 움직이게 만들었지만, 로블록스 공식 가이드가 정의하듯 '
            '분 단위 상호작용(Explore)·핵심 반복 행동(Fight)·진행 엔진(Upgrade)이 순환하는 코어 게임 루프가 갖춰져야 '
            '비로소 하나의 게임이 됩니다.\n\n'
            '15:02~15:05 · 개념 강의. Roblox 공식 Core loops 문서는 코어 루프를 ① 분 단위 상호작용(Explore) '
            '② 가장 반복되는 핵심 행동(Fight) ③ 진행 엔진(Upgrade) 세 단계로 정의한다. '
            '진행 엔진이 빠지면 게임이 금세 단조로워지므로, 1교시에서는 진행·완주·보상의 뼈대를 만들고 '
            '2교시에서 Upgrade(능력 강화)로 순환을 완성한다.\n\n'
            '이미지 출처: Roblox Creator Hub 공식 Core loops 문서 도식(core-loops3.png, 2026-12-10 확인)'
        ),
        image=artwork(
            'core-loops-official.jpg',
            ('EXPLORE, FIGHT, UPGRADE 세 원이 순환 화살표로 연결된 Roblox 공식 코어 루프 도식',
             'Official Roblox Core loops diagram connecting EXPLORE, FIGHT, and UPGRADE in a cycle'),
        ),
        sources=['R-CORE-LOOPS'],
        review='Roblox 공식 Core loops 문서의 3단계 정의(Minute to minute interaction, Most repeated set of actions, Progression engine)와 공식 도식(core-loops3.png)을 원문 대조했다. 타워 게임 매핑은 수업 설계다.',
    ),
    lecture_slide(
        'chapter-01-tower-blueprint',
        ('타워 게임 코어 루프', 'Tower Game Core Loop'),
        ('타워 코어 루프를 완성하는 4가지 핵심 요소',
         'Four core building blocks to complete the tower loop'),
        None,
        (
            '[맥락] 이 3단계 코어 루프를 우리 타워 게임에 적용하려면 ① 기록 그릇과 규칙(leaderstats·GameConfig), '
            '② 진행과 부활 복귀(체크포인트), ③ 완주 보상과 귀환(Finish), ④ 상점과 능력 강화(2교시 Upgrade) '
            '네 가지 기능을 순서대로 만들어야 합니다.\n\n'
            '15:05~15:07 · 설계도 제시. 공식 이론에서 곧장 코드로 뛰지 않고, 오늘 1·2교시에 걸쳐 만들 4가지 기능의 지도를 먼저 펼쳐 보여 준다. '
            '1교시에서는 ①→②→③ 순서로 진행·보상 뼈대를 완성하고, 2교시에서 ④ 상점·능력 강화로 코어 루프를 완성한다. '
            '바로 다음 장부터 첫 번째 요소인 ① 기록 그릇(leaderstats)을 만든다.\n\n'
            '이미지 출처: 우리 타워 코어 루프 구현용 4단계 제작 로드맵 교육용 와이드 도식\n'
            '참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md'
        ),
        image=artwork(
            'p1-tower-blueprint.jpg',
            ('① 기록 그릇과 규칙(leaderstats·GameConfig), ② 진행과 부활 복귀(CFrame·체크포인트), ③ 완주 보상과 귀환(Finish·HUD), ④ 상점과 능력 강화(2교시 RemoteEvent) 4단계 제작 로드맵 도식',
             'Four-step build roadmap connecting leaderstats/GameConfig, checkpoints/CFrame, finish/HUD, and Period 2 RemoteEvent upgrades'),
        ),
    ),
    lecture_slide(
        'chapter-01-leaderstats',
        ('leaderstats 구조', 'leaderstats Structure'),
        ('플레이어별 점수·재화를 기본 리더보드에 자동 표시하는 폴더',
         'Folder that auto-displays player stats on the default leaderboard'),
        points(
            (('소문자 폴더명 필수', 'Lowercase folder name'),
             ('대문자 섞이면 오류 없이 미표시 · 반드시 소문자 leaderstats',
              'Uppercase fails silently · must be lowercase leaderstats')),
            (('IntValue 3종 구성', 'Three IntValue stats'),
             ('Stage(층) · Coins(코인) · Clears(완주) 열 자동 표시',
              'Auto-display Stage, Coins, and Clears columns')),
            (('서버 생성과 동기화', 'Server-side creation'),
             ('ServerScriptService Script에서 PlayerAdded 시 생성',
              'Create in a ServerScriptService Script on PlayerAdded')),
        ),
        (
            '[맥락] 우리 타워에서 이 순환 구조를 실제로 굴리려면 각 플레이어가 지금 몇 층(Stage)에 있고, '
            '코인(Coins)을 얼마나 모았으며, 몇 번 완주(Clears)했는지를 기록할 그릇이 필요한데, Roblox에서는 '
            'Players.PlayerAdded 시점에 소문자 leaderstats 폴더와 IntValue를 만들기만 하면 우측 상단 기본 리더보드까지 자동으로 연동됩니다.\n\n'
            '15:05~15:08 · 개념 설명. 코어 루프가 돌아가려면 진행·보상·완주 수치를 보관할 그릇이 먼저 필요하다. '
            '폴더 이름 대소문자가 틀리면(예: LeaderStats) 리더보드에 표시되지 않으며, 반드시 서버 Script에서 생성해야 모든 클라이언트에 안전하게 복제된다.\n\n'
            '이미지 출처: Roblox 공식 In-experience leaderboards 문서 기반 Explorer 계층 및 리더보드 UI 교육용 도식'
        ),
        image=artwork(
            'p1-leaderstats.jpg',
            ('Explorer의 Players 아래 leaderstats 폴더와 Stage·Coins·Clears IntValue가 우측 상단 리더보드에 연동되는 화면',
             'Play viewport and Player leaderstats IntValues in Explorer linked to the top-right Roblox leaderboard'),
        ),
        sources=['R-SESSION-STATS', 'R-INTVALUE-CHANGED', 'R-PLAYER-FROM-CHARACTER'],
        review='소문자 leaderstats 폴더, IntValue 열 표시, ServerScriptService의 Players.PlayerAdded 생성 규칙을 공식 Leaderboards·IntValue·Players 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-gameconfig',
        ('GameConfig 모듈', 'GameConfig Module'),
        ('여러 스크립트가 공유하는 게임 수치를 한곳에서 관리하는 설정 모듈',
         'Shared ModuleScript managing game values in one place'),
        points(
            (('공용 컨테이너 배치', 'Shared storage container'),
             ('ReplicatedStorage에 두어 서버·클라이언트 모두 require',
              'Place in ReplicatedStorage for both server and client')),
            (('최초 1회 실행·캐시', 'Cached on first require'),
             ('테이블을 한 번 반환해 공유 · 서버·클라이언트 메모리는 분리',
              'Returns a cached table once per runtime environment')),
            (('밸런스 수정 일원화', 'Single tuning point'),
             ('보상·구간 수를 한곳에서 변경 · 업그레이드 표 확장',
              'Tune rewards in one place and extend for upgrades')),
        ),
        (
            '[맥락] 이렇게 플레이어별 기록 그릇을 만들었으니, 이제 층 수나 정상 완주 시 지급할 코인 보상처럼 '
            '여러 스크립트가 함께 참고할 게임 규칙 숫자를 ReplicatedStorage의 ModuleScript(GameConfig) 한곳에 정리해 두어 '
            '나중에 밸런스를 쉽게 바꿀 수 있게 합니다.\n\n'
            '15:08~15:11 · 개념 회수. 2일차에 개념만 다룬 ModuleScript를 실전에서 회수하는 장면이다. '
            '완주 보상을 여러 스크립트에 흩어 적어 두면 밸런스를 바꿀 때 불일치가 생기므로, GameConfig 한곳에서 숫자를 관리한다.\n\n'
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
        'chapter-01-practice-1',
        ('실습 ① 설정·리더보드 구현', 'Practice ① Config & Board'),
        None,
        [
            artwork(
                'p1-practice1-result.jpg',
                ('Day3 Play 실행 시 우측 상단 리더보드에 Stage 0, Coins 0, Clears 0이 표시된 확인 화면',
                 'Expected Play screen showing Stage 0, Coins 0, and Clears 0 on the top-right leaderboard'),
            ),
            points(
                (('작성할 스크립트 2종', 'Two scripts to write'),
                 ('ReplicatedStorage → GameConfig(6장) · ServerScriptService → 왼쪽 코드',
                  'Add GameConfig in ReplicatedStorage and the code at left in ServerScriptService')),
                (('확인할 실행 화면', 'Screen to verify'),
                 ('Test → Play 시 우측 상단 3열 0 표시 · Output 오류 0건 확인',
                  'Confirm three 0 columns at top-right in Play with zero Output errors')),
            ),
        ],
        (
            '[맥락] 지금까지 설계한 구조를 직접 타워에 적용하기 위해, 먼저 MyTowerDay2.rbxl을 열어 '
            'GameConfig와 leaderstats 스크립트를 작성하고 플레이 테스트에서 우측 상단 리더보드에 '
            'Stage · Coins · Clears가 정상 표시되는지 확인합니다.\n\n'
            '15:13~15:22 · 개인 실습 ① (9분). 학생용 따라하기 가이드(materials/PRACTICE-GUIDE.md)와 '
            'scripts/01_GameConfig.luau · 02_LeaderstatsSetup.luau를 함께 제공한다. '
            '가장 흔한 실수는 leaderstats 대소문자 오타와 LocalScript에 작성하는 경우이므로, '
            '리더보드가 안 뜨면 Explorer에서 Players → 내 이름 아래 폴더 이름과 Script 위치를 먼저 확인하게 한다.\n\n'
            '참고: 코드는 ServerScriptService.LeaderstatsSetup 전체 실행 코드 발췌 (materials/scripts/02_LeaderstatsSetup.luau).'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=40,
            label=('ServerScriptService → LeaderstatsSetup (Script)', 'ServerScriptService → LeaderstatsSetup (Script)'),
            text=(
                'local Players = game:GetService("Players")\n\n'
                'Players.PlayerAdded:Connect(function(player)\n'
                '    local stats = Instance.new("Folder")\n'
                '    stats.Name = "leaderstats" -- 소문자 필수(대문자 미표시)\n'
                '    stats.Parent = player\n\n'
                '    for _, name in { "Stage", "Coins", "Clears" } do\n'
                '        local v = Instance.new("IntValue")\n'
                '        v.Name = name\n'
                '        v.Value = 0\n'
                '        v.Parent = stats\n'
                '    end\n'
                'end)',
                'local Players = game:GetService("Players")\n\n'
                'Players.PlayerAdded:Connect(function(player)\n'
                '    local stats = Instance.new("Folder")\n'
                '    stats.Name = "leaderstats" -- 소문자 필수(대문자 미표시)\n'
                '    stats.Parent = player\n\n'
                '    for _, name in { "Stage", "Coins", "Clears" } do\n'
                '        local v = Instance.new("IntValue")\n'
                '        v.Name = name\n'
                '        v.Value = 0\n'
                '        v.Parent = stats\n'
                '    end\n'
                'end)',
            ),
        ),
        sources=['R-SESSION-STATS', 'R-MODULE-SCRIPT', 'R-TEST-MODE', 'R-STUDIO-OUTPUT'],
        review='leaderstats 생성, IntValue 3종 반복 생성, ModuleScript 배치, Test → Play와 Output 확인 절차를 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-cframe-vector3',
        ('리스폰 위치 조정', 'Adjusting Respawn Position'),
        ('부활한 캐릭터를 발판 위 안전 위치로 옮기는 CFrame · Vector3',
         'Using CFrame and Vector3 to respawn safely above a pad'),
        None,
        (
            '[맥락] 기록 그릇과 규칙 숫자가 준비되었으니 첫 번째 순환 단계인 진행을 구현할 차례인데, '
            '타워를 오르다 떨어졌을 때 마지막 체크포인트 위로 캐릭터를 안전하게 되돌려 놓으려면 위치(Vector3)와 '
            '바라보는 방향을 함께 담는 CFrame, 그리고 발판에 끼지 않게 위로 살짝 띄우는 + Vector3.new(0, 4, 0) 원리를 먼저 이해해야 합니다.\n\n'
            '15:11~15:14 · 핵심 개념 보강. 2일차까지 Position만 봤던 입문자에게 CFrame을 수학적으로 외우게 하지 말고, '
            '"Vector3는 위치(x, y, z), CFrame은 위치+방향, 그리고 + Vector3.new(0, 4, 0)은 발판 위로 살짝 띄우는 안전 여백"이라는 '
            '직관으로 짚어 준다.\n\n'
            '이미지 출처: Roblox 공식 CFrames 문서 기반 Vector3·CFrame 비교 및 발판 위 +4 스터드 오프셋 교육용 도식'
        ),
        image=artwork(
            'p1-cframe-vector3.jpg',
            ('Vector3(위치·오프셋)와 CFrame(위치+회전) 비교 및 cp.CFrame + Vector3.new(0, 4, 0)으로 발판 위 4스터드 안전 착지 도식',
             'Comparison of Vector3 and CFrame showing why adding Vector3.new(0, 4, 0) prevents landing inside a pad'),
        ),
        sources=['R-CFRAME-VECTOR3', 'R-MODEL-PIVOTTO'],
        review='CFrame의 위치·회전 통합 표현과 CFrame + Vector3 오프셋 이동 규칙을 공식 CFrames·PVInstance 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-checkpoint',
        ('체크포인트와 리스폰', 'Checkpoints and Respawn'),
        ('진행 단계를 저장하고 부활 시 해당 위치로 복귀하는 구조',
         'Saving progress stages and returning there on respawn'),
        None,
        (
            '[맥락] 이 CFrame 이동 원리를 바탕으로, 층별 체크포인트에 닿았을 때(Touched) 현재 Stage보다 높은 번호인 경우에만 '
            '진행도를 올리고, 캐릭터가 떨어져 부활(CharacterAdded)할 때 character:PivotTo()로 마지막 체크포인트 위에 복귀하게 만듭니다.\n\n'
            '15:14~15:17 · 개념 설명. 체크포인트가 없으면 3층에서 떨어질 때마다 바닥부터 다시 올라가야 해 플레이어가 쉽게 지친다. '
            '부활 직후에는 캐릭터 부품이 아직 다 생성되지 않았을 수 있으므로 WaitForChild("HumanoidRootPart") 뒤 '
            'character:PivotTo(cp.CFrame + GameConfig.RespawnOffset)으로 안전하게 이동시킨다.\n\n'
            '이미지 출처: Touched 진행 갱신과 CharacterAdded·PivotTo 부활 복귀를 정리한 교육용 흐름 도식'
        ),
        image=artwork(
            'p1-checkpoint-respawn.jpg',
            ('좌측 체크포인트 접촉 시 상위 층만 초록 전환·Stage 저장, 우측 CharacterAdded 시 WaitForChild·조회·PivotTo 3단계 부활 복귀 도식',
             'Two-panel diagram showing upward-only checkpoint saves on Touched and 3-step respawn recovery via CharacterAdded and PivotTo'),
        ),
        sources=['R-PART-TOUCHED', 'R-CHARACTER-RESPAWN', 'R-MODEL-PIVOTTO', 'R-PLAYER-FROM-CHARACTER'],
        review='BasePart.Touched, Player.CharacterAdded, PVInstance:PivotTo와 HumanoidRootPart 대기 패턴을 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-practice-2-cp',
        ('실습 ② 체크포인트 구현', 'Practice ② Checkpoints'),
        None,
        [
            artwork(
                'p1-practice2-result.jpg',
                ('Workspace 아래 TowerCheckpoints 폴더 내 CP1~CP3·Finish 배치 및 낙하 복귀·완주 귀환 구성도',
                 'Workspace layout for CP1–CP3 and Finish inside TowerCheckpoints with respawn and summit return'),
            ),
            points(
                (('체크포인트 배치·연결', 'Place pads & wire script'),
                 ('TowerCheckpoints에 CP1~CP3 배치 · CheckpointServer 작성',
                  'Place CP1–CP3 in TowerCheckpoints and add CheckpointServer')),
                (('확인할 실행 동작', 'Behavior to verify'),
                 ('CP1→CP2 빨강→초록 전환 · 낙하 시 CP2 위 부활 확인',
                  'Confirm CP1–CP2 red-to-green change and CP2 respawn on fall')),
            ),
        ],
        (
            '[맥락] 체크포인트와 완주 기능은 역할이 다르므로 하나의 스크립트에 섞지 않고 각각 독립된 서버 스크립트로 분리합니다. '
            '먼저 Workspace → TowerCheckpoints 폴더에 CP1~CP3를 배치하고 CheckpointServer만 작성해 진행·색상 전환·부활 복귀를 검증합니다.\n\n'
            '15:31~15:38 · 개인 실습 ② (7분). 전체 코드는 materials/scripts/03_CheckpointServer.luau로 제공한다. '
            '체크포인트는 도달 전 빨간색에서 도달 시 초록색으로 바뀌며, 나중에 FinishServer가 Stage를 0으로 초기화하면 '
            'Stage.Changed 이벤트를 감지해 자동으로 빨간색으로 복원한다.\n\n'
            '참고: 코드는 ServerScriptService.CheckpointServer 핵심 발췌 (materials/scripts/03_CheckpointServer.luau).'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=40,
            label=('ServerScriptService → CheckpointServer (핵심)', 'ServerScriptService → CheckpointServer (core)'),
            text=(
                'for i = 1, Config.TotalStages do\n'
                '  local cp = folder:FindFirstChild("CP" .. i)\n'
                '  if cp then\n'
                '    cp.Touched:Connect(function(hit)\n'
                '      local p = Players:GetPlayerFromCharacter(\n'
                '        hit.Parent\n'
                '      )\n'
                '      if not p then return end\n'
                '      local s = p.leaderstats\n'
                '      if i > s.Stage.Value then\n'
                '        s.Stage.Value = i\n'
                '        cp.Color = GREEN\n'
                '      end\n'
                '    end)\n'
                '  end\n'
                'end\n\n'
                'player.CharacterAdded:Connect(function(char)\n'
                '  char:WaitForChild("HumanoidRootPart")\n'
                '  task.wait()\n'
                '  local cp = folder:FindFirstChild(\n'
                '    "CP" .. stats.Stage.Value\n'
                '  )\n'
                '  if cp then char:PivotTo(cp.CFrame + offset) end\n'
                'end)',
                'for i = 1, Config.TotalStages do\n'
                '  local cp = folder:FindFirstChild("CP" .. i)\n'
                '  if cp then\n'
                '    cp.Touched:Connect(function(hit)\n'
                '      local p = Players:GetPlayerFromCharacter(\n'
                '        hit.Parent\n'
                '      )\n'
                '      if not p then return end\n'
                '      local s = p.leaderstats\n'
                '      if i > s.Stage.Value then\n'
                '        s.Stage.Value = i\n'
                '        cp.Color = GREEN\n'
                '      end\n'
                '    end)\n'
                '  end\n'
                'end\n\n'
                'player.CharacterAdded:Connect(function(char)\n'
                '  char:WaitForChild("HumanoidRootPart")\n'
                '  task.wait()\n'
                '  local cp = folder:FindFirstChild(\n'
                '    "CP" .. stats.Stage.Value\n'
                '  )\n'
                '  if cp then char:PivotTo(cp.CFrame + offset) end\n'
                'end)',
            ),
        ),
        sources=['R-PART-TOUCHED', 'R-CHARACTER-RESPAWN', 'R-MODEL-PIVOTTO', 'R-TEST-MODE'],
        review='체크포인트 접촉, 색상 전환, CharacterAdded 부활, PivotTo 이동과 Test 검증 절차를 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-finish',
        ('정상 완주와 중복 방지', 'Finish Check and Anti-Repeat'),
        ('플레이어별 debounce로 중복 지급을 막고 보상을 주는 구조',
         'Using per-player debounce to award once and return to start'),
        points(
            (('플레이어별 debounce', 'Per-player debounce'),
             ('단일 변수 대신 clearing[player] 테이블로 타인 방해 차단',
              'Use clearing[player] table so one clear never blocks others')),
            (('1회 지급 후 초기화', 'Award once then reset'),
             ('Coins += 보상 · Clears += 1 · Stage = 0 순서 처리',
              'Add Coins and Clears, then reset Stage to 0')),
            (('출발점 귀환 재도전', 'Return to start'),
             ('SpawnLocation으로 PivotTo 이동해 다음 도전 시작',
              'PivotTo back to SpawnLocation to begin the next run')),
        ),
        (
            '[맥락] 체크포인트로 중간 진행이 안정되었다면 이제 정상 완주 패드(Finish)에서 코인과 완주 횟수를 지급하고 '
            '출발점으로 돌려보낼 차례이며, 이때 한 사람의 연속 접촉이나 동시 완주가 겹치지 않도록 플레이어별 '
            'clearing[player] 테이블로 중복 보상을 막습니다.\n\n'
            '15:17~15:20 · 개념 설명. Touched는 캐릭터의 양발과 다리가 닿으며 0.1초 안에 여러 번 발생할 수 있다. '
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
        'chapter-01-practice-3-finish',
        ('실습 ③ 정상 완주 구현', 'Practice ③ Finish Script'),
        None,
        points(
            (('역할 분리 원칙', 'Single responsibility'),
             ('CheckpointServer와 분리해 ServerScriptService → FinishServer 작성',
              'Create a separate FinishServer script in ServerScriptService')),
            (('상태 기반 연동', 'State-driven sync'),
             ('Stage = 0 초기화 시 CheckpointServer가 색상 자동 복원',
              'Resetting Stage to 0 lets CheckpointServer restore red colors')),
            (('확인할 실행 동작', 'Behavior to verify'),
             ('정상 도달 시 +10·귀환 · 빨간색 복원 · 재접촉 중복 0 확인',
              'Confirm +10 payout, return, red reset, and zero repeat payouts')),
        ),
        (
            '[맥락] 체크포인트가 정상 동작하면 이제 정상 완주 전용 스크립트(FinishServer)를 별도로 추가합니다. '
            '두 스크립트는 서로 직접 참조하지 않고 leaderstats.Stage 값을 매개로 깔끔하게 연동됩니다.\n\n'
            '15:38~15:44 · 개인 실습 ③ (6분). 전체 코드는 materials/scripts/04_FinishServer.luau로 제공한다. '
            'Workspace → TowerCheckpoints → Finish 패드에 닿았을 때 Coins +10, Clears +1, Stage 0 초기화, '
            '체크포인트 빨간색 복원 및 출발점 귀환이 한 번만 실행되는지 확인한다.\n\n'
            '참고: 코드는 ServerScriptService.FinishServer 핵심 실행 코드 (materials/scripts/04_FinishServer.luau).'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=40,
            label=('ServerScriptService → FinishServer (Script)', 'ServerScriptService → FinishServer (Script)'),
            text=(
                'local finish = workspace.TowerCheckpoints.Finish\n'
                'local spawn = workspace.SpawnLocation\n'
                'local clearing = {}\n\n'
                'finish.Touched:Connect(function(hit)\n'
                '  local char = hit.Parent\n'
                '  local p = Players:GetPlayerFromCharacter(char)\n'
                '  if not p or clearing[p] then return end\n'
                '  local s = p:FindFirstChild("leaderstats")\n'
                '  if not s then return end\n\n'
                '  clearing[p] = true\n'
                '  s.Coins.Value += Config.FinishReward\n'
                '  s.Clears.Value += 1\n'
                '  s.Stage.Value = 0\n\n'
                '  char:PivotTo(spawn.CFrame + Config.RespawnOffset)\n'
                '  task.wait(2)\n'
                '  clearing[p] = nil\n'
                'end)',
                'local finish = workspace.TowerCheckpoints.Finish\n'
                'local spawn = workspace.SpawnLocation\n'
                'local clearing = {}\n\n'
                'finish.Touched:Connect(function(hit)\n'
                '  local char = hit.Parent\n'
                '  local p = Players:GetPlayerFromCharacter(char)\n'
                '  if not p or clearing[p] then return end\n'
                '  local s = p:FindFirstChild("leaderstats")\n'
                '  if not s then return end\n\n'
                '  clearing[p] = true\n'
                '  s.Coins.Value += Config.FinishReward\n'
                '  s.Clears.Value += 1\n'
                '  s.Stage.Value = 0\n\n'
                '  char:PivotTo(spawn.CFrame + Config.RespawnOffset)\n'
                '  task.wait(2)\n'
                '  clearing[p] = nil\n'
                'end)',
            ),
        ),
        sources=['R-PART-TOUCHED', 'R-DEBOUNCE', 'R-MODEL-PIVOTTO', 'R-TEST-MODE'],
        review='정상 완주 전용 서버 스크립트의 플레이어별 debounce, 보상 지급, 출발점 귀환 절차를 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-practice-4',
        ('실습 ④ HUD 연동과 검증', 'Practice ④ Live HUD & Check'),
        None,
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
            '[맥락] 서버에서 Stage와 Coins가 정확히 바뀌는 것을 확인했으니, 이제 2일차에 만든 ScreenGui HUD가 '
            'IntValue.Changed 이벤트를 받아 화면 숫자를 실시간으로 갱신하게 연결하고 정상 패드를 다시 밟아도 '
            '보상이 중복 지급되지 않는지 최종 검증합니다.\n\n'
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
                'local player = game.Players.LocalPlayer\n'
                'local hud = script.Parent\n'
                'local stageLabel = hud:WaitForChild("StageLabel")\n'
                'local coinLabel = hud:WaitForChild("CoinLabel")\n'
                'local stats = player:WaitForChild("leaderstats")\n\n'
                'stats.Stage.Changed:Connect(function(val)\n'
                '    stageLabel.Text = "STAGE " .. val\n'
                'end)\n'
                'stats.Coins.Changed:Connect(function(val)\n'
                '    coinLabel.Text = "COINS " .. val\n'
                'end)',
                'local player = game.Players.LocalPlayer\n'
                'local hud = script.Parent\n'
                'local stageLabel = hud:WaitForChild("StageLabel")\n'
                'local coinLabel = hud:WaitForChild("CoinLabel")\n'
                'local stats = player:WaitForChild("leaderstats")\n\n'
                'stats.Stage.Changed:Connect(function(val)\n'
                '    stageLabel.Text = "STAGE " .. val\n'
                'end)\n'
                'stats.Coins.Changed:Connect(function(val)\n'
                '    coinLabel.Text = "COINS " .. val\n'
                'end)',
            ),
        ),
        sources=['R-INTVALUE-CHANGED', 'R-UI-SCREENGUI', 'R-UI-LABELS', 'R-DEBOUNCE'],
        review='IntValue.Changed의 새 숫자 인수 전달, ScreenGui LocalScript 참조, TextLabel 갱신을 공식 문서와 대조했다.',
    ),
]

SECOND_HOUR = [
    dict(
        chapter(
            2,
            TOPICS[1],
            [
                ('클라이언트·서버 역할과 이벤트 교환(RemoteEvent)',
                 'Client/server roles and RemoteEvent exchange'),
                ('서버 권한 검증과 플레이어별 능력 강화 유지',
                 'Server validation and per-player persistent upgrades'),
                ('상점 UI·배너 분리 연결과 성장 루프 동작 확인',
                 'Split shop UI/banner scripts and growth-loop check'),
            ],
        ),
        note=(
            '[맥락] 2교시에서는 클라이언트와 서버의 네트워크 경계와 Roblox 이벤트 교환 방식을 먼저 이해한 뒤, '
            'RemoteEvent로 코인 상점과 점프·스피드 업그레이드 시스템을 구현합니다.\n\n'
            '16:00~16:02 · 도입. 1교시에서 정상 완주로 코인이 쌓이기 시작했다. '
            '이제 모은 코인을 점프와 스피드 강화에 쓰기 위해 클라이언트 UI와 서버 로직을 안전하게 연결한다.\n\n'
            '참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md'
        ),
    ),
    lecture_slide(
        'chapter-02-client-server-boundary',
        ('클라이언트와 서버의 역할', 'Client and Server Roles'),
        ('화면은 내 기기가 담당하고 진짜 데이터는 서버가 관리하는 구조',
         'Client handles display and input while server manages real data'),
        None,
        (
            '[맥락] 상점 버튼을 눌렀을 때 LocalScript에서 바로 Coins.Value -= 10을 쓰면 안 되는 이유를 이해하려면, '
            '내 기기(클라이언트)와 Roblox 서버가 네트워크로 떨어진 별도 컴퓨터이며 복제(Replication)가 서버→클라이언트 한 방향으로만 '
            '자동 동작한다는 점을 먼저 알아야 합니다.\n\n'
            '16:02~16:05 · 기초 네트워크 개념. 서버가 leaderstats.Coins를 바꾸면 엔진이 모든 클라이언트에 자동 복제해 HUD가 갱신되지만, '
            '반대로 클라이언트 LocalScript에서 Coins를 바꿔도 서버에는 전혀 반영되지 않는다. 따라서 UI 입력을 서버에 전달할 공식 통로가 필요하다.\n\n'
            '이미지 출처: Roblox 공식 Client-server runtime 문서 기반 클라이언트–서버 경계 및 복제 방향 교육용 도식'
        ),
        image=artwork(
            'p2-client-server-boundary.jpg',
            ('내 기기 클라이언트와 Roblox 서버 사이의 단방향 자동 복제 허용과 클라이언트 직접 수정 차단을 비교한 네트워크 경계 도식',
             'Network boundary diagram comparing allowed Server-to-Client replication with blocked Client-to-Server direct edits'),
        ),
        sources=['R-CLIENT-SERVER', 'R-SCRIPT-LOCATIONS'],
        review='서버의 최종 상태 권한, 서버→클라이언트 복제(Replication) 방향, LocalScript와 Script 실행 환경 분리를 공식 Client-server runtime 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-event-types',
        ('로블록스 이벤트 교환 방식', 'Roblox Event Exchange'),
        ('스크립트끼리 신호를 주고받을 때 상황에 맞게 고르는 3가지 방법',
         'Three ways scripts exchange signals based on the situation'),
        None,
        (
            '[맥락] Roblox에서 스크립트끼리 신호를 주고받는 공식 객체는 크게 3가지입니다. '
            '같은 쪽 내부 통신에는 BindableEvent, 네트워크 경계를 넘는 단방향 비동기 신호에는 RemoteEvent, '
            '반환값을 기다리는 동기 호출에는 RemoteFunction을 사용합니다.\n\n'
            '16:05~16:08 · 이벤트 교환 방식 비교. BindableEvent는 네트워크를 건너지 않으므로 상점에 쓸 수 없고, '
            'RemoteFunction은 응답 전까지 실행이 멈추며 서버→클라이언트 호출 시 클라이언트 미응답으로 서버가 멈출 위험이 있다. '
            '따라서 상점 구매 요청과 결과 알림에는 실행이 멈추지 않는 RemoteEvent가 가장 적합하다.\n\n'
            '이미지 출처: Roblox 공식 Remote/Bindable events and callbacks 문서 기반 3종 비교 교육용 도식'
        ),
        image=artwork(
            'p2-event-types.jpg',
            ('BindableEvent(같은 쪽 내부), RemoteEvent(네트워크 단방향 비동기), RemoteFunction(네트워크 양방향 동기 대기) 3종 비교 도식',
             'Three-column comparison of BindableEvent, RemoteEvent, and RemoteFunction with analogies and methods'),
        ),
        sources=['R-REMOTE-FINISH', 'R-REMOTE-FUNCTION', 'R-BINDABLE-EVENTS'],
        review='BindableEvent의 동일 환경 내 전달, RemoteEvent의 비동기 단방향 전달, RemoteFunction의 동기 대기(yield) 및 서버→클라 호출 주의사항을 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-remote-flow',
        ('RemoteEvent 통신 구조', 'RemoteEvent Flow'),
        ('요청을 보내고 결과를 돌려받는 클라이언트–서버 대화 흐름',
         'How client and server exchange requests and replies'),
        None,
        (
            '[맥락] RemoteEvent는 클라이언트와 서버 양쪽이 모두 볼 수 있는 ReplicatedStorage에 배치합니다. '
            '클라이언트가 FireServer("Jump")로 1개만 보내도 Roblox 엔진이 맨 앞에 발신자 player를 자동 부착해 '
            '서버의 OnServerEvent(player, kind)로 전달하며, 서버는 FireClient(player, ...)로 해당 플레이어에게만 결과를 돌려줍니다.\n\n'
            '16:08~16:12 · 핵심 동작 원리. 입문자가 가장 많이 헷갈리는 지점이 "보낼 때는 1개인데 받을 때는 왜 2개인가?"이므로, '
            '여러 플레이어가 동시에 접속한 서버에서 누가 보냈는지 엔진이 이름표(player)를 붙여 준다는 점을 강조한다.\n\n'
            '이미지 출처: Roblox 공식 RemoteEvent 문서 기반 ReplicatedStorage·FireServer·FireClient 양방향 흐름 교육용 도식'
        ),
        image=artwork(
            'p2-remote-flow.jpg',
            ('공유 공간 ReplicatedStorage를 통해 내 기기가 요청을 보내면 Roblox가 player 이름표를 붙여 서버에 전달하고 서버가 결과를 돌려주는 대화형 흐름 도식',
             'Friendly two-row diagram showing a client request getting a player tag via ReplicatedStorage and the server sending a targeted reply'),
        ),
        sources=['R-REMOTE-FINISH', 'R-REMOTE-FIRE-SERVER', 'R-CLIENT-SERVER'],
        review='ReplicatedStorage 배치, FireServer/OnServerEvent의 첫 인수 player 자동 전달, FireClient/OnClientEvent 및 FireAllClients 동작을 공식 문서와 대조했다.',
    ),
    dict(
        id='chapter-02-practice-1',
        title=('실습 ① Remotes와 설정', 'Practice ① Remotes & Config'),
        lead=None,
        layout='split',
        columns=[
            [
                artwork(
                    'p2-practice1-remotes.jpg',
                    ('Studio Explorer에서 ReplicatedStorage 아래 GameConfig와 Remotes(BuyUpgrade · NotifyClient) 계층 화면',
                     'Studio Explorer showing GameConfig and Remotes (BuyUpgrade, NotifyClient) inside ReplicatedStorage'),
                ),
                points(
                    (('Remotes 폴더 생성', 'Create Remotes folder'),
                     ('ReplicatedStorage (+) → Folder 추가 → 이름 Remotes',
                      'Click + on ReplicatedStorage, add Folder named Remotes')),
                    (('RemoteEvent 2종 추가', 'Add two RemoteEvents'),
                     ('Remotes (+) → RemoteEvent 2개 → BuyUpgrade · NotifyClient',
                      'Click + on Remotes, add BuyUpgrade and NotifyClient')),
                ),
            ],
            [
                dict(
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
                points(
                    (('GameConfig 표 확장', 'Extend GameConfig'),
                     ('GameConfig의 return GameConfig 바로 위에 위 코드 붙여넣기',
                      'Paste the code above right before return GameConfig')),
                    start=3,
                ),
            ],
        ],
        note=(
            '[맥락] 이제 MyTowerDay3.rbxl을 열어 ReplicatedStorage에 Remotes 폴더와 BuyUpgrade·NotifyClient RemoteEvent를 만들고, '
            'GameConfig에 점프·스피드 단계별 가격과 능력치 표를 추가합니다.\n\n'
            '16:15~16:23 · 개인 실습 ① (8분). 1교시에 저장한 MyTowerDay3.rbxl에서 이어간다. '
            'ReplicatedStorage 옆 + 버튼으로 Folder(Remotes)를 만들고, 그 안에 RemoteEvent 2개(BuyUpgrade, NotifyClient)를 추가한 뒤 '
            'GameConfig의 return GameConfig 위에 Upgrades 표를 붙인다.\n\n'
            '참고: 코드는 ReplicatedStorage.GameConfig에 추가하는 업그레이드 표 발췌.'
        ),
        status='verified',
        source_ids=['R-REMOTE-FIRE-SERVER', 'R-MODULE-SCRIPT', 'R-LUAU-TABLES'],
        review_note='ReplicatedStorage 내 RemoteEvent 배치와 Luau 중첩 테이블 구조를 공식 문서와 대조했다. 가격·수치는 수업 설계 기준이다.',
    ),
    lecture_slide(
        'chapter-02-server-authority',
        ('서버 권한 검증', 'Server Authority'),
        ('클라이언트 조작을 막는 서버 측 가격·잔액·적용 최종 판정',
         'Server-side price, balance, and payout validation'),
        None,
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
        ),
        sources=['R-CLIENT-SERVER-VALIDATION', 'R-REMOTE-FINISH', 'R-CLIENT-SERVER'],
        review='클라이언트 입력 타입 검증, 서버 기준 가격·잔액 확인, 의도와 결과 분리를 공식 Securing the client-server boundary 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-upgrade-tiers',
        ('능력 강화와 부활 유지', 'Upgrades and Respawn'),
        ('점프·스피드 단계 적용과 부활 시 CharacterAdded 유지',
         'Jump and speed tiers kept across CharacterAdded'),
        None,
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
        ),
        sources=['R-HUMANOID-MOVEMENT', 'R-CHARACTER-RESPAWN', 'R-MODULE-SCRIPT'],
        review='Humanoid.WalkSpeed(기본 16), UseJumpPower=false 시 JumpHeight(기본 7.2) 동작과 CharacterAdded 재생성을 공식 문서와 대조했다. 단계별 가격·수치는 수업 설계안이다.',
    ),
    lecture_slide(
        'chapter-02-player-table',
        ('플레이어별 강화 기록 관리', 'Per-Player Upgrade Records'),
        ('여러 명의 단계를 따로 보관하고 다음 가격을 찾는 방법',
         "Keeping each player's tiers separate and finding the next price"),
        None,
        (
            '[맥락] 여러 플레이어가 동시에 강화해도 서로 기록이 섞이지 않게 하려면, 플레이어마다 개인 기록 카드를 따로 보관하고 '
            '1번 칸부터 시작하는 가격표에서 현재 단계 + 1 칸을 조회하는 원리를 알아두어야 합니다.\n\n'
            '16:13~16:17 · 핵심 개념 보강. 멀티플레이 게임에서 단일 변수를 쓰면 한 명이 점프를 강화할 때 전체 기록이 꼬인다. '
            'levels[player][kind]가 "누구의(player) 어떤 능력(kind) 단계"를 뜻함을 짚고, Luau 배열은 0이 아니라 1번부터 시작하므로 '
            '현재 0단계(lv=0)에서 다음 가격을 읽을 때 Costs[lv + 1]을 쓰며, 3단계에서는 Costs[4]가 nil이라 최대 단계를 자연스럽게 판별할 수 있음을 설명한다.\n\n'
            '이미지 출처: Luau 중첩 테이블(levels[player][kind])과 1-based 배열 인덱스(Costs[lv + 1]) 원리 교육용 도식'
        ),
        image=artwork(
            'p2-player-table.jpg',
            ('철수와 영희의 개인 기록 카드 분리 보관과 1번 칸부터 시작하는 가격표에서 현재 단계+1로 다음 가격 및 최대 단계(nil)를 찾는 도식',
             'Friendly diagram showing separate player record cards and 1-based price table lookup returning nil at max tier'),
        ),
        sources=['R-LUAU-TABLES', 'R-PLAYERS-LIFECYCLE'],
        review='Luau 테이블의 1-based 배열 인덱싱과 nil 반환, PlayerAdded/PlayerRemoving 생명주기를 공식 문서와 대조했다.',
    ),
    dict(
        id='chapter-02-practice-2',
        title=('실습 ② 서버 구매 검증', 'Practice ② Server Validation'),
        lead=None,
        layout='split',
        columns=[
            [
                points(
                    (('스크립트 생성', 'Create server script'),
                     ('ServerScriptService (+) → Script 추가 → 이름 UpgradeServer',
                      'Add a Script named UpgradeServer in ServerScriptService')),
                    (('1·2단계: 항목·가격 확인', 'Steps 1–2: Check item & price'),
                     ('유효한 업그레이드인지 확인 후 Costs[lv + 1]에서 가격 조회',
                      'Validate the upgrade key and look up Costs[lv + 1]')),
                    (('3단계: 잔액 비교 후 거절', 'Step 3: Reject if short'),
                     ('Coins.Value < price면 return으로 즉시 종료하고 부족 알림',
                      'Return early and notify client if Coins.Value < price')),
                    (('4단계: 차감·적용·알림', 'Step 4: Deduct, apply, notify'),
                     ('코인 차감 · applyStats 적용 · FireClient 성공 알림 (전체: 06 파일)',
                      'Deduct coins, call applyStats, and notify (full: script 06)')),
                ),
            ],
            [
                dict(
                    kind='code',
                    language='luau',
                    width=42,
                    label=('ServerScriptService → UpgradeServer (핵심)', 'ServerScriptService → UpgradeServer (core)'),
                    text=(
                        'buyEvent.OnServerEvent:Connect(function(player, kind)\n'
                        '  -- ① 요청 항목 확인\n'
                        '  local cfg = Config.Upgrades[kind]\n'
                        '  if not cfg then return end\n'
                        '  -- ② 다음 단계 가격 조회\n'
                        '  local lv = levels[player][kind]\n'
                        '  local price = cfg.Costs[lv + 1]\n'
                        '  if not price then\n'
                        '    notify:FireClient(player, false, "최대 단계")\n'
                        '    return\n'
                        '  end\n'
                        '  -- ③ 잔액 비교 (부족 시 거절)\n'
                        '  local coins = player.leaderstats.Coins\n'
                        '  if coins.Value < price then\n'
                        '    notify:FireClient(player, false, "코인 부족")\n'
                        '    return\n'
                        '  end\n'
                        '  -- ④ 차감 · 능력 적용 · 성공 알림\n'
                        '  coins.Value -= price\n'
                        '  levels[player][kind] = lv + 1\n'
                        '  applyStats(player, player.Character)\n'
                        '  notify:FireClient(player, true, kind .. " 강화!")\n'
                        'end)',
                        'buyEvent.OnServerEvent:Connect(function(player, kind)\n'
                        '  -- 1) Validate upgrade key\n'
                        '  local cfg = Config.Upgrades[kind]\n'
                        '  if not cfg then return end\n'
                        '  -- 2) Look up next tier price\n'
                        '  local lv = levels[player][kind]\n'
                        '  local price = cfg.Costs[lv + 1]\n'
                        '  if not price then\n'
                        '    notify:FireClient(player, false, "Max tier")\n'
                        '    return\n'
                        '  end\n'
                        '  -- 3) Check coin balance\n'
                        '  local coins = player.leaderstats.Coins\n'
                        '  if coins.Value < price then\n'
                        '    notify:FireClient(player, false, "Low coins")\n'
                        '    return\n'
                        '  end\n'
                        '  -- 4) Deduct, apply stats, and notify\n'
                        '  coins.Value -= price\n'
                        '  levels[player][kind] = lv + 1\n'
                        '  applyStats(player, player.Character)\n'
                        '  notify:FireClient(player, true, kind .. " upgraded!")\n'
                        'end)',
                    ),
                ),
            ],
        ],
        note=(
            '[맥락] 다음으로 ServerScriptService에서 BuyUpgrade.OnServerEvent를 받아 최대 단계와 잔액을 확인한 뒤 코인을 차감하고, '
            '캐릭터 능력 적용과 부활 시 재적용, NotifyClient:FireClient 결과 알림까지 연결합니다.\n\n'
            '16:23~16:35 · 개인 실습 ② (12분). 전체 실행 코드는 materials/scripts/06_UpgradeServer.luau로 제공한다. '
            '코드 안의 ①→②→③→④ 주석을 따라가며 "조건이 안 맞으면 return으로 바로 빠져나온다"는 흐름을 짚어 준다.\n\n'
            '참고: 코드는 ServerScriptService.UpgradeServer 핵심 검증 발췌 (materials/scripts/06_UpgradeServer.luau).'
        ),
        status='verified',
        source_ids=['R-REMOTE-FIRE-SERVER', 'R-CLIENT-SERVER-VALIDATION', 'R-HUMANOID-MOVEMENT', 'R-CHARACTER-RESPAWN'],
        review_note='OnServerEvent의 첫 인수 player, 서버 측 조건 검증, FireClient 응답과 Humanoid 적용 패턴을 공식 문서와 대조했다.',
    ),
    dict(
        id='chapter-02-practice-3',
        title=('실습 ③ 상점 UI와 배너', 'Practice ③ Shop UI & Banner'),
        lead=None,
        layout='split',
        columns=[
            [
                artwork(
                    'p2-shop-ui.jpg',
                    ('Day3 스튜디오 Play 화면에 표시된 TowerHUD의 STAGE·COINS 표시, 상점 열기 버튼, 중앙 능력 업그레이드 상점 패널 캡처',
                     'Live Day3 Studio Play capture showing TowerHUD Stage/Coins pills, Shop button, and center Upgrade Shop panel'),
                ),
                dict(
                    kind='code',
                    language='luau',
                    width=40,
                    label=('TowerHUD → ShopClient (07 파일 핵심)', 'TowerHUD → ShopClient (script 07 core)'),
                    text=(
                        'shopBtn.Activated:Connect(function()\n'
                        '  shopFrame.Visible = not shopFrame.Visible\n'
                        'end)\n'
                        'shopFrame.JumpBtn.Activated:Connect(function()\n'
                        '  buyEvent:FireServer("Jump")\n'
                        'end)\n'
                        'shopFrame.SpeedBtn.Activated:Connect(function()\n'
                        '  buyEvent:FireServer("Speed")\n'
                        'end)',
                        'shopBtn.Activated:Connect(function()\n'
                        '  shopFrame.Visible = not shopFrame.Visible\n'
                        'end)\n'
                        'shopFrame.JumpBtn.Activated:Connect(function()\n'
                        '  buyEvent:FireServer("Jump")\n'
                        'end)\n'
                        'shopFrame.SpeedBtn.Activated:Connect(function()\n'
                        '  buyEvent:FireServer("Speed")\n'
                        'end)',
                    ),
                ),
            ],
            [
                points(
                    (('사전 구성 UI 확인', 'Inspect prebuilt UI'),
                     ('StarterGui → TowerHUD 아래 ShopBtn · ShopFrame(JumpBtn/SpeedBtn) · BannerLabel 확인',
                      'Check ShopBtn, ShopFrame (JumpBtn/SpeedBtn), and BannerLabel in TowerHUD')),
                    (('ShopClient 연결 (07 파일)', 'Wire ShopClient (script 07)'),
                     ('TowerHUD 아래 LocalScript 추가 · 상점 토글과 FireServer("Jump"|"Speed") 연결',
                      'Add LocalScript in TowerHUD to toggle shop and call FireServer')),
                    (('BannerClient 연결 (08 파일)', 'Wire BannerClient (script 08)'),
                     ('별도 LocalScript로 NotifyClient.OnClientEvent 수신 · 성공(초록)/부족(빨강) 2초 표시',
                      'Add separate LocalScript for OnClientEvent green/red banner (2 sec)')),
                    (('실행 화면 검증', 'Verify in Play mode'),
                     ('Play 실행 후 상점 열기 클릭 · 0코인 구매 시 부족 배너 표시 확인',
                      'Open shop in Play and confirm low-coin banner at 0 coins')),
                ),
            ],
        ],
        note=(
            '[맥락] 수업 시간 내 UI 배치 부담을 줄이기 위해 StarterGui → TowerHUD에 미리 구성해 둔 상점 UI와 배너를 확인하고, '
            '역할별로 분리된 LocalScript 2종(ShopClient · BannerClient)을 연결합니다.\n\n'
            '16:35~16:47 · 개인 실습 ③ (12분). ShopFrame의 초기 Visible은 false로 두고 ShopBtn.Activated에서 '
            'ShopFrame.Visible = not ShopFrame.Visible로 토글한다. 상점 버튼 요청(07_ShopClient.luau)과 결과 배너 표시(08_BannerClient.luau)를 '
            '각각 독립된 LocalScript로 연결한다.\n\n'
            '이미지 출처: Day3 스튜디오 프로젝트(117904026355869) Play 실행 중 TowerHUD 상점 UI 캡처'
        ),
        status='verified',
        source_ids=['R-UI-SCREENGUI', 'R-UI-BUTTONS', 'R-REMOTE-FIRE-SERVER'],
        review_note='ScreenGui 구성, GuiButton.Activated 크로스플랫폼 입력, RemoteEvent FireServer/OnClientEvent 연동을 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-practice-4',
        ('성장 루프 동작 확인', 'Verify Growth Loop'),
        None,
        None,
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
        ),
        sources=['R-TEST-MODE', 'R-HUMANOID-MOVEMENT', 'R-CHARACTER-RESPAWN', 'R-STUDIO-OUTPUT'],
        review='단일 Test 세션에서의 상호작용 검증, Humanoid 속성 변화, CharacterAdded 재적용과 Output 점검을 공식 문서와 대조했다.',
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
        ('배경음(BGM)과 효과음(SFX)', 'BGM and Sound Effects'),
        ('분위기를 깔아 주는 배경음과 행동에 반응하는 효과음 구분',
         'Ambient BGM for mood vs instant SFX for player actions'),
        None,
        (
            '[맥락] 게임 사운드는 전체 분위기를 반복해 깔아 주는 배경음(BGM)과 체크포인트·구매·완주 순간에 즉각 반응하는 효과음(SFX)으로 나뉩니다. '
            'BGM과 개인 알림음은 SoundService에 두어 거리와 무관하게 일정하게 재생하고, 부스트 패드 같은 현장음만 BasePart 자식으로 3D 공간음을 적용합니다.\n\n'
            '17:06~17:10 · 개념 설명. BGM은 Looped=true, Volume=0.35 수준으로 낮춰 효과음을 가리지 않게 하고, '
            'SFX는 Looped=false로 이벤트 발생 시 :Play()를 1회 호출한다.\n\n'
            '이미지 출처: Roblox 공식 Sound 문서 기반 BGM·SFX 역할 및 2D/3D 배치 비교 도식'
        ),
        image=artwork(
            'p3-sound-scope.jpg',
            ('배경음(BGM)과 효과음(SFX)의 역할·속성·배치 차이 및 SoundId·Volume·Looped·Play 핵심 속성 도식',
             'Comparison of BGM and SFX roles, properties, and placement with four core Sound properties'),
        ),
        sources=['R-SOUND-AUDIO'],
        review='BasePart 자식의 3D 위치 기반 오디오 감쇠, SoundService 전역/2D 재생, SoundId·Volume·Looped·Play를 공식 Sound 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-03-particle-basics',
        ('파티클 이펙트 이해', 'Understanding Particle Effects'),
        ('2D 이미지를 방출해 폭죽·불꽃을 만드는 ParticleEmitter 원리',
         'Emitting 2D sprites for bursts, sparks, and celebrations'),
        None,
        (
            '[맥락] 파티클 이펙트(ParticleEmitter)는 BasePart나 Attachment에서 작은 2D 이미지(Texture)를 수십 개 방출해 '
            '폭죽·불꽃·연기·반짝임을 만드는 시각 연출 객체입니다.\n\n'
            '17:10~17:13 · 개념 설명. 모닥불처럼 계속 뿜어내는 상시 방출(Enabled=true)과 달리, '
            '정상 완주 폭죽은 평소 Enabled=false로 꺼 두고 도착 순간 스크립트에서 ClearParticles:Emit(40)으로 한 번에 터뜨린다.\n\n'
            '이미지 출처: Roblox 공식 ParticleEmitter 문서 기반 4대 핵심 속성 및 상시·순간 폭발 비교 도식'
        ),
        image=artwork(
            'p3-particle-basics.jpg',
            ('ParticleEmitter의 정의, Texture·Rate·Lifetime·Speed 4대 속성, 상시 방출과 Emit(40) 순간 폭발 비교 도식',
             'Overview of ParticleEmitter showing Texture, Rate, Lifetime, Speed, and continuous vs Emit(40) burst modes'),
        ),
        sources=['R-PARTICLE-EMITTER'],
        review='ParticleEmitter의 BasePart/Attachment 배치, Texture·Rate·Lifetime·Speed 속성, Enabled=false와 :Emit(count) 호출을 공식 문서와 대조했다.',
    ),
    dict(
        id='chapter-03-vfx-tween',
        title=('TweenService 움직임 연출', 'TweenService Motion'),
        lead=('이징 커브(EasingStyle)와 목표 속성으로 부드러운 움직임 구현',
              'Smooth motion using EasingStyle curves and goal properties'),
        layout='split',
        columns=[
            [
                artwork(
                    'p3-easing-styles-official.jpg',
                    ('Linear, Sine, Quad, Cubic, Quart, Quint, Exponential, Circular, Back, Bounce, Elastic 11종 이징 커브를 나타낸 Roblox 공식 EasingStyle 차트',
                     'Official Roblox EasingStyle chart illustrating 11 easing curves including Linear, Sine, Quad, Back, Bounce, and Elastic'),
                ),
            ],
            [
                dict(
                    kind='code',
                    language='luau',
                    width=38,
                    label=('TweenService · 부드러운 왕복 이동 발판', 'TweenService · smooth moving platform'),
                    text=(
                        'local TS = game:GetService("TweenService")\n'
                        'local info = TweenInfo.new(\n'
                        '  2, Enum.EasingStyle.Sine,\n'
                        '  Enum.EasingDirection.InOut, -1, true\n'
                        ')\n'
                        'local goal = { Position = pad.Position + Vector3.new(12, 0, 0) }\n'
                        'TS:Create(pad, info, goal):Play()',
                        'local TS = game:GetService("TweenService")\n'
                        'local info = TweenInfo.new(\n'
                        '  2, Enum.EasingStyle.Sine,\n'
                        '  Enum.EasingDirection.InOut, -1, true\n'
                        ')\n'
                        'local goal = { Position = pad.Position + Vector3.new(12, 0, 0) }\n'
                        'TS:Create(pad, info, goal):Play()',
                    ),
                ),
                points(
                    (('TweenService 3요소', 'Three TweenService inputs'),
                     ('대상 객체 · TweenInfo(시간·곡선·반복) · 목표 속성 테이블',
                      'Target instance, TweenInfo timing/curve, and goal properties')),
                    (('상황별 이징 커브 선택', 'Choosing an EasingStyle'),
                     ('왕복 발판은 Sine · UI 배너는 Quad · 강조 연출은 Back · Bounce',
                      'Use Sine for pads, Quad for banners, Back/Bounce for accents')),
                ),
            ],
        ],
        note=(
            '[맥락] TweenService를 사용하면 반복문으로 좌표를 일일이 쪼개 옮길 필요 없이, '
            '목표 속성과 이징 커브(EasingStyle)만 지정해 부드럽게 움직이는 발판이나 자연스러운 알림 배너를 코드 몇 줄로 만들 수 있습니다.\n\n'
            '17:13~17:16 · 개념 설명. Roblox 공식 EasingStyle 차트를 보며 Linear(일정 속도), Sine/Quad(부드러운 가감속), '
            'Back/Bounce/Elastic(탄성·튕김 강조)의 차이를 직관적으로 설명한다.\n\n'
            '이미지 출처: Roblox Creator Hub 공식 Enum.EasingStyle 문서 차트(Easing-Styles-In.png, 2026-12-10 확인)\n'
            '참고: 코드는 TweenService로 발판을 왕복 이동시키는 핵심 발췌 (materials/scripts/10_MovingPad.luau).'
        ),
        status='verified',
        source_ids=['R-TWEEN-SERVICE', 'R-EASING-STYLE'],
        review_note='TweenService:Create, TweenInfo 매개변수와 Enum.EasingStyle 공식 곡선 차트를 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-03-ai-assistant',
        ('AI Assistant 활용', 'Using Studio Assistant'),
        ('자연어 프롬프트로 오디오 검색과 파티클 연출을 빠르게 제작',
         'Finding audio and building particle VFX with prompts'),
        None,
        (
            '[맥락] 오디오를 직접 찾거나 수십 개 파티클 속성을 일일이 맞추기 어렵다면, '
            'Roblox Studio 내장 AI Assistant에 자연어로 요청해 에셋 검색과 ParticleEmitter 초기 구성을 빠르게 만들 수 있습니다.\n\n'
            '17:16~17:19 · 실전 팁. Explorer에서 대상 파트(예: Finish)를 먼저 선택한 상태에서 요청하면 정확한 위치에 생성되며, '
            '결과가 마음에 들지 않으면 "입자 수명을 더 짧게, 크기를 크게 바꿔 줘"처럼 대화로 바로 다듬을 수 있다.\n\n'
            '이미지 출처: Roblox 공식 Studio Assistant 문서 기반 사운드 검색·파티클 제작 프롬프트 활용 도식'
        ),
        image=artwork(
            'p3-ai-assistant.jpg',
            ('Roblox Studio Assistant 3단계 활용법과 Creator Store 사운드 검색·Finish 파티클 이펙트 제작 프롬프트 예시 도식',
             'Three-step Studio Assistant workflow with prompt templates for searching audio and creating particle bursts'),
        ),
        sources=['R-STUDIO-ASSISTANT', 'R-SOUND-AUDIO', 'R-PARTICLE-EMITTER'],
        review='Studio Assistant의 선택 객체 기반 편집, Creator Store 에셋 검색·삽입, ParticleEmitter 속성 구성과 반복 수정을 공식 Assistant 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-03-practice-1',
        ('실습 ① 사운드와 파티클', 'Practice ① Audio & VFX'),
        None,
        None,
        (
            '[맥락] 이제 타워 BGM과 체크포인트·구매 성공·정상 완주 효과음을 연결하고, '
            '정상 패드에 ParticleEmitter 축하 연출을 추가해 이벤트마다 즉각적인 피드백이 오는지 확인합니다.\n\n'
            '17:17~17:29 · 개인 실습 ① (12분). Toolbox의 Audio 탭에서 무료 오디오 Asset ID를 골라 SoundId에 붙여 넣는다. '
            'BGM Volume은 효과음을 가리지 않도록 0.3~0.4 수준으로 낮추고, StarterPlayerScripts에 09_BgmClient.luau를 연결한 뒤 '
            '정상 Finish 완주 시 ClearSFX:Play()와 ClearParticles:Emit(40)이 동시에 터지는지 Test로 확인한다.\n\n'
            '이미지 출처: 실습 ① SoundService 오디오 4종 및 TowerCheckpoints → Finish ClearParticles 배치·트리거 안내 도식'
        ),
        image=artwork(
            'p3-practice-audio-vfx.jpg',
            ('SoundService 아래 BGM·효과음 3종, TowerCheckpoints Finish 아래 ClearParticles, StarterPlayerScripts BgmClient(09 파일) 배치 및 이벤트별 재생 트리거 안내 도식',
             'Guide diagram for SoundService audio objects, Finish ClearParticles, BgmClient (script 09), and event playback triggers'),
        ),
        sources=['R-SOUND-AUDIO', 'R-PARTICLE-EMITTER', 'R-TEST-MODE'],
        review='SoundService 내 Sound 배치, Looped/Volume 설정, ParticleEmitter:Emit(40) 호출을 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-03-udim2-ui',
        ('UDim2와 반응형 UI', 'UDim2 and Responsive UI'),
        ('Scale·Offset·AnchorPoint로 화면 비율에 맞춘 UI 배치',
         'Position responsive UI with Scale, Offset, and AnchorPoint'),
        None,
        (
            '[맥락] 배너 Tween 애니메이션과 마지막 UI 해상도 점검을 제대로 수행하려면, '
            '화면 비율을 뜻하는 Scale과 고정 픽셀 Offset, 그리고 중앙 정렬 기준점인 AnchorPoint의 역할을 이해해야 합니다.\n\n'
            '17:17~17:20 · 핵심 개념 보강. 배너 Tween에서 UDim2.new(0.5, 0, -0.1, 0)이 왜 화면 위 바깥 숨김 위치인지, '
            '최종 QA에서 왜 Scale을 확인해야 하는지를 그림으로 한 번에 정리한다. '
            'AnchorPoint(0.5, 0)를 맞추면 배너의 윗변 정중앙이 X=0.5(화면 중앙)에 딱 맞춰진다.\n\n'
            '이미지 출처: Roblox 공식 UI positioning and sizing 문서 기반 UDim2(Scale·Offset) 및 배너 좌표 교육용 도식'
        ),
        image=artwork(
            'p3-udim2-guide.jpg',
            ('UDim2.new(scaleX, offsetX, scaleY, offsetY) 분해, Scale vs Offset 비교, AnchorPoint(0.5,0) 배너 슬라이드 좌표 도식',
             'Diagram of UDim2 Scale vs Offset and banner slide positions from Y=-0.1 to Y=0.04 with AnchorPoint(0.5, 0)'),
        ),
        sources=['R-UI-UDIM2', 'R-UI-SCREENGUI'],
        review='UDim2의 Scale(0~1 비율)·Offset(고정 픽셀) 구분과 반응형 배치 기준을 공식 UI positioning and sizing 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-03-lighting-themes',
        ('조명과 분위기 마감', 'Lighting and Atmosphere'),
        ('Lighting과 Sky · Atmosphere 타워 테마 연출',
         'Crafting tower themes with Lighting, Sky, and Atmosphere'),
        None,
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
        ),
        sources=['R-GLOBAL-LIGHT', 'R-SKY-ATMOSPHERE'],
        review='Lighting.ClockTime·Brightness와 Sky·Atmosphere 구성 방법을 공식 Global lighting·Atmospheric effects 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-03-practice-2',
        ('실습 ② Tween과 조명 마감', 'Practice ② Tween & Theme'),
        None,
        points(
            (('알림 배너 Tween 적용', 'Tween result banner'),
             ('상점 알림 배너에 부드러운 슬라이드 등장·퇴장 연결',
              'Animate shop result banner with smooth slide in/out')),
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
                'local banner = script.Parent:WaitForChild("BannerLabel")\n'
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
                'local banner = script.Parent:WaitForChild("BannerLabel")\n'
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
        ('최종 6대 QA 확인', 'Final Six-Point QA'),
        None,
        None,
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
        ),
        sources=['R-TEST-MODE', 'R-STUDIO-OUTPUT', 'R-UI-UDIM2'],
        review='Studio Test·Output 점검 및 UDim2 Scale 기반 반응형 UI 기준을 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-03-day4-summary',
        ('4일차', 'Day 4'),
        ('영구 저장·멀티 검증부터 대시보드 공개·판매·운영까지',
         'From DataStore and multiplayer checks to publishing and LiveOps'),
        None,
        (
            '[맥락] 6대 QA를 통과한 MyTowerDay3.rbxl을 저장하고, 4일차에는 DataStoreService 영구 저장과 '
            '2인 멀티플레이 검증을 거쳐 Creator Dashboard 공개·판매·분석·운영·홍보와 2단계 팀 프로젝트로 이어집니다.\n\n'
            '17:52~18:00 · 최종 저장 및 4일차 안내. Stop 상태에서 MyTowerDay3.rbxl을 저장하고 재열기로 파일 손상 여부를 확인한 뒤, '
            '4일차에 다룰 클라우드 게시·영구 저장·수익화·라이브 운영 흐름을 미리 짚어 준다.\n\n'
            '이미지 출처: 4일차 1·2·3교시 핵심 요약 및 MyTowerDay3.rbxl 최종 저장 체크 와이드 도식\n'
            '참고 문서(수업 설계): docs/phase-1/session-04-multiplayer-publishing/README.md'
        ),
        image=artwork(
            'p3-day4-preview.jpg',
            ('4일차 1교시 출시 준비와 영구 저장, 2교시 대시보드 공개와 판매, 3교시 분석·운영·홍보와 2단계 요약 및 3일차 최종 저장 체크 도식',
             'Summary of Day 4 covering DataStore/multiplayer, dashboard publishing/monetization, analytics/LiveOps, and Day 3 final save check'),
        ),
        sources=['R-PLACE-FILE', 'R-LOCAL-OPEN', 'R-TEST-MODE'],
        review='Stop 후 .rbxl 로컬 저장과 재열기 절차를 공식 Place files·Testing modes 문서와 대조했다. 4일차 목차는 lectures/04/lesson.py 기준이다.',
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
