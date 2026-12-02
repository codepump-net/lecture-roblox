# 4회차 2교시 강사 노트

16:00~17:00 · 도입 5분 · 시연 10분 · Studio 실습 25분 · 검증·수정 10분 · 저장 5분 · 휴식 5분 · [강의 슬라이드](../index.html)

## [13장](../index.html#/13) · 한 서버에 두 플레이어를 접속시켜 보상과 기록이 각 화면에 어떻게 보이는지 비교합니다.

16:00~16:02 · 도입. 1교시에 한 플레이어가 A를 완주했을 때 서버에서 보상과 기록을 결정하고 자신의 화면에 결과가 표시된 것을 짚는다. “한 명만 훈련하거나 완주하면 두 화면에서 무엇이 달라지고 무엇이 같을까요?”라고 묻는다.

## [14장](../index.html#/14) · 1교시 저장본을 열어 두 플레이어가 같은 시작 조건에서 출발하도록 준비합니다.

16:02~16:05 · 준비. 1교시 저장본이 없으면 [공통 기록 시작 파일](Village-Records-Start.rbxlx)을 쓴다. 이전 Test가 진행 중이라면 Stop으로 편집 상태에 돌아간다. 자리마다 장소가 열렸는지 확인하고 학생 창의 실행은 16:20에 시작한다. 예시 수치는 공통 파일의 훈련 5코인과 A 완주 10코인이다. 학습자가 만든 장소에서 수치가 다르면 Config 값을 기준으로 기대값을 적는다.

### 참고 자료
- [R-LOCAL-OPEN · MicroProfiler walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md) *(확인일: 2026-12-01 · 도입의 Open from File / Identify the issue 첫 단계)*
- [R-STUDIO-EXPLORER · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · 소개 / Parent-child hierarchy / Object insertion)*
- [R-STUDIO-SOLO-SIDES · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-02 · Playtesting / Toggle client/server / Client Mode / Server Mode)*
- [R-STUDIO-MULTICLIENT · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation) *(확인일: 2026-12-02 · Multi-client simulation)*

## [15장](../index.html#/15) · 비교할 값은 개인 코인, 총 완주 횟수, 코스별 최단 시간입니다.

16:05~16:08 · 개념 설명. 각자의 코인, 기본 플레이어 목록의 완주 횟수, 별도 A·B 순위가 어디에 있는지 짚는다. 기본 목록이 접혔으면 서버 창의 Players → 해당 플레이어 → leaderstats → 완주의 Value를 본다.

### 참고 자료
- [R-MULTICLIENT-PLAYERLIST · Leaderboards](https://create.roblox.com/docs/players/leaderboards.md) *(확인일: 2026-12-02 · Leaderboard views / Manage session leaderboards with leaderstats / Update stats)*
- [R-CLIENT-SERVER · Client-server runtime](https://create.roblox.com/docs/projects/client-server.md) *(확인일: 2026-12-02 · Server / Client / Replication)*
- [R-STUDIO-EXPLORER · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · 소개 / Parent-child hierarchy / Object insertion)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*

## [16장](../index.html#/16) · 코스 순위는 0.1초 단위의 최단 기록을 빠른 순서로 표시합니다.

16:08~16:11 · 순위 예측. 두 기록이 모두 10.0초가 되면 순위 예시는 1위·1위·3위다. 미완주·퇴장이 목록에 미치는 효과는 [제품 검증 P11·P12](../../../lecture-project/game/verification.md#두-클라이언트-통합-검증)에서 확인한다.

### 참고 자료
- [R-RECORDS-ROUNDING · math](https://create.roblox.com/docs/reference/engine/libraries/math.md) *(확인일: 2026-12-02 · math.floor)*
- [R-RECORDS-SORT · table](https://create.roblox.com/docs/reference/engine/libraries/table.md) *(확인일: 2026-12-02 · table.sort)*
- [R-RECORDS-DEPARTURE · Players](https://create.roblox.com/docs/reference/engine/classes/Players.md) *(확인일: 2026-12-02 · Event: Players.PlayerRemoving)*

## [17장](../index.html#/17) · 한 사람씩 행동을 바꿔 두 화면에서 달라질 값을 먼저 예측합니다.

16:11~16:15 · 강사 시연. 수업 전에 실행해 둔 두 클라이언트에서 P1만 훈련한 상태의 잔액 차이와 A를 먼저 완주한 P1의 순위 행을 보여 준다. 두 플레이어가 완주한 결과는 표 또는 미리 확보한 화면으로 읽는다. 학생이 자기 두 창에서 차례로 완주할 시간을 확보한다.

### 참고 자료
- [R-STUDIO-MULTICLIENT · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation) *(확인일: 2026-12-02 · Multi-client simulation)*
- [R-CLIENT-SERVER · Client-server runtime](https://create.roblox.com/docs/projects/client-server.md) *(확인일: 2026-12-02 · Server / Client / Replication)*
- [R-REMOTE-FINISH · Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote.md) *(확인일: 2026-12-02 · Remote events / Server → client)*
- [R-PROMPT-TRAINING · ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) *(확인일: 2026-12-02 · ActionText / KeyboardKeyCode / HoldDuration / Triggered)*

## [18장](../index.html#/18) · Studio에서 서버 하나와 클라이언트 두 개를 실행해 같은 시험을 준비합니다.

16:15~16:20 · 개인 실행 5분. Server & Clients에서 2를 고르고 Play를 누른다. 서버 창과 조작할 두 클라이언트를 구분하고 각자의 시작값을 본다. 기록 패널이 잘리면 Explorer·Properties를 접는다. 그림은 Creator Hub의 Multi-client simulation 절을 발췌했다.

### 참고 자료
- [R-STUDIO-MULTICLIENT · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation) *(확인일: 2026-12-02 · Multi-client simulation)*
- [R-STUDIO-DOCKS · Studio interface](https://create.roblox.com/docs/studio/overview.md) *(확인일: 2026-12-02 · Layout customization / Pin windows)*
- [R-MULTICLIENT-PLAYERLIST · Leaderboards](https://create.roblox.com/docs/players/leaderboards.md) *(확인일: 2026-12-02 · Leaderboard views / Manage session leaderboards with leaderstats / Update stats)*

## [19장](../index.html#/19) · 첫 번째 창에서만 훈련해 코인이 해당 플레이어에게 들어오는지 확인합니다.

16:20~16:23 · 훈련 비교 3분. P1에서 E를 약 0.2초 눌러 한 번 보상을 받은 뒤 P2로 전환한다. 안내 문구가 사라져도 두 잔액을 비교한다. 여러 번 성공했다면 실제 잔액을 기록하고 다음 장의 완주 보상은 증가량으로 비교한다.

### 참고 자료
- [R-PROMPT-TRAINING · ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) *(확인일: 2026-12-02 · ActionText / KeyboardKeyCode / HoldDuration / Triggered)*
- [R-REMOTE-FINISH · Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote.md) *(확인일: 2026-12-02 · Remote events / Server → client)*
- [R-MULTICLIENT-PLAYERLIST · Leaderboards](https://create.roblox.com/docs/players/leaderboards.md) *(확인일: 2026-12-02 · Leaderboard views / Manage session leaderboards with leaderstats / Update stats)*

## [20장](../index.html#/20) · 같은 A 코스를 두 창에서 차례로 완주해 보상과 횟수를 대조합니다.

16:23~16:36 · 순서대로 A 완주 13분. 처음 6분은 P1 완주와 P2의 미완주 확인에, 다음 7분은 P2의 주행에 쓴다. 결과 카드와 잔액을 읽고 기록 창을 닫은 뒤 코스에 들어간다. 16:36까지 P2 미완주라면 A의 현재 목록과 P2의 내 기록을 남긴 뒤 검증 시간에 다시 시도한다. P1도 미완주라면 확인한 단계와 빈 목록을 기록한다.

### 참고 자료
- [R-PLAYER-CONTROLS · Input](https://create.roblox.com/docs/input.md) *(확인일: 2026-12-01 · Default bindings / Character)*
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-REMOTE-FINISH · Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote.md) *(확인일: 2026-12-02 · Remote events / Server → client)*
- [R-MULTICLIENT-PLAYERLIST · Leaderboards](https://create.roblox.com/docs/players/leaderboards.md) *(확인일: 2026-12-02 · Leaderboard views / Manage session leaderboards with leaderstats / Update stats)*
- [R-RECORDS-ATTRIBUTES · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-02 · Methods: Instance:GetAttribute / Instance:SetAttribute)*

## [21장](../index.html#/21) · 두 창에서 같은 코스 탭을 열어 서버 순위가 일치하는지 비교합니다.

16:36~16:40 · 코스 탭 비교 4분. 같은 코스 탭에서 순위·시간·당시 단계를 읽는다. 목록이 늦으면 새 요청이 도착할 때까지 잠시 기다린다. 두 명이 완주했다면 두 기록을 쓰고, P1만 완주했다면 두 창의 한 줄과 P2 미완주를 적는다. B로 바꿔 A 기록이 섞이지 않았는지 본다.

### 참고 자료
- [R-REMOTE-FINISH · Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote.md) *(확인일: 2026-12-02 · Remote events / Server → client)*
- [R-REMOTE-FIRE-SERVER · RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md) *(확인일: 2026-12-02 · Method: FireServer / Event: OnServerEvent)*
- [R-RECORDS-ATTRIBUTES · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-02 · Methods: Instance:GetAttribute / Instance:SetAttribute)*
- [R-RECORDS-SORT · table](https://create.roblox.com/docs/reference/engine/libraries/table.md) *(확인일: 2026-12-02 · table.sort)*

## [22장](../index.html#/22) · 예상과 다르면 보상 값과 표시 위치를 대조해 원인을 찾습니다.

16:40~16:45 · 결과 확인. 먼저 미완주 학생의 주행을 돕고 두 번째 기록을 기다리는 동안 두 창의 현재 목록과 개인 잔액을 대조한다. 모두 마친 학생은 정상에 다시 닿았을 때 코인과 완주 횟수가 그대로인지 확인한다.

16:45~16:50 · 재시험. 두 창의 이름과 탭을 맞추고 목록이 늦으면 다시 연다. 보상이 보이지 않으면 Start와 ③을 확인한다. 16:50까지 못 마친 주행은 확인 대기로 남기고, 모두 마친 학생은 빠른 선택 과제로 P1만 B를 완주해 코스별 목록을 비교할 수 있다.

### 참고 자료
- [R-STUDIO-MULTICLIENT · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation) *(확인일: 2026-12-02 · Multi-client simulation)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*
- [R-STUDIO-DOCKS · Studio interface](https://create.roblox.com/docs/studio/overview.md) *(확인일: 2026-12-02 · Layout customization / Pin windows)*
- [R-REMOTE-FIRE-SERVER · RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md) *(확인일: 2026-12-02 · Method: FireServer / Event: OnServerEvent)*
- [R-MULTICLIENT-PLAYERLIST · Leaderboards](https://create.roblox.com/docs/players/leaderboards.md) *(확인일: 2026-12-02 · Leaderboard views / Manage session leaderboards with leaderstats / Update stats)*
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*

## [23장](../index.html#/23) · 두 창에서 관찰한 값을 기록하고 검증한 장소 파일을 저장합니다.

16:50~16:55 · 기록과 저장. End Session 전에 두 창의 관찰값을 적게 한다. 파일은 1교시의 HUD 수정과 장소 구성을 포함한다. 다음 시간에 접속 검증을 이어 갈 수 있도록 장소 파일과 미확인 항목을 함께 남긴다.

16:55~17:00 · 휴식.

### 참고 자료
- [R-STUDIO-MULTICLIENT · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation) *(확인일: 2026-12-02 · Multi-client simulation)*
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-01 · 로컬 사본 내보내기 / .rbxl 형식)*
- [R-MULTICLIENT-PLAYERLIST · Leaderboards](https://create.roblox.com/docs/players/leaderboards.md) *(확인일: 2026-12-02 · Leaderboard views / Manage session leaderboards with leaderstats / Update stats)*
