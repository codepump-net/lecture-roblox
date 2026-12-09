"""2회차 웹 강의. 1·2·3교시 모두 새 슬라이드 작성 지침(명사구 제목·개조식 본문·강사 노트 맥락 및 출처 분리) 적용."""
from blocks import artwork, chapter, lecture_slide, points

SESSION = 2
DATE = '2026-12-09'
TITLE = ('로블록스 스크립팅 입문', 'Introduction to Roblox Scripting')
SUBTITLE = (
    '스크립팅 환경, Luau 문법과 타워맵 기믹·UI 구현',
    'Scripting setup, Luau syntax, and tower gimmicks & UI',
)
CURRICULUM = 'session-02-luau-growth'
TOPICS = [
    ('로블록스 스크립팅 환경', 'Roblox Scripting Environment'),
    ('스크립트 구조와 Luau', 'Script Types and Luau'),
    ('타워맵 기믹과 인터페이스', 'Tower Gimmicks and UI'),
]

HELLO_CODE = 'print("Hello, World!")\nprint("My Tower Obby Ready")'

ROJO_SETUP_CODE = (
    '# 1. Rokit 초기화 및 Rojo 추가\n'
    'rokit init\n'
    'rokit add rojo-rbx/rojo\n'
    'rokit install\n'
    '\n'
    '# 2. Studio 플러그인 설치 (최초 1회)\n'
    'rojo plugin install\n'
    '\n'
    '# 3. Hello World 프로젝트 생성 및 동기화\n'
    'rojo init\n'
    'rojo serve'
)

HIERARCHY_CODE = (
    'local pad = script.Parent\n'
    'pad.Color = Color3.fromRGB(255, 170, 0)\n'
    'pad.Transparency = 0.3\n'
    'pad.CanCollide = true\n'
    'pad.Material = Enum.Material.Neon'
)

VARS_CODE = (
    'local stageName = "Lava Floor" -- string\n'
    'local jumpBoost = 14           -- number\n'
    'local isActive = true          -- boolean\n'
    'local reward = nil             -- nil\n'
    '\n'
    'print(stageName, jumpBoost, isActive)'
)

IF_CODE_KO = (
    'local health = 0\n'
    '\n'
    'if health <= 0 then\n'
    '    print("리스폰 필요")\n'
    'elseif health < 50 then\n'
    '    print("위험 상태")\n'
    'else\n'
    '    print("안전 상태")\n'
    'end'
)

IF_CODE_EN = (
    'local health = 0\n'
    '\n'
    'if health <= 0 then\n'
    '    print("Respawn needed")\n'
    'elseif health < 50 then\n'
    '    print("Low health")\n'
    'else\n'
    '    print("Safe")\n'
    'end'
)

LOOP_CODE_KO = (
    '-- 정해진 횟수 반복 (카운트다운)\n'
    'for count = 3, 1, -1 do\n'
    '    print("출발:", count)\n'
    '    task.wait(1)\n'
    'end\n'
    '\n'
    '-- 무한 반복 (반드시 task.wait 포함)\n'
    'while true do\n'
    '    task.wait(1)\n'
    'end'
)

LOOP_CODE_EN = (
    '-- Fixed count loop (countdown)\n'
    'for count = 3, 1, -1 do\n'
    '    print("Go:", count)\n'
    '    task.wait(1)\n'
    'end\n'
    '\n'
    '-- Infinite loop (always include task.wait)\n'
    'while true do\n'
    '    task.wait(1)\n'
    'end'
)

EVENT_CODE_KO = (
    'local pad = script.Parent\n'
    'local busy = false\n'
    '\n'
    'local function onTouch(hit)\n'
    '    if busy then return end\n'
    '    local hum = hit.Parent:FindFirstChild("Humanoid")\n'
    '    if not hum then return end\n'
    '    busy = true\n'
    '    print("캐릭터 접촉!")\n'
    '    task.wait(1)\n'
    '    busy = false\n'
    'end\n'
    'pad.Touched:Connect(onTouch)'
)

EVENT_CODE_EN = (
    'local pad = script.Parent\n'
    'local busy = false\n'
    '\n'
    'local function onTouch(hit)\n'
    '    if busy then return end\n'
    '    local hum = hit.Parent:FindFirstChild("Humanoid")\n'
    '    if not hum then return end\n'
    '    busy = true\n'
    '    print("Character touched!")\n'
    '    task.wait(1)\n'
    '    busy = false\n'
    'end\n'
    'pad.Touched:Connect(onTouch)'
)

BLINK_CODE = (
    'local pad = script.Parent\n'
    '\n'
    'while true do\n'
    '    pad.Transparency = 0\n'
    '    pad.Color = Color3.fromRGB(50, 190, 110)\n'
    '    task.wait(1)\n'
    '    pad.Transparency = 0.6\n'
    '    pad.Color = Color3.fromRGB(230, 80, 80)\n'
    '    task.wait(1)\n'
    'end'
)

TOUCH_PRACTICE_CODE = (
    'local pad = script.Parent\n'
    'local busy = false\n'
    '\n'
    'local function onTouch(hit)\n'
    '    if busy then return end\n'
    '    if not hit.Parent:FindFirstChild("Humanoid") then return end\n'
    '    busy = true\n'
    '    pad.Color = Color3.fromRGB(255, 200, 40)\n'
    '    task.wait(1)\n'
    '    pad.Color = Color3.fromRGB(80, 170, 255)\n'
    '    busy = false\n'
    'end\n'
    'pad.Touched:Connect(onTouch)'
)

KILLPART_CODE = (
    'local lava = script.Parent\n'
    '\n'
    'local function onTouch(hit)\n'
    '    local hum = hit.Parent:FindFirstChild("Humanoid")\n'
    '    if hum then\n'
    '        hum.Health = 0\n'
    '    end\n'
    'end\n'
    'lava.Touched:Connect(onTouch)'
)

FADEPAD_CODE = (
    'local pad = script.Parent\n'
    'local busy = false\n'
    '\n'
    'local function onTouch(hit)\n'
    '    if busy then return end\n'
    '    if not hit.Parent:FindFirstChild("Humanoid") then return end\n'
    '    busy = true\n'
    '    task.wait(0.5)\n'
    '    pad.Transparency = 1\n'
    '    pad.CanCollide = false\n'
    '    task.wait(2)\n'
    '    pad.Transparency = 0\n'
    '    pad.CanCollide = true\n'
    '    busy = false\n'
    'end\n'
    'pad.Touched:Connect(onTouch)'
)

BOOSTPAD_CODE = (
    'local pad = script.Parent\n'
    'local busy = false\n'
    '\n'
    'local function onTouch(hit)\n'
    '    if busy then return end\n'
    '    local hum = hit.Parent:FindFirstChild("Humanoid")\n'
    '    if not hum then return end\n'
    '    busy = true\n'
    '    hum.UseJumpPower = false\n'
    '    hum.JumpHeight = 14\n'
    '    task.wait(3)\n'
    '    hum.JumpHeight = 7.2\n'
    '    busy = false\n'
    'end\n'
    'pad.Touched:Connect(onTouch)'
)

UI_BUTTON_CODE_KO = (
    '-- TextButton 아래 LocalScript\n'
    'local button = script.Parent\n'
    'local panel = button.Parent.HelpPanel\n'
    '\n'
    'local function onToggle()\n'
    '    panel.Visible = not panel.Visible\n'
    '    if panel.Visible then\n'
    '        button.Text = "안내 닫기"\n'
    '    else\n'
    '        button.Text = "안내 열기"\n'
    '    end\n'
    'end\n'
    'button.Activated:Connect(onToggle)'
)

UI_BUTTON_CODE_EN = (
    '-- LocalScript inside TextButton\n'
    'local button = script.Parent\n'
    'local panel = button.Parent.HelpPanel\n'
    '\n'
    'local function onToggle()\n'
    '    panel.Visible = not panel.Visible\n'
    '    if panel.Visible then\n'
    '        button.Text = "Close Help"\n'
    '    else\n'
    '        button.Text = "Open Help"\n'
    '    end\n'
    'end\n'
    'button.Activated:Connect(onToggle)'
)


FIRST_HOUR = [
    dict(
        chapter(
            1,
            TOPICS[0],
            [
                ('Studio 스크립팅 환경 · Output · 디버깅', 'Studio scripting tools, Output, and debugging'),
                ('Hello World 실행과 오류 읽기 실습', 'Hello World execution and error reading'),
                ('Rokit · Rojo 외부 개발환경 구축 소개', 'External workflow with Rokit and Rojo'),
            ],
        ),
        note=(
            '[맥락] 1교시에서는 Roblox Studio의 스크립팅 환경과 Rokit·Rojo 기반 외부 개발환경을 익히고, 첫 Hello World 프로젝트를 실행합니다.\n\n'
            '15:00~15:02 · 1교시 도입. 1일차에 블록 배치만으로 타워 Obby를 완성했다면, 오늘 2일차 1교시는 코드를 작성·실행·점검하는 개발환경을 먼저 손에 익히는 시간임을 안내한다.\n\n'
            '참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md'
        ),
    ),
    lecture_slide(
        'chapter-01-why-scripting',
        ('스크립팅이 필요한 이유', 'Why Scripting Matters'),
        ('정적인 타워 블록에 반응·규칙·움직임을 더하는 스크립트', 'Adding rules, reactions, and motion to static tower blocks'),
        None,
        (
            '[맥락] 1일차에 블록 배치만으로 완성한 80×80 타워 Obby는 아직 정적인 공간이지만, 스크립트를 더하면 플레이어에 반응하고 스스로 움직이는 살아있는 게임으로 발전시킬 수 있습니다.\n\n'
            '15:02~15:06 · 동기 부여. 어제 만든 타워는 점프해서 오를 수는 있지만 용암에 닿아도 죽지 않고 발판이 사라지거나 도착 시 축포가 터지지도 않는다. 오늘 3시간 동안 바로 그 정적 타워에 규칙과 UI를 입혀 진짜 게임으로 완성함을 예고한다.\n\n'
            '이미지 출처: 1일차 80×80 타워 예제(ObbySample) 화면과 2일차 확장 기믹 비교 교육용 와이드 도식\n'
            '참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md'
        ),
        image=artwork(
            'p1-why-scripting.jpg',
            ('1일차 정적 타워 Obby와 2일차 스크립트 기믹·UI 적용 비교 도식', 'Comparison of Day 1 static tower Obby and Day 2 scripted gimmicks and UI'),
        ),
        review='1일차 80×80 타워 과제에서 2일차 스크립팅으로 이어지는 교수 설계 슬라이드다.',
    ),
    lecture_slide(
        'chapter-01-studio-env',
        ('Studio 스크립팅 환경', 'Studio Scripting Workspace'),
        ('편집·탐색·출력·분석 도구가 한곳에 통합된 제작 환경', 'Integrated editor, explorer, output, and analysis tools'),
        points(
            (('Script 탭 · 편집기', 'Script tab & editor'),
             ('Explorer에서 Script 생성·더블클릭 시 즉시 열림', 'Opens on Script creation or double-click in Explorer')),
            (('Script Analysis', 'Script Analysis'),
             ('Script 탭 Analysis 버튼 · 문법 오류·경고 실시간 표시', 'Analysis button in Script tab · live errors and warnings')),
            (('Output · Command Bar', 'Output & Command Bar'),
             ('Window 메뉴 또는 Script 탭에서 실행 로그·즉시 실행', 'Run logs and one-liners via Window menu or Script tab')),
        ),
        (
            '[맥락] 이를 위해 Roblox Studio는 별도 프로그램 없이도 Script 탭, Script Editor, Explorer, Output, Script Analysis, Command Bar가 한곳에 통합된 스크립팅 환경을 기본 제공합니다.\n\n'
            '15:06~15:11 · Studio 스크립팅 지도. 1일차에 익힌 4대 영역(상단 툴바·뷰포트·Explorer·Properties)에 오늘 Script Editor·Output·Script Analysis·Command Bar가 추가된다. 별도 IDE 설치 없이 Studio 안에서 바로 코딩하고 Play로 검증할 수 있음을 짚는다.\n\n'
            '이미지 출처: Roblox Creator Hub 공식 문서(Script Editor · Output · Debugging)의 실제 Studio 인터페이스 화면 결합'
        ),
        image=artwork(
            'p1-studio-env.jpg',
            ('Roblox Studio 공식 Script 탭, Script Editor, Output 창 통합 구성 화면', 'Official Roblox Studio Script tab, Script Editor, and Output window composite'),
            ('Studio 스크립팅 3대 영역 · Roblox Creator Hub(2026.12)', 'Three Studio scripting areas · Roblox Creator Hub (Dec 2026)'),
        ),
        sources=['R-SCRIPT-EDITOR', 'R-STUDIO-OUTPUT', 'R-STUDIO-COMMAND', 'R-STUDIO-OVERVIEW'],
        review='Script Editor 자동 열림, Script 탭 Analysis·Output·Debugging 도구와 Window 메뉴 접근 경로를 Roblox 공식 Script Editor·Output·Studio interface 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-script-editor',
        ('스크립트 편집기 핵심 기능', 'Script Editor Features'),
        ('자동 완성·구문 검사·탐색 기능으로 오타와 실수 최소화', 'Autocomplete, linting, and navigation to cut typos'),
        points(
            (('자동 완성 (Autocomplete)', 'Autocomplete'),
             ('데이터 모델·변수·API 제안 · Tab/Enter로 즉시 입력', 'Data model, variable, and API hints · accept with Tab/Enter')),
            (('실시간 구문 검사', 'Real-time linting'),
             ('오류·경고 밑줄 표시 · 마우스 올려 원인 진단 확인', 'Error/warning underlines · hover for diagnostic details')),
            (('탐색 · 찾기 · 바꾸기', 'Navigate & find/replace'),
             ('Ctrl+F(⌘F) 찾기·바꾸기 · Ctrl+Shift+F 전체 검색', 'Ctrl+F (⌘F) find/replace · Ctrl+Shift+F project search')),
            (('다중 커서 · Code Assist', 'Multi-cursor & Code Assist'),
             ('Alt(⌥)+클릭 동시 편집 · AI 코드 제안 참고 지원', 'Alt (⌥)+click multi-edit · optional AI code suggestions')),
        ),
        (
            '[맥락] 그중 코드를 작성하는 Script Editor는 자동 완성(Autocomplete), 실시간 구문 검사(Linter), 코드 접기, 찾기·바꾸기 기능을 지원해 초심자도 오타와 문법 실수를 줄이며 빠르게 코드를 입력할 수 있습니다.\n\n'
            '15:11~15:16 · 편집기 기능 안내. 비전공자가 가장 많이 겪는 문제는 철자 오타다. 끝까지 손으로 다 치려 하지 말고 자동 완성 목록에서 ↑/↓로 고른 뒤 Tab이나 Enter를 누르는 습관을 강조한다. Code Assist는 보조 도구이며 생성 코드를 반드시 직접 확인·테스트해야 함을 함께 안내한다.\n\n'
            '이미지 출처: Roblox Creator Hub 공식 Script Editor 문서의 Autocomplete·Script Analysis·Find/Replace 실제 화면 결합'
        ),
        image=artwork(
            'p1-script-editor.jpg',
            ('Roblox Studio 공식 Autocomplete, Script Analysis, Find/Replace 실제 화면', 'Official Roblox Studio Autocomplete, Script Analysis, and Find/Replace views'),
            ('Script Editor 지원 기능 · Roblox Creator Hub(2026.12)', 'Script Editor features · Roblox Creator Hub (Dec 2026)'),
        ),
        sources=['R-SCRIPT-EDITOR'],
        review='Autocomplete(데이터 모델·변수·API 제안 및 Tab/Enter 확정), Script Analysis 실시간 진단, Find/Replace 단축키, Multi-cursor, Code Assist 주의사항을 공식 Script Editor 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-output-debug',
        ('실행 확인과 디버깅 도구', 'Output and Debugging Tools'),
        ('Output 로그·Command Bar 즉시 실행·중단점 점검', 'Output logs, Command Bar tests, and breakpoints'),
        points(
            (('Output 창 필터 · 지우기', 'Output filters & clear'),
             ('print·warn·오류 표시 · 유형/컨텍스트 필터 · Ctrl+K 지우기', 'Shows print, warn, errors · type/context filter · Ctrl+K clear')),
            (('중단점 (Breakpoint)', 'Breakpoints'),
             ('줄 번호 옆 여백 클릭 · 빨간 점 위치에서 실행 일시 정지', 'Click line gutter · pause execution at the red dot')),
            (('단계 실행 · Watch', 'Stepping & Watch'),
             ('F11(Step Into)·F10(Step Over)로 한 줄씩 변수 점검', 'Inspect variables line by line with F11 and F10')),
            (('Command Bar', 'Command Bar'),
             ('Window → Script → Command Bar · 한 줄 Luau 즉시 실행', 'Window → Script → Command Bar · run one-line Luau')),
        ),
        (
            '[맥락] 작성한 코드가 의도대로 동작하는지는 Output 창에서 실행 로그와 오류 위치를 확인하고, Command Bar로 한 줄 명령을 즉시 시험하거나 중단점(Breakpoint)으로 실행 흐름을 멈춰 점검합니다.\n\n'
            '15:16~15:21 · 디버깅 도구 안내. 오늘 입문 단계에서는 Output 창과 Command Bar를 주로 쓰고, 중단점(Breakpoint)과 Step Over(F10)·Watch는 코드가 길어질 때 쓰는 강력한 도구로 존재와 위치만 확실히 눈에 익혀 둔다.\n\n'
            '이미지 출처: Roblox Creator Hub 공식 Output·Debugging 문서의 실제 창 도해 및 중단점·스텝 도구 화면 결합'
        ),
        image=artwork(
            'p1-output-debug.jpg',
            ('Roblox Studio 공식 Output 창 도해, 활성 Breakpoint, 단계 실행 도구 화면', 'Official Roblox Studio Output diagram, active Breakpoint, and stepping toolbar'),
            ('Output · Breakpoint · Stepping · Roblox Creator Hub(2026.12)', 'Output, Breakpoint, Stepping · Roblox Creator Hub (Dec 2026)'),
        ),
        sources=['R-STUDIO-OUTPUT', 'R-STUDIO-DEBUGGING', 'R-STUDIO-COMMAND'],
        review='Output 창의 유형·컨텍스트·검색 필터와 Ctrl+K(⌘K) 지우기, Breakpoint 여백 클릭 설정·노란 활성 화살표·F11/F10/Shift+F11 단계 실행, Command Bar 경로를 공식 Output·Debugging·Studio interface 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-hello-world',
        ('실습 ① Hello World', 'Practice ① Hello World'),
        ('첫 Script 생성 후 print 실행과 Output 출력 확인', 'Create first Script, run print, and check Output'),
        points(
            (('1. 파일 · Output 열기', '1. Open place & Output'),
             ('1일차 타워 파일 열기 · Window → Output 창 활성화', 'Open Day 1 tower file · enable Window → Output')),
            (('2. Script 추가', '2. Insert Script'),
             ('ServerScriptService 옆 + 클릭 → Script 선택·이름 변경', 'Click + on ServerScriptService → add and rename Script')),
            (('3. 코드 작성', '3. Write code'),
             ('기본 줄 아래 내 타워 인사말 print() 한 줄 추가', 'Add a custom print() line below the default greeting')),
            (('4. Play 확인 · Stop', '4. Play check & Stop'),
             ('▶ Play 실행 → Output 두 줄 확인 후 ■ Stop 복귀', 'Press ▶ Play → verify two Output lines → press ■ Stop')),
        ),
        (
            '[맥락] 이제 직접 내 1일차 타워 파일(또는 제공 예제 파일)의 ServerScriptService에 첫 Script를 추가하고 `print("Hello, World!")`를 실행해 Output 창에 인사말이 출력되는지 확인해 봅니다.\n\n'
            '15:21~15:29 · 개인 실습 ① (8분). 1일차 타워 과제가 없는 수강생은 제공 예제 파일(ObbySample)로 바로 합류시킨다. Script를 추가하면 기본으로 print("Hello world!")가 들어 있음을 확인시키고, 직접 따옴표 안 문구를 수정하거나 두 번째 print() 줄을 추가해 Play → Output 확인 → Stop까지 전원 완주를 점검한다.\n\n'
            '참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=32,
            label=('ServerScriptService / HelloScript', 'ServerScriptService / HelloScript'),
            text=(HELLO_CODE, HELLO_CODE),
        ),
        sources=['R-SCRIPT-INTRO', 'R-STUDIO-OUTPUT', 'R-TEST-MODE', 'R-STUDIO-EXPLORER'],
        review='ServerScriptService에 Script를 삽입해 print()를 작성하고 Play·Output·Stop으로 확인하는 절차를 공식 Create a script·Output·Testing modes·Explorer 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-error-command',
        ('실습 ② 오류 읽기와 실행', 'Practice ② Errors & Command Bar'),
        ('Output 오류 추적과 Command Bar 한 줄 실행 체험', 'Trace Output errors and run one-liners in Command Bar'),
        points(
            (('1. 의도적 오타 만들기', '1. Trigger a typo'),
             ('HelloScript 1번 줄의 닫는 괄호 ) 삭제 후 Play 실행', 'Remove closing ) on line 1 of HelloScript and press Play')),
            (('2. 빨간 오류 클릭 이동', '2. Click red error'),
             ('Output 빨간 줄 클릭 → 오류가 난 스크립트·줄로 즉시 이동', 'Click red Output error → jump straight to script line')),
            (('3. 수정 후 재확인', '3. Fix and re-verify'),
             ('■ Stop → 괄호 복구 → 다시 Play해 정상 출력 확인', 'Press ■ Stop → restore ) → rerun Play to confirm')),
            (('4. Command Bar 시험', '4. Try Command Bar'),
             ('하단 Command Bar에 print("OK", 10 + 20) 입력·Enter', 'Run print("OK", 10 + 20) in Command Bar with Enter')),
        ),
        (
            '[맥락] 이어 코드에 일부러 오타를 넣어 Output의 빨간 오류 메시지와 줄 번호 클릭 이동을 직접 익히고, Command Bar에서 간단한 출력 명령을 실행하며 오류를 두려워하지 않는 습관을 기릅니다.\n\n'
            '15:29~15:37 · 개인 실습 ② (8분). 초심자는 빨간 오류가 뜨면 당황해 코드를 지워 버리곤 한다. 오류가 "어느 스크립트 몇 번째 줄이 문제인지 알려 주는 친절한 힌트"임을 직접 클릭 이동으로 체감시킨다. 마지막에 Command Bar를 열어 Play 없이도 한 줄 Luau를 즉시 시험할 수 있음을 확인한다.\n\n'
            '이미지 출처: Roblox Studio 공식 Output 오류 추적 및 Command Bar 실행 흐름을 정리한 교육용 도식'
        ),
        image=artwork(
            'p1-error-command.jpg',
            ('닫는 괄호 누락 시 Output 빨간 오류 추적과 Command Bar 즉시 실행 흐름 도식', 'Diagram of missing parenthesis Output error traceback and Command Bar execution'),
            ('오류 추적 · Command Bar 실행 흐름 · 수업 실습 도식', 'Error traceback and Command Bar flow · class diagram'),
        ),
        sources=['R-STUDIO-OUTPUT', 'R-SCRIPT-EDITOR', 'R-STUDIO-COMMAND', 'R-TEST-MODE'],
        review='Script Editor 구문 오류 밑줄, Output의 오류 표시·줄 번호 확인, Command Bar의 Luau 즉시 실행 동작을 공식 Script Editor·Output·Studio interface 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-external-tools',
        ('외부 도구 · Rokit과 Rojo', 'External Tools · Rokit & Rojo'),
        ('VS Code·Git 환경에서 로블록스 코드를 작성하는 심화 방식', 'Workflow for coding Roblox in VS Code and Git'),
        None,
        (
            '[맥락] 한편 VS Code나 Git 같은 외부 개발 도구에 이미 익숙한 수강생이라면, Studio 내장 편집기 대신 도구 관리자인 Rokit과 동기화 도구인 Rojo를 조합해 익숙한 에디터와 협업 환경을 그대로 활용할 수 있습니다.\n\n'
            '15:37~15:42 · 심화 소개(개발 친숙자 대상). 비전공자는 "현업이나 전공 팀에서는 이런 도구도 쓰는구나" 수준으로 가볍게 듣고, 이미 VS Code와 Git을 쓰는 수강생은 2단계 팀 프로젝트·해커톤에서 훨씬 쾌적하게 협업할 수 있음을 강조한다.\n\n'
            '이미지 출처: Studio 내장 편집기와 Rokit·Rojo 기반 외부 도구 워크플로우 비교 교육용 와이드 도식'
        ),
        image=artwork(
            'p1-external-tools.jpg',
            ('Roblox Studio 내장 편집기와 Rokit·Rojo 기반 외부 도구 워크플로우 비교', 'Comparison of built-in Studio editor and external Rokit + Rojo workflow'),
        ),
        sources=['R-ROKIT-DOCS', 'R-ROJO-INSTALL'],
        review='Rokit의 Roblox 프로젝트 툴체인 관리 역할과 Rojo의 로컬 파일–Studio 동기화 역할을 Rokit 공식 README 및 Rojo v7 공식 Installation 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-rokit-rojo-arch',
        ('Rokit · Rojo 연동 구조', 'Rokit & Rojo Architecture'),
        ('Rokit 버전 관리와 Rojo의 로컬–Studio 실시간 동기화', 'Rokit tool versions and live Rojo sync to Studio'),
        None,
        (
            '[맥락] 이 워크플로우에서는 Rokit이 프로젝트별 도구 버전을 일관되게 관리하고, Rojo가 로컬의 `.luau` 파일과 `default.project.json` 설정을 Studio Rojo 플러그인으로 실시간 동기화합니다.\n\n'
            '15:42~15:46 · 아키텍처 도식 설명. 4단계 화살표를 따라 ① Rokit(`rokit.toml`)이 팀원 간 도구 버전을 맞추고 ② 로컬 폴더(`src/`, `default.project.json`)에서 코드를 편집하면 ③ `rojo serve`(기본 `localhost:34872`)가 변경을 감지해 ④ Studio Rojo 플러그인(Connect)으로 Explorer에 실시간 반영하는 구조를 한눈에 짚는다.\n\n'
            '이미지 출처: Rokit 공식 README와 Rojo v7 공식 문서(Installation · Creating a New Game)를 바탕으로 제작한 와이드 연동 아키텍처 도식'
        ),
        image=artwork(
            'p1-rokit-rojo-arch.jpg',
            ('Rokit rokit.toml, 로컬 Luau 파일과 default.project.json, rojo serve, Roblox Studio Rojo 플러그인 실시간 동기화 4단계 구조도', '4-step architecture diagram from Rokit and local Luau files through rojo serve to Roblox Studio Rojo plugin live sync'),
        ),
        sources=['R-ROKIT-DOCS', 'R-ROJO-INSTALL', 'R-ROJO-NEWGAME'],
        review='Rokit의 프로젝트별 도구 관리(rokit.toml), Rojo의 default.project.json·src/ 구조, rojo serve(localhost:34872) 및 Studio 플러그인 Connect 실시간 동기화 흐름을 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-rokit-rojo-setup',
        ('Rojo 환경 구축 4단계', '4-Step Rojo Setup'),
        ('Rokit 초기화부터 rojo serve·Studio 플러그인 연결까지', 'From Rokit init to rojo serve and Studio Connect'),
        points(
            (('1. Rokit으로 Rojo 설치', '1. Install Rojo via Rokit'),
             ('rokit init → rokit add rojo-rbx/rojo → rokit install', 'Run rokit init, rokit add rojo-rbx/rojo, rokit install')),
            (('2. Studio 플러그인 설치', '2. Install Studio plugin'),
             ('rojo plugin install 실행 또는 Creator Marketplace 설치', 'Run rojo plugin install or install from Marketplace')),
            (('3. 프로젝트 생성 · 실행', '3. Init & serve project'),
             ('rojo init으로 Hello World 생성 → rojo serve 서버 실행', 'Create Hello World with rojo init, then run rojo serve')),
            (('4. Studio Connect 연결', '4. Connect in Studio'),
             ('Studio Plugins 탭 → Rojo → Connect 클릭 시 실시간 반영', 'Studio Plugins tab → Rojo → Connect for live sync')),
        ),
        (
            '[맥락] 실제 구축은 `rokit init`과 `rokit add rojo-rbx/rojo`로 도구를 준비한 뒤 `rojo init`으로 Hello World 프로젝트를 만들고, `rojo serve`와 Studio 플러그인의 Connect를 눌러 로컬 코드를 Studio에 반영하는 4단계로 이루어집니다.\n\n'
            '15:46~15:52 · 구축 절차 안내(강사 시연 또는 명령 흐름 설명). Rokit 자체 설치는 공식 README의 macOS/Linux(`install.sh`)·Windows(`install.ps1` 또는 `rokit.exe`) 안내를 따른다. VS Code 사용자는 Rojo VS Code 확장(`Rojo: Open Menu`)으로도 동일 흐름을 실행할 수 있음을 덧붙인다.\n\n'
            '참고 문서: Rokit 공식 README, Rojo v7 공식 Installation · Creating a New Game'
        ),
        code=dict(
            kind='code',
            language='bash',
            width=36,
            label=('Terminal · Rokit + Rojo 구축 명령', 'Terminal · Rokit + Rojo setup'),
            text=(ROJO_SETUP_CODE, ROJO_SETUP_CODE),
        ),
        sources=['R-ROKIT-DOCS', 'R-ROJO-INSTALL', 'R-ROJO-NEWGAME'],
        review='rokit init, rokit add rojo-rbx/rojo, rokit install, rojo plugin install, rojo init, rojo serve 및 Studio Plugins 탭 Rojo Connect 절차를 Rokit·Rojo v7 공식 원문과 대조했다.',
    ),
    lecture_slide(
        'chapter-01-studio-mcp',
        ('Studio MCP 연동 방법', 'Connecting Studio MCP'),
        ('내장 MCP 서버로 AI 코딩 도구와 Studio를 직접 연결', 'Link AI coding tools directly to Studio\'s built-in MCP server'),
        None,
        (
            '[맥락] 더 나아가 Roblox Studio 내장 MCP(Model Context Protocol) 서버를 켜고 Quick connect로 Antigravity·Cursor·Claude Code·VS Code 같은 AI 코딩 도구를 연결하면, AI가 열린 Studio의 스크립트 편집·Luau 실행·플레이 테스트까지 직접 도울 수 있습니다.\n\n'
            '15:48~15:52 · 심화 소개 · Studio MCP 연동(개발·AI 친숙자 선택). 별도 외부 서버를 컴파일하지 않고 Studio에 기본 내장된 MCP 서버를 켜는 3단계와 Quick connect 지원 도구(Antigravity·Cursor·Claude Code·VS Code·Codex CLI·Gemini CLI)를 안내한다. 연결 후에는 AI가 열린 Place를 직접 수정할 수 있으므로 반드시 신뢰하는 클라이언트만 연결하고 중요한 작업 전 저장하는 습관을 강조한다.\n\n'
            '이미지 출처: Roblox Creator Hub 공식 문서(Connect to the Roblox Studio MCP server, 2026.12) 기반 와이드 연동 흐름 도식'
        ),
        image=artwork(
            'p1-studio-mcp.jpg',
            ('Roblox Studio 내장 MCP 서버 활성화, Quick Connect 지원 AI 클라이언트, 수동 JSON/CLI 경로 및 보안 주의 도식', 'Diagram of enabling Roblox Studio MCP server, Quick Connect AI clients, manual JSON/CLI paths, and security note'),
        ),
        sources=['R-STUDIO-MCP'],
        review='Studio 내장 MCP 서버(stdio), Assistant → … → Manage MCP Servers → Enable Studio as MCP server, Quick connect 지원 7종 클라이언트, macOS/Windows 수동 경로, 녹색 표시등 및 보안 경고를 공식 Connect to the Roblox Studio MCP server 문서(2026-12-07 갱신)와 대조했다.',
    ),
    lecture_slide(
        'chapter-01-wrapup',
        ('개발환경 선택 가이드', 'Choosing Your Setup'),
        ('Studio 공통 실습 기준과 Rojo·MCP 선택 병행 안내', 'Studio baseline for class and optional Rojo/MCP setup'),
        None,
        (
            '[맥락] 이처럼 수업의 공통 실습은 누구나 바로 따라올 수 있는 Studio 내장 환경으로 진행하되 개발·AI 친숙자는 Rojo와 Studio MCP를 병행할 수 있으며, 잠시 뒤 2교시에서는 이 환경 위에서 세 가지 스크립트 구조와 Luau 언어의 특징·문법을 본격적으로 배워 봅니다.\n\n'
            '15:52~15:55 · 1교시 정리. Rojo와 MCP는 심화 선택 도구이므로 설치 때문에 막힐 필요가 전혀 없으며, 수업 중에는 Studio 내장 환경으로 함께 나아감을 안심시키며 마무리한다.\n\n'
            '15:55~16:00 · 휴식.\n\n'
            '이미지 출처: 수업 공통 Studio 트랙과 개발 친숙자 Rojo·MCP 트랙 선택 가이드 교육용 와이드 도식\n'
            '참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md'
        ),
        image=artwork(
            'p1-env-choice.jpg',
            ('수업 공통 Studio 내장 편집기 트랙과 개발 친숙자 Rokit·Rojo·Studio MCP 병행 트랙 선택 가이드 도식', 'Guide comparing the default Studio editor track and optional Rokit, Rojo, and Studio MCP track'),
        ),
        review='수업 공통 실습 기준(Studio)과 개발·AI 친숙자 선택 병행(Rojo·MCP) 운영 방침을 안내하는 교수 설계 슬라이드다.',
    ),
]

SECOND_HOUR = [
    dict(
        chapter(
            2,
            TOPICS[1],
            [
                ('서버·클라이언트와 Script 3종 구분', 'Server/client roles and three Script types'),
                ('Luau 언어 특징과 핵심 문법 6종', 'Luau language traits and core syntax'),
                ('실제 게임 상황 가정 Studio 실습', 'Hands-on Studio practice in game context'),
            ],
        ),
        note=(
            '[맥락] 2교시에서는 Script·LocalScript·ModuleScript의 역할과 실행 위치를 구분하고, 실제 게임 상황을 가정해 Luau 언어의 특징과 핵심 문법을 실습합니다.\n\n'
            '16:00~16:02 · 2교시 도입. 1교시에 준비한 개발환경 위에서 이제 로블록스 코드의 세 가지 그릇(Script·LocalScript·ModuleScript)과 공식 언어 Luau의 핵심 문법을 타워 게임 상황에 맞춰 익힌다.\n\n'
            '참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md'
        ),
    ),
    lecture_slide(
        'chapter-02-client-server',
        ('서버와 클라이언트의 역할', 'Server and Client Roles'),
        ('멀티플레이 게임의 공용 규칙(서버)과 개별 화면(클라이언트)', 'Shared rules on the server and personal views on each client'),
        points(
            (('기본 멀티플레이 구조', 'Multiplayer by default'),
             ('모든 로블록스 게임은 1개 서버와 다수 클라이언트로 동작', 'Every Roblox experience runs on one server and many clients')),
            (('서버 (Server)', 'Server'),
             ('게임 상태의 최종 권한 · 변경 사항을 복제(Replication)', 'Final authority on game state · replicates updates to all')),
            (('클라이언트 (Client)', 'Client'),
             ('각 플레이어 기기에서 3D 렌더링 · 입력 · 로컬 UI 처리', 'Renders 3D world, handles input, and runs local UI')),
        ),
        (
            '[맥락] 로블록스 멀티플레이 게임은 모든 플레이어가 공유하는 규칙을 처리하는 ‘서버’와 각 플레이어의 화면·입력을 다루는 ‘클라이언트’로 나뉘어 동작합니다.\n\n'
            '16:02~16:06 · 서버–클라이언트 개념. Script와 LocalScript를 왜 나누는지 이해하려면 먼저 “모두가 함께 보는 공용 규칙 = 서버”, “내 화면과 입력 = 클라이언트” 구분이 필요하다. 공식 도해의 1대다 연결 구조를 짚어 준다.\n\n'
            '이미지 출처: Roblox Creator Hub 공식 Client-server runtime 문서 도해(Client-Server-Model.png)와 역할 요약 결합'
        ),
        image=artwork(
            'p2-client-server.jpg',
            ('Roblox 공식 Client-Server 연결 도해와 서버·클라이언트 역할 비교', 'Official Roblox Client-Server diagram and role comparison'),
            ('Client-Server 모델 · Roblox Creator Hub(2026.12)', 'Client-Server model · Roblox Creator Hub (Dec 2026)'),
        ),
        sources=['R-CLIENT-SERVER'],
        review='Roblox의 기본 멀티플레이 클라이언트–서버 구조, 서버 최종 권한과 Replication, 클라이언트의 3D 렌더링·로컬 UI 실행을 공식 Client-server runtime 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-script-types',
        ('Script 3종의 역할 비교', 'Three Script Types'),
        ('서버·클라이언트·공용 모듈 3종 스크립트 역할 구분', 'Distinguishing server, client, and shared module scripts'),
        None,
        (
            '[맥락] 서버 규칙은 `Script`, 플레이어 개별 화면·입력은 `LocalScript`, 여러 스크립트가 함께 쓰는 공용 코드는 `ModuleScript`에 나누어 작성합니다.\n\n'
            '16:06~16:10 · Script 3종 비교. 3교시 타워맵에서 파트 기믹(킬파트·사라지는 발판)은 `Script`로, 화면 HUD와 버튼은 `LocalScript`로 작성하게 됨을 미리 연결해 목적 의식을 분명히 한다.\n\n'
            '이미지 출처: Roblox Creator Hub 공식 Script types and locations 문서 기반 3종 스크립트 역할 비교 와이드 도식'
        ),
        image=artwork(
            'p2-script-types.jpg',
            ('Script, LocalScript, ModuleScript 3종의 실행 주체와 용도 비교 도식', 'Comparison diagram of Script, LocalScript, and ModuleScript roles'),
        ),
        sources=['R-SCRIPT-LOCATIONS'],
        review='Script(Legacy 기본 서버 실행 및 RunContext), LocalScript(클라이언트 전용), ModuleScript(require() 재사용)의 정의를 공식 Script types and locations 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-script-locations',
        ('스크립트 실행 위치 규칙', 'Script Execution Locations'),
        ('배치 컨테이너와 RunContext에 따른 실행·미실행 차이', 'How Explorer containers and RunContext govern execution'),
        None,
        (
            '[맥락] `Script`는 `ServerScriptService`나 `Workspace`에서, `LocalScript`는 `StarterPlayerScripts`·`StarterGui` 등 클라이언트 컨테이너에서, `ModuleScript`는 `ReplicatedStorage` 등에서 `require()`로 실행됩니다.\n\n'
            '16:10~16:14 · 실행 위치 규칙. 초심자가 가장 자주 겪는 "코드는 맞는데 왜 아무 일도 안 일어나죠?"의 1순위 원인이 잘못된 폴더 배치다. `ReplicatedStorage`에 일반 `Script`를 넣으면 실행되지 않음을 표로 강조한다.\n\n'
            '이미지 출처: Roblox Creator Hub 공식 Script types and locations 문서 기반 컨테이너별 실행 규칙 와이드 표'
        ),
        image=artwork(
            'p2-script-locations.jpg',
            ('Explorer 5대 컨테이너별 Script와 LocalScript 실행 가능 여부 비교표', 'Table of Script and LocalScript execution across five Explorer containers'),
        ),
        sources=['R-SCRIPT-LOCATIONS', 'R-DATA-MODEL'],
        review='ServerScriptService·Workspace·StarterPlayerScripts·StarterGui·ReplicatedStorage별 Script(Legacy)와 LocalScript 실행 여부를 공식 Script types and locations·Data model 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-luau-features',
        ('Luau 언어의 핵심 특징', 'Core Traits of Luau'),
        ('Lua 5.1 기반의 빠른 성능·점진적 타입·엔진 통합 언어', 'Fast, gradually typed Lua 5.1 derivative built for Roblox'),
        None,
        (
            '[맥락] Luau는 Lua 5.1을 기반으로 Roblox가 자체 개발한 언어로, 빠른 실행 성능, 점진적 타입 검사, `task` 라이브러리 등 실제 게임 개발에 최적화된 기능을 제공합니다.\n\n'
            '16:14~16:18 · Luau 언어 특징. Python·JavaScript를 조금 아는 수강생은 특히 "목록(배열)이 1부터 시작한다", "같지 않음은 `!=`이 아니라 `~=`", "숫자 `0`도 참(`true`)으로 평가된다"는 세 가지를 꼭 짚어 준다.\n\n'
            '이미지 출처: Roblox Creator Hub 공식 Luau 및 Scripting 문서 기반 Luau 4대 특징 요약 와이드 도식'
        ),
        image=artwork(
            'p2-luau-features.jpg',
            ('Luau의 Lua 5.1 기반, 자료형 표기 생략 가능, 엔진 최적화, 타 언어 대비 주의점 4대 특징 카드', 'Four key traits of Luau: Lua 5.1 base, gradual typing, optimization, and syntax quirks'),
        ),
        sources=['R-LUAU-OVERVIEW', 'R-SCRIPT-LOCATIONS'],
        review='Luau의 Lua 5.1 파생, 점진적 타입, 1-based 배열, ~= 연산자, nil/false 거짓 평가, 복합 대입 및 일반화 반복을 공식 Luau·Scripting 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-variables',
        ('변수와 기본 자료형', 'Variables and Data Types'),
        ('게임 데이터를 담는 local 변수와 4대 기본 자료형', 'Storing game values with local variables and core data types'),
        points(
            (('local 변수 선언', 'local variables'),
             ('값에 이름을 붙여 보관 · 항상 local 키워드 사용 권장', 'Name and store values · prefer local scope by default')),
            (('number · string', 'number & string'),
             ('점프 높이·체력 같은 숫자(number) · 이름·문구(string)', 'Numbers for jump/health · strings for names and labels')),
            (('boolean · nil', 'boolean & nil'),
             ('켜짐/꺼짐(true·false) · 값이 비어 있음(nil)', 'On/off toggles (true/false) · absence of value (nil)')),
        ),
        (
            '[맥락] 실제 게임에서 플레이어 체력(`number`), 안내 문구(`string`), 발판 고정 여부(`boolean`)처럼 바뀌는 데이터를 이름 붙여 보관하는 것이 `local` 변수입니다.\n\n'
            '16:18~16:22 · 변수와 자료형. 1일차 Properties 창에서 보았던 `Name`(string), `Transparency`(number), `Anchored` 체크박스(boolean)가 바로 Luau의 기본 자료형임을 먼저 짚고, 이어지는 장에서 오브젝트 자체도 `local` 변수에 담아 제어한다.\n\n'
            '참고 문서: Roblox Creator Hub Luau · Variables'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=36,
            label=('타워 게임 데이터 변수 예시', 'Tower game variable example'),
            text=(VARS_CODE, VARS_CODE),
        ),
        sources=['R-LUAU-OVERVIEW', 'R-VARIABLES'],
        review='local 범위 선언 권장, string·number·boolean·nil 기본 자료형을 공식 Luau·Scripting·Variables 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-hierarchy-props',
        ('계층 경로와 속성 제어', 'Hierarchy Paths & Properties'),
        ('점(.) 표기법과 script.Parent로 타워 발판 속성 변경', 'Use dot notation and script.Parent to edit tower part properties'),
        points(
            (('점(.) 계층 경로', 'Dot hierarchy path'),
             ('Explorer 부모→자식 구조를 점(.)으로 연결해 대상 지정', 'Chain parent-to-child Explorer hierarchy with dots')),
            (('local pad = script.Parent', 'local pad = script.Parent'),
             ('방금 배운 local 변수에 현재 스크립트의 부모 파트를 저장', 'Store the script\'s parent part in a local variable')),
            (('속성(Properties) 대입', 'Property assignment'),
             ('마우스로 바꾸던 Color·Transparency·CanCollide를 코드로 변경', 'Change Color, Transparency, and CanCollide at runtime')),
        ),
        (
            '[맥락] 1일차에 본 Explorer의 부모–자식 구조는 코드에서 `game.Workspace`나 `script.Parent`처럼 점(`.`)으로 연결해 타워 발판의 `Color`·`Transparency`·`CanCollide`를 제어합니다.\n\n'
            '16:22~16:26 · 계층과 속성 제어. 방금 배운 `local` 변수에 `script.Parent`를 담아 두면 발판 이름을 바꾸더라도 스크립트가 깨지지 않으며, `Color3.fromRGB(빨강, 초록, 파랑)`과 `Enum.Material`로 색·재질까지 바꿀 수 있음을 설명한다.\n\n'
            '참고 문서: Roblox Creator Hub Explorer · BasePart · Parts'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=36,
            label=('Workspace / Pad01 / StyleScript', 'Workspace / Pad01 / StyleScript'),
            text=(HIERARCHY_CODE, HIERARCHY_CODE),
        ),
        sources=['R-STUDIO-EXPLORER', 'R-PART-PHYSICS', 'R-PART-COLOR'],
        review='Explorer 부모–자식 계층, script.Parent 참조, BasePart의 Color·Transparency·CanCollide·Material 속성 대입을 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-conditionals',
        ('연산자와 if 조건문', 'Operators and If Statements'),
        ('비교·논리 연산과 if 분기로 캐릭터·상태 조건 판별', 'Branching on character and state checks with operators and if'),
        points(
            (('대입(=) vs 비교(==, ~=)', 'Assign (=) vs compare'),
             ('=는 값 저장 · ==(같음)·~=(다름)·<·<=로 참/거짓 판별', '= stores values · ==, ~=, <, <= evaluate true/false')),
            (('논리 연산자', 'Logical operators'),
             ('and(모두 참) · or(하나 이상 참) · not(참/거짓 반전)', 'and (both true), or (either true), not (invert)')),
            (('if ~ elseif ~ else ~ end', 'if–elseif–else–end'),
             ('위에서부터 첫 참 조건만 실행 · 끝은 반드시 end로 닫기', 'Runs first true branch from top to bottom · closes with end')),
        ),
        (
            '[맥락] 산술·비교·논리 연산자와 `if` 조건문을 사용하면 “닿은 대상이 플레이어(`Humanoid`)인가?”처럼 게임 상황에 따라 다른 동작을 실행할 수 있습니다.\n\n'
            '16:26~16:30 · 연산자와 조건문. 입문자가 가장 자주 헷갈리는 `=`(대입)와 `==`(비교), 그리고 `then`과 `end` 짝 맞추기를 코드 9줄로 명확히 짚는다.\n\n'
            '참고 문서: Roblox Creator Hub Operators · Control structures'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=34,
            label=('타워 체력 판정 조건문 예시', 'Tower health check conditional'),
            text=(IF_CODE_KO, IF_CODE_EN),
        ),
        sources=['R-OPERATORS', 'R-LUAU-IF'],
        review='대입(=), 비교(==, ~=, <=, <), 논리(and, or, not) 연산자와 if–elseif–else–end 위에서 아래 평가 규칙을 공식 Operators·Control structures 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-loops',
        ('반복문과 task.wait()', 'Loops and task.wait()'),
        ('while·for 반복 실행과 무한 루프 멈춤 방지 규칙', 'Repeating actions with while/for and preventing Studio freezes'),
        points(
            (('for 반복문', 'Numeric for loop'),
             ('시작·끝·증감값으로 정해진 횟수 실행 (예: 3→1 카운트)', 'Runs a fixed count with start, end, and step values')),
            (('while true do 무한 반복', 'Infinite while loop'),
             ('조건이 참인 동안 계속 실행 · 깜빡이는 장애물·HUD 갱신', 'Repeats while true · drives blinking hazards and live HUD')),
            (('필수 안전 규칙 · task.wait()', 'Safety rule · task.wait()'),
             ('무한 반복 안 task.wait() 누락 시 게임·Studio 멈춤 발생', 'Omitting task.wait() in infinite loops freezes Studio')),
        ),
        (
            '[맥락] 깜빡이는 장애물이나 카운트다운처럼 반복되는 게임 동작은 `while`·`for` 반복문으로 작성하며, 무한 반복 안에는 반드시 `task.wait()`를 넣어 스튜디오 멈춤을 방지합니다.\n\n'
            '16:30~16:34 · 반복문과 안전 규칙. 공식 문서에서도 경고(Error)로 강조하듯 `while true do` 안에 `task.wait()`를 빠뜨리면 Studio가 멈춘다. 작성 습관으로 `while true do`를 쓰자마자 `task.wait()`부터 먼저 적도록 안내한다.\n\n'
            '참고 문서: Roblox Creator Hub Control structures · task library'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=36,
            label=('카운트다운 for · 무한 while 예시', 'Countdown for & infinite while'),
            text=(LOOP_CODE_KO, LOOP_CODE_EN),
        ),
        sources=['R-LUAU-IF', 'R-TASK-LIB'],
        review='숫자 for 루프(시작·끝·증감), while true do 무한 루프, 무한 루프 내 task.wait() 필수 경고를 공식 Control structures·task 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-events-debounce',
        ('함수와 Touched 이벤트', 'Functions & Touched Event'),
        ('이벤트 연결(Connect)과 debounce 중복 실행 방지', 'Connecting Touched events with debounce protection'),
        points(
            (('함수 (local function)', 'Functions'),
             ('반복 동작을 이름으로 묶어 호출하거나 이벤트에 전달', 'Group reusable steps by name or pass to an event')),
            (('Touched:Connect(함수)', 'Touched:Connect'),
             ('파트 접촉 시 자동 실행 · 닿은 부위(hit)를 매개변수로 전달', 'Fires on part contact · passes touching part as hit')),
            (('Humanoid 판별 · debounce', 'Humanoid check & debounce'),
             ('발(hit)의 부모 캐릭터에서 Humanoid 확인 · busy로 중복 차단', 'Find Humanoid in hit.Parent character · block repeats via busy')),
        ),
        (
            '[맥락] `local function`으로 동작을 묶고 1일차 28장에서 예고한 `BasePart.Touched:Connect`에 연결하면 접촉 시 실행되며, `debounce` 변수로 중복 실행을 제어합니다.\n\n'
            '16:34~16:38 · 함수·이벤트·debounce. 캐릭터가 발판에 닿으면 왼발·오른발·몸통이 동시에 닿아 `Touched`가 순식간에 여러 번 실행된다. `busy` boolean 잠금(debounce) 패턴이 3교시 모든 타워 기믹의 뼈대가 됨을 강조한다. 제공 예제 `ObbySample`의 `Rest_1.SfxPart.Script`도 똑같은 `onTouch(hit)` + `Humanoid` + `debounce` 뼈대로 작성되어 있음을 함께 짚어 줄 수 있다.\n\n'
            '참고 문서: Roblox Creator Hub Functions · Events · BasePart.Touched'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=38,
            label=('Touched + Humanoid + debounce 패턴', 'Touched + Humanoid + debounce'),
            text=(EVENT_CODE_KO, EVENT_CODE_EN),
        ),
        sources=['R-LUAU-FUNCTIONS', 'R-EVENT-CONNECT', 'R-PART-TOUCHED', 'R-TASK-LIB'],
        review='local function 선언, BasePart.Touched:Connect(함수)와 hit 매개변수 전달, task.wait()를 이용한 중복 방지 흐름을 공식 Functions·Events·BasePart·task 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-practice',
        ('실습 ① 실행 위치 비교', 'Practice ① Script Contexts'),
        ('Server·Client 실행 주체와 Output 컨텍스트 비교', 'Comparing Server and Client execution in Output'),
        points(
            (('1. Server Script 추가', '1. Add Server Script'),
             ('ServerScriptService에 ServerTest 추가 후 print() 작성', 'Add ServerTest in ServerScriptService with print()')),
            (('2. LocalScript 추가', '2. Add LocalScript'),
             ('StarterPlayer → StarterPlayerScripts에 ClientTest 추가', 'Add ClientTest under StarterPlayer → StarterPlayerScripts')),
            (('3. Show Context 확인', '3. Check Show Context'),
             ('Output ⋯ 메뉴 → Show Context 켜고 Play로 Server/Client 확인', 'Enable Show Context in Output ⋯ menu and Play to compare')),
            (('4. 보너스 실험', '4. Bonus check'),
             ('ReplicatedStorage에 Script 추가 시 미실행 여부 직접 확인', 'Verify a default Script in ReplicatedStorage does not run')),
        ),
        (
            '[맥락] `ServerScriptService`의 `Script`와 `StarterPlayerScripts`의 `LocalScript`에 각각 `print()`를 넣어 `Output`에서 실행 주체(Server/Client) 차이를 직접 확인합니다.\n\n'
            '16:38~16:44 · 개인 실습 ① (6분). Output 오른쪽 ⋯ 메뉴에서 `Show Context`를 켜면 각 줄 오른쪽에 `Server`와 `Client`가 표시된다. 공식 문서의 “Your second script” 예제처럼 `ReplicatedStorage` 미실행까지 확인하면 위치 규칙이 확실히 각인된다.\n\n'
            '이미지 출처: Roblox Creator Hub 공식 Output·Scripting 문서 절차를 정리한 Server/Client 실행 비교 도식'
        ),
        image=artwork(
            'p2-practice-context.jpg',
            ('ServerScriptService Script와 StarterPlayerScripts LocalScript의 Output Server/Client 컨텍스트 비교', 'Output comparison of ServerScriptService Script and StarterPlayerScripts LocalScript'),
            ('실습 ① Server · Client 로그 비교 · 수업 실습 도식', 'Practice ① Server vs Client logs · class diagram'),
        ),
        sources=['R-SCRIPT-LOCATIONS', 'R-STUDIO-OUTPUT', 'R-TEST-MODE'],
        review='Output 창의 Show Context 옵션, ServerScriptService/StarterPlayerScripts 실행과 ReplicatedStorage 미실행 동작을 공식 Output·Script types and locations 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-practice-loop',
        ('실습 ② 깜빡이는 발판', 'Practice ② Blinking Pad'),
        ('while·task.wait()로 1초마다 깜빡이는 발판 구현', 'Building a pad that blinks every second with while and task.wait'),
        points(
            (('1. 연습 발판 준비', '1. Place test pad'),
             ('타워 옆에 BlinkPad 파트 생성 · Anchored ☑ 확인', 'Create BlinkPad near tower · confirm Anchored is checked')),
            (('2. Script 삽입', '2. Insert Script'),
             ('BlinkPad 아래 + 클릭 → Script 추가 후 왼쪽 10줄 작성', 'Click + on BlinkPad → add Script and enter the 10 lines')),
            (('3. Play 동작 확인', '3. Verify in Play'),
             ('1초마다 초록(불투명) ↔ 빨강(반투명) 전환 관찰', 'Watch green (opaque) alternate with red (translucent)')),
            (('4. 변형 실험', '4. Tune timing'),
             ('■ Stop 후 task.wait(0.3)으로 바꿔 속도 변화 체감', 'Press ■ Stop and change delay to task.wait(0.3)')),
        ),
        (
            '[맥락] 타워 옆 연습 발판에 `script.Parent`와 `while true do`·`task.wait(1)`을 작성해 1초마다 색과 투명도가 바뀌는 동작을 Studio에서 확인합니다.\n\n'
            '16:44~16:50 · 개인 실습 ② (6분). `script.Parent`가 방금 만든 `BlinkPad`를 가리킨다는 점과, `task.wait()` 숫자를 줄이면 깜빡임 주기가 빨라진다는 점을 직접 바꿔 보며 체감한다.\n\n'
            '참고 문서: Roblox Creator Hub Control structures · task · BasePart'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=36,
            label=('Workspace / BlinkPad / BlinkScript', 'Workspace / BlinkPad / BlinkScript'),
            text=(BLINK_CODE, BLINK_CODE),
        ),
        sources=['R-LUAU-IF', 'R-TASK-LIB', 'R-PART-COLOR', 'R-TEST-MODE'],
        review='while true do, task.wait(), BasePart.Transparency·Color3.fromRGB 변경 및 Play/Stop 검증 절차를 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-practice-touch',
        ('실습 ③ 밟으면 반응하는 발판', 'Practice ③ Reactive Pad'),
        ('Touched·if·debounce 조합 반응형 발판 구현', 'Building a reactive pad using Touched, if, and debounce'),
        points(
            (('1. 반응 발판 생성', '1. Create reactive pad'),
             ('TouchPad 생성 · Anchored ☑ · 밟을 높이 배치', 'Create TouchPad · Anchored on · place at walkable height')),
            (('2. 이벤트 코드 작성', '2. Write event script'),
             ('TouchPad Script에 Touched·Humanoid·busy 작성', 'Add Script under TouchPad with Touched, Humanoid, and busy')),
            (('3. Play 접촉 검증', '3. Playtest contact'),
             ('발판을 밟으면 노란색으로 바뀌고 1초 뒤 파란색 복구 확인', 'Step on pad to turn yellow, then reset to blue after 1s')),
            (('4. 원리 확인', '4. Check debounce'),
             ('연속으로 밟아도 1초 동안 중복 실행되지 않음을 확인', 'Confirm rapid stepping does not re-trigger during 1s wait')),
        ),
        (
            '[맥락] 연습 발판에 `Touched:Connect`, `Humanoid` 판별(`if`), `debounce`를 조합해 플레이어가 밟을 때만 색이 바뀌고 1초 뒤 복구되는 발판을 완성합니다.\n\n'
            '16:50~16:56 · 개인 실습 ③ (6분). 이 12줄 코드가 3교시 킬파트·사라지는 발판·부스트 패드의 공통 뼈대다. 전원 발판 색이 바뀌는지 순회 확인한다. 여유가 있는 수강생은 `ObbySample`의 `Rest_1.SfxPart.Script`를 열어 색 변경 자리에 `sfx:Play()`만 바뀐 실전 사운드 트리거와 비교해 보게 한다. 배포 스크립트: `lectures/02/materials/scripts/05-ReactScript.server.luau`.\n\n'
            '참고 문서: Roblox Creator Hub BasePart.Touched · Events · task'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=38,
            label=('Workspace / TouchPad / ReactScript', 'Workspace / TouchPad / ReactScript'),
            text=(TOUCH_PRACTICE_CODE, TOUCH_PRACTICE_CODE),
        ),
        sources=['R-PART-TOUCHED', 'R-EVENT-CONNECT', 'R-LUAU-IF', 'R-TASK-LIB'],
        review='BasePart.Touched:Connect, FindFirstChild("Humanoid") 분기, boolean debounce와 task.wait() 복구 흐름을 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-02-summary',
        ('Luau 핵심 문법 요약', 'Luau Core Syntax Summary'),
        ('2교시 스크립트 구조·문법과 실전 타워 기믹 1:1 매핑', 'Mapping Period 2 script types and syntax to tower gimmicks'),
        None,
        (
            '[맥락] 2교시에서 익힌 스크립트 구조와 Luau 핵심 문법이 3교시 타워맵 기믹과 UI에 어떻게 그대로 쓰이는지 정리하고 휴식 후 실전 적용으로 넘어갑니다.\n\n'
            '16:56~16:58 · 2교시 정리. 6가지 핵심 문법이 3교시 파트 기믹(Script)과 화면 UI(LocalScript)에 각각 어떻게 연결되는지 한눈에 짚는다.\n\n'
            '16:58~17:00 · 짧은 휴식 후 3교시 타워맵 실전 적용 시작.\n\n'
            '이미지 출처: 2교시 Luau 핵심 문법 6종과 3교시 타워 기믹·UI 매핑 교육용 와이드 치트시트\n'
            '참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md'
        ),
        image=artwork(
            'p2-cheat-sheet.jpg',
            ('2교시 Luau 핵심 문법 6종과 3교시 타워 기믹·인터페이스 1:1 매핑 치트시트', 'Cheat sheet mapping 6 Period 2 Luau concepts to Period 3 tower gimmicks and UI'),
        ),
        review='2교시 학습 문법을 3교시 타워맵 기믹과 인터페이스 실습으로 연결하는 교수 설계 정리 슬라이드다.',
    ),
]

THIRD_HOUR = [
    dict(
        chapter(
            3,
            TOPICS[2],
            [
                ('1일차 타워맵 파트 기믹 적용 (Script)', 'Tower part gimmicks with Server Scripts'),
                ('ScreenGui · SurfaceGui · Decal · Texture', 'ScreenGui, SurfaceGui, Decal, and Texture'),
                ('이미지 · 텍스처 · 폰트 · LocalScript UI 실습', 'Images, textures, fonts, and LocalScript UI'),
            ],
        ),
        note=(
            '[맥락] 3교시에서는 타워 파트에 서버 Script 기믹을 적용하고, ScreenGui·SurfaceGui·Decal과 이미지·텍스처·폰트로 게임 인터페이스를 완성합니다.\n\n'
            '17:00~17:02 · 3교시 도입. 이제 1·2교시에서 익힌 개발환경과 Script/LocalScript·Luau 문법을 어제 만든 80×80 타워맵에 직접 적용해 파트 기믹과 게임 인터페이스를 모두 완성한다.\n\n'
            '참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md'
        ),
    ),
    lecture_slide(
        'chapter-03-tower-map',
        ('타워 적용 지도', 'Tower Upgrade Map'),
        ('파트 기믹(Script)과 인터페이스(UI·Decal) 역할 분담', 'Splitting tower work into part Scripts and UI/Decals'),
        None,
        (
            '[맥락] 게임의 물리 규칙은 `Workspace`의 `Script`로, 시각 안내와 조작은 `Decal`·`Texture`·`SurfaceGui`·`ScreenGui`(`LocalScript`)로 나누어 구현합니다.\n\n'
            '17:02~17:05 · 적용 지도. 3교시가 두 부분(파트 스크립트 20분 + 인터페이스·이미지·폰트 30분 + 전체 완주 저장 10분)으로 나뉨을 한눈에 안내한다.\n\n'
            '이미지 출처: 1일차 80×80 타워 예제(ObbySample)와 3교시 Part A·Part B 적용 구성을 정리한 교육용 와이드 도식\n'
            '참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md'
        ),
        image=artwork(
            'p3-tower-map.jpg',
            ('1일차 타워맵에 파트 기믹(Script)과 인터페이스(Decal·SurfaceGui·ScreenGui)를 적용하는 구성 지도', 'Diagram mapping Server Script part gimmicks and UI/Decal interfaces onto the Day 1 tower'),
        ),
        review='2교시에서 배운 Script(서버)와 LocalScript(클라이언트)를 1일차 타워맵에 적용하는 교수 설계 지도다.',
    ),
    lecture_slide(
        'chapter-03-killpart',
        ('파트 예제 ① 킬파트', 'Part Example ① Kill Part'),
        ('Touched와 Health = 0으로 닿으면 리스폰되는 함정 구현', 'Instant respawn hazard using Touched and Health = 0'),
        points(
            (('접촉 감지 (Touched)', 'Detect contact'),
             ('용암·레이저 파트 아래 Script 삽입 후 Touched:Connect', 'Insert Script inside lava/laser part with Touched:Connect')),
            (('캐릭터 판별 (Humanoid)', 'Find Humanoid'),
             ('hit.Parent:FindFirstChild("Humanoid")로 플레이어 확인', 'Check hit.Parent:FindFirstChild("Humanoid") for characters')),
            (('즉시 리스폰 처리', 'Trigger respawn'),
             ('hum.Health = 0으로 사망 후 SpawnLocation 복귀', 'Setting hum.Health = 0 respawns at SpawnLocation')),
            (('ObbySample 비교 · DamageBrick', 'ObbySample · DamageBrick'),
             ('Preview.Damage는 TakeDamage(20)로 일부 체력만 감소', 'Preview.Damage uses TakeDamage(20) for partial damage')),
        ),
        (
            '[맥락] `Touched` 이벤트로 닿은 대상의 `Humanoid`를 찾아 `Health = 0`으로 설정하면 닿는 즉시 리스폰되는 킬파트를 만들 수 있습니다.\n\n'
            '17:05~17:08 · 파트 예제 ① 킬파트. 2교시에서 배운 `Touched:Connect`와 `if` 조건문을 딱 8줄로 응용한 첫 실전 기믹이다. 빨간 `Neon` 재질을 주면 플레이어가 위험 구역임을 즉시 알아본다. 제공 예제 `ObbySample`의 `Preview.Damage.DamageBrick`을 열어 비교하면 즉시 사망(`Health = 0`) 대신 `TakeDamage(20)` + 1초 debounce로 체력만 깎는 변형을 보여 줄 수 있으며, 구버전 `wait(1)`→`task.wait(1)`·`hit.parent`→`hit.Parent` 개선 포인트도 함께 짚는다.\n\n'
            '참고 문서: Roblox Creator Hub BasePart.Touched · Humanoid'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=36,
            label=('Workspace / KillPart / KillScript', 'Workspace / KillPart / KillScript'),
            text=(KILLPART_CODE, KILLPART_CODE),
        ),
        sources=['R-PART-TOUCHED', 'R-EVENT-CONNECT', 'R-LUAU-IF', 'R-JUMP-HEIGHT'],
        review='BasePart.Touched, FindFirstChild("Humanoid"), Humanoid.Health = 0 사망·리스폰 동작을 공식 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-03-fadepad',
        ('파트 예제 ② 사라지는 발판', 'Part Example ② Fading Pad'),
        ('debounce와 투명도·충돌 제어로 사라지는 발판 구현', 'Timed disappearing platform with debounce and collision toggle'),
        points(
            (('중복 실행 잠금 (busy)', 'Debounce lock'),
             ('밟는 순간 busy = true로 설정해 복구 전 재실행 차단', 'Set busy = true on contact to block repeats until reset')),
            (('0.5초 후 소멸', 'Disappear after 0.5s'),
             ('Transparency = 1 · CanCollide = false로 발판 통과 처리', 'Set Transparency = 1 and CanCollide = false to drop through')),
            (('2초 후 자동 복구', 'Restore after 2s'),
             ('task.wait(2) 뒤 투명도 0·충돌 true 복구 후 잠금 해제', 'Restore Transparency = 0, CanCollide = true, then unlock')),
            (('ObbySample 심화 · DisappearPart', 'ObbySample · DisappearPart'),
             ('Test_3.Sphere는 TweenService로 1초간 서서히 투명 전환', 'Test_3.Sphere uses TweenService for a smooth 1s fade')),
        ),
        (
            '[맥락] `Touched`와 `debounce`를 결합해 밟은 뒤 잠시 후 `Transparency = 1`·`CanCollide = false`로 사라지고 `task.wait()` 후 복구되는 발판을 구현합니다.\n\n'
            '17:08~17:11 · 파트 예제 ② 사라지는 발판. 1일차 28장의 `Transparency`·`CanCollide`와 2교시 `debounce`·`task.wait()`가 그대로 결합된다. 0.5초·2초 숫자를 바꾸면 난이도를 자유롭게 조절할 수 있다. 제공 예제 `ObbySample`의 `Test_3.Sphere.DisappearPart`를 열어 보면 같은 구조에 `TweenService`만 더해 1초 동안 서서히 투명해지고 복구되는 연출로 확장할 수 있음을 보여 준다.\n\n'
            '참고 문서: Roblox Creator Hub BasePart · task'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=40,
            label=('Workspace / FadePad / FadeScript', 'Workspace / FadePad / FadeScript'),
            text=(FADEPAD_CODE, FADEPAD_CODE),
        ),
        sources=['R-PART-PHYSICS', 'R-PART-TOUCHED', 'R-TASK-LIB', 'R-LUAU-IF'],
        review='BasePart.Transparency(0~1), BasePart.CanCollide, Touched, task.wait() 조합을 공식 BasePart·task 문서와 대조했다. 0.5초·2초는 수업용 밸런스 값이다.',
    ),
    lecture_slide(
        'chapter-03-boostpad',
        ('파트 예제 ③ 부스트 패드', 'Part Example ③ Boost Pad'),
        ('Humanoid 점프·이동속도 일시 강화와 자동 복구 구현', 'Temporary jump or speed boost on Humanoid with auto-reset'),
        points(
            (('UseJumpPower = false', 'UseJumpPower = false'),
             ('스터드 단위 JumpHeight 적용을 위해 먼저 false로 설정', 'Set false first so JumpHeight works in stud units')),
            (('점프 높이 일시 상승', 'Temporary jump boost'),
             ('JumpHeight = 14 적용 · 기본값(약 7.2)의 2배 높이 도약', 'Raise JumpHeight to 14 (about 2x default 7.2) for 3s')),
            (('스피드 패드 응용', 'Speed pad variant'),
             ('같은 구조에서 WalkSpeed = 32 → 16으로 바꾸면 가속 패드', 'Swap to WalkSpeed = 32 → 16 for a speed boost pad')),
        ),
        (
            '[맥락] `Humanoid`의 `JumpHeight`(`UseJumpPower = false`)나 `WalkSpeed`를 잠시 높였다가 되돌려 높은 구간을 넘는 부스트 패드를 만듭니다.\n\n'
            '17:11~17:14 · 파트 예제 ③ 부스트 패드. `Humanoid` 속성 이름만 바꾸면 점프 패드와 스피드 패드를 똑같은 코드 구조로 만들 수 있음을 강조한다.\n\n'
            '참고 문서: Roblox Creator Hub Humanoid · BasePart.Touched · task'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=38,
            label=('Workspace / BoostPad / BoostScript', 'Workspace / BoostPad / BoostScript'),
            text=(BOOSTPAD_CODE, BOOSTPAD_CODE),
        ),
        sources=['R-JUMP-HEIGHT', 'R-PART-TOUCHED', 'R-TASK-LIB'],
        review='Humanoid.UseJumpPower=false 및 JumpHeight(스터드 단위) 제어를 공식 Humanoid 문서와 대조했다. 14·7.2·3초는 수업용 체험 값이다.',
    ),
    lecture_slide(
        'chapter-03-practice-parts',
        ('실습 ① 타워 파트 기믹', 'Practice ① Tower Gimmicks'),
        ('내 타워맵에 킬파트·사라지는 발판·부스트 패드 직접 배치', 'Place kill parts, fading pads, and boosts in your tower'),
        None,
        (
            '[맥락] 내 80×80 타워맵에 킬파트 1구간과 사라지는 발판(또는 부스트 패드)을 직접 배치·연결하고 `Play`로 동작을 검증합니다.\n\n'
            '17:14~17:24 · 개인 실습 ① (10분). 하나를 제대로 만들고 테스트한 뒤 `Duplicate`하면 스크립트까지 함께 복사되는 효율적인 제작 습관을 익힌다. 여유 있는 수강생은 `ObbySample` 안의 `DamageBrick`·`DisappearPart`·`SfxPart`·`RotatePart`·`CelebrationTrigger` 스크립트를 직접 열어 보거나 파트를 복제해 응용해 볼 수 있다. 전체 실습 스크립트와 `ObbySample` 경로표는 `lectures/02/materials/scripts/README.md`에 정리되어 있다.\n\n'
            '이미지 출처: 3교시 파트 기믹 3종 적용 체크리스트 교육용 와이드 도식\n'
            '참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md'
        ),
        image=artwork(
            'p3-practice-parts.jpg',
            ('킬파트, 사라지는 발판, 부스트 패드 3종 적용 및 테스트 체크리스트 도식', 'Checklist diagram for placing and testing KillPart, FadePad, and BoostPad'),
        ),
        sources=['R-PART-TOUCHED', 'R-OBBY-DUPLICATE', 'R-TEST-MODE'],
        review='Explorer Duplicate(자식 Script 포함 복제)와 Play/Stop 검증 절차를 공식 Explorer·Testing modes 문서와 대조했다. 기믹 배치는 수업 설계다.',
    ),
    lecture_slide(
        'chapter-03-ui-concepts',
        ('게임 인터페이스 3대 유형', 'Three UI Container Types'),
        ('2D 화면 HUD와 3D 월드 UI 컨테이너 3종 역할 구분', 'Distinguishing 2D screen HUD and 3D world UI containers'),
        points(
            (('ScreenGui (2D 화면 고정)', 'ScreenGui (2D screen)'),
             ('StarterGui 배치 → 입장 시 PlayerGui 복제 · HUD·메뉴·버튼', 'Placed in StarterGui → clones to PlayerGui · HUD and menus')),
            (('SurfaceGui (3D 파트 면)', 'SurfaceGui (3D face)'),
             ('BasePart 면(Face)에 평면 표시 · 층수 표지판·경고판', 'Flat UI on a BasePart Face · floor signs and warning boards')),
            (('BillboardGui (카메라 추적)', 'BillboardGui (3D float)'),
             ('3D 공간에서 항상 카메라를 바라봄 · 머리 위 이름표·마커', 'Always faces camera in 3D space · name tags and markers')),
        ),
        (
            '[맥락] 플레이어 화면에 고정되는 `ScreenGui`, 3D 파트 면에 UI를 띄우는 `SurfaceGui`, 파트 면에 이미지를 입히는 `Decal`·`Texture`의 역할과 차이를 구분합니다.\n\n'
            '17:24~17:29 · UI 컨테이너 3종 비교. 공식 문서 실제 화면 3종을 나란히 보며 "화면 고정 = ScreenGui", "벽·기둥 표지판 = SurfaceGui", "항상 나를 보는 3D 표시 = BillboardGui"로 직관적으로 구분한다.\n\n'
            '이미지 출처: Roblox Creator Hub 공식 문서(On-screen / In-game UI containers)의 ScreenGui·SurfaceGui·BillboardGui 실제 예시 결합'
        ),
        image=artwork(
            'p3-ui-concepts.jpg',
            ('Roblox 공식 ScreenGui, SurfaceGui, BillboardGui 3종 실제 화면 비교', 'Official Roblox examples of ScreenGui, SurfaceGui, and BillboardGui'),
            ('UI 컨테이너 3종 · Roblox Creator Hub(2026.12)', 'Three UI containers · Roblox Creator Hub (Dec 2026)'),
        ),
        sources=['R-UI-SCREENGUI', 'R-UI-SURFACEGUI'],
        review='ScreenGui(StarterGui→PlayerGui 복제), SurfaceGui(BasePart Face 평면 표시), BillboardGui(항상 카메라 방향 표시)의 정의와 공식 이미지를 Creator Hub 원문과 대조했다.',
    ),
    lecture_slide(
        'chapter-03-decal-texture',
        ('Decal과 Texture 적용', 'Applying Decals & Textures'),
        ('단일 맞춤(Decal)과 반복 타일(Texture) 이미지 적용법', 'Single-stretch Decals vs repeating-tile Textures on parts'),
        points(
            (('Decal (이미지 1장 맞춤)', 'Decal (Stretch to fit)'),
             ('지정 Face에 이미지 1장을 늘려 표시 · 포스터·스폰 마크', 'Stretches one image across a Face · posters and emblems')),
            (('Texture (반복 타일링)', 'Texture (Repeating tile)'),
             ('StudsPerTileU/V 크기로 가로·세로 반복 · 격자·벽돌 패턴', 'Repeats by StudsPerTileU/V size · grids and brick patterns')),
            (('적용 핵심 속성', 'Key properties'),
             ('Face(면 방향) · ColorMapContent(Asset ID) · Color3 · Transparency', 'Face direction, ColorMapContent (Asset ID), Color3, Transparency')),
        ),
        (
            '[맥락] 1일차 `SpawnLocation`(`Decal`)과 `Baseplate`(`Texture`)을 확장해 `Face` 방향과 Asset ID(`rbxassetid://`)·`StudsPerTileU/V`로 타워 벽·발판에 이미지와 패턴을 입힙니다.\n\n'
            '17:29~17:33 · Decal과 Texture. 1일차에 본 SpawnLocation 태양 마크가 Decal이고, Baseplate 4×4 격자가 Texture였음을 상기시킨다. 면 방향이 헷갈릴 때는 파트 우클릭 → `Show Orientation Indicator`로 Front(파란 F)·Top(초록 화살표)을 확인하는 팁을 알려 준다.\n\n'
            '이미지 출처: Roblox Creator Hub 공식 Textures and decals 문서의 Decal·Texture 비교 화면 결합'
        ),
        image=artwork(
            'p3-decal-texture.jpg',
            ('Roblox 공식 Decal 단일 맞춤과 Texture 반복 타일링 비교 화면', 'Official Roblox comparison of stretched Decal and repeating Texture'),
            ('Decal vs Texture · Roblox Creator Hub(2026.12)', 'Decal vs Texture · Roblox Creator Hub (Dec 2026)'),
        ),
        sources=['R-TEXTURES-DECALS', 'R-DECAL', 'R-TEXTURE'],
        review='Decal(면 맞춤 스트레치)과 Texture(StudsPerTileU/V 반복), Face·ColorMapContent·Color3·Transparency 속성 및 Show Orientation Indicator를 공식 Textures and decals 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-03-ui-styling',
        ('이미지 · 폰트 UI 디자인', 'Styling Images & Fonts'),
        ('FontFace·Image·UICorner로 표지판과 화면 HUD 꾸미기', 'Styling signs and HUDs with FontFace, Image, and UICorner'),
        points(
            (('TextLabel · 폰트 지정', 'TextLabel & FontFace'),
             ('FontFace로 글꼴·굵기 선택 · TextScaled로 자동 크기 맞춤', 'Pick font and weight via FontFace · auto-fit with TextScaled')),
            (('ImageLabel · 배경 숨김', 'ImageLabel & transparency'),
             ('Image 속성에 Asset ID 입력 · BackgroundTransparency = 1', 'Set Asset ID in Image · set BackgroundTransparency = 1')),
            (('TextButton · 외형 보정', 'TextButton & modifiers'),
             ('UICorner(둥근 모서리)·UIStroke(테두리)로 깔끔한 카드 연출', 'Add UICorner and UIStroke for polished HUD cards')),
        ),
        (
            '[맥락] `TextLabel`·`ImageLabel`·`TextButton`의 `FontFace`·`TextScaled`·`Image`·`UICorner` 속성을 다뤄 타워 표지판(`SurfaceGui`)과 화면 HUD(`ScreenGui`)를 디자인합니다.\n\n'
            '17:33~17:37 · 이미지·폰트 스타일링. `SurfaceGui`와 `ScreenGui` 안에 들어가는 `TextLabel`·`ImageLabel`·`TextButton`의 속성은 완전히 동일하므로 한 번 익히면 3D 표지판과 2D HUD를 모두 꾸밀 수 있다.\n\n'
            '이미지 출처: Roblox Creator Hub 공식 StarterGui→PlayerGui 복제 도해와 UI 요소 스타일링 정리'
        ),
        image=artwork(
            'p3-ui-styling.jpg',
            ('Roblox 공식 StarterGui에서 PlayerGui 복제 도해 및 TextLabel·ImageLabel·TextButton 핵심 속성 카드', 'Official StarterGui to PlayerGui diagram with TextLabel, ImageLabel, and TextButton styling cards'),
            ('StarterGui 복제 · UI 스타일링 · Roblox Creator Hub(2026.12)', 'StarterGui cloning & UI styling · Roblox Creator Hub (Dec 2026)'),
        ),
        sources=['R-UI-SCREENGUI', 'R-UI-LABELS', 'R-UI-BUTTONS'],
        review='StarterGui→PlayerGui 복제 구조, TextLabel(FontFace·TextScaled·TextColor3), ImageLabel(Image·BackgroundTransparency=1), TextButton(Activated) 속성을 공식 UI 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-03-ui-script',
        ('화면 UI 스크립트 연동', 'Scripting Screen UI'),
        ('Activated 클릭 토글과 버튼 문구 전환 코드 패턴', 'Toggle panels and update button text with Activated'),
        points(
            (('클라이언트 LocalScript', 'Client LocalScript'),
             ('개인 기기 화면 반응 → TextButton에 LocalScript 배치', 'Screen UI runs per client · place LocalScript in TextButton')),
            (('Activated 이벤트 연결', 'Activated event'),
             ('PC 클릭·모바일 탭 모두 지원하는 Activated:Connect() 사용', 'Use Activated:Connect() for both PC clicks and mobile taps')),
            (('Visible 반전 · if 문구 전환', 'Toggle Visible & text'),
             ('not으로 창을 열고 닫으며 if~else로 버튼 글자까지 전환', 'Invert Visible with not and update button label with if–else')),
        ),
        (
            '[맥락] `ScreenGui` 아래 `LocalScript`를 붙여 실시간 타워 높이/타이머를 표시(`while` + `task.wait`)하거나 `Activated` 이벤트로 안내 창을 열고 닫습니다.\n\n'
            '17:37~17:41 · UI와 LocalScript 연동. 2교시에서 배운 `not` 논리 연산자가 `panel.Visible = not panel.Visible` 토글 한 줄로 쓰이는 순간을 짚어 준다. `Activated`가 PC 클릭과 모바일 터치를 모두 지원하는 공식 권장 이벤트임을 안내한다.\n\n'
            '참고 문서: Roblox Creator Hub Text & image buttons · On-screen UI containers'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=40,
            label=('StarterGui / TowerHud / HelpBtn / ToggleUI', 'StarterGui / TowerHud / HelpBtn / ToggleUI'),
            text=(UI_BUTTON_CODE_KO, UI_BUTTON_CODE_EN),
        ),
        sources=['R-UI-BUTTONS', 'R-UI-SCREENGUI', 'R-OPERATORS'],
        review='LocalScript에서 GuiButton.Activated:Connect() 연결과 GuiObject.Visible 반전 토글 동작을 공식 Text & image buttons·On-screen UI containers 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-03-practice-ui',
        ('실습 ② 이미지·폰트·UI', 'Practice ② Images, Fonts & UI'),
        ('Decal·SurfaceGui 표지판과 ScreenGui HUD 직접 구현', 'Build Decal/SurfaceGui signs and a ScreenGui HUD'),
        None,
        (
            '[맥락] 타워에 `Decal`/`Texture`와 `SurfaceGui` 표지판(폰트 적용)을 붙이고, `StarterGui`에 `ScreenGui`(이미지·폰트·`LocalScript` 연동)를 직접 구성해 확인합니다.\n\n'
            '17:41~17:52 · 개인 실습 ② (11분). Toolbox(Creator Store) → Images에서 원하는 이미지를 찾아 우클릭 `Copy Asset ID`로 바로 붙여 보는 실습을 진행한다. 표지판 글자가 안 보이면 `SurfaceGui.Face` 방향을 먼저 확인하도록 안내한다.\n\n'
            '이미지 출처: 3교시 이미지·텍스처·폰트 및 SurfaceGui·ScreenGui 실습 미션 안내 와이드 도식'
        ),
        image=artwork(
            'p3-practice-ui.jpg',
            ('Decal·Texture·SurfaceGui 3D 표지판과 ScreenGui·ImageLabel·TextButton 2D HUD 실습 미션 도식', 'Mission guide for Decal/Texture/SurfaceGui signs and ScreenGui HUD practice'),
        ),
        sources=['R-TEXTURES-DECALS', 'R-UI-SURFACEGUI', 'R-UI-SCREENGUI', 'R-UI-LABELS', 'R-UI-BUTTONS'],
        review='Decal/Texture Asset ID 적용, SurfaceGui.Face 방향 확인, StarterGui 내 ScreenGui·ImageLabel·TextLabel(FontFace)·TextButton(Activated) 실습 절차를 공식 UI·Decal 문서와 대조했다.',
    ),
    lecture_slide(
        'chapter-03-final-wrapup',
        ('완주 검증과 2일차 정리', 'Final Playtest & Wrap-up'),
        ('파트 기믹·UI 통합 테스트와 MyTowerDay2.rbxl 최종 저장', 'Full gimmick/UI playtest and saving MyTowerDay2.rbxl'),
        None,
        (
            '[맥락] 출발부터 꼭대기까지 파트 기믹·표지판·화면 UI·`Output`을 함께 검증하고 `MyTowerDay2.rbxl`로 저장·재열기하며 2일차를 마무리합니다.\n\n'
            '17:52~18:00 · 통합 검증 및 마무리 (8분). 1일차 정적 블록 타워가 오늘 3시간 만에 살아 움직이는 게임으로 변모한 성취를 함께 확인하고, 저장한 `MyTowerDay2.rbxl`을 바탕으로 3일차 게임 시스템 확장으로 이어감을 안내하며 마친다.\n\n'
            '이미지 출처: 1일차→2일차→3일차 타워 프로젝트 누적 성장 로드맵 및 최종 저장 체크 와이드 도식\n'
            '참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md'
        ),
        image=artwork(
            'p3-final-tower.jpg',
            ('1일차 정적 타워에서 2일차 MyTowerDay2.rbxl 완성 및 3일차 확장 로드맵 도식', 'Roadmap from Day 1 static tower to Day 2 MyTowerDay2.rbxl and Day 3 expansion'),
        ),
        sources=['R-TEST-MODE', 'R-STUDIO-OUTPUT', 'R-PLACE-FILE', 'R-LOCAL-OPEN'],
        review='Play/Stop 검증, Output 오류 확인, .rbxl 로컬 저장과 재열기 절차를 공식 Testing modes·Output·Place files 문서와 대조했다. 파일명 MyTowerDay2.rbxl은 수업 설계다.',
    ),
]

NOTE_GROUPS = [
    ('first-hour-notes.md', '2회차 1교시 강사 노트',
     '15:00~16:00 · 도입 2분 · Studio 스크립팅 환경 19분 · Hello World·오류·Command Bar 실습 16분 · Rokit·Rojo 소개 15분 · 정리·휴식 8분', FIRST_HOUR),
    ('second-hour-notes.md', '2회차 2교시 강사 노트',
     '16:00~17:00 · 도입 2분 · 서버·클라이언트·Script 3종 12분 · Luau 특징·핵심 문법 24분 · Studio 실습 ①~③ 18분 · 정리·휴식 4분', SECOND_HOUR),
    ('third-hour-notes.md', '2회차 3교시 강사 노트',
     '17:00~18:00 · 도입 2분 · 파트 기믹 3종·실습 ① 22분 · ScreenGui·SurfaceGui·Decal·이미지·폰트·실습 ② 28분 · 통합 검증·저장 8분', THIRD_HOUR),
]

SLIDES = [
    *FIRST_HOUR,
    *SECOND_HOUR,
    *THIRD_HOUR,
]
