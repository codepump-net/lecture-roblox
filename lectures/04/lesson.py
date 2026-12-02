"""4일차 서버·클라이언트와 출시 슬라이드."""
from blocks import artwork, chapter, comparison, lecture_slide, points

SESSION = 4
DATE = '2026-12-11'
TITLE = ('로블록스 게임의 출시', 'Releasing a Roblox Game')
SUBTITLE = (
    '두 플레이어의 기록을 검증하고 게시한 게임에 다른 계정으로 접속할 수 있는지 확인한다.',
    'Verify both players’ records and check whether another account can join the published game.',
)
CURRICULUM = 'session-04-multiplayer-publishing'
TOPICS = [
    ('서버·클라이언트와 코스별 기록', 'Server, Client, and Course Records'),
    ('두 클라이언트의 기록 비교', 'Comparing Records Across Two Clients'),
    ('게시·접속 확인과 회고', 'Publishing, Access Checks, and Wrap-up'),
]
SUMMARIES = [
    [
        ('규칙·기록을 맡는 서버와 화면·입력을 맡는 클라이언트의 역할을 구분한다.', 'Separate the server’s authority over rules and records from client rendering and input.'),
        ('서버가 특정 플레이어에게 완주 알림을 보내는 RemoteEvent 흐름을 따라간다.', 'Follow how a RemoteEvent sends a completion notice from server to a player.'),
        ('HUD 문구를 수정하고 Client·Server를 전환하며 A·B의 개인 기록을 비교한다.', 'Edit the HUD and switch between Client and Server to compare personal records for A and B.'),
    ],
    [
        ('현재 세션의 완주 횟수 표시와 코스별 최단 시간 순위 규칙의 차이를 익힌다.', 'Compare session clear counts with per-course fastest-time ranking rules.'),
        ('Server & Clients에서 두 창을 번갈아 조작해 플레이어별 자원·보상·기록 분리를 확인한다.', 'Run two clients in Server & Clients to verify separate coins, rewards, and records.'),
        ('같은 코스를 두 창에서 차례로 완주하고 각 기록과 순위를 비교한다.', 'Finish the same course in each window in turn and compare times and rankings.'),
    ],
    [
        ('클라우드 게시와 이용자 공개·접근 설정의 차이를 이해하고 메타데이터를 입력한다.', 'Distinguish cloud publishing from player access settings and fill in game metadata.'),
        ('허용된 범위에서 게시·접속을 확인하고 수정한 장소를 업데이트한다.', 'Verify publishing and access within the available permissions, then update the edited place.'),
        ('직접 다룬 기능을 설명·검증하고 2단계 팀 프로젝트 희망 역할을 공유한다.', 'Present and test a feature you modified, then share your preferred team role.'),
    ],
]

FIRST_HOUR = [
    dict(
        chapter(1, (
            'A 코스에서 받은 보상과 기록이 내 화면에 어떻게 나타나는지 따라갑니다.',
            'We follow how a Course A reward and time reach the player’s screen.',
        ), SUMMARIES[0]),
        note='15:00~15:02 · 도입. A를 완주했을 때 코인은 늘고 결과 카드가 뜬다는 3회차 장면을 떠올린다. “누가 완주 시간과 보상을 정하고, 누가 그 결과를 보여 주나요?”를 묻는다. 오늘은 각자 한 클라이언트로 완주하고 A와 B 기록을 함께 확인한다.',
    ),
    lecture_slide(
        'open-records-place',
        ('기록 기능을 켜면 지난 시간에 만든 두 코스를 그대로 사용할 수 있습니다.',
         'Enabling records lets us keep using the two courses we made last time.'),
        ('저장한 마을을 열고 이 수업 파일의 기록 기능을 활성화합니다.',
         'Open the saved village and enable the project’s records feature.'),
        points(
            (('시작 장소', 'Starting place'), ('File → Open from File로 Village-Retry.rbxl을 엽니다. 없으면 제공된 Village-Records-Start.rbxlx를 엽니다.', 'Choose File → Open from File and open Village-Retry.rbxl. Use the provided Village-Records-Start.rbxlx if needed.')),
            (('기록 기능', 'Records feature'), ('ReplicatedStorage → JumpUp → Config에서 Day = 4를 확인합니다. 개인 장소에 Day = 3이 보이면 4로 바꿉니다.', 'Open ReplicatedStorage → JumpUp → Config and check that Day = 4. Change Day = 3 to 4 in your own place.')),
            (('확인 시점', 'When to check'), ('편집 상태에서 준비를 마칩니다. 문구를 고친 뒤 첫 Test에서 “서버 기록” 버튼을 확인합니다.', 'Finish setup in edit mode. After editing the HUD text, check the Server Records button in your first Test.'))),
        '15:02~15:05 · 시작 파일 확인. Village-Retry.rbxl의 코스와 장애물 배치를 이어 쓴다. 파일이 없거나 완주 연결에 문제가 있으면 [공통 기록 시작 파일](Village-Records-Start.rbxlx)을 연다. 개인 파일에서 Config.Day를 4로 바꾼 뒤 편집 상태에 머문다. 첫 학생 Test는 HUD 문구를 고친 뒤 한 번만 시작한다.',
        sources=['R-LOCAL-OPEN', 'R-STUDIO-EXPLORER', 'R-TEST-MODE'],
        review='로컬 장소 열기, Explorer 계층, Test와 Stop은 공식 원문에서 확인했다. Config.Day가 켜는 기능과 버튼의 위치는 수업 파일에서 확인했다.'),
    lecture_slide(
        'server-decides-client-displays',
        ('플레이 중 서버는 완주와 보상을 확정하고 클라이언트는 결과를 표시합니다.',
         'During play, the server confirms finishes and rewards, and the client displays the result.'),
        ('하나의 완주를 규칙 처리와 화면 표시로 나누어 봅니다.',
         'Trace the rules and the display for a single finish.'),
        comparison(
            [('실행 위치', 'Execution context'), ('점프업 타워 마을에서 하는 일', 'Role in Jump Up Tower Village')],
            [('서버', 'Server'), ('Challenge가 도착과 ③ 통과를 확인하고 시간을 계산합니다. 완주 보상을 더한 뒤 Records가 코스별 개인 최단 기록을 비교합니다.', 'Challenge checks the finish and checkpoint ③ and calculates the time. The server grants the reward and Records compares the player’s best time for that course.')],
            [('내 클라이언트', 'My client'), ('이동과 점프 입력을 받아 3D 월드를 보여 줍니다. JumpUpClient는 서버가 보낸 시간·보상을 내 화면의 결과 카드에 그립니다.', 'It handles movement and jump input and renders the 3D world. JumpUpClient puts the time and reward from the server on the result card.')]),
        '15:05~15:09 · 역할 설명. 훈련 코인과 공방 구매도 2회차부터 서버에서 처리했다는 점을 회수한다. 3회차의 ③ 통과와 정상 판정을 가리키며 서버가 확인한 결과가 여러 플레이어에게 일관된 기준이 되는 이유를 묻는다. 한 플레이어의 카드 문구만 고쳐도 서버의 보상액과 기록 계산은 같은 코드를 실행한다는 예측을 받는다.',
        sources=['R-CLIENT-SERVER', 'R-SCRIPT-LOCATIONS', 'R-CLIENT-SERVER-VALIDATION', 'R-SERVER-TIME'],
        review='서버의 상태 권한, 클라이언트의 렌더링, 서버 검증의 목적과 서버 기준 시각을 확인했다. ③ 통과, 보상과 기록 처리는 Challenge의 프로젝트 규칙이다.'),
    lecture_slide(
        'finish-message',
        ('서버가 보낸 완주 메시지는 해당 플레이어의 결과 카드를 엽니다.',
         'The server’s finish message opens the result card for the player who finished.'),
        ('제공 코드에서 보내는 줄과 받는 줄을 찾아 짝지어 읽습니다.',
         'Match the sending and receiving lines in the provided code.'),
        points(
            (('보내기', 'Send'), ('Challenge의 player는 완주한 플레이어입니다. Finish와 함께 코스, 기록 단위, 보상, 갱신 여부 등을 전달합니다.', 'In Challenge, player is the player who finished. The Finish message carries the course, time in tenths, reward, and whether the record improved.')),
            (('받기', 'Receive'), ('JumpUpClient는 OnClientEvent에서 Finish를 골라 코스 이름으로 제목을 만들고 시간과 코인을 표시합니다.', 'JumpUpClient handles Finish in OnClientEvent, builds the title from the course name, and displays the time and reward.'))),
        '15:09~15:13 · 발췌 코드 읽기. 같은 ReplicatedStorage → JumpUp → Event를 양쪽에서 사용한다. RemoteEvent 한 번의 호출은 한 방향으로 메시지를 보내고 응답을 기다리지 않는다. 발췌는 설명을 위해 전달 값 일부만 보여 준다. 실습에서는 이벤트를 새로 만들 필요 없이 JumpUpClient의 문구 두 곳을 찾아 쓴다. result.Visible이 true가 되는 줄도 함께 찾는다.',
        sources=['R-REMOTE-FINISH', 'R-SCRIPT-LOCATIONS', 'R-HUD-TEXT'],
        review='RemoteEvent의 비동기 단방향 전달과 FireClient의 수신자, OnClientEvent의 인자 및 Text 속성에 근거한다. Finish의 인자와 분기는 제공 코드에서 확인했다.',
        code=dict(kind='code', language='luau', width=60,
                  label=('완주 메시지 연결부 발췌', 'Finish message excerpts'),
                  text=('''-- 서버 · Challenge
Event:FireClient(player, "Finish", {
    Course = course,
    Ticks = ticks,
    Reward =
        Config.Courses[course].Reward,
})

-- 클라이언트 · 수신 분기
elseif kind == "Finish" then
    resultTitle.Text =
        data.Course .. " 코스 완주!"''',
                        '''-- Server · Challenge
Event:FireClient(player, "Finish", {
    Course = course,
    Ticks = ticks,
    Reward =
        Config.Courses[course].Reward,
})

-- Client · handler branch
elseif kind == "Finish" then
    resultTitle.Text =
        data.Course .. " 코스 완주!"'''))),
    lecture_slide(
        'compare-tenths',
        ('서버는 0.1초 단위로 같은 코스의 시간을 비교해 가장 빠른 기록을 남깁니다.',
         'The server compares times for the same course in tenths of a second and keeps the fastest.'),
        ('첫 기록이 12.34초였을 때 각 시도의 결과를 예측합니다.',
         'Predict each result when the first finish took 12.34 seconds.'),
        comparison(
            [('후속 시도', 'Later attempt'), ('화면에 표시할 A 최단 시간', 'Best A time to display')],
            [('12.44초 완주 → 12.4초', 'Finish in 12.44 s → 12.4 s'), ('12.3초를 유지합니다.', 'Keep 12.3 s.')],
            [('12.29초 완주 → 12.3초', 'Finish in 12.29 s → 12.3 s'), ('같은 123 단위이므로 기존 기록과 당시 단계를 유지합니다.', 'Both store 123 tenths, so keep the existing time and level.')],
            [('12.21초 완주 → 12.2초', 'Finish in 12.21 s → 12.2 s'), ('더 빠른 12.2초로 갱신합니다.', 'Update to the faster 12.2 s.')],
            [('B에 입장한 뒤 취소', 'Enter Course B, then cancel'), ('B는 미완주로 남고 A 기록은 그대로 표시됩니다.', 'B remains unfinished and A keeps its own time.')]),
        '15:13~15:16 · 예상값 계산. 12.34에 10을 곱한 뒤 0.5를 더하고 math.floor로 내리면 정수 123을 얻는다. 화면에는 10으로 나눈 12.3초가 보인다. ServerScriptService → JumpUpServer → Records의 Update에서 s.Best[course]와 ticks < old.Ticks를 연결해 읽는다. 각 행은 같은 첫 기록과 독립적으로 비교하는 예시다. 같은 시간이면 당시 단계도 그대로 남는다. 이 교시에서 동점은 개인 기록의 갱신 여부만 다루고 다음 교시에서 플레이어 간 순위를 비교한다.',
        sources=['R-RECORDS-ROUNDING'],
        review='math.floor의 내림 의미를 공식 문서에서 확인했다. 정수 0.1초 저장, 더 작은 값만 채택, 코스별 기록과 미완주 처리는 Records와 Challenge의 프로젝트 규칙이다.'),
    lecture_slide(
        'inspect-studio-client-server',
        ('Studio의 Client와 Server 보기를 전환하면 표시와 처리 위치를 함께 확인할 수 있습니다.',
         'Switching Studio’s Client and Server views lets us inspect where display and processing happen.'),
        ('같은 Test를 실행한 상태에서 상단의 Client·Server 전환을 사용합니다.',
         'Use the Client/Server toggle at the top while the same Test is running.'),
        points(
            (('Client 보기', 'Client view'), ('캐릭터를 조작합니다. 오른쪽 위 “서버 기록”을 눌러 A와 B 탭에 무엇이 표시되는지 봅니다.', 'Control the avatar. Open Server Records at the top right and inspect the A and B tabs.')),
            (('Server 보기', 'Server view'), ('Explorer에서 ServerScriptService → JumpUpServer → Records를 찾습니다. Players 아래 내 플레이어의 Properties에서 BestA·BestB 속성을 확인합니다.', 'Find ServerScriptService → JumpUpServer → Records in Explorer. Select your player under Players and inspect BestA and BestB in Properties.')),
            (('시작 값', 'Initial values'), ('완주 전에는 BestA와 BestB가 0입니다. Client로 돌아가면 두 탭에 “미완주”가 표시됩니다.', 'Before a finish, BestA and BestB are 0. Back in Client view, both tabs show Unfinished.'))),
        '15:16~15:20 · 시연. Test 중 Client에서는 플레이어 화면을 보여 주고 Server에서는 Explorer와 Properties를 열어 실행 위치와 BestA·BestB를 확인한다. 기록 버튼은 서버에 목록을 요청하고, 서버는 A·B 목록을 요청한 플레이어에게 보낸다. 탭을 바꾸면 받은 목록 중 선택한 코스를 그린다. Properties의 Attributes가 아래쪽에 있으면 스크롤한다. 작은 화면에서 기록 창이 잘리면 Explorer·Properties를 접어 뷰포트를 넓힌다. 편집 시연 전 Stop을 누른다.',
        sources=['R-STUDIO-SOLO-SIDES', 'R-SCRIPT-LOCATIONS', 'R-STUDIO-EXPLORER', 'R-STUDIO-ATTRIBUTES', 'R-RECORDS-ATTRIBUTES', 'R-STUDIO-DOCKS', 'R-REMOTE-FIRE-SERVER', 'R-REMOTE-FINISH'],
        review='Studio 단일 플레이의 보기 전환, Explorer 차이, Properties의 Attributes와 창 접기를 원문에서 확인했다. 요청과 응답의 각 방향은 RemoteEvent에 근거한다. 값과 탭 표시는 수업의 State, Bootstrap, JumpUpClient에서 확인했다.'),
    lecture_slide(
        'edit-two-hud-messages',
        ('클라이언트의 목표와 완주 문구를 고쳐 플레이할 때 읽을 안내를 만듭니다.',
         'We edit the client’s objective and finish text to guide the player during play.'),
        ('Stop 상태에서 StarterPlayer → StarterPlayerScripts → JumpUpClient를 엽니다.',
         'After Stop, open StarterPlayer → StarterPlayerScripts → JumpUpClient.'),
        points(
            (('목표 문구', 'Objective text'), ('“훈련하거나 A를 완주해”를 찾아 첫 줄의 문구만 바꿉니다. 줄바꿈 \\n과 보상·강화에 쓰는 숫자 연결은 둡니다.', 'Find “훈련하거나 A를 완주해” and edit just those first-line words. Keep the \\n and the expression that supplies the upgrade cost.')),
            (('완주 제목', 'Finish title'), ('“ 코스 완주!”를 찾아 따옴표 속 문구를 바꿉니다. data.Course와 앞의 공백을 유지하면 A 또는 B가 붙습니다.', 'Find “ 코스 완주!” and change the quoted words. Keep data.Course and the leading space so A or B prefixes the title.')),
            (('첫 Test', 'First Test'), ('Test를 시작해 첫 목표 문구와 오른쪽 위의 “서버 기록” 버튼을 확인합니다.', 'Start Test and check the new objective and the Server Records button at top right.'))),
        '15:20~15:27 · 개인 편집 7분. 2분에 경로를 열고, 4분에 목표와 완주 제목을 바꾼다. 예시 목표는 “A 기록에 도전하거나 훈련해”, 예시 완주 문구는 “ 코스 시간 기록 완료!”다. 마지막 1분에 첫 Test를 열어 문구와 “서버 기록” 버튼을 함께 확인한다. 버튼이 없으면 Stop 후 Day = 4를 확인한다.',
        sources=['R-STUDIO-SOLO-SIDES', 'R-SCRIPT-LOCATIONS', 'R-STUDIO-EXPLORER', 'R-HUD-TEXT'],
        review='StarterPlayerScripts의 LocalScript 위치와 TextLabel.Text의 역할, Stop 뒤 재실행을 원문에서 확인했다. 검색 문자열과 수정 예시는 수업용 JumpUpClient에 해당한다.'),
    lecture_slide(
        'finish-a-compare-b',
        ('A를 완주한 뒤 두 탭을 열어 같은 플레이어의 A와 B 기록을 비교합니다.',
         'After finishing A, we open both tabs and compare the same player’s A and B records.'),
        ('이번 Test에서 A는 한 번 완주하고 B는 비워 둡니다.',
         'In this Test, finish A once and leave B unfinished.'),
        points(
            (('A 완주', 'Finish A'), ('파란 Start → ③ → 별 정상까지 올라갑니다. 결과 카드가 뜨면 새 제목과 시간·보상을 읽은 뒤 “마을에서 다시 도전”을 누릅니다.', 'Reach the star summit by way of the blue Start and checkpoint ③. Read your new title, time, and reward, then choose Return and Try Again.')),
            (('두 탭 비교', 'Compare both tabs'), ('“서버 기록”의 A 탭에서 내 시간과 순위 행을, B 탭에서 “미완주”와 빈 목록을 확인합니다.', 'In Server Records, check your time and ranking row in tab A and confirm that tab B shows Unfinished with an empty list.')),
            (('서버 값 확인', 'Check the server values'), ('Server 보기에서 같은 플레이어의 BestA와 BestB를 적고 Client의 두 탭 결과와 나란히 비교합니다.', 'In Server view, write down the same player’s BestA and BestB and compare them with the two Client tabs.'))),
        '15:27~15:40 · 개인 실행. 8분은 A 완주와 필요 시 재시도, 3분은 기록 패널의 A·B 탭 비교, 2분은 Server 보기의 값 확인에 배정한다. 결과 카드는 잠시 뒤 닫히므로 먼저 제목·시간을 읽는다. 같은 Test에서 탭만 바꿔 본다. 실습 중 이미 B까지 완주했다면 새 Test에서 A만 완주해 B의 미완주 표시를 확인한다. 슬라이드 그림은 공통 시작 사본을 1인 Test로 실행해 같은 세션에서 찍은 A·B 탭이다. 플레이어 이름은 “테스트 플레이어”로 표시했다.',
        sources=['R-STUDIO-SOLO-SIDES', 'R-PLAYER-CONTROLS', 'R-RECORDS-ATTRIBUTES', 'R-RECORDS-ROUNDING', 'R-REMOTE-FINISH'],
        review='Studio 전환, 속성 읽기, 시간 단위, 조작과 결과 통지는 공식 문서를 대조했다. 사진과 A·B 비교는 4회차 파일의 같은 1인 Test에서 확인했다.',
        image=artwork('records-a-b.jpg',
                      ('같은 Studio Test의 기록 화면에서 A에는 플레이어 행이 하나 있고 B에는 미완주 빈 목록이 있다.',
                       'In the same Studio Test, A has one player row and B shows Unfinished with an empty list.'),
                      ('Studio 실습 예시 · A 완주 직후의 A·B 탭',
                       'Studio example · A and B tabs after finishing A'))),
    lecture_slide(
        'verify-records-flow',
        ('서버가 계산한 값과 화면의 결과를 맞춰 보면 어느 단계가 동작했는지 설명할 수 있습니다.',
         'Matching the server values to the display tells us which steps worked.'),
        ('내가 적은 값으로 세 가지 기준을 확인합니다.',
         'Use your own observations to check three outcomes.'),
        comparison(
            [('확인할 대상', 'Check'), ('일치해야 하는 결과', 'Expected match')],
            [('완주 직후 카드', 'Finish card'), ('바꾼 제목, A의 완주 시간, 지급된 보상이 보입니다. 이 카드는 이번 시도의 결과를 보여 줍니다.', 'It shows your revised title, the A finish time, and the reward for this attempt.')],
            [('A 최단 기록', 'Best A time'), ('서버 BestA가 123이면 A 탭은 12.3초를 표시합니다. 숫자 대신 내 실행에서 나온 값을 사용합니다.', 'A server BestA of 123 appears as 12.3 s in tab A. Apply the same comparison to your own value.')],
            [('B 미완주', 'Unfinished B'), ('같은 Test에서 B를 완주하지 않았다면 BestB가 0이고 B 탭에는 시간과 순위 행이 생기지 않습니다.', 'If you did not finish B in this Test, BestB is 0 and tab B contains no time or ranked row.')]),
        '15:40~15:46 · 확인. 입장 문구가 달라졌는지와 실제로 바꾼 완주 제목을 먼저 확인한다. 결과 카드의 이번 시간과 A 탭의 최단 시간은 첫 완주에서 같다. 시간이 남으면 같은 Test에서 A를 다시 완주해 이번 시간이 더 길 때 카드만 새 시간을 보여 주고 A 탭의 최단은 유지되는지 확인한다. 한 번의 추가 완주 시 10코인과 완주 횟수는 정상적으로 늘어난다. 기록 동점은 위 예시 계산으로 판단한다.',
        sources=['R-RECORDS-ATTRIBUTES', 'R-STUDIO-SOLO-SIDES', 'R-HUD-TEXT', 'R-RECORDS-ROUNDING'],
        review='속성, 텍스트 표시와 반올림에 쓰는 내림을 공식 문서에서 확인했다. 기록값과 카드·탭의 대조는 수업 구현 기준이며 123은 계산 예시다.'),
    lecture_slide(
        'locate-display-issue',
        ('값과 표시가 어긋나면 서버 기록에서 클라이언트 표시까지 차례로 확인합니다.',
         'If the value and display disagree, trace the issue from the server record to the client display.'),
        ('증상에 해당하는 곳 한 군데를 확인하고 새 Test로 다시 실행합니다.',
         'Check the step that matches the symptom, then run a fresh Test.'),
        points(
            (('서버 기록 버튼이 안 보임', 'Records button missing'), ('Stop을 누르고 Config의 Day = 4를 확인합니다.', 'Press Stop and check Day = 4 in Config.')),
            (('완주 시간과 보상이 모두 안 보임', 'Both the time and reward are missing'), ('A에서 Start와 ③을 순서대로 지나 별 정상에 도착했는지 봅니다. 서버 BestA의 값도 확인합니다.', 'Check that you crossed Start and checkpoint ③ before touching the summit star. Inspect the server’s BestA as well.')),
            (('문구가 그대로이거나 HUD가 안 뜸', 'Text is unchanged or the HUD is missing'), ('JumpUpClient의 목표 줄과 완주 분기를 확인합니다. HUD 전체가 안 뜨면 Output에서 오류가 가리키는 줄과 따옴표를 확인합니다.', 'Check the objective line and Finish branch in JumpUpClient. If the whole HUD is missing, open Output and inspect the line and quotation marks indicated by the error.'))),
        '15:46~15:50 · 수정 시간. 여러 변경을 동시에 하기보다 증상에 맞는 한 곳을 찾게 한다. 서버 BestA가 정상인데 카드의 제목만 예상과 다르면 메시지 처리 지점의 resultTitle.Text를 봐야 한다. 실제 완주에 시간이 필요한 학생은 이전 시도의 결과와 비교하고 새 Test에서 문구를 확인한다. 새 Test는 초기 상태에서 시작하므로 A 기록을 다시 만들려면 완주가 필요하다.',
        sources=['R-STUDIO-SOLO-SIDES', 'R-STUDIO-OUTPUT', 'R-SCRIPT-LOCATIONS', 'R-HUD-TEXT', 'R-RECORDS-ATTRIBUTES'],
        review='Output의 오류 위치 확인, LocalScript UI 표시 및 Studio 실행 경계를 공식 문서에서 확인했다. 증상과 점검 대상의 대응은 수업 장소의 동작을 따른다.'),
    lecture_slide(
        'save-records-place',
        ('확인한 기록 화면을 저장본에 담고 다음 교시에 두 클라이언트로 비교 범위를 넓힙니다.',
         'We save the verified records UI and expand the comparison to two clients next period.'),
        ('수정한 장소 파일과 이번 테스트에서 적은 결과를 남깁니다.',
         'Keep the edited place and your observations from this test.'),
        points(
            (('결과 기록', 'Record your results'), ('“서버 BestA __ → A 탭 __초, BestB 0 → B 탭 미완주”를 적습니다. 보상과 시간을 서버에서 확정하는 이유를 한 문장으로 설명합니다.', 'Write “Server BestA __ → A tab __ s, BestB 0 → B tab Unfinished.” Explain in one sentence why the server decides rewards and times.')),
            (('장소 파일 저장', 'Save the place'), ('Stop 후 File → Save to File 또는 Download a Copy로 Village-Records.rbxl을 저장합니다.', 'After Stop, choose File → Save to File or Download a Copy and save Village-Records.rbxl.')),
            (('다음 교시', 'Next period'), ('다시 시작하면 기록은 비어 있습니다. 두 클라이언트에서 새 완주 기록이 어떻게 집계되는지 확인합니다.', 'Records start empty on the next run. We will check how new finishes from two clients are recorded.'))),
        '15:50~15:55 · 저장 및 설명. 4일차 설정과 문구는 장소 파일에 남고, 실제 완주 결과는 관찰 기록으로 남긴다. 수업 게임은 현재 서버 세션의 기록을 메모리에 보관한다. “서버가 같은 규칙으로 시간과 보상을 계산하고 내 클라이언트는 이를 받아 보여 준다” 정도의 자기 문장을 확인한다. 다음 교시에는 같은 장소 파일에서 두 클라이언트를 띄운다.\n\n15:55~16:00 · 휴식.',
        sources=['R-STUDIO-SOLO-SIDES', 'R-PLACE-FILE', 'R-CLIENT-SERVER'],
        review='Stop 후 편집 복귀, 로컬 장소 저장과 서버·클라이언트 역할을 공식 문서에서 확인했다. 기록의 세션 범위는 수업용 State의 저장 방식에 따른다.'),
]

SECOND_HOUR = [
    dict(
        chapter(2, (
            '한 서버에 두 플레이어를 접속시켜 보상과 기록이 각 화면에 어떻게 보이는지 비교합니다.',
            'We connect two players to one server to compare how rewards and records appear on each screen.',
        ), SUMMARIES[1]),
        note='16:00~16:02 · 도입. 1교시에 한 플레이어가 A를 완주했을 때 서버에서 보상과 기록을 결정하고 자신의 화면에 결과가 표시된 것을 짚는다. “한 명만 훈련하거나 완주하면 두 화면에서 무엇이 달라지고 무엇이 같을까요?”라고 묻는다.',
    ),
    lecture_slide(
        'open-multiclient-place',
        ('1교시 저장본을 열어 두 플레이어가 같은 시작 조건에서 출발하도록 준비합니다.',
         'We open the place from first period to give both players the same starting conditions.'),
        ('앞에서 수정한 HUD가 있는 장소를 사용합니다.',
         'Use the place that contains your HUD edits from the previous period.'),
        points(
            (('장소 열기', 'Open the place'), ('File → Open from File로 Village-Records.rbxl을 엽니다. 저장본이 없으면 제공된 Village-Records-Start.rbxlx를 엽니다.', 'Choose File → Open from File and open Village-Records.rbxl. Use Village-Records-Start.rbxlx if needed.')),
            (('기록 기능 확인', 'Check the records feature'), ('ReplicatedStorage → JumpUp → Config에서 Day = 4인지 확인합니다.', 'In ReplicatedStorage → JumpUp → Config, check that Day = 4.')),
            (('출발 상태 예측', 'Predict the starting state'), ('새 테스트 세션에서는 두 플레이어 모두 코인과 완주 횟수가 0이고 A·B의 최단 기록은 비어 있습니다.', 'A new test session starts both players with zero coins and clears, and no best time for A or B.'))),
        '16:02~16:05 · 준비. 1교시 저장본이 없으면 [공통 기록 시작 파일](Village-Records-Start.rbxlx)을 쓴다. 이전 Test가 진행 중이라면 Stop으로 편집 상태에 돌아간다. 자리마다 장소가 열렸는지 확인하고 학생 창의 실행은 16:20에 시작한다. 예시 수치는 공통 파일의 훈련 5코인과 A 완주 10코인이다. 학습자가 만든 장소에서 수치가 다르면 Config 값을 기준으로 기대값을 적는다.',
        sources=['R-LOCAL-OPEN', 'R-STUDIO-EXPLORER', 'R-STUDIO-SOLO-SIDES', 'R-STUDIO-MULTICLIENT'],
        review='로컬 파일 열기와 Explorer, 테스트 전환은 공식 문서를 확인했다. 장소 파일명, Day와 접속별 초기 상태는 수업 프로젝트 구현에 따른다.'),
    lecture_slide(
        'distinguish-rewards-and-records',
        ('비교할 값은 개인 코인, 총 완주 횟수, 코스별 최단 시간입니다.',
         'We compare personal coins, total clears, and best times by course.'),
        ('같은 서버에 접속해도 화면마다 개인 값과 함께 보는 값이 있습니다.',
         'Players on one server see their own values alongside shared values.'),
        comparison(
            [('값과 확인 위치', 'Value and location'), ('읽는 방법', 'How to read it')],
            [('개인 코인 · 왼쪽 HUD', 'Personal coins · left HUD'), ('이 창에서 조작하는 플레이어의 현재 잔액입니다. 보상과 구매에 따라 바뀝니다.', 'The balance of the player you control in this window. Rewards and purchases change it.')],
            [('총 완주 횟수 · 기본 플레이어 목록', 'Total clears · built-in PlayerList'), ('현재 서버의 플레이어별 “완주” 수치입니다. A나 B를 한 번 완주할 때마다 해당 플레이어의 횟수가 1 늘어납니다.', 'The current server’s Clear count for each player. Finishing A or B adds one to that player’s count.')],
            [('최단 시간 · “서버 기록”', 'Best times · Server Records'), ('A·B 탭에서 코스별 순위를 봅니다. 위의 “내 기록”은 현재 창의 플레이어, 아래 목록은 같은 서버의 완주 기록입니다.', 'The A and B tabs show per-course ranks. My Record belongs to the player in this window. The list below is shared by the server.')]),
        '16:05~16:08 · 개념 설명. 각자의 코인, 기본 플레이어 목록의 완주 횟수, 별도 A·B 순위가 어디에 있는지 짚는다. 기본 목록이 접혔으면 서버 창의 Players → 해당 플레이어 → leaderstats → 완주의 Value를 본다.',
        sources=['R-MULTICLIENT-PLAYERLIST', 'R-CLIENT-SERVER', 'R-STUDIO-EXPLORER', 'R-STUDIO-PROPERTIES'],
        review='기본 PlayerList의 Here, leaderstats 값 갱신과 별도 영구 목록을 공식 원문에서 확인했다. “완주”, 코인, 코스별 기록 UI는 State와 JumpUpClient에 근거한다.'),
    lecture_slide(
        'read-course-rankings',
        ('코스 순위는 0.1초 단위의 최단 기록을 빠른 순서로 표시합니다.',
         'Each course ranks best times in tenths of a second, fastest first.'),
        ('A 코스의 예시 기록으로 순위가 어떻게 매겨지는지 판단합니다.',
         'Assign ranks to the example times from Course A.'),
        comparison(
            [('예시 플레이어', 'Example player'), ('A 최단 시간과 순위', 'Best A time and rank')],
            [('하늘 · 10.04초', 'Haneul · 10.04 s'), ('10.0초 · 공동 1위', '10.0 s · tied for first')],
            [('유진 · 10.02초', 'Yujin · 10.02 s'), ('10.0초 · 공동 1위', '10.0 s · tied for first')],
            [('지민 · 12.20초', 'Jimin · 12.20 s'), ('12.2초 · 3위', '12.2 s · third')],
            [('민서 · 아직 미완주', 'Minseo · no finish yet'), ('A 탭의 순위 행 없음', 'No ranked row in tab A')]),
        '16:08~16:11 · 순위 예측. 두 기록이 모두 10.0초가 되면 순위 예시는 1위·1위·3위다. 미완주·퇴장이 목록에 미치는 효과는 [제품 검증 P11·P12](../../../lecture-project/game/verification.md#두-클라이언트-통합-검증)에서 확인한다.',
        sources=['R-RECORDS-ROUNDING', 'R-RECORDS-SORT', 'R-RECORDS-DEPARTURE'],
        review='math.floor, table.sort의 비교 기준과 PlayerRemoving의 발생 시점을 공식 문서에서 확인했다. 0.1초 반올림, 공동 순위, 미완주·퇴장자 제외와 당시 단계는 프로젝트 규칙이다.'),
    lecture_slide(
        'predict-two-client-results',
        ('한 사람씩 행동을 바꿔 두 화면에서 달라질 값을 먼저 예측합니다.',
         'We change one player’s action at a time and predict which values will change on each screen.'),
        ('아래 예측을 강사 시연에서 확인한 뒤 자기 장소에서 재현합니다.',
         'Watch the demo confirm these predictions, then repeat the test in your own place.'),
        comparison(
            [('행동 순서', 'Action order'), ('예상 코인 · P1 / P2', 'Expected coins · P1 / P2'), ('A 코스 순위 목록', 'Course A ranking')],
            [('P1만 훈련 1회', 'P1 trains once'), ('5 / 0', '5 / 0'), ('두 창 모두 비어 있음', 'Empty in both windows')],
            [('P1이 A 처음 완주', 'P1 finishes A for the first time'), ('15 / 0', '15 / 0'), ('두 창 모두 P1만 표시', 'Only P1 in both windows')],
            [('P2도 A 처음 완주', 'P2 finishes A for the first time'), ('15 / 10', '15 / 10'), ('두 창 모두 P1·P2가 같은 순서로 표시', 'Both windows show P1 and P2 in the same order')]),
        '16:11~16:15 · 강사 시연. 수업 전에 실행해 둔 두 클라이언트에서 P1만 훈련한 상태의 잔액 차이와 A를 먼저 완주한 P1의 순위 행을 보여 준다. 두 플레이어가 완주한 결과는 표 또는 미리 확보한 화면으로 읽는다. 학생이 자기 두 창에서 차례로 완주할 시간을 확보한다.',
        sources=['R-STUDIO-MULTICLIENT', 'R-CLIENT-SERVER', 'R-REMOTE-FINISH', 'R-PROMPT-TRAINING'],
        review='여러 클라이언트 실행, Triggered의 플레이어 전달, FireClient의 수신 범위를 공식 원문에서 확인했다. 표는 공통 장소의 훈련 보상 5와 A 완주 보상 10을 기준으로 한 예측이다.'),
    lecture_slide(
        'launch-two-clients',
        ('Studio에서 서버 하나와 클라이언트 두 개를 실행해 같은 시험을 준비합니다.',
         'We start one server and two clients in Studio to set up the same test.'),
        ('개인 실습 ① · 5분 · 같은 컴퓨터의 두 플레이어 창을 준비합니다.',
         'Individual practice ① · 5 min · Set up both player windows on one computer.'),
        points(
            (('모드와 인원', 'Mode and player count'), ('Studio 상단 테스트 메뉴에서 Server & Clients를 고르고 클라이언트 수를 2로 맞춥니다. Play를 누릅니다.', 'Choose Server & Clients in Studio’s test menu, set the client count to 2, and press Play.')),
            (('창 이름 확인', 'Identify the windows'), ('캐릭터를 조작할 수 있는 창 두 개를 찾고 플레이어 이름을 확인합니다. 실습 기록에는 각각 P1과 P2로 적습니다.', 'Find the two windows with playable avatars and check the player names. Label the windows P1 and P2 in your notes.')),
            (('시작값 기록', 'Record the starting values'), ('두 창의 코인과 완주 횟수가 0이고 “서버 기록”의 A 탭이 비어 있는지 확인합니다.', 'Check that both players have zero coins and clears, and that tab A in Server Records is empty.'))),
        '16:15~16:20 · 개인 실행 5분. Server & Clients에서 2를 고르고 Play를 누른다. 서버 창과 조작할 두 클라이언트를 구분하고 각자의 시작값을 본다. 기록 패널이 잘리면 Explorer·Properties를 접는다. 그림은 Creator Hub의 Multi-client simulation 절을 발췌했다.',
        sources=['R-STUDIO-MULTICLIENT', 'R-STUDIO-DOCKS', 'R-MULTICLIENT-PLAYERLIST'],
        review='공식 Multi-client simulation의 모드·인원·Play와 Layout customization의 패널 접기를 확인했다. 그림은 공식 문서의 메뉴와 인원 조작부를 발췌한 것이다.',
        image=artwork('studio-server-clients.png',
                      ('Studio 상단의 Server & Clients 메뉴, Play 버튼과 2로 설정한 클라이언트 수',
                       'Studio’s Server & Clients menu, Play button, and client count set to 2'),
                      ('Roblox Creator Hub · Server & Clients 실행 조작부',
                       'Roblox Creator Hub · Server & Clients controls'))),
    lecture_slide(
        'compare-training-reward',
        ('첫 번째 창에서만 훈련해 코인이 해당 플레이어에게 들어오는지 확인합니다.',
         'We train in the first window and check that the reward goes to that player.'),
        ('개인 실습 ② · 3분 · P2는 마을에 두고 P1만 훈련합니다.',
         'Individual practice ② · 3 min · Leave P2 at the village and train with P1 only.'),
        points(
            (('P1 훈련 1회', 'Train once with P1'), ('P1 창에서 초록 훈련장에 접근합니다. E를 한 번 길게 눌러 “훈련 성공”과 코인 증가를 확인합니다.', 'Approach the green training area in P1’s window. Hold E until the prompt completes, then check the training notice and balance increase.')),
            (('P2 잔액 대조', 'Check the P2 balance'), ('P2 창으로 옮겨 훈련 보상 안내와 잔액을 확인합니다. 공통 시작 파일의 기대 잔액은 P1 5코인, P2 0코인입니다.', 'Switch to P2’s window and check the balance and training notice. The starter file should show 5 coins for P1 and 0 for P2.')),
            (('다음 비교의 기준', 'Baseline for the next check'), ('두 창의 잔액을 적어 둡니다. 훈련 후에도 두 플레이어의 완주 횟수는 0입니다.', 'Write down both balances. Both players still have zero clears after training.'))),
        '16:20~16:23 · 훈련 비교 3분. P1에서 E를 약 0.2초 눌러 한 번 보상을 받은 뒤 P2로 전환한다. 안내 문구가 사라져도 두 잔액을 비교한다. 여러 번 성공했다면 실제 잔액을 기록하고 다음 장의 완주 보상은 증가량으로 비교한다.',
        sources=['R-PROMPT-TRAINING', 'R-REMOTE-FINISH', 'R-MULTICLIENT-PLAYERLIST'],
        review='ProximityPrompt의 입력과 대상 플레이어 전달, RemoteEvent의 개인 수신, leaderstats의 세션 통계 표시를 근거로 한다. 보상 수치와 훈련 시 완주 불변은 Economy.Train의 프로젝트 동작이다.'),
    lecture_slide(
        'clear-a-in-each-client',
        ('같은 A 코스를 두 창에서 차례로 완주해 보상과 횟수를 대조합니다.',
         'We finish Course A in each window and compare the rewards and clear counts.'),
        ('개인 실습 ③ · 13분 · 완주할 때마다 결과 카드와 두 창의 잔액을 적습니다.',
         'Individual practice ③ · 13 min · After each finish, record the result card and both balances.'),
        points(
            (('P1의 A 완주', 'P1 finishes A'), ('파란 Start → ③ → 별 정상까지 올라갑니다. P1에만 결과 카드가 뜨고 코인은 10, 완주 횟수는 1 늘어납니다.', 'Climb from the blue Start through checkpoint ③ to the star summit. P1 alone receives the result card, 10 coins, and one clear.')),
            (('P2의 미완주 상태', 'Check P2 before finishing'), ('P2의 코인과 완주 횟수는 그대로입니다. 이때 P2의 A 탭에는 P1의 기록 한 줄과 내 기록 “미완주”가 보입니다.', 'P2’s coins and clears stay the same. In P2’s A tab, one row shows P1’s time while My Record says Unfinished.')),
            (('P2의 A 완주', 'P2 finishes A'), ('기록 창을 닫고 P2도 같은 경로로 올라갑니다. 이번에는 P2의 코인이 10, 완주 횟수가 1 늘어나고 P1의 값은 그대로입니다.', 'Close the records panel and take P2 up the same route. P2 gains 10 coins and one clear, and P1’s values stay the same.'))),
        '16:23~16:36 · 순서대로 A 완주 13분. 처음 6분은 P1 완주와 P2의 미완주 확인에, 다음 7분은 P2의 주행에 쓴다. 결과 카드와 잔액을 읽고 기록 창을 닫은 뒤 코스에 들어간다. 16:36까지 P2 미완주라면 A의 현재 목록과 P2의 내 기록을 남긴 뒤 검증 시간에 다시 시도한다. P1도 미완주라면 확인한 단계와 빈 목록을 기록한다.',
        sources=['R-PLAYER-CONTROLS', 'R-PART-TOUCHED', 'R-REMOTE-FINISH', 'R-MULTICLIENT-PLAYERLIST', 'R-RECORDS-ATTRIBUTES'],
        review='캐릭터 입력, 물리 접촉, 개인 통지, 플레이어의 통계와 속성은 공식 문서에 근거한다. Start·③·정상 판정과 각 플레이어별 보상·기록 반영은 수업 장소의 Challenge와 State에서 확인했다.'),
    lecture_slide(
        'compare-a-and-b-tabs',
        ('두 창에서 같은 코스 탭을 열어 서버 순위가 일치하는지 비교합니다.',
         'We open the same course tab in both windows to compare the shared ranking.'),
        ('개인 실습 ④ · 4분 · 두 창에서 A 탭을 비교하고 B 탭도 확인합니다.',
         'Individual practice ④ · 4 min · Compare tab A in both windows and check tab B as well.'),
        comparison(
            [('확인 화면', 'Screen to check'), ('두 창에서 비교할 값', 'Values to compare')],
            [('A 탭 · 내 기록', 'Tab A · My Record'), ('P1에는 P1의 최단 시간, P2에는 P2의 최단 시간이 보입니다. 첫 완주라면 각 결과 카드의 시간과 같습니다.', 'P1 sees P1’s best time and P2 sees P2’s. On their first finish, these match the times on their result cards.')],
            [('A 탭 · 순위 목록', 'Tab A · ranking list'), ('두 창의 순서·시간·단계가 일치합니다. P1만 완주했다면 한 줄과 P2의 “미완주”를 먼저 기록합니다.', 'Order, times, and levels agree across both windows. If only P1 has finished, record the single row and P2’s Unfinished status.')],
            [('B 탭 · 미완주', 'Tab B · Unfinished'), ('이 테스트에서 B를 완주한 사람이 없으므로 두 창 모두 내 기록은 “미완주”이고 순위 목록은 비어 있습니다.', 'Neither player has finished B in this test, so both windows show Unfinished and an empty ranking.')]),
        '16:36~16:40 · 코스 탭 비교 4분. 같은 코스 탭에서 순위·시간·당시 단계를 읽는다. 목록이 늦으면 새 요청이 도착할 때까지 잠시 기다린다. 두 명이 완주했다면 두 기록을 쓰고, P1만 완주했다면 두 창의 한 줄과 P2 미완주를 적는다. B로 바꿔 A 기록이 섞이지 않았는지 본다.',
        sources=['R-REMOTE-FINISH', 'R-REMOTE-FIRE-SERVER', 'R-RECORDS-ATTRIBUTES', 'R-RECORDS-SORT'],
        review='서버 요청, 개인 응답과 플레이어 속성 읽기, 배열 정렬은 공식 원문에 근거한다. Bootstrap이 같은 코스별 목록을 만들며, 내 기록과 탭별 표시는 수업 HUD의 동작이다.'),
    lecture_slide(
        'verify-multiclient-results',
        ('예상과 다르면 보상 값과 표시 위치를 대조해 원인을 찾습니다.',
         'When a result differs from the prediction, we compare values and where they appear to find the cause.'),
        ('같은 세션에서 아래 기준을 점검하고 필요한 항목을 한 번 더 실행합니다.',
         'Check these outcomes in the same session and repeat any step that needs verification.'),
        points(
            (('코인과 완주 횟수', 'Coins and clear counts'), ('공통 시작 파일에서 기대 잔액은 P1 15, P2 10이며 완주 횟수는 각각 1입니다. 한번 완주한 정상에 다시 닿아도 같은 도전의 보상은 한 번입니다.', 'With the starter file, expect 15 coins for P1, 10 for P2, and one clear each. Touching the summit again after a clear does not add a second reward for that run.')),
            (('시간과 순위', 'Times and ranking'), ('두 창에서 A 탭의 플레이어·시간·순위가 일치하고 B가 비어 있는지 확인합니다. 다르면 먼저 새 목록을 받아 같은 탭으로 맞춥니다.', 'Check that both A tabs agree on names, times, and ranks and that B is empty. If they differ, refresh the list and check that both windows show the same tab.')),
            (('완주 결과 확인', 'Confirm a finish'), ('보상이 뜨지 않았다면 Start와 ③을 밟았는지 확인하고 다시 올라갑니다. 계속 어긋나면 서버 창의 Output과 플레이어별 실제 값을 확인합니다.', 'If the reward did not appear, check that you crossed Start and checkpoint ③, then try again. If the result still differs, check the server’s Output and the player’s values.'))),
        '16:40~16:45 · 결과 확인. 먼저 미완주 학생의 주행을 돕고 두 번째 기록을 기다리는 동안 두 창의 현재 목록과 개인 잔액을 대조한다. 모두 마친 학생은 정상에 다시 닿았을 때 코인과 완주 횟수가 그대로인지 확인한다.\n\n16:45~16:50 · 재시험. 두 창의 이름과 탭을 맞추고 목록이 늦으면 다시 연다. 보상이 보이지 않으면 Start와 ③을 확인한다. 16:50까지 못 마친 주행은 확인 대기로 남기고, 모두 마친 학생은 빠른 선택 과제로 P1만 B를 완주해 코스별 목록을 비교할 수 있다.',
        sources=['R-STUDIO-MULTICLIENT', 'R-STUDIO-OUTPUT', 'R-STUDIO-DOCKS', 'R-REMOTE-FIRE-SERVER', 'R-MULTICLIENT-PLAYERLIST', 'R-PART-TOUCHED'],
        review='End Session과 Output, 패널 접기, 접촉 이벤트 처리의 근거를 공식 원문에서 확인했다. 동일 도전의 한 번 지급, 기록 목록 갱신과 수치는 수업 코드에 해당한다.'),
    lecture_slide(
        'save-multiclient-place',
        ('두 창에서 관찰한 값을 기록하고 검증한 장소 파일을 저장합니다.',
         'We write down what both clients showed and save the tested place.'),
        ('다음 교시에는 이 로컬 파일을 열어 게시와 접속 설정을 진행합니다.',
         'Next period, we open this local file for publishing and access settings.'),
        points(
            (('관찰 기록', 'Test notes'), ('P1·P2의 코인, 완주 횟수, A의 시간과 순위, B의 빈 목록을 적습니다. 확인한 결과와 다시 볼 항목을 표시합니다.', 'Record the coins, clears, and A time and rank for P1 and P2, along with the empty B list. Note what you verified and what still needs checking.')),
            (('테스트 종료', 'End the test'), ('테스트 창에서 End Session을 눌러 서버와 두 클라이언트를 함께 닫습니다.', 'Choose End Session in a test window to close the server and both clients.')),
            (('편집 창에서 저장', 'Save from the editor'), ('File → Save to File 또는 Download a Copy로 Village-Multiplayer.rbxl을 저장합니다. 시간과 순위는 이번 세션의 관찰 기록에 남깁니다.', 'Choose File → Save to File or Download a Copy and save Village-Multiplayer.rbxl. Keep the times and ranks in your test notes.'))),
        '16:50~16:55 · 기록과 저장. End Session 전에 두 창의 관찰값을 적게 한다. 파일은 1교시의 HUD 수정과 장소 구성을 포함한다. 다음 시간에 접속 검증을 이어 갈 수 있도록 장소 파일과 미확인 항목을 함께 남긴다.\n\n16:55~17:00 · 휴식.',
        sources=['R-STUDIO-MULTICLIENT', 'R-PLACE-FILE', 'R-MULTICLIENT-PLAYERLIST'],
        review='공식 문서에서 End Session과 로컬 장소 사본 저장 절차를 확인했다. 장소 이름과 기록 양식, 세션 데이터 범위는 수업 설계와 게임 구현에 따른다.'),
]


THIRD_HOUR = [
    dict(
        chapter(3, (
            '완성한 게임을 게시하고 다른 플레이어가 접속할 수 있는지 확인합니다.',
            'We publish our finished game and check whether another player can join.',
        ), SUMMARIES[2]),
        note='17:00~17:02 · 도입. 2교시에는 두 Studio 창에서 완주와 보상을 비교했다. 이번에는 그 장소를 Roblox에 저장하고, 허용된 계정으로 게임을 실제 실행했는지 확인한다. 마지막에는 각자 바꾼 기능과 다음 팀 프로젝트에서 맡아 볼 작업을 적는다.',
    ),
    lecture_slide(
        'open-tested-place-for-publish',
        ('먼저 두 클라이언트로 검증한 장소와 수업에서 사용할 테스트 범위를 확인합니다.',
         'We begin with the place tested by two clients and the access available for testing today.'),
        ('2교시에서 저장한 장소를 게시와 업데이트에 사용합니다.',
         'Use the place saved last period for publishing and updates.'),
        points(
            (('장소 파일', 'Place file'), ('File → Open from File로 Village-Multiplayer.rbxl을 엽니다. 사본이 필요하면 공통 시작 파일을 엽니다.', 'Use File → Open from File to open Village-Multiplayer.rbxl. Open the shared starter file if needed.')),
            (('편집 상태', 'Edit mode'), ('이전 두 창이 열려 있으면 End Session을 누릅니다. 2교시의 테스트 결과를 곁에 둡니다.', 'If the previous test is still running, choose End Session. Keep your results from second period handy.')),
            (('접속 확인 준비', 'Prepare an access check'), ('운영팀이 준비한 테스트 계정을 사용할 수 있는지 확인합니다. 계정이 없으면 게시 상태를 기록하고 강사 시연을 봅니다.', 'Check whether a test account arranged by the course team is available. If none is available, record your publishing status and watch the instructor demo.'))),
        '17:02~17:05 · 준비. Village-Multiplayer.rbxl을 연다. 저장본을 열 수 없으면 [공통 시작 파일](Village-Records-Start.rbxlx)을 쓰고, 자신이 확인한 테스트 결과를 그대로 기록한다. 수업 전 운영팀은 Studio의 Publish 메뉴와 Creator Dashboard의 경로, 시연 계정과 초대·접속 가능 여부를 최신 공식 문서와 화면으로 확인한다. 콘텐츠 등급이나 공개 조건이 필요한 시연용 게임은 사전에 준비한다. 3교시 중 인증·설문이 길어지면 로컬 검증과 개인 회고를 예정 시간에 진행한다.',
        sources=['R-LOCAL-OPEN', 'R-STUDIO-MULTICLIENT', 'R-PUBLISH-PLAYTEST'],
        review='로컬 파일 열기, 세션 종료, 테스트 초대 자격을 공식 문서에서 확인했다. 시작 파일과 확인에 쓰는 계정은 수업에서 정한다.'),
    lecture_slide(
        'distinguish-saving-publishing-access',
        ('로컬 파일을 저장한 뒤 클라우드에 게시하고 이용자 접근 범위를 설정합니다.',
         'We save a local copy, publish it to the cloud, and then set who can access it.'),
        ('단계마다 확인할 증거가 다릅니다.',
         'Look for different evidence at each step.'),
        comparison(
            [('단계', 'Step'), ('확인할 증거', 'Evidence')],
            [('로컬 저장', 'Local save'), ('Studio에서 다시 열 수 있는 .rbxl 또는 .rbxlx 파일이 있습니다.', 'A .rbxl or .rbxlx file can be reopened in Studio.')],
            [('첫 클라우드 게시', 'First cloud publication'), ('Creator Dashboard에 내 게임이 생기고 시작 장소가 연결됩니다. 최초 접근은 기본 권한 범위로 제한됩니다.', 'The game and its start place appear in Creator Dashboard. Access starts with the default permissions.')],
            [('접근 설정과 접속 확인', 'Access settings and join check'), ('설정된 대상이 게임 페이지의 Play를 눌러 시작 장소에 들어올 수 있는지 확인합니다.', 'Check whether an account in the selected audience can use Play on the game page and enter the start place.')]),
        '17:05~17:08 · 개념 설명. 수업에서 사용하는 게시라는 말은 첫 클라우드 저장을 포함하고, 공개는 이용자 범위를 넓히는 동작이라고 구분한다. 링크가 있어도 계정과 대상 설정에 따라 플레이 가능 여부가 달라진다. 제작자 계정의 접속과 준비된 테스트 계정의 접속을 구분해 기록한다.',
        sources=['R-PLACE-FILE', 'R-PUBLISH-CREATE', 'R-PUBLISH-AUDIENCE', 'R-PUBLISH-DETAIL-LINK'],
        review='로컬 파일 내보내기, 첫 게시의 기본 접근 범위, 공개 대상 설정, 상세 페이지 링크를 공식 문서와 대조했다.'),
    lecture_slide(
        'enter-game-details',
        ('첫 게시에서는 이름과 설명으로 플레이어가 할 일을 알려 줍니다.',
         'For the first publication, the name and description tell players what they can do.'),
        ('File → Publish를 열어 Game details에 게임 정보를 입력합니다.',
         'Choose File → Publish and enter the game information in Game details.'),
        points(
            (('이름과 장르', 'Name and genre'), ('Name에 게임 이름을 적고 Genre에서 실제 플레이에 맞는 장르를 고릅니다.', 'Enter the game’s name and choose a genre that matches the gameplay.')),
            (('설명 한 문장', 'One-sentence description'), ('예시. “마을에서 코인을 모아 점프를 강화하고 두 타워의 최단 시간에 도전하세요.”', 'Example. “Earn coins in the village, upgrade your jump, and race for your best time on two towers.”')),
            (('첫 저장', 'First save'), ('Save로 클라우드에 저장한 뒤 Creator Dashboard에서 이름과 소유 계정을 확인합니다.', 'Select Save to store the game in the cloud, then check its name and owner in Creator Dashboard.'))),
        '17:08~17:12 · 메타데이터 시연. Name·Genre·Description을 찾아 예시를 입력하고, Studio가 이미지 입력을 요구하면 수업 전에 준비한 게임 이미지로 진행한다. 첫 저장 후 표시되는 Publish 화면의 테스트 초대와 공개 항목을 짚는다. 그림은 Roblox Creator Hub의 Publish games 절에 실린 Game details 예시에서 입력부를 발췌했다. 예시의 이름과 설명은 수강생이 제작한 장소에 맞게 바꾼다.',
        sources=['R-PUBLISH-CREATE'],
        review='Studio의 첫 게시 화면, Name·Genre·Description·Save와 메타데이터 작성 요령을 공식 원문에서 확인했다. 이미지는 해당 절의 Games-Details.png에서 잘라 썼다.',
        image=artwork('studio-game-details.png',
                      ('Roblox Studio의 Game details 화면에서 이름, 장르, 설명을 입력하고 Save로 저장하는 영역',
                       'Game details fields for the name, genre, and description, with the Save button'),
                      ('Roblox Creator Hub · Game details 입력부',
                       'Roblox Creator Hub · Game details fields'))),
    lecture_slide(
        'check-ratings-and-audience',
        ('게시한 게임의 콘텐츠 등급과 계정 요건을 확인해 접속 대상을 정합니다.',
         'We check the content rating and account requirements before choosing an audience.'),
        ('Creator Dashboard에서 내 게임을 선택하고 Publish settings를 엽니다.',
         'Select your game in Creator Dashboard, then open Publish settings.'),
        points(
            (('Content ratings', 'Content ratings'), ('실제 게임에서 볼 수 있는 콘텐츠를 기준으로 설문과 등급 상태를 확인합니다.', 'Check the questionnaire and rating status against the content players can actually encounter.')),
            (('Manage Audience', 'Manage Audience'), ('Manage access에서 Playtest와 Public 설정을 확인합니다. 바꿀 때는 대상별 요건을 확인하고 허용된 범위를 골라 Save Changes를 누릅니다.', 'Use Manage access to check the Playtest and Public settings. Before changing them, check the requirements, choose an allowed audience, and select Save Changes.')),
            (('이번 수업의 대상', 'Audience for this lesson'), ('준비된 테스트 계정에 허용된 범위에서 진행합니다. 계정 요건 때문에 공개할 수 없으면 현재 범위와 확인 대기 항목을 적습니다.', 'Use the access available to the prepared test account. If the release requirements block public access, note the current audience and what still needs testing.'))),
        '17:12~17:16 · 조건 확인 시연. Content ratings의 질문은 실제 게임 콘텐츠에 맞춰 답한다. 학습자가 등급을 임의로 고르지 않으며 전체 설문에 걸리는 시간은 공식 문서에서 15분~1시간으로 안내한다. 16세 이상 및 Trusted Friends 공개에는 정상 상태의 생성 2일 이상 계정, 연령 확인, 콘텐츠 관련 응답이 필요하다. 전 연령에는 별도 인증·2단계 인증·구독 또는 수수료 선택·평가·전체 설문 요건이 추가된다. 조건은 강의 직전 다시 확인한다. 계정 인증과 유료 절차는 수업 전 확인 범위이며, 수강생의 필수 실습은 준비된 범위에서 게시·테스트하는 것이다.',
        sources=['R-PUBLISH-RATINGS', 'R-PUBLISH-AUDIENCE', 'R-PUBLISH-REQUIREMENTS'],
        review='Content ratings 경로, 설문 응답 기준과 시간, Playtest·Public 설정 및 대상별 공개 요건을 공식 원문에서 확인했다. 제한된 테스트 범위와 시간 배분은 수업 설계다.'),
    lecture_slide(
        'demonstrate-external-join',
        ('허용된 별도 계정이 게임 페이지에서 Play를 눌러 마을에 들어오는지 확인합니다.',
         'We check that an authorized account can press Play on the game page and enter the village.'),
        ('강사 시연에서 링크를 여는 단계부터 게임이 시작되는 단계까지 봅니다.',
         'Watch the instructor open the link and follow it through to gameplay.'),
        points(
            (('상세 페이지 열기', 'Open the game page'), ('Creator Dashboard의 게임 타일 ⋯에서 Copy URL을 선택합니다. 준비된 계정으로 그 주소를 엽니다.', 'Choose Copy URL from the game tile’s ⋯ menu in Creator Dashboard, then open it with the test account.')),
            (('Play와 등장 확인', 'Press Play and check the spawn'), ('Play를 눌러 마을에 들어가면 캐릭터 이동과 첫 목표 문구를 확인합니다.', 'Press Play. After spawning in the village, check movement and the first objective.')),
            (('결과 남기기', 'Record the outcome'), ('접속했다면 보인 화면을 적습니다. 막혔다면 표시된 메시지와 테스트 계정의 접근 범위를 확인합니다.', 'If the account joins, record what it sees. If blocked, note the message and check the account’s access.'))),
        '17:16~17:20 · 접속 시연. 수업 전에 운영팀이 테스트 접근을 준비한 시연용 게임과 별도 계정을 사용한다. Early testers 기능을 쓸 경우 File → Invite early testers 경로와 플랫폼이 허용하는 초대 대상을 보여 준다. 초대가 이미 준비됐으면 그 계정으로 링크에서 Play를 눌러 마을에 등장하고 움직이는 장면을 보여 준다. 링크 열림, Play 가능 여부, 실제 등장 여부를 각각 확인한다. 접속을 막는 안내가 뜨면 대상 설정과 콘텐츠 등급, 계정 조건을 대조한다.',
        sources=['R-PUBLISH-DETAIL-LINK', 'R-PUBLISH-PLAYTEST', 'R-PUBLISH-AUDIENCE', 'R-PLAYER-CONTROLS'],
        review='상세 페이지 URL, Play 진입, Early testers 초대와 접근 대상 설정, 기본 캐릭터 조작을 공식 문서에서 확인했다. 마을에서 볼 화면은 수업 게임의 시작 장소와 HUD에 해당한다.'),
    lecture_slide(
        'publish-your-tested-build',
        ('이 흐름대로 각자 검증한 장소를 자신의 게임으로 게시합니다.',
         'We follow those steps to publish our tested place as our own game.'),
        ('2교시 파일을 연 상태에서 이름·장르·설명을 입력하고 첫 버전을 확인합니다.',
         'With the place from second period open, enter its name, genre, and description and confirm the first version.'),
        points(
            (('첫 버전 게시', 'Publish the first version'), ('File → Publish에서 Game details를 작성하고 Save를 누릅니다.', 'Choose File → Publish, complete Game details, and select Save.')),
            (('대상 확인', 'Check the destination'), ('Creator Dashboard에서 게시한 게임과 소유 계정을 확인하고 ⋯ → Copy URL로 상세 페이지 주소를 복사합니다.', 'Confirm the game and its owner in Creator Dashboard, then choose ⋯ → Copy URL to copy the game page link.')),
            (('저장 결과 기록', 'Record the result'), ('게임이 보이면 이름과 링크를 적습니다. 게시가 막히면 Studio 안내를 적고 로컬 저장본을 이어 씁니다.', 'If the game appears, record its name and link. If publishing is blocked, note the Studio message and continue with the local file.'))),
        '17:20~17:26 · 개인 실습. 3분에 이름·장르·설명을 쓰고 3분에 게시 확인과 링크 기록을 한다. 자신의 게임과 소유 계정을 확인한다. 이미 같은 수업 게임을 게시했다면 새 이름으로 중복 생성할 필요 없이 그 게임의 최신 저장 상태와 링크를 확인한다. 계정이나 네트워크 문제로 멈춘 경우 로컬 사본을 사용해 접속 시연과 HUD 재검증으로 이어 간다.',
        sources=['R-PUBLISH-CREATE', 'R-PUBLISH-DETAIL-LINK', 'R-PLACE-FILE'],
        review='첫 게시와 상세 페이지 URL 절차는 공식 원문에 근거한다. 시간과 게시 불가 시 이어서 할 과제는 수업 설계다.'),
    lecture_slide(
        'test-approved-access',
        ('준비된 계정으로 링크를 열어 설정한 접근 범위에서 실제로 플레이되는지 확인합니다.',
         'We open the link with the prepared account to check whether it can play within the configured audience.'),
        ('상세 페이지, Play, 마을 도착의 순서로 확인한 결과를 남깁니다.',
         'Record whether the game page opened, whether Play worked, and whether the account reached the village.'),
        points(
            (('접근 범위 확인', 'Confirm the audience'), ('Manage Audience → Manage access에서 적용된 범위를 확인합니다. 준비된 대상에게 초대가 필요하면 File → Invite early testers를 엽니다.', 'Check who can play in Manage Audience → Manage access. If the prepared tester needs an invitation, choose File → Invite early testers.')),
            (('별도 계정으로 실행', 'Play with the test account'), ('사용할 수 있는 테스트 계정으로 링크의 Play를 누릅니다. 마을이 뜨면 이동과 HUD를 확인하고 바꿀 점 하나를 고릅니다.', 'With the available test account, press Play on the game page. If the village loads, check movement and the HUD, then identify one thing to improve.')),
            (('17:34에 결과 정리', 'Record the outcome at 17:34'), ('접속이 막혀 있으면 설정과 메시지를 적고 확인 대기로 남깁니다. Studio에서 첫 화면을 확인하고 문구 수정으로 넘어갑니다.', 'If access is still blocked, record the settings and message and mark the join as pending. Check the first screen in Studio and move on to the HUD edit.'))),
        '17:26~17:34 · 개인 접속 검증. 3분에 접근 범위, 4분에 별도 계정의 Play와 마을 도착, 1분에 개선점을 확인한다. 새 초대가 필요하면 미리 준비한 대상만 사용한다. 17:34까지 접속이 풀리지 않으면 메시지와 확인 대기 상태를 적고 로컬 Studio에서 첫 화면을 확인해 HUD 수정으로 넘어간다.',
        sources=['R-PUBLISH-AUDIENCE', 'R-PUBLISH-PLAYTEST', 'R-PUBLISH-DETAIL-LINK', 'R-STUDIO-SOLO-SIDES'],
        review='대상 설정과 초대 조건, 상세 페이지의 Play와 Studio Test를 공식 문서에서 확인했다. 관찰 기준과 대체 실습은 프로젝트 기준이다.'),
    lecture_slide(
        'test-and-update-the-same-game',
        ('첫 화면에서 발견한 개선점 하나를 수정해 같은 게임의 새 버전으로 반영합니다.',
         'We make one improvement to the first screen and apply it to a new version of the same game.'),
        ('Stop 후 StarterPlayer → StarterPlayerScripts → JumpUpClient를 엽니다.',
         'After Stop, open StarterPlayer → StarterPlayerScripts → JumpUpClient.'),
        points(
            (('한 줄 수정', 'Change one line'), ('“첫 강화에 필요한”이 있는 줄을 찾습니다. 줄바꿈 앞 문구를 “파란 A에 도전하거나 훈련해”처럼 구체적으로 바꿉니다.', 'Find the line containing “첫 강화에 필요한” and edit the words before the line break to give a concrete first action.')),
            (('Studio에서 재확인', 'Recheck in Studio'), ('새 Test로 접속해 바꾼 목표와 강화 비용이 보이는지 확인한 뒤 Stop을 누릅니다.', 'Start a fresh Test, check the new objective and the upgrade cost, then press Stop.')),
            (('같은 게임에 반영', 'Update the same game'), ('업데이트 게시가 가능하면 같은 장소에서 File → Publish로 버전 이름을 입력해 게시합니다. 제한된 경우에는 가능한 저장 방식을 사용합니다.', 'When an update can be published, choose File → Publish from the same place, name the version, and publish. If blocked, use the save option available to you.'))),
        '17:34~17:40 · 수정 및 업데이트. StarterPlayer → StarterPlayerScripts → JumpUpClient를 열어 “첫 강화에 필요한”이 있는 줄에서 문구를 찾는다. 줄바꿈과 뒤에 연결된 Config는 유지한다. 같은 게임의 시작 장소를 편집 중인지 확인한다. 업데이트가 허용되면 File → Publish 창에서 Publish를 고르고 버전 이름을 입력한다. 이미 클라우드에 저장한 장소에서 업데이트 게시가 제한되면 가능한 경우 Save to Roblox with Notes로 저장하고, 클라우드 이용이 막히면 로컬 사본으로 남긴다. 새 버전이 나타나도 이전 서버가 유지될 수 있으므로, 접속할 수 있을 때 최신 세션에서 확인한다.',
        sources=['R-HUD-TEXT', 'R-SCRIPT-LOCATIONS', 'R-STUDIO-SOLO-SIDES', 'R-PUBLISH-VERSION', 'R-PUBLISH-UPDATES', 'R-PLACE-FILE'],
        review='LocalScript 편집 위치, Text의 의미, Test 재실행, 버전 이름을 동반한 게시와 구버전 서버 유지 가능성을 공식 원문에서 확인했다. 예시 문구와 기대 결과는 수업 파일의 새 Test에서 확인했다.'),
    lecture_slide(
        'reflect-on-a-tested-change',
        ('수정한 기능을 설명하고 예상했던 변화와 실제 결과를 연결합니다.',
         'We explain a feature we changed and connect the prediction to the observed result.'),
        ('직접 바꾼 기능 하나로 아래 세 문장을 완성합니다.',
         'Complete these three prompts using one feature you changed yourself.'),
        comparison(
            [('회고 질문', 'Reflection prompt'), ('작성 예시', 'Example response')],
            [('무슨 기능을 어디서 바꿨나요?', 'What did you change and where?'), ('JumpUpClient에서 첫 목표가 파란 A와 훈련장을 안내하도록 문구를 바꿨습니다.', 'I changed the first objective in JumpUpClient to point players toward Course A or training.')],
            [('어떤 결과를 예상했나요?', 'What did you expect?'), ('처음 들어오면 새 문구와 같은 강화 비용이 함께 보일 것으로 예상했습니다.', 'I expected the new message and the same upgrade cost on the first screen.')],
            [('어떻게 확인했고 무엇이 남았나요?', 'How did you check it, and what remains?'), ('Studio 새 Test에서 문구와 비용을 확인했습니다. 다음에는 별도 계정의 새 접속에서 확인할 차례입니다.', 'I checked the message and cost in a fresh Studio Test. The next check is a new join from the test account.')]),
        '17:40~17:45 · 결과 확인. 서버를 이용할 수 있으면 최신 세션에서 바뀐 첫 화면을 확인한다. 업데이트 상태는 Studio의 Window → Version History와 새 Test에서 확인한다. 별도 계정으로 실제 본 화면과 접속이 보류된 항목을 기록한다.\n\n17:45~17:50 · 개인 회고. 접속이나 업데이트 확인이 남아도 정시에 회고를 시작한다. 직접 변형한 HUD, 또는 앞 회차의 훈련 보상·점프·장애물·기록 UI 중 하나를 선택한다. 기능이 하는 일과 바꾼 위치, 예상, 재실행에서 본 결과를 자신의 문장으로 남긴다.',
        sources=['R-STUDIO-SOLO-SIDES', 'R-HUD-TEXT', 'R-PUBLISH-VERSION', 'R-PUBLISH-UPDATES'],
        review='새 Test와 TextLabel, 버전 상태 및 접속 세션 확인의 근거는 공식 문서에 있다. 회고 질문과 예시에 쓰는 HUD는 프로젝트 사례다.'),
    lecture_slide(
        'hand-off-to-team-project',
        ('확인 결과와 맡아 보고 싶은 작업을 남겨 다음 팀 프로젝트에 연결합니다.',
         'We carry our verification results and a preferred task into the next team project.'),
        ('내 게임을 이어서 검증할 사람에게 필요한 정보와 내가 맡을 작업 한 가지를 적습니다.',
         'Write down what someone needs to continue testing your game and one task you would like to take on.'),
        points(
            (('게임 인계 기록', 'Game handoff'), ('게임 이름과 링크 또는 로컬 파일, 현재 접근 대상, 접속 결과, 새 버전 확인 여부와 남은 문제 한 가지를 적습니다.', 'Record the game name and link or local file, current audience, join result, update verification, and one remaining issue.')),
            (('희망 역할', 'Preferred role'), ('월드·아트, 스크립팅, UI·테스트 가운데 하나를 골라 첫 작업을 씁니다. 예를 들어 “UI·테스트에서 첫 안내와 새 접속을 확인한다”라고 적습니다.', 'Choose world/art, scripting, or UI/testing and name your first task. One example is “UI/testing: verify the first objective and a fresh join.”')),
            (('지원이 필요한 작업', 'Task where you need support'), ('팀에서 도움받고 싶은 작업도 하나 남깁니다. 강사에게 기록을 전달할 때 접속이 확인된 범위를 함께 적습니다.', 'Name one task you would like help with. Include the verified access scope when you hand the record to the instructor.'))),
        '17:50~17:55 · 전달 및 저장. 각자 작성한 기록과 희망 역할을 남기고 필요한 경우 편집 상태에서 최신 장소 파일을 로컬로 저장한다. 링크가 있으면 실제 접근 결과도 함께 기록한다. 운영팀은 개인 기록을 다음 주 네 팀의 편성 및 역할 계획에 활용한다.\n\n17:55~18:00 · 저장 위치와 남은 확인 항목을 점검하고 1단계를 마무리한다.',
        sources=['R-PLACE-FILE', 'R-PUBLISH-DETAIL-LINK', 'R-PUBLISH-AUDIENCE'],
        review='로컬 사본 저장, 상세 페이지 URL, 접근 범위 설정은 공식 원문에서 확인했다. 개인 기록의 항목, 역할과 팀 편성 활용은 수업 설계다.'),
]


NOTE_GROUPS = [
    ('first-hour-notes.md', '4회차 1교시 강사 노트',
     '15:00~16:00 · 도입 5분 · 시연 15분 · Studio 실습 20분 · 검증·수정 10분 · 저장 5분 · 휴식 5분', FIRST_HOUR),
    ('second-hour-notes.md', '4회차 2교시 강사 노트',
     '16:00~17:00 · 도입 5분 · 시연 10분 · Studio 실습 25분 · 검증·수정 10분 · 저장 5분 · 휴식 5분', SECOND_HOUR),
    ('third-hour-notes.md', '4회차 3교시 강사 노트',
     '17:00~18:00 · 도입 5분 · 시연 15분 · 게시·접속·업데이트 20분 · 확인·개인 회고 10분 · 인계 5분 · 마무리 5분', THIRD_HOUR),
]


SLIDES = [
    *FIRST_HOUR,
    *SECOND_HOUR,
    *THIRD_HOUR,
]
