"""4회차 웹 강의. 출시 실습과 공식 가이드 기반 운영 수업."""
from pathlib import Path

from blocks import artwork, chapter, comparison, lecture_slide, points

SESSION = 4
DATE = '2026-12-11'
TITLE = ('로블록스 게임 출시와 운영', 'Publishing and Operating a Roblox Game')
SUBTITLE = (
    '영구 저장·멀티 검증부터 대시보드 공개·판매·분석·운영·홍보까지',
    'From DataStore and multiplayer checks to dashboard publishing, monetization, analytics, and growth',
)
CURRICULUM = 'session-04-multiplayer-publishing'
TOPICS = [
    ('출시 준비와 영구 저장', 'Launch Prep and DataStore'),
    ('대시보드 공개와 판매', 'Dashboard Publishing and Monetization'),
    ('분석·운영·홍보와 2단계', 'Analytics, LiveOps, Growth, and Phase 2'),
]

TEST_ASSET = 'https://prod.docsiteassets.roblox.com/assets/studio/general/'

FIRST_HOUR = [
    dict(
        chapter(1, TOPICS[0], [
            ('클라우드 첫 게시와 Studio API 권한 설정',
             'First cloud publish and Studio API Services setup'),
            ('DataStoreService 저장 원리와 재접속 검증',
             'DataStoreService persistence and rejoin checks'),
            ('Server & Clients 2인 멀티플레이 독립 검증',
             'Two-client multiplayer isolation verification'),
        ]),
        note='15:00~15:02 · 1교시 도입. 3일차까지 만든 MyTowerDay3.rbxl을 실제 출시 가능한 게임으로 넘기기 위해 영구 저장과 2인 멀티플레이 검증을 순서대로 마무리한다.',
    ),
    lecture_slide(
        'launch-gaps',
        ('3일차 제작 결과의 한계', 'Limits of the Day 3 Build'),
        ('재접속 시 데이터 초기화와 1인 테스트의 한계 점검',
         'Data reset on rejoin and single-player testing limits'),
        None,
        '[맥락] 3일차에 완성한 MyTowerDay3.rbxl은 코어 게임 루프와 상점·연출을 모두 갖추었지만, 로컬 파일 상태에서는 재접속할 때마다 코인과 업그레이드가 초기화되고 혼자서만 테스트할 수 있다는 두 가지 출시 전 한계가 남아 있습니다.\n\n15:02~15:07 · 발표 가이드. 3일차 완성작의 6대 QA 통과 성과를 짚은 뒤, "지금 게임을 껐다 다시 켜면 내 코인과 점프 강화는 어떻게 될까요?"라고 질문하며 영구 저장과 2인 멀티 검증의 필요성을 자연스럽게 꺼낸다.\n\n이미지 출처: 자체 제작 한글 와이드 도식 · MyTowerDay3 로컬 완성작과 MyTowerDay4 출시 준비본 비교\n참고 문서(수업 설계): docs/phase-1/session-04-multiplayer-publishing/README.md',
        image=artwork(
            's04-01-launch-gaps.jpg',
            ('로컬 완성작 MyTowerDay3의 두 가지 한계(재접속 초기화·1인 테스트 한계)와 1교시 해결책(DataStoreService 영구 저장·2인 검증)을 비교한 한글 와이드 도식',
             'Korean wide diagram comparing two local-build gaps in MyTowerDay3 with Hour 1 solutions'),
        ),
    ),
    lecture_slide(
        'datastore-key-value',
        ('영구 저장의 원리', 'How DataStore Works'),
        ('UserId 사물함 키로 코인·클리어·강화 단계를 클라우드 보관',
         'Storing coins, clears, and upgrades by UserId locker key'),
        None,
        '[맥락] 클라우드 영구 저장소인 DataStoreService는 닉네임이 바뀌어도 변하지 않는 Player.UserId를 사물함 번호(Key)로 삼아 코인·클리어·강화 단계를 하나의 테이블 상자(Value)로 보관합니다.\n\n15:07~15:14 · 발표 가이드. 사물함 번호(Key)와 사물함 안 상자(Value) 비유로 설명한다. "닉네임을 바꾸면 내 기록이 사라지지 않을까?"라고 질문하며 변하지 않는 UserId를 키로 쓰는 이유를 짚는다.\n\n이미지 출처: 자체 제작 한글 와이드 도식 · Player.UserId 키와 MyTowerData_v1 데이터 테이블 구조',
        image=artwork(
            's04-03-datastore-kv.jpg',
            ('Player.UserId를 사물함 키로 삼아 MyTowerData_v1에 Coins·Clears·JumpLv·SpeedLv를 묶어 저장하는 한글 와이드 도식',
             'Korean wide diagram mapping Player.UserId key to a MyTowerData_v1 table'),
        ),
        sources=['R-DATASTORE-BASICS', 'R-PLAYERS-LIFECYCLE'],
        review='DataStoreService의 서버 전용 Key-Value 저장 방식과 변경되지 않는 Player.UserId 식별자 사용 근거를 공식 원문 및 Day4(132739577354671) 실행에서 확인했다.',
    ),
    lecture_slide(
        'load-save-lifecycle',
        ('불러오기와 저장 시점', 'Load and Save Lifecycle'),
        ('입장 시 꺼내고 플레이 중 보관한 뒤 퇴장 시 저장',
         'Load on join, keep in memory, and save on leave'),
        None,
        '[맥락] 실제 게임에서는 플레이어가 입장할 때(PlayerAdded) GetAsync로 기록을 꺼내 복원하고, 플레이 중에는 서버 메모리에 임시 보관하다가 퇴장(PlayerRemoving)과 서버 종료(BindToClose) 시 SetAsync로 저장하는 3단계 주기로 영구 저장을 완성합니다.\n\n15:14~15:21 · 발표 가이드. "코인을 1개 먹을 때마다 클라우드에 저장하면 안 되나요?"라는 질문으로 서버 임시 보관의 이유를 설명한다. 입장 시 1회 읽기 → 메모리에서 빠르게 갱신 → 퇴장·종료 시 저장하는 3단계 주기만 깔끔하게 잡는다.\n\n이미지 출처: 자체 제작 한글 와이드 도식 · 입장·플레이·퇴장 3단계 저장 주기',
        image=artwork(
            's04-05-load-save-lifecycle.jpg',
            ('입장(GetAsync), 플레이(서버 임시 보관), 퇴장·종료(SetAsync) 3단계 저장 주기를 정리한 한글 와이드 도식',
             'Korean wide diagram of join GetAsync, in-memory play, and leave/shutdown SetAsync'),
        ),
        sources=['R-DATASTORE-BASICS', 'R-PLAYERS-LIFECYCLE', 'R-DATAMODEL-BINDTOCLOSE'],
        review='PlayerAdded·PlayerRemoving·BindToClose 3단계 저장 주기를 공식 원문 및 Day4(132739577354671) 실행에서 확인했다.',
    ),
    lecture_slide(
        'first-publish-api',
        ('실습 ① 게시와 API 권한 켜기', 'Practice 1: Publish & API Access'),
        ('클라우드 게시 후 Studio API 서비스 접근 활성화',
         'Publish to cloud and enable Studio API Services'),
        None,
        '[맥락] DataStoreService를 Studio에서 테스트하려면 먼저 File > Publish to Roblox로 게임을 클라우드에 게시하고, Experience Settings > Security에서 Enable Studio Access to API Services를 켜고 저장해야 합니다.\n\n15:21~15:29 · 실습 가이드. 실제 Day4 장소에서 스위치를 켜기 전 실행하면 StudioAccessToApisNotAllowed 경고가 뜨고, 스위치를 켠 뒤에는 정상 초기화된다. 학생들이 1→2→3단계 순서대로 직접 설정하고 Save까지 누르도록 안내한다.\n\n이미지 출처: 자체 제작 한글 와이드 도식 · Studio 첫 게시 및 API 권한 활성화 3단계',
        image=artwork(
            's04-02-publish-api.jpg',
            ('File Publish to Roblox, Experience Settings Security, Enable Studio Access to API Services 활성화 3단계 한글 와이드 도식',
             'Korean wide diagram of the three steps to publish and enable Studio Access to API Services'),
        ),
        sources=['R-PUBLISH-CREATE', 'R-DATASTORE-BASICS'],
        review='미게시·미허용 상태에서의 StudioAccessToApisNotAllowed 차단과 Publish 후 Experience Settings > Security 활성화 절차를 공식 원문 및 Day4(132739577354671)에서 실측 확인했다.',
    ),
    lecture_slide(
        'datastore-load-code',
        ('DataStore 불러오기 코드', 'DataStore Load Code'),
        ('pcall 보호 호출로 GetAsync 복원 · DataLoaded 표시',
         'Guard GetAsync with pcall and mark DataLoaded on join'),
        points(
            (('★ pcall 보호 호출 (필수)', '★ pcall Safety Guard'),
             ('네트워크 오류에도 스크립트가 멈추지 않게 감싸는 안전장치',
              'Wraps GetAsync so network errors never crash the script')),
            (('기존 기록 복원', 'Restore saved stats'),
             ('저장 데이터가 있으면 코인·클리어·강화 단계를 바로 반영',
              'Apply coins, clears, and upgrade levels when data exists')),
            (('DataLoaded 표시', 'Mark DataLoaded'),
             ('불러오기 성공 시에만 true 기록 · 실패 시 덮어쓰기 차단',
              'Set DataLoaded true only on success to guard future saves')),
        ),
        '[맥락] DataStoreServer의 불러오기 함수(loadData)는 PlayerAdded 시점에 Player_UserId 키로 GetAsync를 호출해 코인·클리어·강화 단계를 복원하고, 성공 시에만 DataLoaded 속성을 true로 기록합니다.\n\n15:29~15:33 · 코드 해설 ① 불러오기. 가장 먼저 ★ pcall을 강조한다. 클라우드 통신은 언제든 일시적 오류가 날 수 있으므로 반드시 pcall(function() ... end)로 감싸야 게임 전체가 멈추지 않는다. pcall이 실패하면 원본은 warn으로 Output에 남기고 DataLoaded를 켜지 않은 채 끝난다. 성공하고 기존 데이터(data)가 있으면 leaderstats와 속성(JumpLv·SpeedLv)에 복원하고, 처음 온 플레이어는 0에서 시작한다. 마지막 줄의 DataLoaded = true가 핵심 안전장치다. 원본은 이 스크립트보다 먼저 들어온 플레이어도 Players:GetPlayers()와 task.spawn으로 같은 함수에 넘겨 불러온다. 전체 원본은 lectures/04/materials/scripts/DataStoreServer.server.lua다.',
        code=dict(
            kind='code',
            language='luau',
            width=56,
            label=('DataStoreServer · ① 입장 시 불러오기 (pcall + GetAsync)', 'DataStoreServer · 1. Load on join (pcall + GetAsync)'),
            text=(
                '''local store = DataStoreService:GetDataStore("MyTowerData_v1")

local function loadData(player)
    local leaderstats = player:WaitForChild("leaderstats")
    -- ★ 핵심: pcall로 감싸 오류 시 스크립트 중단 방지
    local ok, data = pcall(function()
        return store:GetAsync("Player_" .. player.UserId)
    end)
    if not ok then return end -- 실패: DataLoaded 없이 종료
    if data then -- 저장된 기록이 있으면 복원
        leaderstats.Coins.Value = data.Coins or 0
        leaderstats.Clears.Value = data.Clears or 0
        player:SetAttribute("JumpLv", data.JumpLv or 0)
        player:SetAttribute("SpeedLv", data.SpeedLv or 0)
    end
    player:SetAttribute("DataLoaded", true)
end
Players.PlayerAdded:Connect(loadData)''',
                '''local store = DataStoreService:GetDataStore("MyTowerData_v1")

local function loadData(player)
    local leaderstats = player:WaitForChild("leaderstats")
    -- ★ Core: wrap with pcall to prevent crashes on error
    local ok, data = pcall(function()
        return store:GetAsync("Player_" .. player.UserId)
    end)
    if not ok then return end -- failed: no DataLoaded
    if data then -- restore saved stats
        leaderstats.Coins.Value = data.Coins or 0
        leaderstats.Clears.Value = data.Clears or 0
        player:SetAttribute("JumpLv", data.JumpLv or 0)
        player:SetAttribute("SpeedLv", data.SpeedLv or 0)
    end
    player:SetAttribute("DataLoaded", true)
end
Players.PlayerAdded:Connect(loadData)''',
            ),
        ),
        sources=['R-DATASTORE-BASICS', 'R-LUAU-PCALL', 'R-PLAYERS-LIFECYCLE'],
        review='Day4(132739577354671)에 실제 구현·검증한 DataStoreServer의 GetDataStore, pcall, GetAsync, 기록 복원, DataLoaded 설정 및 PlayerAdded 연결 발췌다. 실패 시 warn, 완료 print, 먼저 들어온 플레이어를 불러오는 반복문은 생략했다.',
    ),
    lecture_slide(
        'datastore-save-code',
        ('DataStore 저장 코드', 'DataStore Save Code'),
        ('퇴장·서버 종료 시 pcall 안에서 SetAsync 안전 저장',
         'Save packed stats safely inside pcall on exit'),
        points(
            (('DataLoaded 사전 확인', 'Check DataLoaded first'),
             ('불러오기에 실패한 플레이어는 저장을 건너뛰어 데이터 보호',
              'Skip saving if initial load failed to protect existing data')),
            (('★ pcall로 감싼 SetAsync', '★ SetAsync inside pcall'),
             ('Coins·Clears·JumpLv·SpeedLv를 payload로 안전하게 저장',
              'Pack stats into payload and write safely inside pcall')),
            (('퇴장 · 서버 종료 연결', 'Leave & shutdown hooks'),
             ('PlayerRemoving과 game:BindToClose 두 곳에 saveData 연결',
              'Connect saveData to both PlayerRemoving and BindToClose')),
        ),
        '[맥락] DataStoreServer의 저장 함수(saveData)는 DataLoaded가 true인 플레이어의 코인·클리어·강화 단계를 하나의 payload 테이블로 묶어 pcall 안에서 SetAsync로 기록하며, PlayerRemoving과 game:BindToClose 두 이벤트에 연결해 저장 누락을 막습니다.\n\n15:33~15:37 · 코드 해설 ② 저장하기. 첫 줄의 if not DataLoaded then return end가 왜 중요한지 짚고, 저장(SetAsync) 역시 반드시 ★ pcall로 감싸야 함을 다시 강조한다. 일반 퇴장은 PlayerRemoving, 서버 종료나 Studio Stop은 BindToClose가 챙겨 준다. 원본은 pcall의 결과를 ok, err로 받아 Output에 [DataStore] 저장 완료 또는 저장 실패를 남기며, 10장 실습에서 이 로그를 확인한다.',
        code=dict(
            kind='code',
            language='luau',
            width=56,
            label=('DataStoreServer · ② 퇴장·종료 시 저장 (pcall + SetAsync)', 'DataStoreServer · 2. Save on exit (pcall + SetAsync)'),
            text=(
                '''local function saveData(player)
    if not player:GetAttribute("DataLoaded") then return end
    local payload = {
        Coins = player.leaderstats.Coins.Value,
        Clears = player.leaderstats.Clears.Value,
        JumpLv = player:GetAttribute("JumpLv") or 0,
        SpeedLv = player:GetAttribute("SpeedLv") or 0,
    }
    -- ★ 핵심: 저장 호출도 반드시 pcall로 감싸 실행
    pcall(function()
        store:SetAsync("Player_" .. player.UserId, payload)
    end)
end
Players.PlayerRemoving:Connect(saveData)
game:BindToClose(function()
    for _, p in Players:GetPlayers() do saveData(p) end
end)''',
                '''local function saveData(player)
    if not player:GetAttribute("DataLoaded") then return end
    local payload = {
        Coins = player.leaderstats.Coins.Value,
        Clears = player.leaderstats.Clears.Value,
        JumpLv = player:GetAttribute("JumpLv") or 0,
        SpeedLv = player:GetAttribute("SpeedLv") or 0,
    }
    -- ★ Core: always wrap SetAsync inside pcall too
    pcall(function()
        store:SetAsync("Player_" .. player.UserId, payload)
    end)
end
Players.PlayerRemoving:Connect(saveData)
game:BindToClose(function()
    for _, p in Players:GetPlayers() do saveData(p) end
end)''',
            ),
        ),
        sources=['R-DATASTORE-BASICS', 'R-LUAU-PCALL', 'R-PLAYERS-LIFECYCLE', 'R-DATAMODEL-BINDTOCLOSE'],
        review='Day4(132739577354671)에 실제 구현·검증한 DataStoreServer의 DataLoaded 가드, payload 테이블 SetAsync, PlayerRemoving 및 game:BindToClose 연결 발췌다. 원본의 저장 완료 print와 저장 실패 warn은 생략했다.',
    ),
    lecture_slide(
        'upgrade-attribute-sync',
        ('강화 단계 속성 연동', 'Syncing Upgrade Attributes'),
        ('local 변수 대신 Player Attribute로 강화 단계 공유',
         'Sharing upgrade levels via Player Attributes'),
        points(
            (('기존 구조의 한계', 'Limit of local table'),
             ('3일차 local levels 테이블은 다른 스크립트에서 읽기 불가',
              'Day 3 local levels table is invisible to other scripts')),
            (('Attribute로 공유', 'Share via Attributes'),
             ('JumpLv · SpeedLv를 Player 속성에 저장해 양쪽에서 접근',
              'Store JumpLv and SpeedLv on Player for shared access')),
            (('복원 시 즉시 반영', 'Auto-apply on load'),
             ('GetAttributeChangedSignal이 캐릭터 점프·속도 자동 갱신',
              'GetAttributeChangedSignal updates JumpHeight and WalkSpeed')),
        ),
        '[맥락] 3일차 UpgradeServer의 local levels 테이블은 다른 스크립트에서 접근할 수 없으므로, JumpLv와 SpeedLv를 Player의 Attribute로 옮겨 DataStoreServer와 공유하고 복원 즉시 캐릭터 점프 높이와 이동 속도에 반영합니다.\n\n15:34~15:39 · 코드 해설. "왜 DataStoreServer 하나만 추가하면 안 되고 UpgradeServer도 같이 고칠까요?"를 질문한다. 스크립트 안의 local 변수는 남의 방에 잠겨 있는 셈이라, 누구나 볼 수 있는 Player의 이름표(Attribute)로 꺼내 두면 DataStoreServer가 복원하자마자 UpgradeServer가 감지해 점프 높이를 9로 올려 준다.',
        code=dict(
            kind='code',
            language='luau',
            width=54,
            label=('ServerScriptService → UpgradeServer 연동 발췌', 'UpgradeServer Attribute sync excerpt'),
            text=(
                '''local function getLevel(player, kind)
    return player:GetAttribute(kind .. "Lv") or 0
end

-- PlayerAdded 안: 속성이 바뀌면 즉시 능력 재적용
local function refresh()
    applyStats(player)
end
player:GetAttributeChangedSignal("JumpLv"):Connect(refresh)
player:GetAttributeChangedSignal("SpeedLv"):Connect(refresh)

-- 상점 구매 성공 시 Attribute 갱신
player:SetAttribute(kind .. "Lv", lv + 1)''',
                '''local function getLevel(player, kind)
    return player:GetAttribute(kind .. "Lv") or 0
end

-- Inside PlayerAdded: re-apply when Attributes change
local function refresh()
    applyStats(player)
end
player:GetAttributeChangedSignal("JumpLv"):Connect(refresh)
player:GetAttributeChangedSignal("SpeedLv"):Connect(refresh)

-- Update Attribute on shop purchase
player:SetAttribute(kind .. "Lv", lv + 1)''',
            ),
        ),
        sources=['R-RECORDS-ATTRIBUTES', 'R-HUMANOID-MOVEMENT'],
        review='Instance:GetAttribute, SetAttribute, GetAttributeChangedSignal과 Humanoid 능력 재적용을 공식 문서 및 Day4(132739577354671) 실행에서 확인했다.',
    ),
    lecture_slide(
        'datastore-practice-verify',
        ('실습 ② 저장 구현과 재접속 검증', 'Practice 2: Save & Rejoin Check'),
        ('DataStoreServer 배치 후 Play 재실행으로 코인·강화 복원 확인',
         'Add DataStoreServer and verify coins and upgrades on rejoin'),
        points(
            (('1단계 · 스크립트 연결', 'Step 1 · Add scripts'),
             ('DataStoreServer 추가 · UpgradeServer 속성 연동',
              'Add DataStoreServer and link UpgradeServer')),
            (('2단계 · 1차 실행과 저장', 'Step 2 · Run 1 & save'),
             ('Play에서 코인·점프 강화 후 Stop · Output 저장 완료 로그 확인',
              'Earn coins and upgrade in Play, Stop, check Output save log')),
            (('3단계 · 2차 실행 복원', 'Step 3 · Run 2 restore'),
             ('새 Play 입장 시 COINS 20과 점프 높이(9) 자동 복원 확인',
              'Start a fresh Play and confirm COINS 20 and JumpHeight 9 restore')),
            (('4단계 · 접속 효과음', 'Step 4 · Join sound'),
             ('접속 때는 조용 · 완주 때만 ClearSFX', 'Silent on join; ClearSFX only on finish')),
        ),
        '[맥락] ServerScriptService에 DataStoreServer를 추가하고 UpgradeServer와 JumpLv·SpeedLv 속성을 연동한 뒤, Play에서 코인을 얻고 점프를 강화한 다음 Stop과 재실행을 거쳐 데이터와 점프 높이가 그대로 복원되는지 실제 화면과 Output 로그로 검증합니다.\n\n15:29~15:42 · 실습 가이드. 왼쪽 스크린샷은 실제 Day4(132739577354671) 장소에서 Coins=20·Clears=3·JumpLv=1 저장 후 재접속해 스폰 지점에서 COINS 20과 JumpHeight=9가 자동 복원된 화면이다. Output에서 [DataStore] 저장 완료 → [DataStore] 불러오기 완료 순서를 함께 확인한다. 3일차 HudClient는 Clears 값이 바뀌면 완주 효과음을 내므로, 저장값을 불러오는 접속 순간에도 소리가 난다. FinishServer의 stats.Clears.Value += 1 아래에 player:SetAttribute("Finished", (player:GetAttribute("Finished") or 0) + 1)를 넣고, HudClient의 clears.Changed:Connect를 player:GetAttributeChangedSignal("Finished"):Connect로 바꾸고, 더 쓰지 않는 local clears 줄은 지운다. Finished는 저장하지 않는 값이라 완주할 때만 소리가 난다. 4일차에 새로 만들거나 고친 스크립트의 전체 원본은 lectures/04/materials/scripts에 있다(DataStoreServer · UpgradeServer · FinishServer · HudClient · CheckpointServer).\n\n이미지 출처: 실제 Roblox Studio 실행 캡처 · Day4(132739577354671) DataStore 재접속 복원 화면',
        image=artwork(
            's04-rejoin-verified.jpg',
            ('Day4 타워 스폰 패드 위에서 재접속 직후 좌측 상단 HUD에 COINS 20이 자동 복원된 실제 Roblox Studio 실행 화면',
             'Actual Roblox Studio screenshot showing COINS 20 restored on the HUD immediately after rejoining Day4'),
            ('실제 실행 화면 · 재접속 직후 COINS 20 자동 복원',
             'Live Studio test · COINS 20 restored on rejoin'),
        ),
        sources=['R-DATASTORE-BASICS', 'R-STUDIO-OUTPUT', 'R-TEST-MODE', 'R-RECORDS-ATTRIBUTES'],
        review='Day4(132739577354671)에서 DataStoreServer와 UpgradeServer Attribute 연동을 실제 구현하고 Play 1 → Stop([DataStore] 저장 완료) → Play 2([DataStore] 불러오기 완료 · COINS 20 · JumpHeight=9)를 실측 검증했다. 완주 효과음은 Finished 속성 신호로 바꾼 뒤, Studio Play에서 저장된 Clears를 불러올 때 ClearSFX가 재생되지 않고 완주할 때 재생되는 것을 확인했다.',
    ),
    lecture_slide(
        'global-top100-board',
        ('확장 · 전 세계 TOP 10', 'Bonus: Global TOP 10'),
        ('게임 전체의 완주 순위를 보여주는 로비 게시판',
         'A lobby board for game-wide rankings'),
        points(
            (('완주 횟수 저장', 'Save clear counts'),
             ('OrderedDataStore에 완주 횟수만 별도 저장',
              'Store only clear counts in OrderedDataStore, separate from player saves')),
            (('상위 기록 조회', 'Read top records'),
             ('서버에서 완주 횟수가 높은 순으로 10명 조회',
              'The server reads the top 10 records by clear count')),
            (('로비 게시판에 표시', 'Show the lobby board'),
             ('SurfaceGui에 순위·표시 이름·완주 횟수',
              'SurfaceGui shows rank, display name, and clears')),
            (('완주 직후 갱신', 'Update on finish'),
             ('Finished 신호를 받아 바로 다시 그리기',
              'Redraw as soon as Finished fires')),
        ),
        (
            '[맥락] 앞에서 개인 기록을 다시 불러왔다면, 이번에는 여러 플레이어의 완주 횟수를 순위표로 비교합니다.\n\n'
            '15:42~15:43 · 결과 시연. 왼쪽의 1위·완주 5회를 먼저 가리킨다. '
            '앞 장의 저장소는 내 코인·완주·강화를 되돌려주는 곳이고, 별도의 OrderedDataStore는 '
            '사용자 ID마다 완주 횟수 하나만 보관해 여러 플레이어의 기록을 비교하는 곳이다. '
            'SurfaceGui는 결과를 로비에 놓인 3D 게시판의 한 면에 보여준다. '
            '캡처는 기록 한 건 표시의 근거다. 여러 기록의 정렬은 임시 저장소의 기록 21건으로 확인했다. '
            'Workspace에 둔 SurfaceGui는 스크롤 입력을 받지 않으므로 게시판에 10줄이 모두 들어가도록 상위 10명만 조회한다. '
            '게시판 GUI는 Workspace의 Top10Board 안에 이름이 BoardGui인 SurfaceGui로 둔다. 서버 스크립트가 이 경로를 찾으므로 StarterGui에 두면 게시판이 비어 있게 된다. '
            '10장의 Finished 신호를 받으면 바로 다시 그리고, 그 밖에는 서버가 켜질 때, 입장해 기록을 불러왔을 때, 60초마다 갱신한다. '
            '“완주 8회 기록이 추가되면 5회 기록은 몇 위가 될까요?”라고 묻고 후속 장에서 순서가 어떻게 결정되는지 보여준다.\n\n'
            '이미지 출처: Day4(132739577354671) 2026-12-11 Roblox Studio 플레이 테스트 캡처 · 로비 Top10Board'
        ),
        image=artwork(
            's04-top10-board.jpg',
            ('Day4 타워 로비의 3D TOP 10 게시판에 1위의 표시 이름과 완주 5회가 표시된 Studio 실행 화면',
             'Studio run showing a rank 1 display name with 5 clears on the Day 4 lobby board'),
            ('실제 실행 화면 · TOP 10 게시판 1위 · 완주 5회',
             'Live Studio test · Rank 1 with 5 clears on the TOP 10 board'),
        ),
        layout='visual',
        sources=['R-DATASTORE-BASICS', 'R-ORDERED-DATASTORE', 'R-UI-SURFACEGUI', 'R-RECORDS-ATTRIBUTES'],
        review='게임 범위 저장, 정수 기록의 정렬 조회, 3D 파트 표면의 UI 표시를 공식 문서 및 Day4 서버 소스와 대조했다. 2026-12-11 실행 캡처의 검증 범위는 기록 1건의 표시 이름·완주 횟수 표시다. Day4의 Studio Play에서 BoardGui를 Top10Board 안에 둔 뒤, 임시 저장소로 기록 21건 중 상위 10건이 높은 순으로 게시판 안에 모두 보이는 것, 완주 약 1초 뒤 갱신, 갱신 요청이 겹쳐도 행이 중복되지 않는 것을 확인했다. 게시판 위 마우스 휠 스크롤은 목록을 움직이지 않았고, 같은 입력으로 일반 화면 GUI는 스크롤됐다.',
    ),
    lecture_slide(
        'ordered-datastore-compare',
        ('OrderedDataStore', 'OrderedDataStore'),
        ('정렬 조회를 더한 순위용 저장소', 'A data store with sorted reads for rankings'),
        [
            comparison(
                [('구분', 'Aspect'), ('일반 DataStore', 'DataStore'), ('OrderedDataStore', 'OrderedDataStore')],
                [('수업 속 용도', 'Use in this course'), ('개인 기록 복원', 'Restoring player saves'), ('완주 순위 비교', 'Ranking clear counts')],
                [('여는 함수', 'Opened with'), ('GetDataStore',) * 2, ('GetOrderedDataStore',) * 2],
                [('저장 값', 'Stored value'), ('코인·완주·강화를 묶은 표', 'A table of coins, clears, upgrades'), ('정수만', 'Integers only')],
                [('정렬 조회', 'Sorted read'), ('없음', 'None'), ('GetSortedAsync · 한 번에 최대 100건', 'GetSortedAsync · up to 100 per page')],
                [('버전·메타데이터', 'Versions & metadata'), ('지원', 'Supported'), ('미지원', 'Not supported')],
            ),
            points(
                (('공통점', 'In common'), ('SetAsync·GetAsync 등 기본 읽기·쓰기', 'Basic reads and writes such as SetAsync and GetAsync')),
                (('타워의 구성', 'In our tower'), ('개인 기록은 일반 · 완주 횟수만 순위 저장소', 'Player saves in DataStore · only clear counts in the ordered store')),
            ),
        ],
        (
            '[맥락] 순위 저장소는 완전히 다른 서비스가 아니라, 기본 읽기·쓰기에 값 순서 조회를 더한 데이터 저장소입니다.\n\n'
            '15:43~15:44 · 비교 해설. 두 저장소 모두 DataStoreService에서 이름으로 열고 SetAsync·GetAsync를 쓴다는 공통점을 먼저 말한다. '
            '차이는 순서대로 여러 키를 읽는 GetSortedAsync다. 그 대신 저장 값은 정수여야 하고 버전 기록과 메타데이터가 없다. '
            '그래서 수업 타워는 되돌려 받아야 하는 개인 기록은 일반 저장소에 두고, 비교할 완주 횟수 하나만 순위 저장소에 따로 둔다. '
            '이 역할 분담과 저장 항목은 우리 프로젝트의 설계이며 Roblox가 정한 규칙이 아니다.'
        ),
        sources=['R-DATASTORE-BASICS', 'R-ORDERED-DATASTORE', 'R-DATASTORE-LIMITS'],
        review='상속 관계, 정수 값 요건, GetSortedAsync, 버전·메타데이터 미지원, 최대 페이지 크기 100을 공식 문서 원문(.md)에서 확인했다. 저장 항목과 역할 분담은 수업 설계다.',
    ),
    lecture_slide(
        'top100-save-explained',
        ('완주 기록의 순위 저장', 'Saving a Clear Count'),
        ('내 완주 4회를 순위 저장소에 기록',
         'Saving 4 clears to the ranking store'),
        points(
            (('불러오기 확인', 'Data loaded check'),
             ('DataLoaded 전이면 함수 종료',
              'Return until DataLoaded is true')),
            (('완주 횟수 읽기', 'Clear count'),
             ('leaderstats.Clears.Value · 예시 4회',
              'leaderstats.Clears.Value · 4 here')),
            (('저장 키 생성', 'Storage key'),
             ('tostring(player.UserId) · 예시 "1234"',
              'tostring(player.UserId) · e.g. "1234"')),
            (('순위 저장', 'Ranking save'),
             ('SetAsync(key, clears) · pcall 보호 호출',
              'SetAsync(key, clears) inside pcall')),
        ),
        (
            '[맥락] 개인 기록에서 읽은 누적 완주 횟수를 사용자 ID에 연결해 저장하면 '
            '다른 플레이어의 완주 횟수와 같은 기준으로 비교할 수 있습니다.\n\n'
            '15:44~15:46 · 저장 해설. 11장의 완주 4회를 출발점으로 잡고 ID는 수업용 가상 값 "1234"로 둔다. '
            'LeaderstatsSetup은 Clears를 만들고, FinishServer는 완주를 확인할 때 이를 1씩 늘린다. '
            'DataStoreServer는 입장 시 개인 기록에서 이전 Clears를 복원한다. '
            'GlobalLeaderboardServer의 syncPlayerRank는 그 시점의 누적값을 별도 OrderedDataStore에 반영한다. '
            '같은 ID에 이미 3이 있으면 현재 누적값 4로 바뀐다. 3과 4를 더하지 않는다.\n\n'
            'syncPlayerRank는 player를 받아 DataLoaded 속성을 먼저 확인하고, 개인 기록을 아직 불러오지 못했으면 바로 끝난다. '
            'DataStoreServer는 leaderstats 폴더를 기다린 뒤에 DataLoaded를 true로 두므로 폴더를 다시 검사하지 않는다. '
            'player.leaderstats.Clears.Value가 누적 완주 횟수이고, tostring(player.UserId)가 저장 키다. '
            'rankStore는 함수 밖에서 선언한 OrderedDataStore이며 SetAsync가 키에 횟수를 기록한다. '
            'key는 설명을 위해 원본의 SetAsync 첫 번째 인수에서 분리했다. '
            '원본은 테스트 계정이 아닌지(UserId 1 이상), 완주 횟수가 1 이상인지도 확인하고, SetAsync 실패 시 경고한다. '
            '화면 코드는 저장 흐름의 핵심 줄만 담은 것이다.'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=42,
            label=('ServerScriptService / GlobalLeaderboardServer',) * 2,
            emphasis=('"DataLoaded"', 'Clears.Value', 'player.UserId', 'SetAsync(key, clears)'),
            text=('''local function syncPlayerRank(player)
  if not player:GetAttribute(
    "DataLoaded"
  ) then return end
  local clears =
    player.leaderstats.Clears.Value
  local key = tostring(player.UserId)
  pcall(function()
    rankStore:SetAsync(key, clears)
  end)
end''',) * 2,
        ),
        sources=['R-DATASTORE-BASICS', 'R-ORDERED-DATASTORE', 'R-RECORDS-ATTRIBUTES', 'R-LUAU-PCALL'],
        review='사용자 ID 키, SetAsync의 값 저장, OrderedDataStore 정수 요건, 속성 읽기, 보호 호출을 공식 문서와 대조했다. 코드는 Day4 syncPlayerRank의 핵심 줄이다. DataLoaded가 true일 때 leaderstats가 있다는 것은 DataStoreServer의 실행 순서로 확인했다. 예시 ID는 실제 실행 기록이 아니다.',
    ),
    lecture_slide(
        'top100-query-explained',
        ('순위 조회와 게시판 표시', 'Reading and Showing Ranks'),
        ('저장한 완주 4회를 게시판 한 줄로 표시',
         'From the saved count of 4 to one board row'),
        points(
            (('높은 순 조회', 'Highest first'),
             ('GetSortedAsync(false, 10) · 상위 10건',
              'GetSortedAsync(false, 10) · top 10')),
            (('첫 페이지 목록', 'First page'),
             ('GetCurrentPage() · 조회 결과를 배열로 반환',
              'GetCurrentPage() returns an array')),
            (('기록 한 건', 'One record'),
             ('rank 순위 · entry.key ID · entry.value 횟수',
              'rank, entry.key (ID), entry.value (clears)')),
            (('표시 이름 보여주기', 'Display name label'),
             ('ID로 찾은 이름을 흰색·왼쪽 정렬로 배치',
              'Name from ID, white and left-aligned')),
        ),
        (
            '[맥락] 순위 저장소에서 받은 목록의 순서가 등수가 되고, '
            '각 기록의 ID와 완주 횟수가 게시판의 이름과 숫자가 됩니다.\n\n'
            '15:46~15:48 · 조회와 표시 해설. 13장에서 저장한 가상의 “1234 → 4”를 그대로 가져온다. '
            '비교용으로 2회 기록 하나가 더 있다고 가정하면, 첫 페이지에는 4회·2회 순으로 들어간다. '
            'GetSortedAsync의 false는 높은 값부터, 10은 한 페이지에 받을 건수다. 한 페이지는 최대 100건까지 받을 수 있지만 게시판에 보이는 10줄만 받는다. '
            'GetCurrentPage는 조회 직후 첫 페이지에 든 기록 목록을 꺼낸다. '
            'ipairs의 첫 번째 값은 목록의 순번이므로 첫 기록의 rank는 1이다. '
            'entry.key는 저장한 ID, entry.value는 완주 횟수다. getPlayerName은 ID로 표시 이름(DisplayName)을 찾는 실제 함수다. UserService의 GetUserInfosByUserIdsAsync를 쓰며, 표시 이름을 따로 정하지 않은 사용자는 계정 이름이 그대로 나온다. 표시 이름은 서로 겹칠 수 있고 바뀔 수 있으므로 기록의 키로는 사용자 ID를 쓴다. '
            '예시 이름 PlayerA는 가상 값이며, 순위·이름·횟수는 기존 게시판처럼 한 줄에 표시된다. '
            '“8회 기록이 추가되면 4회는 몇 위가 될까요?”라고 묻는다. 답은 2위다.\n\n'
            '같은 파일의 57행 drawBoard를 찾는다. 58~64행에서 상위 목록을 pcall로 조회하고 실패하면 경고만 남기며, 65행에서 첫 페이지를 꺼낸다. '
            '69~72행에서 이름을 먼저 모두 찾고, 74~76행에서 기존 행을 지운 뒤 78~90행에서 행을 만든다. '
            'addText는 43~54행에서 정의된다. 87행은 순위, 88행은 표시 이름, 89행은 완주 횟수의 TextLabel을 배치한다. '
            '이름 찾기처럼 기다리는 일을 먼저 끝내고 지우기와 그리기는 한 번에 하므로, 갱신이 겹쳐도 행이 두 번 생기지 않는다. '
            '화면에는 원본의 88행 호출을 줄바꿈해 남겼다. 조회 보호 호출, 기존 행 정리, 행 생성, 순위·완주 횟수 표시 호출은 축약에서 생략했다. '
            '화면 코드는 핵심 줄만 발췌한 것이며 그대로 실행하는 코드는 아니다. 보이는 줄 번호는 lectures/04/materials/scripts의 원본 기준이다.'
        ),
        code=dict(
            kind='code',
            language='luau',
            width=42,
            label=('ServerScriptService / GlobalLeaderboardServer',) * 2,
            emphasis=('GetSortedAsync(false, 10)', 'GetCurrentPage()', 'getPlayerName(', 'names[rank]'),
            text=('''local function drawBoard()
  local pages =
    rankStore:GetSortedAsync(false, 10)
  local entries = pages:GetCurrentPage()

  local names = {}
  for rank, entry in ipairs(entries) do
    names[rank] =
      getPlayerName(tonumber(entry.key))
  end

  for rank, entry in ipairs(entries) do
    addText(row, names[rank],
      0.22, 0.52,
      Enum.TextXAlignment.Left,
      Color3.fromRGB(255, 255, 255))
  end
end''',) * 2,
        ),
        sources=['R-ORDERED-DATASTORE', 'R-PAGES-CURRENT', 'R-USER-INFOS', 'R-DISPLAY-NAME', 'R-UI-LABELS', 'R-LUAU-PCALL'],
        review='정렬과 첫 페이지 반환, 항목의 키·값, 사용자 ID로 표시 이름 조회 및 텍스트 표시를 공식 문서와 Day4 구현에 대조했다. 원본의 조회·이름 찾기 구간과 addText 이름 표시 호출을 남긴 설명용 축약이며 가상 예시는 실제 실행 검증이 아니다. Day4 Studio Play에서 갱신 세 번을 겹쳐도 행이 중복되지 않았다.',
    ),
    lecture_slide(
        'two-client-run',
        ('2인 테스트 실행 방법', 'Running a Two-Player Test'),
        ('Studio 왼쪽 위 실행 버튼 줄에서 설정',
         'Set it up in the top-left play controls'),
        points(
            (('실행 목록 열기', 'Open the mode list'),
             ('창 왼쪽 위 ▶ 옆의 Test ∨ 클릭',
              'Click Test ∨ beside ▶ at the top left')),
            (('모드·인원 선택', 'Pick mode and players'),
             ('Server & Clients 선택 · 인원 칸 2',
              'Choose Server & Clients · set 2')),
            (('시험 시작', 'Start the test'),
             ('파란 ▶ 클릭 · 서버 창 1개 + 플레이어 창 2개',
              'Blue ▶ · one server and two player windows')),
            (('시험 종료', 'End the test'),
             ('빨간 End Session 버튼 · 세 창 모두 종료',
              'Red End Session button · closes all three')),
        ),
        (
            '[맥락] 실행 목록에서 Server & Clients와 인원 2를 고르면 한 컴퓨터에서 '
            '서버 하나와 플레이어 둘을 띄워 멀티플레이를 시험할 수 있습니다.\n\n'
            '15:48~15:49 · 실행 시연. 학생과 같은 화면에서 천천히 한 번 따라 한다. '
            '① 실행 버튼은 리본의 Home·Model 탭 안이 아니라 창 왼쪽 위에 따로 있다. 처음에는 Test라고 표시된 칸을 누른다. '
            '② 목록에서 Server & Clients를 고르면 칸에는 “Server &…”로 줄여 보인다. 오른쪽에 생긴 사람 아이콘 숫자를 2로 맞춘다. '
            '③ 파란 ▶을 누른다(단축키 F7). 창이 모두 뜰 때까지 기다리고, 캐릭터를 조작하는 두 창을 나란히 놓는다. 서버 창에서는 플레이하지 않는다. '
            '④ 종료는 아무 창에서나 빨간 End Session 버튼을 누른다. 지금은 위치만 보여 주고 실제 종료는 다음 장의 비교 후에 한다. '
            '그림 ①의 보라색 테두리가 실행 버튼 줄의 위치, ②가 모드와 인원 칸, ③이 종료 버튼이다.\n\n'
            '이미지 출처: Roblox Creator Hub Studio testing modes 문서 화면 3장의 왼쪽 부분 발췌 · 번호 추가 · 2026-12-11 확인\n'
            + TEST_ASSET + 'Mezzanine-Testing-Controls.png\n'
            + TEST_ASSET + 'Mezzanine-Testing-Mode-Server-Clients.png\n'
            + TEST_ASSET + 'Mezzanine-Testing-End-Session.png'
        ),
        image=artwork(
            's04-two-client-run.jpg',
            ('1번 Studio 왼쪽 위의 실행 목록, 2번 Server and Clients 선택과 인원 2, 3번 빨간 End Session 버튼',
             '1: play controls at Studio’s top left. 2: Server & Clients with two players. 3: red End Session button'),
            ('Studio 실행 버튼 · Creator Hub(2026-12)',
             'Studio play controls · Creator Hub (Dec 2026)'),
        ),
        sources=['R-STUDIO-MULTICLIENT'],
        review='공식 Studio testing modes의 Multi-client simulation 절과 화면에서 목록 위치, Server & Clients, 인원 선택, Play(F7), End Session을 대조했다. 강의 환경의 Studio에서 직접 실행한 검증은 아니다.',
    ),
    lecture_slide(
        'two-client-verify',
        ('2인 멀티플레이 검증', 'Two-Client Verification'),
        ('완주한 사람에게만 보상이 돌아가는지 확인',
         'Only the finisher earns the reward'),
        points(
            (('두 명으로 시험 시작', 'Start a two-player test'),
             ('앞 장의 순서로 Server & Clients 2명 실행',
              'Server & Clients · two players, as shown')),
            (('한 사람만 완주', 'Finish with one player'),
             ('플레이어 창 하나만 완주 · 다른 창은 대기',
              'Finish in one player window · the other waits')),
            (('기록이 섞였는지 확인', 'Check for mixed records'),
             ('대기한 쪽도 바뀌면 보상 코드 점검 완료',
              'If the waiting player’s stats change too, reward code checked')),
            (('체크포인트 색 비교', 'Compare checkpoint colors'),
             ('HudClient가 각자 화면에서 색칠 · 두 창의 색 비교',
              'HudClient paints per screen · compare both windows')),
        ),
        (
            '[맥락] 두 플레이어를 같은 테스트 서버에 넣고 한 사람만 완주시키면 '
            '보상과 완주 기록이 그 사람에게만 적용되는지 확인할 수 있습니다.\n\n'
            '15:49~15:51 · 발표 가이드. 앞 장에서 시작한 2인 시험을 그대로 이어 간다. '
            '두 창에서 시작 시점의 코인과 완주 횟수를 읽고, 첫 번째 플레이어 창에서만 코스를 완주한다. '
            '두 창의 같은 항목을 다시 비교한다. 왼쪽의 0·10·1은 설명용 숫자다. '
            '둘째의 기록이 꼭 0이어야 하는 것은 아니며 자기 시작값 그대로면 된다. '
            '첫째의 기록이 안 바뀌면 완주 판정을, 둘째까지 바뀌면 보상을 받은 플레이어를 점검한다. '
            '공용 순위표가 두 화면에서 함께 갱신되는 것은 개인 기록이 섞인 것이 아니다. '
            '체크포인트 색도 두 창에서 비교한다. 3일차 CheckpointServer는 서버에서 색을 바꿨기 때문에 '
            '한 사람이 밟은 체크포인트가 다른 사람 화면에서도 초록색이 되고, 누군가 완주하면 모두의 색이 빨간색으로 돌아갔다. '
            '4일차에는 CheckpointServer에서 RED·GREEN, resetColors, cp.Color = GREEN, '
            'Stage가 0이 될 때 resetColors를 부르는 연결을 지우고 Stage 기록과 부활 위치 이동만 남긴다. '
            'HudClient에는 GameConfig와 TowerCheckpoints를 읽는 줄, RED·GREEN, paintCheckpoints 함수를 더하고 '
            '시작할 때와 stage.Changed 안에서 부른다. paintCheckpoints는 내 Stage 이하인 CP만 초록색, 나머지는 빨간색으로 칠한다. '
            '첫째가 CP1을 밟은 뒤 첫째 창에서만 CP1이 초록색인지, 완주한 뒤 첫째 창의 색만 빨간색으로 돌아가는지 본다. '
            '전체 원본은 lectures/04/materials/scripts의 CheckpointServer.server.lua와 HudClient.client.lua다. '
            '비교가 끝나면 End Session으로 서버와 두 창을 종료한다. 이 시험은 같은 서버의 개인 기록을 보는 것이며, '
            '별도 서버 간 순위 공유나 재접속 저장을 검증하는 것은 아니다.\n\n'
            '이미지 출처: 자체 제작 한글 비교표 · 두 플레이어의 수업용 예시 값'
        ),
        image=artwork(
            's04-two-player-results-ko.svg',
            ('첫 번째 플레이어의 코인은 0에서 10, 완주는 0에서 1로 증가하고 두 번째 플레이어의 두 값은 0으로 유지된 예시',
             'Example: player one’s coins go from 0 to 10 and clears from 0 to 1; both of player two’s stats stay at 0'),
        ),
        sources=['R-STUDIO-MULTICLIENT', 'R-MULTICLIENT-PLAYERLIST', 'R-CLIENT-SERVER'],
        review='공식 Studio 문서에서 서버 한 개와 2인 클라이언트 실행·종료 절차를 확인했다. 개인 코인·완주가 섞이지 않아야 한다는 판정과 이미지 숫자는 수업 설계이며 실측 증거가 아니다. 체크포인트 색 설명은 3일차 CheckpointServer와 4일차 materials/scripts의 CheckpointServer·HudClient 원본을 대조한 것이다. LocalScript가 클라이언트에서 실행된다는 점은 공식 문서로 확인했다. 클라이언트에서 바꾼 색이 다른 창에 보이지 않는다는 문장은 확인한 공식 문서에서 찾지 못했고 2인 시험으로 실행 검증하지 않았으므로 수업 전에 직접 확인한다.',
    ),
    lecture_slide(
        'publish-dashboard-ready',
        ('저장과 배포', 'Save and Publish'),
        ('클라우드 저장·게시부터 테스터의 입장까지',
         'From cloud save and publish to a tester joining'),
        points(
            (('클라우드 저장', 'Save to the cloud'),
             ('File → Save to Roblox · 게시 없는 저장',
              'File → Save to Roblox · not a publish')),
            (('검증한 버전 게시', 'Publish the tested build'),
             ('File → Publish to Roblox · 플레이용 버전',
              'File → Publish to Roblox · live version')),
            (('테스터 초대', 'Invite testers'),
             ('File → Invite early testers → 친구 선택',
              'File → Invite early testers → friends')),
            (('공유·접속 확인', 'Share and verify'),
             ('Copy URL → 테스터가 Play → 변경점 확인',
              'Copy URL → tester presses Play → check update')),
        ),
        (
            '[맥락] 검증한 장소를 정확한 게임에 게시하고, 접속이 허용된 테스터가 '
            '상세 페이지에서 실제로 들어와 변경점을 확인하면 배포 과정을 끝까지 검증할 수 있습니다.\n\n'
            '15:51~15:55 · 배포 시연. 수업 시작 전에 시연용 게임과 편집 권한이 없는 테스터 계정을 준비한다. '
            '4분 동안 강사가 한 번 따라 보이고, 학생은 허용된 실습 게임에서 같은 순서를 적용한다. '
            '이 장의 기본 목표는 초대 또는 테스트 권한으로 하는 제한 배포다. 전체 이용자 공개나 설정 변경은 2교시에서 다룬다.\n\n'
            '① 저장 · 16장의 테스트를 종료하고, 6장에서 이미 게시한 자기 실습 게임의 시작 장소인지 확인한다. '
            'Creator Dashboard > Creations > 게임 > Configurations > Places의 별 표시가 시작 장소다. '
            'Studio의 File > Save to Roblox는 작업 내용을 Roblox 클라우드에 저장한다. '
            '저장만으로는 게시 버전이 바뀌지 않으므로 이용자에게 반영하려면 게시가 필요하다. '
            '파일로 내려받기(Save to File · Download a Copy)는 파일을 따로 보관하거나 전달할 때 쓰며 배포 단계가 아니다.\n\n'
            '② 게시 · Studio에서 File > Publish to Roblox를 선택한다. '
            '버전 이름과 변경 메모를 입력하는 창이 열리면 기록한 뒤 게시한다. '
            'Creator Dashboard의 시작 장소 > Version History 또는 Studio의 Window > Version History에서 '
            '저장 항목이 아닌 게시 항목의 이름과 시각을 확인한다. 왼쪽 ②의 초록색 Published가 게시 완료 표식이다. '
            '게임 타일이 이미 존재하거나 더 높은 번호의 저장본이 있는 것은 이번 게시의 증거가 아니다.\n\n'
            '③ 초대 · Studio의 File > Invite early testers를 열고 친구를 선택한 뒤 Invite를 누른다. '
            '대시보드에서는 Publish settings > Manage audience에서 초대와 테스트 권한을 관리한다. '
            '초대에는 편집 권한을 새로 줄 필요는 없다. 초대에 친구 관계나 연령 확인 조건이 적용될 수 있다. '
            '일반 공개나 공개된 게임의 업데이트·공개 대상 변경은 대상별 Roblox 공개 요건을 먼저 확인한다. '
            '실습에서는 조건을 충족하지 않는 경우 공개 설정을 강행하지 않고 준비된 시연 계정으로 결과를 비교한다.\n\n'
            '④ 검증 · 왼쪽 ④처럼 Creator Dashboard의 게임 타일 위에서 ⋯ > Copy URL을 열어 상세 페이지 주소를 복사한다. '
            '허용된 별도 계정으로 주소를 열어 Play를 누르고 시작 장소에 들어간다. '
            '주소가 열리거나 제작자 자신의 계정으로 입장하는 것만으로는 테스터의 접속 증거가 아니다. '
            '이번 버전에서 바꾼 것을 하나 골라 확인한다. 입장이 막히면 테스터 권한과 공개 대상을, '
            '입장했는데 변경점이 없으면 시작 장소와 게시 버전부터 다시 확인한다. '
            '이미 공개 중인 게임에서는 이전 서버가 옛 버전을 실행할 수 있으므로 기존 서버의 화면만 보고 게시 실패로 판단하지 않는다. '
            '수업 완료 증거는 게임 상세 페이지 링크, 게시 버전 이름·시각, 테스터의 입장과 변경점 확인이다.\n\n'
            '15:55~16:00 · 휴식.\n\n'
            '이미지 출처: ① 자체 제작 저장·게시 비교 도식 · '
            '② Roblox Creator Hub Version History 문서의 공식 화면(강조 테두리 추가) · '
            '③ Roblox Creator Hub의 초기 테스터 초대 공식 화면(강조 테두리 추가) · ④ Roblox Creator Dashboard의 게임 타일 메뉴 실제 캡처(2026-12-11, 별도 예제 게임). '
            '제품 UI는 원문 그대로, 타일 설명은 한글로 표기했다. 화면은 읽기 전용으로 확인했으며 실제 게시나 접근 권한 변경은 하지 않았다.'
        ),
        layout='visual',
        image=dict(
            kind='screenshot-grid',
            mode='detail',
            caption=('비교 도식과 실제 화면 일부 · 눌러서 확대',
                     'Diagram and interface details · select to enlarge'),
            items=[
                artwork('s04-save-vs-publish.svg',
                        ('Save to Roblox는 클라우드 저장, Publish to Roblox는 새 게시 버전을 만드는 비교 도식',
                         'Save to Roblox stores in the cloud; Publish to Roblox creates a new live version'),
                        ('스튜디오 · 저장과 게시', 'Studio · Save and publish')),
                artwork('s04-release-02-version-history.svg',
                        ('공식 Version History 창 전체에서 초록색 Published 표식을 강조한 화면',
                         'Official Version History window with the green Published status highlighted'),
                        ('스튜디오 · 게시 표식', 'Studio · Published status')),
                artwork('s04-release-03-invite-window.svg',
                        ('Studio의 Invite early testers 창 전체에서 Invite 버튼을 강조한 공식 화면',
                         'Official Invite early testers window with the Invite button highlighted'),
                        ('스튜디오 · 테스터 초대', 'Studio · Invite testers')),
                artwork('s04-release-04-copy-url.png',
                        ('Creator Dashboard 게임 타일의 더보기 메뉴에서 Copy URL이 보이는 화면',
                         'Copy URL in the menu for a Creator Dashboard game tile'),
                        ('대시보드 · 주소 복사', 'Dashboard · Copy URL')),
            ],
        ),
        sources=['R-PLACE-FILE', 'R-PUBLISH-CREATE', 'R-PUBLISH-START-PLACE', 'R-PUBLISH-VERSION', 'R-PUBLISH-AUDIENCE',
                 'R-PUBLISH-PLAYTEST', 'R-PUBLISH-DETAIL-LINK', 'R-PUBLISH-REQUIREMENTS', 'R-PUBLISH-UPDATES'],
        review='기존 시작 장소의 게시, 게시 이력, 테스터 접근, 링크 공유를 공식 원문과 대조했다. 대시보드 링크 화면은 실제로 열어 읽기 전용으로 캡처했고, 버전 기록과 초대 창은 공식 화면이며, 저장·게시 비교는 자체 제작 도식이다. 버전 기록은 공식 예시이며 네 이미지를 이어 붙인 하나의 배포 기록이나 학생의 입장 검증 증거는 아니다.',
    ),
]

GUIDE_ASSET = 'https://prod.docsiteassets.roblox.com/assets/'
DESIGN_NOTE = 'docs/phase-1/session-04-multiplayer-publishing/README.md'
SPRING_PASS = (Path(__file__).parent / 'materials/scripts/SpringPass.server.lua').read_text().strip()
SPRING_SHOP = (Path(__file__).parent / 'materials/scripts/SpringShop.client.lua').read_text().strip()
SPRING_EQUIP = (Path(__file__).parent / 'materials/scripts/SpringEquip.server.lua').read_text().strip()
# One Script, shown on two slides: wearing the accessory, then the hotbar.
SPRING_WEAR, SPRING_HOTBAR = SPRING_EQUIP.split('\n\nlocal function makeTool')
SPRING_HOTBAR = 'local function makeTool' + SPRING_HOTBAR
UPGRADE_SERVER = (Path(__file__).parent / 'materials/scripts/UpgradeServer.server.lua').read_text().strip()


def lua_block(text, start, end, dedent=0):
    # Copy real Studio lines (tab-indented) from `start` up to `end` for a slide.
    begin = text.index(start)
    block = text[begin:text.index(end, begin)].rstrip()
    lines = [line[dedent:] if line.startswith('\t' * dedent) else line for line in block.split('\n')]
    return '\n'.join(lines).replace('\t', '    ')


# The spring lines live in UpgradeServer: applyStats, then the CharacterAdded hook.
SPRING_BOOST = (lua_block(UPGRADE_SERVER, 'local function applyStats', '\n\nPlayers.PlayerAdded')
                + '\n\n' + lua_block(UPGRADE_SERVER, 'player.CharacterAdded', '\n\t-- DataStore', dedent=1))


def snap(name, title, alt, *, existing=False):
    filename = name if existing else f's04-guide-{name}.jpg'
    return dict(src=f'materials/images/{filename}', caption=title, alt=alt)


def shots(*items, mode='detail', official=True):
    caption = ('공식 가이드 화면 · 눌러서 확대', 'Roblox guide captures · Select to enlarge') if official else (
        '수업 화면과 공식 예시 · 눌러서 확대', 'Course captures and guide examples · Select to enlarge')
    return dict(kind='screenshot-grid', items=items, mode=mode, caption=caption)


def teach(context, time, guide, *, images=(), design=False):
    parts = [f'[맥락] {context}', f'{time} · 발표 가이드. {guide}']
    if images:
        parts.append('이미지 출처: ' + ' / '.join(images) + ' · 확인 2026-12-11')
    if design:
        parts.append('참고 문서(수업 설계): ' + DESIGN_NOTE)
    return '\n\n'.join(parts)

INVITE_BUTTON = (Path(__file__).parent / 'materials/scripts/InviteButton.client.lua').read_text().strip()
REFERRAL_REWARD = (Path(__file__).parent / 'materials/scripts/ReferralReward.server.lua').read_text().strip()
REFERRAL_REWARD_EN = (REFERRAL_REWARD.replace('초대한 사람', 'who invited')
                      .replace('초대 없이 들어옴', 'joined without an invite')
                      .replace('같은 서버에 있는지 확인', 'must be in this server')
                      .replace('계정당 한 번', 'once per account'))
TOWER_FUNNEL = (Path(__file__).parent / 'materials/scripts/TowerFunnel.server.lua').read_text().strip()

SECOND_HOUR = [
    dict(
        chapter(2, TOPICS[1], [
            ('게시 버전과 다른 사람의 입장 권한', 'Published versions and player access'),
            ('게임 소개 화면과 판매 상품 준비', 'Prepare the game page and purchase options'),
            ('구매 확인과 게임 속 광고', 'Purchase checks and in-game ads'),
        ]),
        note=teach('완성한 타워를 누가 플레이할 수 있는지 확인한 다음, 플레이어에게 보일 소개와 판매 항목을 준비한다.',
                   '16:00~16:02', '17장에서 사용한 링크를 소재로 첫 질문을 던진다. 내 계정에서 열린 링크가 친구에게도 열리는가? 뒤에서는 판매 여부와 관계없이 무료로 완주 가능한 프로젝트를 예로 든다.', design=True),
    ),
    lecture_slide(
        'publish-vs-release',
        ('저장·게시·공개 구분', 'Save, Publish, and Release'),
        ('저장·게시·접근 설정의 서로 다른 효과', 'What saving, publishing, and access each change'),
        points(
            (('클라우드 저장', 'Save to Roblox'), ('작업 내용 보관 · 게시 버전은 그대로', 'Keeps your work; live version unchanged')),
            (('클라우드 게시', 'Publish to Roblox'), ('이용자가 플레이할 새 버전 반영', 'Releases a new version for players')),
            (('플레이 접근', 'Allow player access'), ('입장 권한이 있는 다른 계정의 Play 확인', 'Verify Play with a different, authorized account')),
        ),
        teach('게임의 위치와 플레이할 수 있는 사람이 다르므로 단계마다 확인할 증거도 다르다.',
              '16:02~16:06', '왼쪽은 저장과 게시의 비교, 오른쪽은 Roblox의 첫 게시 예시다. 저장은 제작자의 작업을 보관하고, 게시는 이용자가 들어가는 버전을 바꾼다. 이미 만든 게임의 수정본은 Version History에서 게시된 버전인지 확인한다. 게임 카드가 보이거나 제작자 계정으로 입장했다는 사실만으로 공개되었다고 판단하지 않는다. 마지막 확인은 허용 대상에 속한 다른 계정의 실제 플레이로 한다.',
              images=('자체 제작 도식 materials/images/s04-save-vs-publish.svg', GUIDE_ASSET + 'publishing/Games-Details.png')),
        image=shots(
            snap('s04-save-vs-publish.svg', ('저장과 게시', 'Save and publish'), ('Save to Roblox는 클라우드 저장, Publish to Roblox는 새 게시 버전 반영', 'Save to Roblox stores your work; Publish to Roblox releases a new version'), existing=True),
            snap('publish-first', ('첫 게시 정보 입력', 'First publish details'), ('Roblox Studio 공식 Game details 입력 화면', 'Official Roblox Studio Game details form')),
            official=False,
        ),
        sources=['R-PLACE-FILE', 'R-PUBLISH-CREATE', 'R-PUBLISH-AUDIENCE', 'R-PUBLISH-VERSION', 'R-PUBLISH-DETAIL-LINK'],
        review='클라우드 저장, 게시 버전, 플레이 접근 설정을 공식 문서와 대조해 구분했다. 비교 도식은 자체 제작이며 공식 첫 게시 화면은 별도 예시다.',
    ),
    lecture_slide(
        'audience-tiers',
        ('공개 대상과 요건', 'Audience Access and Requirements'),
        ('접근 범위를 고르는 설정과 공개 자격의 분리', 'Separate access settings from release eligibility'),
        points(
            (('제한 테스트', 'Limited playtest'), ('Playtest에서 초대 테스터와 권한 계정 확인', 'Check invited testers and permitted accounts in Playtest')),
            (('16세 이상 공개', 'Release for ages 16+'), ('정상 계정 2일 이상 · 연령 확인 · 콘텐츠 질문', 'Account in good standing for 2+ days, age check, content question')),
            (('전 연령 공개', 'Release to all ages'), ('추가 계정 인증·2단계 인증·게임 평가·전체 설문', 'Additional verification, 2-step verification, evaluation, full survey')),
        ),
        teach('테스트 대상에게 먼저 열어 준 뒤, 일반 이용자에게 넓힐 때는 첨부된 공개 자격을 확인한다.',
              '16:06~16:13', '대시보드에서 게임을 선택한 뒤 Publish settings → Manage Audience → Manage access로 들어간다. 공식 안내의 탭은 Playtest와 Public이다. 16세 이상 및 Trusted Friends, 전 연령은 자격 범위 명칭이지 탭 이름이 아니다. 전 연령에는 구독 유지 또는 환급 가능 게시 수수료 선택도 있으므로 아래 공식 요건을 확인한다. 수업에서는 17장의 실제 초대 화면과 공식 Studio 초대를 연결하고, 요건을 충족하지 않은 경우 제한 테스트 결과까지만 확인한다. 수수료 납부나 일반 공개를 요구하지 않는다.',
              images=(GUIDE_ASSET + 'publishing/Early-testers.png', '17장 읽기 전용 실습 캡처 materials/images/s04-release-03-early-testers.png')),
        image=shots(
            snap('invite', ('Studio에서 친구 초대', 'Invite friends in Studio'), ('공식 Studio 초기 테스터 초대 창', 'Official early tester invitation dialog in Studio')),
            snap('s04-release-03-early-testers.png', ('대시보드에서 초대 관리', 'Manage tester access'), ('Creator Dashboard의 초기 테스터 관리 버튼', 'Early tester Manage button in Creator Dashboard'), existing=True),
            official=False,
        ),
        sources=['R-PUBLISH-AUDIENCE', 'R-PUBLISH-PLAYTEST', 'R-PUBLISH-REQUIREMENTS'],
        review='접근 설정 탭과 공개 자격을 나눴다. 전 연령 추가 요건을 축약한 화면을 완전한 체크리스트로 쓰지 않도록 노트에서 선택 요건과 공식 링크를 보완했다.',
    ),
    lecture_slide(
        'content-maturity-ratings',
        ('콘텐츠 등급 설문', 'Content Ratings Questionnaire'),
        ('플레이어가 실제로 만나는 콘텐츠 기준의 응답', 'Answers based on content players can actually encounter'),
        points(
            (('설문 열기', 'Open the questionnaire'), ('게시 설정 → Content ratings → Get a rating', 'Publish settings → Content ratings → Get a rating')),
            (('게임 내용 점검', 'Check the game content'), ('가장 강한 콘텐츠와 등장 빈도까지 확인', 'Check the strongest content and how often it occurs')),
            (('결과 미리보기', 'Review the preview'), ('Roblox 등급·지역별 IARC 등급과 제한 확인', 'Check Roblox maturity, regional IARC ratings, and restrictions')),
        ),
        teach('등급을 직접 고르는 대신 실제 플레이에서 만날 수 있는 내용을 정확히 알려 준다.',
              '16:13~16:18', '왼쪽 공식 캡처는 Studio 첫 공개에서 보이는 첫 질문만 잘라 낸 것이다. 대시보드 전체 설문의 버튼이나 Preview로 오해하지 않게 한다. 타워를 직접 플레이하고 실제 화면·음향·상호작용 사례를 하나씩 확인한 후 질문의 도움말과 비교한다. Preview에서 결과와 제한을 검토한 뒤 조건에 맞을 때만 제출한다. Roblox Kids·Select에서는 검토자가 미리 입력한 등급을 확인하고 수락하는 경우도 있다. 수업 프로젝트의 등급이나 특정 문항 정답을 단정하지 않는다.',
              images=(GUIDE_ASSET + 'publishing/Publish-Rating.png (Studio 첫 질문 발췌)',)),
        image=shots(snap('audience-rating', ('첫 공개 질문 · 연령 제한 소재 확인', 'First release question · Age-restricted content'),
                         ('Studio 첫 공개에서 연령 제한 콘텐츠가 들어 있는지 묻는 공식 예시', 'Official example of Studio asking about age-restricted content at first release'))),
        layout='visual',
        sources=['R-PUBLISH-RATINGS', 'R-PUBLISH-REQUIREMENTS'],
        review='첫 공개 질문 이미지는 전체 설문이 아니다. 본문은 공식 대시보드 Generate ratings 경로, 응답 기준, Preview와 IARC 지역 등급 의미에 한정했다.',
    ),
    lecture_slide(
        'dashboard-metadata',
        ('게임 소개 화면 꾸미기', 'Set Up the Game Page'),
        ('처음 보는 이용자가 무엇을 하는 게임인지 알 수 있는 소개', 'A game page that tells new players what they will do'),
        points(
            (('이름·설명', 'Name and description'), ('게시 설정 → Game details에 타워 완주 목표 입력', 'Publish settings → Game details for the tower goal')),
            (('상세용 썸네일', 'Game page thumbnail'), ('시작 장소의 Thumbnails에서 실제 플레이 이미지 등록', 'Upload a real gameplay image in the start place’s Thumbnails')),
            (('외부에서 보기', 'Check as a visitor'), ('17장의 Copy URL로 이미지·설명 반영 확인', 'Use Copy URL from page 17 to check the image and description')),
        ),
        teach('관리자가 적은 정보가 플레이어의 게임 상세 페이지에서 어떻게 보이는지 대조한다.',
              '16:18~16:23', 'Configurations → Places → 시작 장소 → Thumbnails에서 Experience Detail Page 탭을 선택한다. 이미지 비율은 16:9이고 권장 해상도는 1920×1080이다. 수업 문구 예시는 “발판을 넘어 꼭대기까지 도전하는 타워”다. 소개를 저장한 뒤 타일 메뉴 Copy URL로 실제 게임 페이지를 열어 내용이 맞는지 확인한다. 링크를 얻는 동작과 플레이 권한은 별개이며 이미지 검토가 반영에 영향을 줄 수 있다.',
              images=(GUIDE_ASSET + 'creator-dashboard/Manage-Thumbnails.png', GUIDE_ASSET + 'publishing/experiences-places-assets/Experience-Page-Example.jpg')),
        image=shots(
            snap('thumbnail-edit', ('제작자의 썸네일 관리', 'Creator view: thumbnails'), ('창작자 대시보드의 썸네일 편집 화면', 'Thumbnail controls in Creator Dashboard')),
            snap('details-page', ('플레이어의 게임 상세 페이지', 'Player view: game page'), ('게임 이미지와 Play 버튼이 보이는 공식 상세 페이지 예시', 'Official game detail page with art and a Play button')),
            mode='stacked',
        ),
        sources=['R-PUBLISH-RATINGS', 'R-PUBLISH-DETAIL-LINK', 'R-PUBLISH-THUMBNAILS', 'R-PUBLISH-START-PLACE'],
        review='설문 문서의 Game details 설정 위치와 Thumbnails 가이드의 상세 페이지 탭 및 이미지 규격을 대조했다. 공식 예시 화면은 수업 프로젝트가 아니다.',
    ),
    lecture_slide(
        'passes-vs-products',
        ('패스와 개발자 상품', 'Passes vs. Developer Products'),
        ('한 번 구매하는 혜택과 반복 구매하는 소모품', 'A one-time perk versus a repeatable consumable'),
        comparison(
            (('종류', 'Type'), ('타워 설계 예시', 'Tower example'), ('재구매', 'Buy again?')),
            (('패스', 'Pass'), ('팔에 끼우는 스프링 사용권', 'Access to a wearable arm spring'), ('한 번', 'Once')),
            (('개발자 상품', 'Developer product'), ('스크린샷용 폭죽 1회권', 'One firework for a screenshot'), ('반복 가능', 'Repeatable')),
        ),
        teach('같은 유료 구매처럼 보여도 혜택을 계속 사용할지, 쓸 때마다 새로 살지에 따라 상품이 달라진다.',
              '16:23~16:29', '그림은 Roblox 문서의 마나 보충제 구매 창이다. 이 창은 가격과 상품을 확인할 수 있다는 예시이지, 스크린샷만으로 패스 여부를 판별하는 방법은 아니다. 수업 타워에서는 스프링에 반복 구매가 필요한지, 폭죽 1회를 사용하면 다시 살 수 있는지 각각 묻는다. 일반 인앱 Robux 판매 분배와 DevEx 환전은 별개다. 예시 상품을 등록하거나 실제 Robux를 쓰지 않는다.',
              images=(GUIDE_ASSET + 'monetization/developer-products/Buy-Product-Example.jpg',), design=True),
        image=shots(snap('purchase-dialog', ('플레이어가 확인하는 구매 창', 'Purchase prompt seen by a player'),
                         ('구매 대상과 가격이 표시된 공식 개발자 상품 구매 창', 'Official developer product prompt showing item and price'))),
        sources=['R-MONETIZATION-PASSES', 'R-MONETIZATION-PRODUCTS', 'R-MONETIZATION-SALE-SHARE'],
        review='일회 패스와 반복 상품의 공식 정의를 수업용 타워 예로 대비했다. 화면 속 상품·가격과 수업 설계는 별개다.',
    ),
    lecture_slide(
        'creator-rewards-devex',
        ('크리에이터 보상과 DevEx', 'Creator Rewards and DevEx'),
        ('플랫폼에서 Robux를 얻는 과정과 환전 신청의 차이', 'Earning Robux and requesting a cash-out are separate'),
        points(
            (('플레이 참여 보상', 'Daily Engagement'), ('플레이 시간과 대상 이용자 등 지급 조건 확인', 'Check eligible players, play time, and other conditions')),
            (('이용자 유입 보상', 'Audience Expansion'), ('신규·복귀 이용자 유입에 별도 조건 적용', 'Separate eligibility for new and returning users')),
            (('DevEx 환전 신청', 'Request a DevEx cash-out'), ('적격 Earned Robux와 신청 자격 확인', 'Check qualifying Earned Robux and eligibility')),
        ),
        teach('대시보드에서 보는 Robux 보상과 현금 환전은 서로 다른 일이다.',
              '16:29~16:34', '대시보드의 Monetization → Creator Rewards에서 보상 항목별 예상 합계를 읽는다. 화면은 공식 예시이며 수업 타워의 매출이 아니다. 10분이 모든 이용자에 대한 자동 지급 기준은 아니다. 직접 구매한 Robux나 기프트 카드로 받은 잔액을 Earned Robux로 보지 않는다. 현재 최소 보유 요건 등은 DevEx 공식 자격 안내에서 확인한다. 수업에서 신청 화면을 열거나 예상 수익을 제시하지 않는다.',
              images=(GUIDE_ASSET + 'monetization/creator-rewards/dashboard.png (보상 합계와 추세 발췌)',)),
        image=shots(snap('rewards', ('보상 종류별 추정 합계와 추세', 'Estimated rewards and trends by type'),
                         ('Creator Rewards 대시보드 공식 예시의 총계와 유형별 그래프', 'Official Creator Rewards totals and chart by reward type'))),
        layout='visual',
        sources=['R-CREATOR-REWARDS', 'R-DEVEX-PROGRAM', 'R-DEVEX-EARNED-ROBUX'],
        review='Roblox 보상의 서로 다른 조건, 대시보드 예상치, 적격 Earned Robux에 대한 DevEx 자격을 구분했다. 수익·환전 보장이나 환율 예시는 넣지 않았다.',
    ),
    lecture_slide(
        'spring-pass-setup',
        ('스프링 패스 준비', 'Set Up a Spring Pass'),
        ('스프링에 구매 입구를 만드는 네 단계', 'Four steps to turn a spring into a purchase point'),
        points(
            (('패스 만들기', 'Create a pass'), ('Monetization → Passes → Create pass', 'Monetization → Passes → Create pass')),
            (('번호 복사', 'Copy the ID'), ('패스의 ⋯ → Copy Asset ID', 'Pass ⋯ → Copy Asset ID')),
            (('스프링 고정', 'Anchor the spring'), ('이름 Spring · Anchored 켜기', 'Name it Spring and turn on Anchored')),
            (('프롬프트 달기', 'Add the prompt'), ('Spring의 + → ProximityPrompt', 'Spring + → ProximityPrompt')),
        ),
        teach('스프링 모델에 ProximityPrompt를 달면 가까이 온 플레이어가 키 하나로 구매 흐름을 시작할 수 있다.',
              '16:34~16:36', '대시보드에서 패스를 만들고 번호를 복사해 둔다. Studio에서는 Workspace의 Spring을 선택해 Properties의 Anchored를 켠다. 켜지 않으면 스프링이 밀리거나 넘어질 수 있다. Explorer에서 Spring의 +를 눌러 ProximityPrompt를 넣고 이름은 바꾸지 않는다. ObjectText는 스프링, ActionText는 착용으로 적고 RequiresLineOfSight는 끈다. E는 ProximityPrompt의 기본 키이며 패스가 없으면 구매 창, 있으면 착용에 쓴다. 착용할 때 스프링을 복사하므로 Spring은 Model이 아닌 MeshPart나 Part 하나로 둔다. Toolbox에서 모델을 새로 가져오는 학생은 안에 모르는 Script가 있으면 지운 뒤 사용한다. 패스 가격과 판매 여부는 시연 전에 확인한다.',
              images=('수업 장소 Day4의 Play 화면 materials/images/s04-spring-place.jpg', GUIDE_ASSET + 'creator-dashboard/Options-Button-Pass.png'), design=True),
        image=shots(
            snap('s04-spring-place.jpg', ('수업 타워의 스프링', 'The spring in the class tower'), ('타워 바닥에 놓인 스프링 모델과 아바타', 'Spring model on the tower floor next to an avatar'), existing=True),
            snap('pass-id', ('패스 카드의 ⋯ 메뉴', 'The ⋯ menu on a pass card'), ('공식 Creator Dashboard 패스 카드에서 메뉴 위치를 표시한 예시', 'Official Creator Dashboard pass card with overflow menu highlighted')),
            mode='stacked', official=False,
        ),
        sources=['R-MONETIZATION-PASSES', 'R-PROXIMITY-PROMPT'],
        review='공식 패스 생성·번호 복사 경로와 ProximityPrompt 추가 절차를 대조했다. 수업 장소의 Play 화면에서 스프링을 촬영했다. 시연용 패스(2116657637)는 이 화면 촬영 뒤에 등록했다.',
    ),
    lecture_slide(
        'spring-pass-server',
        ('패스 확인과 지급', 'Check and Grant the Pass'),
        ('서버가 소유를 확인해 HasSpring 표시', 'The server checks ownership and sets HasSpring'),
        points(
            (('스크립트 위치', 'Where it goes'), ('ServerScriptService → Script', 'ServerScriptService → Script')),
            (('번호 넣기', 'Set the ID'), ('PASS_ID = 복사한 패스 번호', 'PASS_ID = your copied pass ID')),
            (('입장할 때', 'On join'), ('이미 산 플레이어는 바로 지급', 'Owners get access right away')),
            (('구매한 직후', 'After buying'), ('재접속 없이 바로 지급', 'Access without rejoining')),
        ),
        teach('구매 결과는 서버가 받아 플레이어에게 표시해야 재접속 때와 구매 직후에 같은 혜택이 적용된다.',
              '16:36~16:40', 'ServerScriptService에 Script를 추가해 SpringPass로 이름 짓고 PASS_ID를 바꾼다. 0인 채로는 동작하지 않는다. 입장할 때는 UserOwnsGamePassAsync로 확인하고, 접속 중 구매는 PromptGamePassPurchaseFinished로 받는다. 표시는 Player의 Attribute이며 Explorer의 Players에서 확인할 수 있다. 코인 묶음 같은 반복 구매 상품은 이 방식이 아니라 개발자 상품과 ProcessReceipt를 쓴다. 무료 체험을 켠 패스는 체험 중에도 true가 되므로 영구 아이템 지급에는 GetPassOwnershipAsync를 확인한다.'),
        code=dict(kind='code', language='luau', width=64,
                  label=('ServerScriptService → SpringPass', 'ServerScriptService → SpringPass'),
                  text=(SPRING_PASS, SPRING_PASS.replace('내 패스 번호', 'your pass ID')),
                  emphasis=('PASS_ID = 0', 'UserOwnsGamePassAsync', 'PromptGamePassPurchaseFinished', 'HasSpring')),
        sources=['R-MONETIZATION-PASSES', 'R-RECORDS-ATTRIBUTES', 'R-LUAU-PCALL'],
        review='공식 Passes의 서버 소유 확인·구매 완료 처리와 무료 체험 주의를 대조했다. 모의 서비스로 소유·미소유·구매·취소·조회 오류를 확인했고, Day4의 Server & Clients 테스트 구매에서 HasSpring 지급을 확인했다. 게시 게임의 실제 결제는 검증하지 않았다.',
    ),
    lecture_slide(
        'spring-pass-prompt',
        ('스프링 구매 창', 'Spring Purchase Prompt'),
        ('패스가 없으면 E로 구매 창 열기', 'Without the pass, E opens the purchase'),
        points(
            (('스크립트 위치', 'Where it goes'), ('StarterPlayerScripts → LocalScript', 'StarterPlayerScripts → LocalScript')),
            (('패스가 없을 때', 'Without the pass'), ('E → 게임 패스 구매 창', 'E opens the pass purchase prompt')),
            (('패스가 있을 때', 'With the pass'), ('구매 창 없이 착용 · 다음 두 장', 'Equips instead; see next slides')),
        ),
        teach('패스가 없는 플레이어가 E를 누르면 구매 창이 열려 스프링이 구매 입구가 된다.',
              '16:40~16:41', 'StarterPlayer의 StarterPlayerScripts에 LocalScript를 추가해 SpringShop으로 이름 짓고 같은 PASS_ID를 넣는다. 패스를 만든 제작자 계정은 이미 소유한 것으로 조회되어 일반 Play에서는 구매 창이 뜨지 않는다. 구매 흐름은 15장의 Server & Clients를 인원 1로 실행해 테스트 플레이어 창에서 보여 준다. 스프링에 다가가 E를 누르고, 창의 This is a test purchase 안내를 확인한 뒤 Buy를 누른다. Purchase completed에서 OK를 눌러 창을 닫으면 서버가 지급한다. 다음 두 장의 착용 스크립트까지 넣었다면 E를 다시 눌러 팔에 끼우는 것을 보여 준다.'),
        code=dict(kind='code', language='luau', width=60,
                  label=('StarterPlayerScripts → SpringShop', 'StarterPlayerScripts → SpringShop'),
                  text=(SPRING_SHOP, SPRING_SHOP.replace('내 패스 번호', 'your pass ID')),
                  emphasis=('Triggered', 'HasSpring', 'PromptGamePassPurchase')),
        sources=['R-MONETIZATION-PASSES', 'R-PROXIMITY-PROMPT', 'R-PROXIMITY-PROMPT-CLASS', 'R-CLIENT-SERVER-VALIDATION'],
        review='공식 구매 창 호출과 ProximityPrompt.Triggered·기본 키 E를 대조했다. Day4의 Studio Play에서 미소유 상태를 임시로 만들어 E를 눌렀을 때 구매 창이 열리는 것을 확인했다(제작자 계정이라 이미 보유 문구 표시). 실제 미소유 계정의 테스트 구매는 이전 코드로만 확인했다.',
    ),
    lecture_slide(
        'spring-pass-equip',
        ('팔에 끼우는 스프링', 'Wear the Spring on the Arm'),
        ('스프링 복사본을 팔 액세서리로 만들기', 'Turn a copy of the spring into an accessory'),
        points(
            (('스크립트 위치', 'Where it goes'), ('ServerScriptService → Script', 'ServerScriptService → Script')),
            (('액세서리 만들기', 'Build it'), ('스프링 복사본 → Accessory의 Handle', 'A copy of the spring as the Handle')),
            (('팔에 맞추기', 'Aim at the arm'), ('RightShoulderAttachment 복사', 'Copy RightShoulderAttachment')),
            (('착용하기', 'Put it on'), ('AddAccessory → 오른팔에 결합', 'AddAccessory joins it to the arm')),
        ),
        teach('스프링 복사본을 액세서리로 만들면 손에 드는 대신 팔에 끼울 수 있다.',
              '16:41~16:42', 'ServerScriptService에 Script를 추가해 SpringEquip으로 이름 짓는다. 이 장의 코드는 앞부분이며 다음 장의 코드를 같은 Script 아래에 이어 붙인다. Handle 안의 Attachment와 캐릭터의 Attachment 이름이 같으면 그 부위에 결합한다. 팔의 부착점을 그대로 복사하면 스프링이 팔을 감싼다. 크기 1.4 × 1.1 × 1.4는 수업에서 정한 값이며 아바타 비율에 따라 Roblox가 함께 키울 수 있으니 어색하면 조절한다. 다른 플레이어에게도 보이도록 서버에서 만든다.'),
        code=dict(kind='code', language='luau', width=60,
                  label=('ServerScriptService → SpringEquip ①', 'ServerScriptService → SpringEquip 1'),
                  text=(SPRING_WEAR, SPRING_WEAR.replace('팔에 액세서리 끼우기', 'put the accessory on')
                        .replace('복사본의 프롬프트 제거', 'drop the copied prompt')
                        .replace('팔 둘레에 맞춤', 'fit around the arm')
                        .replace('같은 이름끼리 결합', 'matching names join')),
                  emphasis=('Handle', 'RightShoulderAttachment', 'AddAccessory')),
        sources=['R-ACCESSORY', 'R-HUMANOID-ADDACCESSORY', 'R-ACCESSORY-POINTS', 'R-CLIENT-SERVER'],
        review='공식 Accessory와 Humanoid:AddAccessory의 같은 이름 Attachment 결합, 어깨 부착점 이름, 서버 복제를 대조했다. Day4의 Studio Play에서 제작자 계정으로 스프링이 오른팔에 끼워지는 것을 화면으로 확인했다. 다른 플레이어 화면의 표시는 확인하지 않았다.',
    ),
    lecture_slide(
        'spring-pass-hotbar',
        ('핫바로 착용·해제', 'Equip from the Hotbar'),
        ('E로 핫바에 담고 숫자키로 켜고 끄기', 'E adds it; a number key toggles it'),
        points(
            (('이어 붙이기', 'Append'), ('같은 SpringEquip 아래에 입력', 'Type it below in SpringEquip')),
            (('핫바 칸', 'Hotbar slot'), ('손잡이 없는 Tool → Backpack', 'A Tool with no handle in Backpack')),
            (('착용·해제', 'On and off'), ('Equipped 생성 · Unequipped 삭제', 'Equipped adds; Unequipped removes')),
            (('확인 순서', 'Check'), ('E → 1(해제) → 1(착용)', 'E, then 1 (off), then 1 (on)')),
        ),
        teach('착용 아이템을 핫바의 도구로 두면 플레이어가 원할 때 끼고 뺄 수 있다.',
              '16:42~16:43', '앞 장 코드 아래에 이어 붙인다. RequiresHandle을 끄면 손에는 아무것도 들지 않고 핫바 칸만 생긴다. RequiresHandle을 켠 채 Handle이 없으면 Equipped와 Unequipped가 발생하지 않는다. 스프링에서 E를 누르면 핫바에 담기며 바로 착용하고, 핫바의 칸을 누르거나 숫자 1을 누를 때마다 해제와 착용이 바뀐다. 패스가 없으면 핫바에 담기지 않는다. 부활하면 Backpack이 비므로 E를 다시 눌러 받는다.'),
        code=dict(kind='code', language='luau', width=60,
                  label=('ServerScriptService → SpringEquip ②', 'ServerScriptService → SpringEquip 2'),
                  text=(SPRING_HOTBAR, SPRING_HOTBAR.replace('핫바 칸 만들기', 'make the hotbar slot')
                        .replace('손에는 들지 않음', 'nothing in the hand')
                        .replace('-- 착용', '-- on').replace('-- 미착용', '-- off')
                        .replace('"스프링"', '"Spring"')),
                  emphasis=('RequiresHandle', 'Equipped', 'Unequipped', 'EquipTool')),
        sources=['R-TOOL-HOTBAR', 'R-HUMANOID-EQUIP', 'R-PROXIMITY-PROMPT-CLASS'],
        review='공식 Tool의 핫바 표시·RequiresHandle·Equipped·Unequipped와 Humanoid:EquipTool, ProximityPrompt.Triggered의 Player 전달을 대조했다. Day4의 Studio Play에서 E 착용, 숫자 1로 해제·재착용, E 재착용을 확인했고 핫바에 스프링 칸이 표시됐다.',
    ),
    lecture_slide(
        'spring-pass-boost',
        ('착용 중 최대 능력치', 'Max Stats While Worn'),
        ('팔에 스프링이 있으면 점프·속도 최대', 'Top jump and speed with the spring on'),
        points(
            (('고칠 곳', 'Where it goes'), ('ServerScriptService → UpgradeServer', 'ServerScriptService → UpgradeServer')),
            (('착용 중', 'While worn'), ('점프 높이 13 · 이동 속도 28', 'Jump height 13, walk speed 28')),
            (('해제하면', 'Taken off'), ('상점에서 산 단계로 복귀', 'Back to the bought levels')),
            (('다시 계산', 'Recalculate'), ('끼우거나 뺄 때 · 강화할 때', 'On wear, removal, or upgrade')),
        ),
        teach('팔에 스프링을 끼운 동안만 최대 능력치를 주면 착용과 해제의 차이를 바로 느낄 수 있다.',
              '16:43~16:44', '새 Script를 만들지 않고 1교시에 고친 UpgradeServer를 연다. applyStats에 ArmSpring 확인 네 줄을 더하고, CharacterAdded 안에 ChildAdded·ChildRemoved 두 줄을 더한다. 팔에 ArmSpring이 있으면 3일차 GameConfig 표의 마지막 값인 점프 13, 속도 28을 쓴다. 캐릭터에 무엇이 붙거나 빠질 때마다 다시 계산하므로 착용·해제가 바로 반영되고, 착용 중에 강화를 사도 최대치가 유지된다. 점프와 속도를 이 스크립트 한 곳에서만 정하므로 다른 스크립트와 값을 서로 덮어쓰지 않는다. 이 값은 코인 강화로도 도달할 수 있으므로 공정한 상품 설계 장에서 이어 이야기한다.'),
        code=dict(kind='code', language='luau', width=60,
                  label=('ServerScriptService → UpgradeServer · 스프링 부분', 'ServerScriptService → UpgradeServer · spring lines'),
                  text=(SPRING_BOOST, SPRING_BOOST.replace('표의 몇 번째 값', 'index in the table')
                        .replace('착용 중: 최고 값', 'worn: top value')
                        .replace('스프링을 끼우거나', 'spring put on')
                        .replace('빼면 다시 계산', 'or off: recalculate')),
                  emphasis=('ArmSpring', 'JumpHeight', 'WalkSpeed', 'ChildAdded', 'ChildRemoved')),
        sources=['R-HUMANOID-MOVEMENT', 'R-CHILD-EVENTS', 'R-RECORDS-ATTRIBUTES'],
        review='공식 JumpHeight·WalkSpeed, ChildAdded·ChildRemoved, Attribute 읽기를 대조했다. 최대치는 이 수업 GameConfig의 설계값이다. Day4의 Studio Play에서 E 착용 시 13·28, 숫자 1로 해제하면 산 단계 값, 착용 중 점프 강화를 사도 13·28 유지, 착용한 채 쓰러진 뒤 부활하면 산 단계 값으로 돌아오는 것을 확인했다.',
    ),
    lecture_slide(
        'immersive-ad-billboard',
        ('게임 속 광고판', 'In-Game Ad Billboard'),
        ('Part에 AdGui를 넣어 광고 자리 만들기', 'Add an AdGui to a part to create an ad space'),
        points(
            (('판 만들기', 'Make the board'), ('Block Part · 8×4.5 ~ 32×18 studs', 'Block part from 8×4.5 to 32×18 studs')),
            (('AdGui 넣기', 'Insert AdGui'), ('Explorer에서 Part의 + → AdGui', 'In Explorer, the part’s + → AdGui')),
            (('면 고르고 게시', 'Face, then publish'), ('Face로 보이는 면 지정 → File → Publish', 'Set Face, then File → Publish')),
            (('광고 송출 조건', 'Serving conditions'), ('공개 게임 · 월 방문자 2,000명 · 본인 인증', 'Public game, 2,000 monthly visitors, ID check')),
        ),
        teach('게임 안의 판에 AdGui를 넣으면 광고 자리가 되지만, 자격을 갖춘 게임에만 광고가 송출된다.',
              '16:44~16:48', '로비의 빈 벽에 Part를 하나 만들어 순서를 보여 준다. 판은 Workspace에 두고 같은 면에 다른 AdGui나 SurfaceGui를 겹치지 않으며 앞을 가리지 않는다. 영상 광고도 받으려면 AdGui의 EnableVideoAds를 켠다. 송출 조건은 공개 게임, 만 13세 이상, 계정 본인 인증과 2단계 인증, 심사를 통과한 콘텐츠 설문, 월 순 방문자 2,000명 등이다. 조건을 채워도 광고 송출이 보장되지는 않는다. 방금 만든 수업 게임에는 광고가 나오지 않고 대체 이미지가 보이는 것이 정상이다. 광고를 늘리려고 클릭이나 노출을 부풀리면 제재 대상이다.',
              images=(GUIDE_ASSET + 'monetization/immersive-ads/ImageAds-Sample.jpg',)),
        image=shots(snap('s04-ad-billboard.jpg', ('이미지 광고가 표시되는 광고판', 'A billboard showing an image ad'),
                         ('16 대 9 이미지 광고 자리를 보여 주는 공식 예시 광고판', 'Official example billboard with a 16:9 image ad space'), existing=True)),
        sources=['R-ADS-IMMERSIVE'],
        review='공식 Immersive ads의 Billboards 삽입 절차, 크기 범위, 게시자 자격을 대조했다. Studio 삽입과 실제 광고 송출은 실행 검증하지 않았다.',
    ),
    lecture_slide(
        'rewarded-video-ad',
        ('보상형 영상 광고', 'Rewarded Video Ads'),
        ('원할 때 영상을 보고 받는 게임 속 보상', 'Players opt in to a video and earn an item'),
        points(
            (('보상 상품 만들기', 'Create the reward'), ('보상은 개발자 상품 · 예: 코인 묶음', 'A developer product, such as a coin pack')),
            (('광고 켜기', 'Turn serving on'), ('Monetization → Ads → Settings', 'Monetization → Ads → Settings')),
            (('버튼으로 재생', 'Play from a button'), ('ShowRewardedVideoAdAsync 서버 호출', 'Server calls ShowRewardedVideoAdAsync')),
            (('시청 후 지급', 'Grant after viewing'), ('ProcessReceipt에서 지급 · 시청 강요 금지', 'Grant in ProcessReceipt; never force viewing')),
        ),
        teach('이용자가 버튼을 눌러 영상을 끝까지 보면 약속한 개발자 상품을 지급하고 게임은 광고 수익을 얻는다.',
              '16:48~16:52', '대시보드에서 게임을 고르고 Monetization → Ads → Settings의 Rewarded Video Serving enabled를 켠 뒤 보상 상품을 선택하는 순서를 보여 준다. 게임에서는 클라이언트가 GetAdAvailabilityNowAsync로 재생 가능 여부를 확인해 버튼을 보이고, 서버가 CreateAdRewardFromDevProductId와 ShowRewardedVideoAdAsync를 호출한다. 지급은 ProcessReceipt에서 한다. 버튼에는 무엇을 받는지 적고, 무작위 보상이나 Robux 지급은 할 수 없다. 자격은 공개 게임, 만 13세 이상, 본인 인증과 2단계 인증, 월 순 방문자 2,000명 등이다. 수업 게임은 자격이 없으므로 코드 작성 실습은 하지 않고 전체 예제는 참고 자료에서 확인한다.',
              images=(GUIDE_ASSET + 'promotion/ads-manager/EnableRewardedVideoAdsCreatorHub.png',)),
        image=shots(snap('s04-ad-rewarded.jpg', ('대시보드의 보상형 광고 켜기', 'Enable rewarded video in the dashboard'),
                         ('Ads Settings의 Rewarded Video Serving enabled 스위치', 'Serving enabled toggle under Rewarded Video in Ads Settings'), existing=True)),
        sources=['R-ADS-REWARDED'],
        review='공식 Rewarded video ads의 설정 경로, API 흐름, ProcessReceipt 지급, 자격과 보상 제한을 대조했다. 광고 재생은 실행 검증하지 않았다.',
    ),
    lecture_slide(
        'ethical-monetization',
        ('공정한 판매 상품 설계', 'Fair Product Design'),
        ('결제하지 않아도 완주할 수 있는 타워 설계', 'A tower players can finish without paying'),
        points(
            (('구매 전 확인', 'Check before purchase'), ('가격·효과·사용 기간의 명확한 안내', 'Show the price, effect, and duration clearly')),
            (('무료로 완주', 'Finish without paying'), ('결제 없이 같은 목표에 도전 가능한지 확인', 'Check that non-payers can attempt the same goal')),
            (('강요 없는 선택', 'A meaningful choice'), ('거절 후에도 계속 플레이 가능한 흐름', 'Keep the game playable after declining')),
        ),
        teach('팔 수 있는 상품을 고르는 일과 필요하지 않은 구매를 유도하지 않는 일은 함께 설계해야 한다.',
              '16:52~16:55', '두 카드에서 같은 스프링가 어떻게 다르게 소개되는지 살펴본다. 어떤 조건이 플레이에 불편을 주는지 한 가지씩 말하고, 무료 계정이 마지막 발판까지 갈 수 있는지 확인하는 방법을 질문한다. 투명한 안내는 Roblox 공식 지침, 무료 완주 보장은 이 수업의 자체 기준이다. 그 뒤 5분 휴식.',
              images=('수업용 대비 도식 · 아래 공식 Monetization 지침을 타워 사례로 각색',), design=True),
        image=dict(
            kind='scenario-pair',
            items=[
                dict(label=('바꿀 설계', 'Needs revision'), title=('도전 중 반복 노출', 'Repeated interruptions'),
                     scenario=('넘어질 때마다 결제 창 · 스프링 지속 기간 미안내', 'A prompt after each fall, with no duration for the spring pass')),
                dict(label=('권장 수업 예시', 'Course example'), title=('선택해서 쓰는 스프링', 'An optional spring'),
                     scenario=('스프링 영구 사용권 · 닫아도 도전 계속', 'Permanent spring access; closing the prompt keeps the run going')),
            ],
            caption=('타워 수업 예시 · 실제 판매 화면 아님', 'Tower class examples · Not a live shop'),
        ),
        sources=['R-MONETIZATION-GUIDELINES', 'R-MONETIZATION-PASSES'],
        review='공식 지침의 투명한 상품 제시와 불필요한 구매 압박을 수업 사례로 연결했다. 사례 카드와 무료 완주 기준은 교육 설계다.',
    ),
]


THIRD_HOUR = [
    dict(
        chapter(3, TOPICS[2], [
            ('유입·재방문·결제·오류를 읽는 방법', 'Read acquisition, return, sales, and error data'),
            ('지표로 개선점 찾기와 새 버전 운영', 'Choose improvements and manage updates'),
            ('이벤트·추천·홍보·친구 초대', 'Events, discovery, promotion, and invites'),
        ]),
        note=teach('공개 후에는 수치에서 문제 후보를 찾고, 작은 변경을 반영한 뒤 다시 확인하는 순서가 필요하다.',
                   '17:00~17:02', '완주가 어려웠다는 친구의 한마디에서 시작한다. 지표로 어느 구간을 의심할 수 있는지, 코드가 아니라 운영 도구로 할 일은 무엇인지 연결한다.', design=True),
    ),
    lecture_slide(
        'live-growth-loop',
        ('공개 후 운영 질문', 'Questions After Release'),
        ('게임 하나를 고른 뒤 확인할 네 가지 질문', 'Four questions to ask after selecting a game'),
        comparison(
            (('질문', 'Question'), ('볼 곳', 'Where to look')),
            (('어디서 왔나?', 'Where did players come from?'), ('유입 · Acquisition', 'Acquisition')),
            (('다시 왔나?', 'Did they return?'), ('재방문 · Retention', 'Retention')),
            (('무엇을 구매했나?', 'What sold?'), ('수익화 · Monetization', 'Monetization')),
            (('업데이트 후 문제가 있나?', 'Did errors follow the update?'), ('오류 보고서 · Error Report', 'Error Report')),
        ),
        teach('지표 이름을 외우기 전에 답하고 싶은 운영 질문을 정하면 어떤 메뉴가 필요한지 알 수 있다.',
              '17:02~17:06', 'Analytics Home의 게임 목록에서 프로젝트를 고르는 모습을 보여 준다. 화면은 Roblox 문서에 있는 예시다. 유입·재방문·결제는 이용 행동, Error Report는 실행 오류와 경고에 대한 도구다. 이 네 줄을 대시보드의 공식 탭 분류나 필수 지표 목록으로 소개하지 않는다.',
              images=(GUIDE_ASSET + 'analytics/overview/watchlist.png (게임 목록 발췌)',)),
        image=shots(snap('analytics-home', ('먼저 확인할 게임 선택', 'Choose a game to examine'),
                         ('Analytics Home 게임 목록의 공식 예시', 'Official Analytics Home watchlist example'))),
        sources=['R-ANALYTICS-HOME', 'R-ANALYTICS-DASHBOARD', 'R-ANALYTICS-ACQUISITION',
                 'R-ANALYTICS-RETENTION', 'R-ANALYTICS-SALES-METRICS', 'R-ANALYTICS-ERROR-REPORT'],
        review='공식 도구의 기능을 네 가지 수업 질문으로 묶었다. Monetization은 수익화 개요와 판매 데이터를 구분해 볼 수 있는 영역이다.',
    ),
    lecture_slide(
        'analytics-kpis',
        ('핵심 지표 읽기', 'Read Key Dashboard Metrics'),
        ('집계 기간과 비교 대상부터 확인하는 지표 읽기', 'Start with the date range and the group being compared'),
        points(
            (('유입', 'Acquisition'), ('홈·검색 등 경로별 플레이 시작 비교', 'Compare plays from Home, Search, and other sources')),
            (('재방문', 'Retention'), ('첫 플레이 다음 날 돌아온 신규 이용자 비율', 'Share of new players who return the next day')),
            (('결제 전환', 'Payer conversion'), ('집계 대상 중 결제한 이용자의 비율', 'Share of the measured players who made a purchase')),
            (('오류', 'Errors'), ('같은 기간에 늘어난 오류와 영향받은 장소 확인', 'Find error spikes and affected places in the same period')),
        ),
        teach('숫자는 누구를 어떤 기간에 집계했는지 파악한 다음 비교해야 한다.',
              '17:06~17:12', '왼쪽 차트는 공식 재방문 예시다. 100명이 처음 플레이하고 다음 날 24명이 돌아왔다면 1일 재방문율은 24%다. 이 숫자는 설명용이며 화면 속 수치나 수업 결과가 아니다. Error Report에서는 같은 기간과 장소를 고른 뒤 경고와 오류를 구분한다. 전체 KPI의 공식 자격은 일일 활성 사용자 10명 초과와 플레이 시간 10시간을 7일 연속 충족하는 것이고, 소유자는 이메일 인증·2단계 인증 및 활성화를 확인한다. 조건을 충족하지 않은 신작은 공식 예시로 읽기 실습을 한다.',
              images=(GUIDE_ASSET + 'analytics/retention/AnalyticsRetentionChart.png (상단 그래프 발췌)', GUIDE_ASSET + 'analytics/error-report/error-report-table.png')),
        image=shots(
            snap('retention', ('재방문 그래프 · 시작일 기준', 'Retention chart · First play date'), ('처음 플레이한 날짜별 재방문 그래프 공식 예시', 'Official retention chart grouped by initial play date')),
            snap('error-table', ('오류 목록 · 기간과 장소 확인', 'Error list · Check date and place'), ('Creator Dashboard에 기록된 오류 및 경고 목록의 공식 예시', 'Official Creator Dashboard list of errors and warnings')),
            mode='stacked',
        ),
        sources=['R-ANALYTICS-DASHBOARD', 'R-ANALYTICS-ACQUISITION', 'R-ANALYTICS-RETENTION',
                 'R-ANALYTICS-SALES-METRICS', 'R-ANALYTICS-ERROR-REPORT'],
        review='공식 재방문 집계 단위, 결제 전환, 오류 필터를 대조했다. 전체 KPI 활성화 요건과 예시 계산은 강사 노트에 기록했다.',
    ),
    lecture_slide(
        'funnel-event-code',
        ('퍼널 이벤트 붙이기', 'Add Funnel Events'),
        ('입장 → 첫 체크포인트 → 완주를 서버에서 기록', 'Log join, first checkpoint, and finish on the server'),
        points(
            (('스크립트 위치', 'Where it goes'), ('ServerScriptService → Script', 'ServerScriptService → Script')),
            (('기록 함수', 'Logging call'), ('플레이어 · 단계 번호 · 단계 이름', 'Player, step number, step name')),
            (('연결할 부품', 'Parts to watch'), ('3일차 TowerCheckpoints의 CP1·Finish', 'CP1 and Finish in Day 3 TowerCheckpoints')),
            (('반복 접촉 차단', 'Stop repeats'), ('Attribute로 접속당 한 번만 전송', 'An Attribute sends once per visit')),
        ),
        teach('단계를 통과하는 순간 서버에서 AnalyticsService를 호출해야 대시보드의 퍼널에 데이터가 쌓인다.',
              '17:12~17:17', 'Explorer에서 ServerScriptService에 Script를 추가하고 이름을 TowerFunnel로 바꾼 뒤 코드를 붙여 넣는다. 부품 이름이 3일차와 다르면 CP1과 Finish를 자기 이름으로 바꾼다. LogOnboardingFunnelStepEvent는 처음 시작하는 과정처럼 이용자당 한 번 보는 퍼널용이며 단계 번호는 1부터 순서대로 붙인다. 뒤 단계를 기록하면 건너뛴 앞 단계도 통과한 것으로 집계된다. 상점처럼 반복되는 과정은 LogFunnelStepEvent를 사용한다. 클라이언트와 Studio에서는 이벤트가 전송되지 않으므로 다음 장에서 게시 후 확인한다.', design=True),
        code=dict(kind='code', language='luau', width=58,
                  label=('ServerScriptService → TowerFunnel', 'ServerScriptService → TowerFunnel'),
                  text=(TOWER_FUNNEL, TOWER_FUNNEL.replace('접속당 한 번', 'once per visit')),
                  emphasis=('LogOnboardingFunnelStepEvent', 'CP1', 'Finish')),
        sources=['R-ANALYTICS-FUNNEL', 'R-ANALYTICS-FUNNEL-API'],
        review='공식 Funnel events의 서버 전용·일회성 퍼널 호출과 API 서명을 대조했다. 모의 서비스로 세 단계가 한 번씩만 기록되는 것을 확인했다. 게시 게임의 실제 수집은 검증하지 않았다.',
    ),
    lecture_slide(
        'funnel-event-check',
        ('이벤트 수집 확인', 'Check Event Collection'),
        ('게시한 게임에서 플레이한 뒤 대시보드 확인', 'Play the published game, then check the dashboard'),
        points(
            (('게시', 'Publish'), ('File → Publish · Studio Play는 미전송', 'File → Publish; Studio Play sends nothing')),
            (('실제 접속', 'Play live'), ('Roblox에서 입장 → CP1 → 완주', 'Join in Roblox, reach CP1, then finish')),
            (('바로 확인', 'Check now'), ('Analytics → Funnel → View Events', 'Analytics → Funnel → View Events')),
            (('그래프 확인', 'Check the chart'), ('퍼널 그래프는 보통 24시간 뒤 표시', 'The funnel chart usually takes 24 hours')),
        ),
        teach('퍼널 그래프는 늦게 나타나므로 당일에는 View Events의 최근 이벤트 목록으로 연결을 확인한다.',
              '17:17~17:19', '게시한 게임을 Roblox 앱에서 열어 첫 체크포인트를 밟고 완주한다. 대시보드에서 게임을 고르고 Analytics의 Funnel 페이지 위쪽 View Events를 누른 뒤 새로고침한다. 이벤트가 없으면 게시 여부, 스크립트 위치, 부품 이름, Error Report를 차례로 확인한다. 그림은 Economy 페이지의 공식 예시라 목록의 이벤트 종류가 다르며, Funnel 페이지에서도 같은 View Events 버튼을 쓴다. Funnel 페이지는 게임이 퍼널 이벤트를 보내기 시작한 뒤 열리므로 수업 전에 시연용 게임에서 한 번 보내 둔다.',
              images=(GUIDE_ASSET + 'analytics/event-types/Event-Tracking.png',)),
        image=shots(snap('s04-funnel-view-events.jpg', ('View Events의 최근 이벤트 목록', 'Recent events in View Events'),
                         ('이벤트 종류와 사용자 ID가 나열된 View Events 공식 예시', 'Official View Events list with event types and user IDs'), existing=True)),
        sources=['R-ANALYTICS-EVENT-CHECK', 'R-ANALYTICS-FUNNEL'],
        review='공식 Validate your event tracking의 View Events 경로와 24시간 지연, Studio 미전송 조건을 대조했다. 수업 게임으로 확인한 화면은 아니다.',
    ),
    lecture_slide(
        'metric-diagnosis',
        ('지표로 개선점 찾기', 'Use Metrics to Choose an Improvement'),
        ('이용자가 많이 떠난 단계에서 한 번에 한 가지 변경', 'Change one thing at the step where many players leave'),
        points(
            (('단계 나누기', 'Define the steps'), ('수업 타워: 입장 → 첫 발판 → 완주', 'Class tower: join → first platform → finish')),
            (('원인 가설 세우기', 'Form a hypothesis'), ('첫 발판 도달이 적다면 길 안내를 현장에서 확인', 'If few reach the first platform, check the route markers in play')),
            (('변경 효과 비교', 'Compare after one change'), ('안내 표지 하나 변경 · 비슷한 조건에서 다시 비교', 'Change one sign, then compare under similar conditions')),
        ),
        teach('퍼널에서 많이 이탈하는 지점은 조사 시작점이며 그것만으로 원인을 확정할 수 없다.',
              '17:19~17:23', '공식 식물 게임에서 농장 입장과 씨앗 심기 사이에 이용자가 많이 줄어든 두 줄을 찾는다. 타워에서는 첫 발판을 찾기 어렵다는 가설을 세운 뒤 직접 관찰한다. 첫 발판 간격이 문제인지, 가는 방향을 모르는 것인지 분리해 본다. 시연 데이터는 실제 게임의 결과가 아니다. 타워의 세 단계 데이터는 앞의 두 장에서 붙인 이벤트로 모은다.',
              images=(GUIDE_ASSET + 'analytics/event-types/Plant-Game-Funnel.png (단계와 이탈률 발췌)',), design=True),
        image=shots(snap('funnel', ('공식 예시 · 농장 입장 → 씨앗 심기', 'Official example · Enter farm → plant seed'),
                         ('농장 입장과 씨앗 심기 사이에 이탈이 생긴 공식 퍼널 화면', 'Official funnel showing drop-off from entering the farm to planting a seed'))),
        layout='visual',
        sources=['R-ANALYTICS-FUNNEL', 'R-ANALYTICS-RETENTION'],
        review='공식 Plant Game 차트를 이탈 위치 읽기에 사용했다. 타워의 단계·가설·변경 대조는 교육 설계다.',
    ),
    lecture_slide(
        'safe-updates-migration',
        ('새 버전과 서버 재시작', 'New Versions and Server Restarts'),
        ('버전 게시와 접속 중인 서버를 교체하는 동작의 구분', 'Publishing a version is separate from replacing running servers'),
        points(
            (('버전 기록 확인', 'Check version history'), ('Studio → Window → Version History에서 게시 확인', 'Studio → Window → Version History to confirm publish')),
            (('구버전만 재시작', 'Target outdated servers'), ('대시보드 → Configurations → Server management', 'Dashboard → Configurations → Server management')),
            (('영향·결과 점검', 'Check impact and results'), ('장소·대상 서버 확인 후 새 버전에서 변경점 확인', 'Confirm affected places and servers, then test the new version')),
        ),
        teach('새 버전이 올라갔다고 기존 서버가 즉시 바뀌지는 않으므로 게시 확인과 서버 전환을 분리한다.',
              '17:23~17:27', 'Studio에서 File > Publish to Roblox로 게시한 버전 기록을 확인하고, 대시보드에서는 장소 선택 → Restart Servers → Restart only servers with outdated versions를 확인한다. 필요하면 Delay server restart를 사용할 수 있지만 이용자가 일시적으로 끊길 수 있다. 재시작하지 않으면 기존 서버는 플레이어가 나갈 때까지 구버전을 계속 제공할 수 있다. 바로 이전 버전을 복원해도 자동으로 게시되는 것은 아니다. 두 캡처는 다른 공식 예시이며, 수업은 확인 창까지 시연하고 실제 운영 서버의 재시작을 요구하지 않는다.',
              images=(GUIDE_ASSET + 'studio/general/Version-History.png (상단 발췌)',
                      'https://devforum.roblox.com/t/introducing-server-management/3941907 (Roblox 발표의 Confirm Server Restart 화면 발췌)')),
        image=shots(
            snap('version-history', ('Studio 게시 버전 기록', 'Studio version history'), ('Studio Version History에서 Published 항목이 보이는 예시', 'Official Studio Version History with published entries')),
            snap('restart', ('대시보드 재시작 확인 창', 'Dashboard restart confirmation'), ('구버전만 재시작 및 지연 항목이 포함된 공식 확인 창 예시', 'Official confirmation with outdated-only and delay options')),
            mode='stacked',
        ),
        sources=['R-PUBLISH-VERSION', 'R-PUBLISH-UPDATES'],
        review='현행 Server management 가이드에 맞췄다. Studio 기록과 운영 재시작의 차이를 가르치며, 무중단을 보장하지 않는다.',
    ),
    lecture_slide(
        'events-community-liveops',
        ('이벤트와 업데이트 공지', 'Events and Update Announcements'),
        ('열리는 시간을 미리 알리는 이벤트와 변경 소식의 차이', 'A scheduled event is different from an announcement about changes'),
        points(
            (('이벤트 만들기', 'Create an event'), ('Engagement → Events & Updates → Create Event or Update', 'Engagement → Events & Updates → Create Event or Update')),
            (('일정과 장소', 'Set time and place'), ('타워 경주 일정·입장 장소·공개 범위 지정', 'Set the tower race schedule, place, and visibility')),
            (('커뮤니티 일정', 'Community schedule'), ('그룹 관리자가 만든 이벤트는 그룹 Events에서 확인', 'See events created by a group admin on the group Events tab')),
            (('업데이트 공지', 'Announce an update'), ('예: 수정된 발판 위치를 알림 구독자에게 안내', 'Example: tell opted-in players about moved platforms')),
        ),
        teach('플레이어가 특정 시간에 참여할 일정과 이미 바뀐 내용을 알려 주는 공지를 구분한다.',
              '17:27~17:31', '공식 캡처의 예정 이벤트에서 Notify Me를 찾아 본다. 이 버튼을 누른 사람에게 이벤트가 시작될 때 Roblox 알림이 간다. 이미 시작했다면 Join Event가 표시될 수 있다. 수업 예시인 주말 타워 경주는 가상의 시연이며 Create로 실제 공개하지 않는다. 업데이트 소식은 별도 옵션으로, 이용자가 알림을 구독했을 때 전달된다.',
              images=(GUIDE_ASSET + 'creator-dashboard/Creations-Events-Example.png', GUIDE_ASSET + 'promotion/experience-events/Experience-Page-Promotion.png')),
        image=shots(
            snap('event-card', ('제작자가 등록한 이벤트 카드', 'Published event card'), ('공식 가이드의 이벤트 카드 예시', 'Official event listing example')),
            snap('event-notify', ('플레이어의 알림 신청·참여', 'Player view: notify or join'), ('게임 상세 페이지에 예정 이벤트의 Notify Me와 진행 중 이벤트의 Join Event 표시', 'Game page showing Notify Me for an upcoming event and Join Event for a live event')),
        ),
        sources=['R-EXPERIENCE-EVENTS'],
        review='이벤트와 공지 알림의 대상을 구분하고, 날짜·장소·공개 범위는 이벤트 설정으로 한정했다.',
    ),
    lecture_slide(
        'home-discovery-thumbnails',
        ('홈 추천과 썸네일', 'Home Recommendations and Thumbnails'),
        ('홈 추천용 이미지와 상세 페이지용 이미지의 구분', 'Separate Home recommendation images from game detail images'),
        points(
            (('추천의 순서', 'How recommendation works'), ('플레이할 만한 후보 선정 → 이용자별 순위 결정', 'Select candidate games, then rank them for each player')),
            (('홈용 이미지 준비', 'Prepare Home images'), ('Thumbnails → Home Page에서 16:9 이미지 선택', 'Thumbnails → Home Page for 16:9 images')),
            (('개인화와 확인', 'Personalization'), ('활성 이미지 2장 이상 · 홈 유입에서 결과 확인', 'At least two active images; review Home traffic results')),
        ),
        teach('추천 노출을 약속할 수는 없지만 실제 플레이를 잘 보여 주는 커스텀 이미지를 준비할 수 있다.',
              '17:31~17:35', '기본 썸네일만 쓰는 게임은 홈 추천 노출 대상이 되지 않는다고 공식 문서는 안내한다. 업로드만 하면 추천이 반드시 늘어나는 것은 아니다. 시작 장소의 Home Page 탭에서 활성 이미지를 두 장 이상 설정하고, 세팅 뒤 해당 탭의 Thumbnail Performance 지표를 본다. 22장에서 다룬 Experience Detail Page 탭과 화면 위치가 다르다. 타워의 첫 발판과 정상 도전 장면처럼 실제 서로 다른 플레이 장면을 후보로 고른다.',
              images=(GUIDE_ASSET + 'publishing/experience-metadata/Thumbnail-Home-Page-Tab.png (설정 위치 발췌)',)),
        image=shots(snap('thumbnail-home', ('홈용으로 활성화할 이미지 선택', 'Choose active Home thumbnails'),
                         ('Creator Dashboard의 Home Page 탭과 썸네일 설정 목록이 보이는 공식 예시', 'Official Creator Dashboard Home Page tab with thumbnail settings'))),
        layout='visual',
        sources=['R-HOME-DISCOVERY', 'R-PUBLISH-THUMBNAILS'],
        review='공식 추천의 후보 선정과 순위 결정, 별도 홈용 이미지, 활성 이미지 두 장 이상 조건을 대조했다. 노출이나 결과 개선을 보장하지 않는다.',
    ),
    lecture_slide(
        'ads-manager-external',
        ('광고와 외부 홍보', 'Ads Manager and External Promotion'),
        ('유료 광고 결과와 외부 공유 유입의 구분', 'Separate paid campaign results from traffic from shared links'),
        points(
            (('유료 광고', 'Paid campaigns'), ('Ads Manager에서 목표·예산·16:9 소재 설정', 'Set a goal, budget, and 16:9 creative in Ads Manager')),
            (('결과 읽기', 'Read results'), ('기간을 맞춰 광고 유입 횟수와 플레이당 비용 비교', 'Compare ad-driven plays and cost per play over the same dates')),
            (('외부 공유', 'External sharing'), ('게임 링크 공유 · Roblox 소셜 링크의 자격 확인', 'Share the game URL; check Roblox social link eligibility')),
        ),
        teach('광고에 돈을 쓰는 방법과 링크를 공유하는 방법은 다르며, 광고 결과가 홈 추천 순위를 보장하지 않는다.',
              '17:35~17:40', '캠페인 표에서 Plays와 CPP를 찾는다. CPP는 전체 광고비를 광고로 시작된 플레이로 나눈 값이다. 현행 광고 목표는 문서의 Plays, 제한 제공 Earnings, Qualify for Kids and Select를 참고한다. 이름이나 성과를 외우기보다 목표에 맞는 지표 하나를 고른다. 소셜 링크는 연령 확인 16세 이상·지역 등 조건이 적용되므로 게임 안에 외부 링크를 직접 넣지 않는다. 광고비 결제 없이 예시 리포트 읽기로 실습한다.',
              images=(GUIDE_ASSET + 'promotion/ads-manager/AdsManagerReportingTable.png',)),
        image=shots(snap('ad-table', ('광고 리포트 · Plays와 플레이당 비용(CPP)', 'Ad report · Plays and cost per play (CPP)'),
                         ('공식 Ads Manager 리포트의 캠페인별 행과 성과 열', 'Official Ads Manager report showing campaigns and performance columns'))),
        layout='visual',
        sources=['R-ADS-MANAGER', 'R-ANALYTICS-ACQUISITION', 'R-SOCIAL-LINKS-HELP', 'R-HOME-DISCOVERY', 'R-PUBLISH-DETAIL-LINK'],
        review='현행 Ads Manager 목표·리포트, 광고와 자연 추천의 관계, Roblox 소셜 링크 표시 조건을 공식 원문과 대조했다. 집행 실습이 아니다.',
    ),
    lecture_slide(
        'friend-invite-button',
        ('친구 초대 버튼', 'Friend Invite Button'),
        ('버튼을 눌러 Roblox 초대 창 열기', 'Open the Roblox invite prompt from a button'),
        points(
            (('버튼 만들기', 'Make a button'), ('StarterGui → ScreenGui → TextButton', 'StarterGui → ScreenGui → TextButton')),
            (('스크립트 넣기', 'Add the script'), ('버튼 안에 LocalScript 추가', 'Add a LocalScript inside the button')),
            (('게시 후 확인', 'Publish and check'), ('게임에서 클릭 → 초대 창 확인', 'Click in game and check the prompt')),
        ),
        teach('초대할 수 있는지 먼저 확인한 뒤 초대 창을 열면 플레이어가 게임 안에서 친구를 부를 수 있다.',
              '17:40~17:45', 'Explorer에서 StarterGui에 ScreenGui를 넣고 그 안에 TextButton을 만든다. 버튼 글자는 친구 초대로 바꾸고 화면에서 잘 보이는 곳에 둔다. 버튼에 LocalScript를 추가해 코드를 붙여 넣는다. 플랫폼이나 계정에 따라 초대를 보낼 수 없을 수 있으므로 CanSendGameInviteAsync를 pcall로 감싼다. 게시한 게임에 접속해 초대 창이 열리는지 확인한다.'),
        code=dict(kind='code', language='luau', width=52,
                  label=('TextButton → LocalScript', 'TextButton → LocalScript'),
                  text=(INVITE_BUTTON, INVITE_BUTTON),
                  emphasis=('CanSendGameInviteAsync', 'PromptGameInvite')),
        sources=['R-INVITE-PROMPT'],
        review='공식 Player invite prompts의 확인 후 호출 순서를 따른 LocalScript다. 문법 컴파일만 확인했으며 초대 창은 실행 검증하지 않았다.',
    ),
    lecture_slide(
        'friend-referral-reward',
        ('친구 초대 보상', 'Friend Referral Reward'),
        ('ServerScriptService에 Script 추가 · 두 사람에게 코인 10', 'Add a server Script · 10 coins for both players'),
        dict(kind='code', language='luau', width=80,
             label=('ServerScriptService → ReferralReward', 'ServerScriptService → ReferralReward'),
             text=(REFERRAL_REWARD, REFERRAL_REWARD_EN),
             emphasis=('ReferredByPlayerId', 'DataLoaded', 'UpdateAsync')),
        teach('초대로 들어온 사람의 입장 정보에서 초대자를 확인하면 두 사람에게 보상을 한 번 지급할 수 있다.',
              '17:45~17:52', '3일차 코인과 4일차 DataStoreServer를 그대로 쓴다. 저장 데이터를 불러오기 전에 코인을 더하면 덮어써지므로 DataLoaded를 기다린다. 코인 10과 계정당 1회는 이 수업의 설계다. 이 예제는 초대한 사람이 같은 서버에 있을 때만 두 사람에게 지급한다. 다른 서버에 있거나 나간 경우까지 지급하려면 대기 보상을 저장하는 추가 설계가 필요하다. 지급 기록을 남긴 직후 퇴장하면 보상이 누락될 수 있는 단순 예제다. 부계정 악용도 고려한다. 대시보드 Engagement → Referral Rewards의 Add Reward Details에서 배너를 작성하고 Publish하되 실제 구현과 같은 내용을 적는다. 확인은 게시한 게임에서 다른 계정이 초대를 받아 입장해야 한다.', design=True),
        sources=['R-REFERRAL', 'R-DATASTORE-UPDATEASYNC'],
        review='공식 Friend referral system의 ReferredByPlayerId, 중복 지급 방지, 보상 배너와 UpdateAsync를 대조했다. 모의 서비스로 첫 지급·재지급 차단·초대자 부재·저장 오류를 확인했다. Day4 Studio Play에서 초대 없이 들어오면 ReferredByPlayerId가 nil이고 이전 코드는 GetPlayerByUserId(nil) 오류가 나는 것을 확인해 nil 확인 줄을 더했고, 고친 코드는 오류 없이 끝났다. 실제 초대 입장은 검증하지 않았다.',
    ),
]

NOTE_GROUPS = [
    ('first-hour-notes.md', '4회차 1교시 강사 노트',
     '15:00~16:00 · 출시 준비(첫 게시 · DataStore 영구 저장 · 2인 멀티플레이 검증)', FIRST_HOUR),
    ('second-hour-notes.md', '4회차 2교시 강사 노트',
     '16:00~17:00 · Creator Dashboard 공개 설정과 판매(수익화) 이론', SECOND_HOUR),
    ('third-hour-notes.md', '4회차 3교시 강사 노트',
     '17:00~18:00 · 대시보드 분석 · 운영(LiveOps) · 홍보와 2단계 연결', THIRD_HOUR),
]

SLIDES = [
    *FIRST_HOUR,
    *SECOND_HOUR,
    *THIRD_HOUR,
]
