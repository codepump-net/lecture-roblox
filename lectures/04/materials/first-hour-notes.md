# 4회차 1교시 강사 노트

15:00~16:00 · 출시 준비(첫 게시 · DataStore 영구 저장 · 2인 멀티플레이 검증) · [강의 슬라이드](../index.html)

## [2장](../index.html#/2) · 출시 준비와 영구 저장

15:00~15:02 · 1교시 도입. 3일차까지 만든 MyTowerDay3.rbxl을 실제 출시 가능한 게임으로 넘기기 위해 영구 저장과 2인 멀티플레이 검증을 순서대로 마무리한다.

## [3장](../index.html#/3) · 3일차 제작 결과의 한계

[맥락] 3일차에 완성한 MyTowerDay3.rbxl은 코어 게임 루프와 상점·연출을 모두 갖추었지만, 로컬 파일 상태에서는 재접속할 때마다 코인과 업그레이드가 초기화되고 혼자서만 테스트할 수 있다는 두 가지 출시 전 한계가 남아 있습니다.

15:02~15:07 · 발표 가이드. 3일차 완성작의 6대 QA 통과 성과를 짚은 뒤, "지금 게임을 껐다 다시 켜면 내 코인과 점프 강화는 어떻게 될까요?"라고 질문하며 영구 저장과 2인 멀티 검증의 필요성을 자연스럽게 꺼낸다.

이미지 출처: 자체 제작 한글 와이드 도식 · MyTowerDay3 로컬 완성작과 MyTowerDay4 출시 준비본 비교
참고 문서(수업 설계): docs/phase-1/session-04-multiplayer-publishing/README.md

## [4장](../index.html#/4) · 영구 저장의 원리

[맥락] 클라우드 영구 저장소인 DataStoreService는 닉네임이 바뀌어도 변하지 않는 Player.UserId를 사물함 번호(Key)로 삼아 코인·클리어·강화 단계를 하나의 테이블 상자(Value)로 보관합니다.

15:07~15:14 · 발표 가이드. 사물함 번호(Key)와 사물함 안 상자(Value) 비유로 설명한다. "닉네임을 바꾸면 내 기록이 사라지지 않을까?"라고 질문하며 변하지 않는 UserId를 키로 쓰는 이유를 짚는다.

이미지 출처: 자체 제작 한글 와이드 도식 · Player.UserId 키와 MyTowerData_v1 데이터 테이블 구조

### 참고 자료
- [R-DATASTORE-BASICS · Data Stores](https://create.roblox.com/docs/cloud-services/data-stores) *(확인일: 2026-12-09 · Enable Studio Access / Accessing a Data Store / Reading and Writing Data / Best Practices)*
- [R-PLAYERS-LIFECYCLE · Players](https://create.roblox.com/docs/reference/engine/classes/Players) *(확인일: 2026-12-09 · Events: PlayerAdded / PlayerRemoving · Player.UserId)*

## [5장](../index.html#/5) · 불러오기와 저장 시점

[맥락] 실제 게임에서는 플레이어가 입장할 때(PlayerAdded) GetAsync로 기록을 꺼내 복원하고, 플레이 중에는 서버 메모리에 임시 보관하다가 퇴장(PlayerRemoving)과 서버 종료(BindToClose) 시 SetAsync로 저장하는 3단계 주기로 영구 저장을 완성합니다.

15:14~15:21 · 발표 가이드. "코인을 1개 먹을 때마다 클라우드에 저장하면 안 되나요?"라는 질문으로 서버 임시 보관의 이유를 설명한다. 입장 시 1회 읽기 → 메모리에서 빠르게 갱신 → 퇴장·종료 시 저장하는 3단계 주기만 깔끔하게 잡는다.

이미지 출처: 자체 제작 한글 와이드 도식 · 입장·플레이·퇴장 3단계 저장 주기

### 참고 자료
- [R-DATASTORE-BASICS · Data Stores](https://create.roblox.com/docs/cloud-services/data-stores) *(확인일: 2026-12-09 · Enable Studio Access / Accessing a Data Store / Reading and Writing Data / Best Practices)*
- [R-PLAYERS-LIFECYCLE · Players](https://create.roblox.com/docs/reference/engine/classes/Players) *(확인일: 2026-12-09 · Events: PlayerAdded / PlayerRemoving · Player.UserId)*
- [R-DATAMODEL-BINDTOCLOSE · DataModel](https://create.roblox.com/docs/reference/engine/classes/DataModel) *(확인일: 2026-12-09 · Methods: BindToClose)*

## [6장](../index.html#/6) · 실습 ① 게시와 API 권한 켜기

[맥락] DataStoreService를 Studio에서 테스트하려면 먼저 File > Publish to Roblox로 게임을 클라우드에 게시하고, Experience Settings > Security에서 Enable Studio Access to API Services를 켜고 저장해야 합니다.

15:21~15:29 · 실습 가이드. 실제 Day4 장소에서 스위치를 켜기 전 실행하면 StudioAccessToApisNotAllowed 경고가 뜨고, 스위치를 켠 뒤에는 정상 초기화된다. 학생들이 1→2→3단계 순서대로 직접 설정하고 Save까지 누르도록 안내한다.

이미지 출처: 자체 제작 한글 와이드 도식 · Studio 첫 게시 및 API 권한 활성화 3단계

### 참고 자료
- [R-PUBLISH-CREATE · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#publish-games) *(확인일: 2026-12-11 · Publish games / Game details)*
- [R-DATASTORE-BASICS · Data Stores](https://create.roblox.com/docs/cloud-services/data-stores) *(확인일: 2026-12-09 · Enable Studio Access / Accessing a Data Store / Reading and Writing Data / Best Practices)*

## [7장](../index.html#/7) · DataStore 불러오기 코드

[맥락] DataStoreServer의 불러오기 함수(loadData)는 PlayerAdded 시점에 Player_UserId 키로 GetAsync를 호출해 코인·클리어·강화 단계를 복원하고, 성공 시에만 DataLoaded 속성을 true로 기록합니다.

15:29~15:33 · 코드 해설 ① 불러오기. 가장 먼저 ★ pcall을 강조한다. 클라우드 통신은 언제든 일시적 오류가 날 수 있으므로 반드시 pcall(function() ... end)로 감싸야 게임 전체가 멈추지 않는다. pcall이 실패하면 원본은 warn으로 Output에 남기고 DataLoaded를 켜지 않은 채 끝난다. 성공하고 기존 데이터(data)가 있으면 leaderstats와 속성(JumpLv·SpeedLv)에 복원하고, 처음 온 플레이어는 0에서 시작한다. 마지막 줄의 DataLoaded = true가 핵심 안전장치다. 원본은 이 스크립트보다 먼저 들어온 플레이어도 Players:GetPlayers()와 task.spawn으로 같은 함수에 넘겨 불러온다. 전체 원본은 lectures/04/materials/scripts/DataStoreServer.server.lua다.

### 참고 자료
- [R-DATASTORE-BASICS · Data Stores](https://create.roblox.com/docs/cloud-services/data-stores) *(확인일: 2026-12-09 · Enable Studio Access / Accessing a Data Store / Reading and Writing Data / Best Practices)*
- [R-LUAU-PCALL · Lua Globals — pcall](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals) *(확인일: 2026-12-09 · pcall)*
- [R-PLAYERS-LIFECYCLE · Players](https://create.roblox.com/docs/reference/engine/classes/Players) *(확인일: 2026-12-09 · Events: PlayerAdded / PlayerRemoving · Player.UserId)*

## [8장](../index.html#/8) · DataStore 저장 코드

[맥락] DataStoreServer의 저장 함수(saveData)는 DataLoaded가 true인 플레이어의 코인·클리어·강화 단계를 하나의 payload 테이블로 묶어 pcall 안에서 SetAsync로 기록하며, PlayerRemoving과 game:BindToClose 두 이벤트에 연결해 저장 누락을 막습니다.

15:33~15:37 · 코드 해설 ② 저장하기. 첫 줄의 if not DataLoaded then return end가 왜 중요한지 짚고, 저장(SetAsync) 역시 반드시 ★ pcall로 감싸야 함을 다시 강조한다. 일반 퇴장은 PlayerRemoving, 서버 종료나 Studio Stop은 BindToClose가 챙겨 준다. 원본은 pcall의 결과를 ok, err로 받아 Output에 [DataStore] 저장 완료 또는 저장 실패를 남기며, 10장 실습에서 이 로그를 확인한다.

### 참고 자료
- [R-DATASTORE-BASICS · Data Stores](https://create.roblox.com/docs/cloud-services/data-stores) *(확인일: 2026-12-09 · Enable Studio Access / Accessing a Data Store / Reading and Writing Data / Best Practices)*
- [R-LUAU-PCALL · Lua Globals — pcall](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals) *(확인일: 2026-12-09 · pcall)*
- [R-PLAYERS-LIFECYCLE · Players](https://create.roblox.com/docs/reference/engine/classes/Players) *(확인일: 2026-12-09 · Events: PlayerAdded / PlayerRemoving · Player.UserId)*
- [R-DATAMODEL-BINDTOCLOSE · DataModel](https://create.roblox.com/docs/reference/engine/classes/DataModel) *(확인일: 2026-12-09 · Methods: BindToClose)*

## [9장](../index.html#/9) · 강화 단계 속성 연동

[맥락] 3일차 UpgradeServer의 local levels 테이블은 다른 스크립트에서 접근할 수 없으므로, JumpLv와 SpeedLv를 Player의 Attribute로 옮겨 DataStoreServer와 공유하고 복원 즉시 캐릭터 점프 높이와 이동 속도에 반영합니다.

15:34~15:39 · 코드 해설. "왜 DataStoreServer 하나만 추가하면 안 되고 UpgradeServer도 같이 고칠까요?"를 질문한다. 스크립트 안의 local 변수는 남의 방에 잠겨 있는 셈이라, 누구나 볼 수 있는 Player의 이름표(Attribute)로 꺼내 두면 DataStoreServer가 복원하자마자 UpgradeServer가 감지해 점프 높이를 9로 올려 준다.

### 참고 자료
- [R-RECORDS-ATTRIBUTES · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-02 · Methods: Instance:GetAttribute / Instance:SetAttribute)*
- [R-HUMANOID-MOVEMENT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-09 · Properties: WalkSpeed / UseJumpPower / JumpHeight)*

## [10장](../index.html#/10) · 실습 ② 저장 구현과 재접속 검증

[맥락] ServerScriptService에 DataStoreServer를 추가하고 UpgradeServer와 JumpLv·SpeedLv 속성을 연동한 뒤, Play에서 코인을 얻고 점프를 강화한 다음 Stop과 재실행을 거쳐 데이터와 점프 높이가 그대로 복원되는지 실제 화면과 Output 로그로 검증합니다.

15:29~15:42 · 실습 가이드. 왼쪽 스크린샷은 실제 Day4(132739577354671) 장소에서 Coins=20·Clears=3·JumpLv=1 저장 후 재접속해 스폰 지점에서 COINS 20과 JumpHeight=9가 자동 복원된 화면이다. Output에서 [DataStore] 저장 완료 → [DataStore] 불러오기 완료 순서를 함께 확인한다. 3일차 HudClient는 Clears 값이 바뀌면 완주 효과음을 내므로, 저장값을 불러오는 접속 순간에도 소리가 난다. FinishServer의 stats.Clears.Value += 1 아래에 player:SetAttribute("Finished", (player:GetAttribute("Finished") or 0) + 1)를 넣고, HudClient의 clears.Changed:Connect를 player:GetAttributeChangedSignal("Finished"):Connect로 바꾸고, 더 쓰지 않는 local clears 줄은 지운다. Finished는 저장하지 않는 값이라 완주할 때만 소리가 난다. 4일차에 새로 만들거나 고친 스크립트의 전체 원본은 lectures/04/materials/scripts에 있다(DataStoreServer · UpgradeServer · FinishServer · HudClient · CheckpointServer).

이미지 출처: 실제 Roblox Studio 실행 캡처 · Day4(132739577354671) DataStore 재접속 복원 화면

### 참고 자료
- [R-DATASTORE-BASICS · Data Stores](https://create.roblox.com/docs/cloud-services/data-stores) *(확인일: 2026-12-09 · Enable Studio Access / Accessing a Data Store / Reading and Writing Data / Best Practices)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-RECORDS-ATTRIBUTES · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-02 · Methods: Instance:GetAttribute / Instance:SetAttribute)*

## [11장](../index.html#/11) · 확장 · 전 세계 TOP 10

[맥락] 앞에서 개인 기록을 다시 불러왔다면, 이번에는 여러 플레이어의 완주 횟수를 순위표로 비교합니다.

15:42~15:43 · 결과 시연. 왼쪽의 1위·완주 5회를 먼저 가리킨다. 앞 장의 저장소는 내 코인·완주·강화를 되돌려주는 곳이고, 별도의 OrderedDataStore는 사용자 ID마다 완주 횟수 하나만 보관해 여러 플레이어의 기록을 비교하는 곳이다. SurfaceGui는 결과를 로비에 놓인 3D 게시판의 한 면에 보여준다. 캡처는 기록 한 건 표시의 근거다. 여러 기록의 정렬은 임시 저장소의 기록 21건으로 확인했다. Workspace에 둔 SurfaceGui는 스크롤 입력을 받지 않으므로 게시판에 10줄이 모두 들어가도록 상위 10명만 조회한다. 게시판 GUI는 Workspace의 Top10Board 안에 이름이 BoardGui인 SurfaceGui로 둔다. 서버 스크립트가 이 경로를 찾으므로 StarterGui에 두면 게시판이 비어 있게 된다. 10장의 Finished 신호를 받으면 바로 다시 그리고, 그 밖에는 서버가 켜질 때, 입장해 기록을 불러왔을 때, 60초마다 갱신한다. “완주 8회 기록이 추가되면 5회 기록은 몇 위가 될까요?”라고 묻고 후속 장에서 순서가 어떻게 결정되는지 보여준다.

이미지 출처: Day4(132739577354671) 2026-12-11 Roblox Studio 플레이 테스트 캡처 · 로비 Top10Board

### 참고 자료
- [R-DATASTORE-BASICS · Data Stores](https://create.roblox.com/docs/cloud-services/data-stores) *(확인일: 2026-12-09 · Enable Studio Access / Accessing a Data Store / Reading and Writing Data / Best Practices)*
- [R-ORDERED-DATASTORE · OrderedDataStore](https://create.roblox.com/docs/reference/engine/classes/OrderedDataStore) *(확인일: 2026-12-11 · Description / OrderedDataStore Basics / GetSortedAsync)*
- [R-UI-SURFACEGUI · In-game UI containers](https://create.roblox.com/docs/ui/in-experience-containers.md) *(확인일: 2026-12-11 · Surface UI (Face, Size, Warning) / Billboard UI)*
- [R-RECORDS-ATTRIBUTES · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-02 · Methods: Instance:GetAttribute / Instance:SetAttribute)*

## [12장](../index.html#/12) · OrderedDataStore

[맥락] 순위 저장소는 완전히 다른 서비스가 아니라, 기본 읽기·쓰기에 값 순서 조회를 더한 데이터 저장소입니다.

15:43~15:44 · 비교 해설. 두 저장소 모두 DataStoreService에서 이름으로 열고 SetAsync·GetAsync를 쓴다는 공통점을 먼저 말한다. 차이는 순서대로 여러 키를 읽는 GetSortedAsync다. 그 대신 저장 값은 정수여야 하고 버전 기록과 메타데이터가 없다. 그래서 수업 타워는 되돌려 받아야 하는 개인 기록은 일반 저장소에 두고, 비교할 완주 횟수 하나만 순위 저장소에 따로 둔다. 이 역할 분담과 저장 항목은 우리 프로젝트의 설계이며 Roblox가 정한 규칙이 아니다.

### 참고 자료
- [R-DATASTORE-BASICS · Data Stores](https://create.roblox.com/docs/cloud-services/data-stores) *(확인일: 2026-12-09 · Enable Studio Access / Accessing a Data Store / Reading and Writing Data / Best Practices)*
- [R-ORDERED-DATASTORE · OrderedDataStore](https://create.roblox.com/docs/reference/engine/classes/OrderedDataStore) *(확인일: 2026-12-11 · Description / OrderedDataStore Basics / GetSortedAsync)*
- [R-DATASTORE-LIMITS · Data store error codes and limits](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits) *(확인일: 2026-12-11 · Error codes — PageSizeGreater / PageSizeLesser)*

## [13장](../index.html#/13) · 완주 기록의 순위 저장

[맥락] 개인 기록에서 읽은 누적 완주 횟수를 사용자 ID에 연결해 저장하면 다른 플레이어의 완주 횟수와 같은 기준으로 비교할 수 있습니다.

15:44~15:46 · 저장 해설. 11장의 완주 4회를 출발점으로 잡고 ID는 수업용 가상 값 "1234"로 둔다. LeaderstatsSetup은 Clears를 만들고, FinishServer는 완주를 확인할 때 이를 1씩 늘린다. DataStoreServer는 입장 시 개인 기록에서 이전 Clears를 복원한다. GlobalLeaderboardServer의 syncPlayerRank는 그 시점의 누적값을 별도 OrderedDataStore에 반영한다. 같은 ID에 이미 3이 있으면 현재 누적값 4로 바뀐다. 3과 4를 더하지 않는다.

syncPlayerRank는 player를 받아 DataLoaded 속성을 먼저 확인하고, 개인 기록을 아직 불러오지 못했으면 바로 끝난다. DataStoreServer는 leaderstats 폴더를 기다린 뒤에 DataLoaded를 true로 두므로 폴더를 다시 검사하지 않는다. player.leaderstats.Clears.Value가 누적 완주 횟수이고, tostring(player.UserId)가 저장 키다. rankStore는 함수 밖에서 선언한 OrderedDataStore이며 SetAsync가 키에 횟수를 기록한다. key는 설명을 위해 원본의 SetAsync 첫 번째 인수에서 분리했다. 원본은 테스트 계정이 아닌지(UserId 1 이상), 완주 횟수가 1 이상인지도 확인하고, SetAsync 실패 시 경고한다. 화면 코드는 저장 흐름의 핵심 줄만 담은 것이다.

### 참고 자료
- [R-DATASTORE-BASICS · Data Stores](https://create.roblox.com/docs/cloud-services/data-stores) *(확인일: 2026-12-09 · Enable Studio Access / Accessing a Data Store / Reading and Writing Data / Best Practices)*
- [R-ORDERED-DATASTORE · OrderedDataStore](https://create.roblox.com/docs/reference/engine/classes/OrderedDataStore) *(확인일: 2026-12-11 · Description / OrderedDataStore Basics / GetSortedAsync)*
- [R-RECORDS-ATTRIBUTES · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-02 · Methods: Instance:GetAttribute / Instance:SetAttribute)*
- [R-LUAU-PCALL · Lua Globals — pcall](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals) *(확인일: 2026-12-09 · pcall)*

## [14장](../index.html#/14) · 순위 조회와 게시판 표시

[맥락] 순위 저장소에서 받은 목록의 순서가 등수가 되고, 각 기록의 ID와 완주 횟수가 게시판의 이름과 숫자가 됩니다.

15:46~15:48 · 조회와 표시 해설. 13장에서 저장한 가상의 “1234 → 4”를 그대로 가져온다. 비교용으로 2회 기록 하나가 더 있다고 가정하면, 첫 페이지에는 4회·2회 순으로 들어간다. GetSortedAsync의 false는 높은 값부터, 10은 한 페이지에 받을 건수다. 한 페이지는 최대 100건까지 받을 수 있지만 게시판에 보이는 10줄만 받는다. GetCurrentPage는 조회 직후 첫 페이지에 든 기록 목록을 꺼낸다. ipairs의 첫 번째 값은 목록의 순번이므로 첫 기록의 rank는 1이다. entry.key는 저장한 ID, entry.value는 완주 횟수다. getPlayerName은 ID로 표시 이름(DisplayName)을 찾는 실제 함수다. UserService의 GetUserInfosByUserIdsAsync를 쓰며, 표시 이름을 따로 정하지 않은 사용자는 계정 이름이 그대로 나온다. 표시 이름은 서로 겹칠 수 있고 바뀔 수 있으므로 기록의 키로는 사용자 ID를 쓴다. 예시 이름 PlayerA는 가상 값이며, 순위·이름·횟수는 기존 게시판처럼 한 줄에 표시된다. “8회 기록이 추가되면 4회는 몇 위가 될까요?”라고 묻는다. 답은 2위다.

같은 파일의 57행 drawBoard를 찾는다. 58~64행에서 상위 목록을 pcall로 조회하고 실패하면 경고만 남기며, 65행에서 첫 페이지를 꺼낸다. 69~72행에서 이름을 먼저 모두 찾고, 74~76행에서 기존 행을 지운 뒤 78~90행에서 행을 만든다. addText는 43~54행에서 정의된다. 87행은 순위, 88행은 표시 이름, 89행은 완주 횟수의 TextLabel을 배치한다. 이름 찾기처럼 기다리는 일을 먼저 끝내고 지우기와 그리기는 한 번에 하므로, 갱신이 겹쳐도 행이 두 번 생기지 않는다. 화면에는 원본의 88행 호출을 줄바꿈해 남겼다. 조회 보호 호출, 기존 행 정리, 행 생성, 순위·완주 횟수 표시 호출은 축약에서 생략했다. 화면 코드는 핵심 줄만 발췌한 것이며 그대로 실행하는 코드는 아니다. 보이는 줄 번호는 lectures/04/materials/scripts의 원본 기준이다.

### 참고 자료
- [R-ORDERED-DATASTORE · OrderedDataStore](https://create.roblox.com/docs/reference/engine/classes/OrderedDataStore) *(확인일: 2026-12-11 · Description / OrderedDataStore Basics / GetSortedAsync)*
- [R-PAGES-CURRENT · Pages — GetCurrentPage](https://create.roblox.com/docs/reference/engine/classes/Pages#GetCurrentPage) *(확인일: 2026-12-11 · GetCurrentPage)*
- [R-USER-INFOS · UserService — GetUserInfosByUserIdsAsync](https://create.roblox.com/docs/reference/engine/classes/UserService#GetUserInfosByUserIdsAsync) *(확인일: 2026-12-11 · GetUserInfosByUserIdsAsync)*
- [R-DISPLAY-NAME · Player — DisplayName](https://create.roblox.com/docs/reference/engine/classes/Player#DisplayName) *(확인일: 2026-12-11 · DisplayName / Usage Notes)*
- [R-UI-LABELS · Text & image labels](https://create.roblox.com/docs/ui/labels.md) *(확인일: 2026-12-09 · Create labels on the screen / Create labels on part faces / Adjust ImageLabel properties)*
- [R-LUAU-PCALL · Lua Globals — pcall](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals) *(확인일: 2026-12-09 · pcall)*

## [15장](../index.html#/15) · 2인 테스트 실행 방법

[맥락] 실행 목록에서 Server & Clients와 인원 2를 고르면 한 컴퓨터에서 서버 하나와 플레이어 둘을 띄워 멀티플레이를 시험할 수 있습니다.

15:48~15:49 · 실행 시연. 학생과 같은 화면에서 천천히 한 번 따라 한다. ① 실행 버튼은 리본의 Home·Model 탭 안이 아니라 창 왼쪽 위에 따로 있다. 처음에는 Test라고 표시된 칸을 누른다. ② 목록에서 Server & Clients를 고르면 칸에는 “Server &…”로 줄여 보인다. 오른쪽에 생긴 사람 아이콘 숫자를 2로 맞춘다. ③ 파란 ▶을 누른다(단축키 F7). 창이 모두 뜰 때까지 기다리고, 캐릭터를 조작하는 두 창을 나란히 놓는다. 서버 창에서는 플레이하지 않는다. ④ 종료는 아무 창에서나 빨간 End Session 버튼을 누른다. 지금은 위치만 보여 주고 실제 종료는 다음 장의 비교 후에 한다. 그림 ①의 보라색 테두리가 실행 버튼 줄의 위치, ②가 모드와 인원 칸, ③이 종료 버튼이다.

이미지 출처: Roblox Creator Hub Studio testing modes 문서 화면 3장의 왼쪽 부분 발췌 · 번호 추가 · 2026-12-11 확인
https://prod.docsiteassets.roblox.com/assets/studio/general/Mezzanine-Testing-Controls.png
https://prod.docsiteassets.roblox.com/assets/studio/general/Mezzanine-Testing-Mode-Server-Clients.png
https://prod.docsiteassets.roblox.com/assets/studio/general/Mezzanine-Testing-End-Session.png

### 참고 자료
- [R-STUDIO-MULTICLIENT · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation) *(확인일: 2026-12-11 · Multi-client simulation)*

## [16장](../index.html#/16) · 2인 멀티플레이 검증

[맥락] 두 플레이어를 같은 테스트 서버에 넣고 한 사람만 완주시키면 보상과 완주 기록이 그 사람에게만 적용되는지 확인할 수 있습니다.

15:49~15:51 · 발표 가이드. 앞 장에서 시작한 2인 시험을 그대로 이어 간다. 두 창에서 시작 시점의 코인과 완주 횟수를 읽고, 첫 번째 플레이어 창에서만 코스를 완주한다. 두 창의 같은 항목을 다시 비교한다. 왼쪽의 0·10·1은 설명용 숫자다. 둘째의 기록이 꼭 0이어야 하는 것은 아니며 자기 시작값 그대로면 된다. 첫째의 기록이 안 바뀌면 완주 판정을, 둘째까지 바뀌면 보상을 받은 플레이어를 점검한다. 공용 순위표가 두 화면에서 함께 갱신되는 것은 개인 기록이 섞인 것이 아니다. 체크포인트 색도 두 창에서 비교한다. 3일차 CheckpointServer는 서버에서 색을 바꿨기 때문에 한 사람이 밟은 체크포인트가 다른 사람 화면에서도 초록색이 되고, 누군가 완주하면 모두의 색이 빨간색으로 돌아갔다. 4일차에는 CheckpointServer에서 RED·GREEN, resetColors, cp.Color = GREEN, Stage가 0이 될 때 resetColors를 부르는 연결을 지우고 Stage 기록과 부활 위치 이동만 남긴다. HudClient에는 GameConfig와 TowerCheckpoints를 읽는 줄, RED·GREEN, paintCheckpoints 함수를 더하고 시작할 때와 stage.Changed 안에서 부른다. paintCheckpoints는 내 Stage 이하인 CP만 초록색, 나머지는 빨간색으로 칠한다. 첫째가 CP1을 밟은 뒤 첫째 창에서만 CP1이 초록색인지, 완주한 뒤 첫째 창의 색만 빨간색으로 돌아가는지 본다. 전체 원본은 lectures/04/materials/scripts의 CheckpointServer.server.lua와 HudClient.client.lua다. 비교가 끝나면 End Session으로 서버와 두 창을 종료한다. 이 시험은 같은 서버의 개인 기록을 보는 것이며, 별도 서버 간 순위 공유나 재접속 저장을 검증하는 것은 아니다.

이미지 출처: 자체 제작 한글 비교표 · 두 플레이어의 수업용 예시 값

### 참고 자료
- [R-STUDIO-MULTICLIENT · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation) *(확인일: 2026-12-11 · Multi-client simulation)*
- [R-MULTICLIENT-PLAYERLIST · Leaderboards](https://create.roblox.com/docs/players/leaderboards.md) *(확인일: 2026-12-02 · Leaderboard views / Manage session leaderboards with leaderstats / Update stats)*
- [R-CLIENT-SERVER · Client-server runtime](https://create.roblox.com/docs/projects/client-server.md) *(확인일: 2026-12-09 · Server / Client / Replication)*

## [17장](../index.html#/17) · 저장과 배포

[맥락] 검증한 장소를 정확한 게임에 게시하고, 접속이 허용된 테스터가 상세 페이지에서 실제로 들어와 변경점을 확인하면 배포 과정을 끝까지 검증할 수 있습니다.

15:51~15:55 · 배포 시연. 수업 시작 전에 시연용 게임과 편집 권한이 없는 테스터 계정을 준비한다. 4분 동안 강사가 한 번 따라 보이고, 학생은 허용된 실습 게임에서 같은 순서를 적용한다. 이 장의 기본 목표는 초대 또는 테스트 권한으로 하는 제한 배포다. 전체 이용자 공개나 설정 변경은 2교시에서 다룬다.

① 저장 · 16장의 테스트를 종료하고, 6장에서 이미 게시한 자기 실습 게임의 시작 장소인지 확인한다. Creator Dashboard > Creations > 게임 > Configurations > Places의 별 표시가 시작 장소다. Studio의 File > Save to Roblox는 작업 내용을 Roblox 클라우드에 저장한다. 저장만으로는 게시 버전이 바뀌지 않으므로 이용자에게 반영하려면 게시가 필요하다. 파일로 내려받기(Save to File · Download a Copy)는 파일을 따로 보관하거나 전달할 때 쓰며 배포 단계가 아니다.

② 게시 · Studio에서 File > Publish to Roblox를 선택한다. 버전 이름과 변경 메모를 입력하는 창이 열리면 기록한 뒤 게시한다. Creator Dashboard의 시작 장소 > Version History 또는 Studio의 Window > Version History에서 저장 항목이 아닌 게시 항목의 이름과 시각을 확인한다. 왼쪽 ②의 초록색 Published가 게시 완료 표식이다. 게임 타일이 이미 존재하거나 더 높은 번호의 저장본이 있는 것은 이번 게시의 증거가 아니다.

③ 초대 · Studio의 File > Invite early testers를 열고 친구를 선택한 뒤 Invite를 누른다. 대시보드에서는 Publish settings > Manage audience에서 초대와 테스트 권한을 관리한다. 초대에는 편집 권한을 새로 줄 필요는 없다. 초대에 친구 관계나 연령 확인 조건이 적용될 수 있다. 일반 공개나 공개된 게임의 업데이트·공개 대상 변경은 대상별 Roblox 공개 요건을 먼저 확인한다. 실습에서는 조건을 충족하지 않는 경우 공개 설정을 강행하지 않고 준비된 시연 계정으로 결과를 비교한다.

④ 검증 · 왼쪽 ④처럼 Creator Dashboard의 게임 타일 위에서 ⋯ > Copy URL을 열어 상세 페이지 주소를 복사한다. 허용된 별도 계정으로 주소를 열어 Play를 누르고 시작 장소에 들어간다. 주소가 열리거나 제작자 자신의 계정으로 입장하는 것만으로는 테스터의 접속 증거가 아니다. 이번 버전에서 바꾼 것을 하나 골라 확인한다. 입장이 막히면 테스터 권한과 공개 대상을, 입장했는데 변경점이 없으면 시작 장소와 게시 버전부터 다시 확인한다. 이미 공개 중인 게임에서는 이전 서버가 옛 버전을 실행할 수 있으므로 기존 서버의 화면만 보고 게시 실패로 판단하지 않는다. 수업 완료 증거는 게임 상세 페이지 링크, 게시 버전 이름·시각, 테스터의 입장과 변경점 확인이다.

15:55~16:00 · 휴식.

이미지 출처: ① 자체 제작 저장·게시 비교 도식 · ② Roblox Creator Hub Version History 문서의 공식 화면(강조 테두리 추가) · ③ Roblox Creator Hub의 초기 테스터 초대 공식 화면(강조 테두리 추가) · ④ Roblox Creator Dashboard의 게임 타일 메뉴 실제 캡처(2026-12-11, 별도 예제 게임). 제품 UI는 원문 그대로, 타일 설명은 한글로 표기했다. 화면은 읽기 전용으로 확인했으며 실제 게시나 접근 권한 변경은 하지 않았다.

### 참고 자료
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-11 · 도입부: 클라우드 저장·게시 / 로컬 사본 내보내기 / .rbxl 형식)*
- [R-PUBLISH-CREATE · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#publish-games) *(확인일: 2026-12-11 · Publish games / Game details)*
- [R-PUBLISH-START-PLACE · Configure games and places — Identify the start place](https://create.roblox.com/docs/projects/configure-games#allow-copying) *(확인일: 2026-12-11 · Allow copying, steps 1–4: start place marker)*
- [R-PUBLISH-VERSION · Version History](https://create.roblox.com/docs/projects/version-history) *(확인일: 2026-12-11 · Version History / Publish with version notes / Through the Creator Dashboard)*
- [R-PUBLISH-AUDIENCE · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#target-audience) *(확인일: 2026-12-11 · Release games / Target audience)*
- [R-PUBLISH-PLAYTEST · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#invite-early-testers) *(확인일: 2026-12-11 · Invite early testers / Target audience의 Playtest)*
- [R-PUBLISH-DETAIL-LINK · Configure games and places](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link) *(확인일: 2026-12-11 · Copy landing page link: Creator Dashboard)*
- [R-PUBLISH-REQUIREMENTS · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#release-requirements) *(확인일: 2026-12-11 · Release requirements)*
- [R-PUBLISH-UPDATES · Release game updates](https://create.roblox.com/docs/projects/update-games) *(확인일: 2026-12-11 · Introduction / Restart servers / Notifications on servers)*
