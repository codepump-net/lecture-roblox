# 4회차 1교시 강사 노트

15:00~16:00 · 도입 5분 · 시연 15분 · Studio 실습 20분 · 검증·수정 10분 · 저장 5분 · 휴식 5분 · [강의 슬라이드](../index.html)

## [2장](../index.html#/2) · A 코스에서 받은 보상과 기록이 내 화면에 어떻게 나타나는지 따라갑니다.

15:00~15:02 · 도입. A를 완주했을 때 코인은 늘고 결과 카드가 뜬다는 3회차 장면을 떠올린다. “누가 완주 시간과 보상을 정하고, 누가 그 결과를 보여 주나요?”를 묻는다. 오늘은 각자 한 클라이언트로 완주하고 A와 B 기록을 함께 확인한다.

## [3장](../index.html#/3) · 기록 기능을 켜면 지난 시간에 만든 두 코스를 그대로 사용할 수 있습니다.

15:02~15:05 · 시작 파일 확인. Village-Retry.rbxl의 코스와 장애물 배치를 이어 쓴다. 파일이 없거나 완주 연결에 문제가 있으면 [공통 기록 시작 파일](Village-Records-Start.rbxlx)을 연다. 개인 파일에서 Config.Day를 4로 바꾼 뒤 편집 상태에 머문다. 첫 학생 Test는 HUD 문구를 고친 뒤 한 번만 시작한다.

### 참고 자료
- [R-LOCAL-OPEN · MicroProfiler walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md) *(확인일: 2026-12-01 · 도입의 Open from File / Identify the issue 첫 단계)*
- [R-STUDIO-EXPLORER · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · 소개 / Parent-child hierarchy / Object insertion)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [4장](../index.html#/4) · 플레이 중 서버는 완주와 보상을 확정하고 클라이언트는 결과를 표시합니다.

15:05~15:09 · 역할 설명. 훈련 코인과 공방 구매도 2회차부터 서버에서 처리했다는 점을 회수한다. 3회차의 ③ 통과와 정상 판정을 가리키며 서버가 확인한 결과가 여러 플레이어에게 일관된 기준이 되는 이유를 묻는다. 한 플레이어의 카드 문구만 고쳐도 서버의 보상액과 기록 계산은 같은 코드를 실행한다는 예측을 받는다.

### 참고 자료
- [R-CLIENT-SERVER · Client-server runtime](https://create.roblox.com/docs/projects/client-server.md) *(확인일: 2026-12-02 · Server / Client / Replication)*
- [R-SCRIPT-LOCATIONS · Script types and locations](https://create.roblox.com/docs/scripting/locations.md) *(확인일: 2026-12-02 · Script locations)*
- [R-CLIENT-SERVER-VALIDATION · Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary.md) *(확인일: 2026-12-02 · Validating remote inputs / Context/permission validation)*
- [R-SERVER-TIME · Workspace](https://create.roblox.com/docs/reference/engine/classes/Workspace.md) *(확인일: 2026-12-02 · Method: GetServerTimeNow)*

## [5장](../index.html#/5) · 서버가 보낸 완주 메시지는 해당 플레이어의 결과 카드를 엽니다.

15:09~15:13 · 발췌 코드 읽기. 같은 ReplicatedStorage → JumpUp → Event를 양쪽에서 사용한다. RemoteEvent 한 번의 호출은 한 방향으로 메시지를 보내고 응답을 기다리지 않는다. 발췌는 설명을 위해 전달 값 일부만 보여 준다. 실습에서는 이벤트를 새로 만들 필요 없이 JumpUpClient의 문구 두 곳을 찾아 쓴다. result.Visible이 true가 되는 줄도 함께 찾는다.

### 참고 자료
- [R-REMOTE-FINISH · Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote.md) *(확인일: 2026-12-02 · Remote events / Server → client)*
- [R-SCRIPT-LOCATIONS · Script types and locations](https://create.roblox.com/docs/scripting/locations.md) *(확인일: 2026-12-02 · Script locations)*
- [R-HUD-TEXT · TextLabel](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) *(확인일: 2026-12-02 · Property: TextLabel.Text)*

## [6장](../index.html#/6) · 서버는 0.1초 단위로 같은 코스의 시간을 비교해 가장 빠른 기록을 남깁니다.

15:13~15:16 · 예상값 계산. 12.34에 10을 곱한 뒤 0.5를 더하고 math.floor로 내리면 정수 123을 얻는다. 화면에는 10으로 나눈 12.3초가 보인다. ServerScriptService → JumpUpServer → Records의 Update에서 s.Best[course]와 ticks < old.Ticks를 연결해 읽는다. 각 행은 같은 첫 기록과 독립적으로 비교하는 예시다. 같은 시간이면 당시 단계도 그대로 남는다. 이 교시에서 동점은 개인 기록의 갱신 여부만 다루고 다음 교시에서 플레이어 간 순위를 비교한다.

### 참고 자료
- [R-RECORDS-ROUNDING · math](https://create.roblox.com/docs/reference/engine/libraries/math.md) *(확인일: 2026-12-02 · math.floor)*

## [7장](../index.html#/7) · Studio의 Client와 Server 보기를 전환하면 표시와 처리 위치를 함께 확인할 수 있습니다.

15:16~15:20 · 시연. Test 중 Client에서는 플레이어 화면을 보여 주고 Server에서는 Explorer와 Properties를 열어 실행 위치와 BestA·BestB를 확인한다. 기록 버튼은 서버에 목록을 요청하고, 서버는 A·B 목록을 요청한 플레이어에게 보낸다. 탭을 바꾸면 받은 목록 중 선택한 코스를 그린다. Properties의 Attributes가 아래쪽에 있으면 스크롤한다. 작은 화면에서 기록 창이 잘리면 Explorer·Properties를 접어 뷰포트를 넓힌다. 편집 시연 전 Stop을 누른다.

### 참고 자료
- [R-STUDIO-SOLO-SIDES · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-02 · Playtesting / Toggle client/server / Client Mode / Server Mode)*
- [R-SCRIPT-LOCATIONS · Script types and locations](https://create.roblox.com/docs/scripting/locations.md) *(확인일: 2026-12-02 · Script locations)*
- [R-STUDIO-EXPLORER · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · 소개 / Parent-child hierarchy / Object insertion)*
- [R-STUDIO-ATTRIBUTES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-02 · Property filter / Instance attributes)*
- [R-RECORDS-ATTRIBUTES · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-02 · Methods: Instance:GetAttribute / Instance:SetAttribute)*
- [R-STUDIO-DOCKS · Studio interface](https://create.roblox.com/docs/studio/overview.md) *(확인일: 2026-12-02 · Layout customization / Pin windows)*
- [R-REMOTE-FIRE-SERVER · RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md) *(확인일: 2026-12-02 · Method: FireServer / Event: OnServerEvent)*
- [R-REMOTE-FINISH · Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote.md) *(확인일: 2026-12-02 · Remote events / Server → client)*

## [8장](../index.html#/8) · 클라이언트의 목표와 완주 문구를 고쳐 플레이할 때 읽을 안내를 만듭니다.

15:20~15:27 · 개인 편집 7분. 2분에 경로를 열고, 4분에 목표와 완주 제목을 바꾼다. 예시 목표는 “A 기록에 도전하거나 훈련해”, 예시 완주 문구는 “ 코스 시간 기록 완료!”다. 마지막 1분에 첫 Test를 열어 문구와 “서버 기록” 버튼을 함께 확인한다. 버튼이 없으면 Stop 후 Day = 4를 확인한다.

### 참고 자료
- [R-STUDIO-SOLO-SIDES · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-02 · Playtesting / Toggle client/server / Client Mode / Server Mode)*
- [R-SCRIPT-LOCATIONS · Script types and locations](https://create.roblox.com/docs/scripting/locations.md) *(확인일: 2026-12-02 · Script locations)*
- [R-STUDIO-EXPLORER · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · 소개 / Parent-child hierarchy / Object insertion)*
- [R-HUD-TEXT · TextLabel](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) *(확인일: 2026-12-02 · Property: TextLabel.Text)*

## [9장](../index.html#/9) · A를 완주한 뒤 두 탭을 열어 같은 플레이어의 A와 B 기록을 비교합니다.

15:27~15:40 · 개인 실행. 8분은 A 완주와 필요 시 재시도, 3분은 기록 패널의 A·B 탭 비교, 2분은 Server 보기의 값 확인에 배정한다. 결과 카드는 잠시 뒤 닫히므로 먼저 제목·시간을 읽는다. 같은 Test에서 탭만 바꿔 본다. 실습 중 이미 B까지 완주했다면 새 Test에서 A만 완주해 B의 미완주 표시를 확인한다. 슬라이드 그림은 공통 시작 사본을 1인 Test로 실행해 같은 세션에서 찍은 A·B 탭이다. 플레이어 이름은 “테스트 플레이어”로 표시했다.

### 참고 자료
- [R-STUDIO-SOLO-SIDES · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-02 · Playtesting / Toggle client/server / Client Mode / Server Mode)*
- [R-PLAYER-CONTROLS · Input](https://create.roblox.com/docs/input.md) *(확인일: 2026-12-01 · Default bindings / Character)*
- [R-RECORDS-ATTRIBUTES · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-02 · Methods: Instance:GetAttribute / Instance:SetAttribute)*
- [R-RECORDS-ROUNDING · math](https://create.roblox.com/docs/reference/engine/libraries/math.md) *(확인일: 2026-12-02 · math.floor)*
- [R-REMOTE-FINISH · Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote.md) *(확인일: 2026-12-02 · Remote events / Server → client)*

## [10장](../index.html#/10) · 서버가 계산한 값과 화면의 결과를 맞춰 보면 어느 단계가 동작했는지 설명할 수 있습니다.

15:40~15:46 · 확인. 입장 문구가 달라졌는지와 실제로 바꾼 완주 제목을 먼저 확인한다. 결과 카드의 이번 시간과 A 탭의 최단 시간은 첫 완주에서 같다. 시간이 남으면 같은 Test에서 A를 다시 완주해 이번 시간이 더 길 때 카드만 새 시간을 보여 주고 A 탭의 최단은 유지되는지 확인한다. 한 번의 추가 완주 시 10코인과 완주 횟수는 정상적으로 늘어난다. 기록 동점은 위 예시 계산으로 판단한다.

### 참고 자료
- [R-RECORDS-ATTRIBUTES · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-02 · Methods: Instance:GetAttribute / Instance:SetAttribute)*
- [R-STUDIO-SOLO-SIDES · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-02 · Playtesting / Toggle client/server / Client Mode / Server Mode)*
- [R-HUD-TEXT · TextLabel](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) *(확인일: 2026-12-02 · Property: TextLabel.Text)*
- [R-RECORDS-ROUNDING · math](https://create.roblox.com/docs/reference/engine/libraries/math.md) *(확인일: 2026-12-02 · math.floor)*

## [11장](../index.html#/11) · 값과 표시가 어긋나면 서버 기록에서 클라이언트 표시까지 차례로 확인합니다.

15:46~15:50 · 수정 시간. 여러 변경을 동시에 하기보다 증상에 맞는 한 곳을 찾게 한다. 서버 BestA가 정상인데 카드의 제목만 예상과 다르면 메시지 처리 지점의 resultTitle.Text를 봐야 한다. 실제 완주에 시간이 필요한 학생은 이전 시도의 결과와 비교하고 새 Test에서 문구를 확인한다. 새 Test는 초기 상태에서 시작하므로 A 기록을 다시 만들려면 완주가 필요하다.

### 참고 자료
- [R-STUDIO-SOLO-SIDES · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-02 · Playtesting / Toggle client/server / Client Mode / Server Mode)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*
- [R-SCRIPT-LOCATIONS · Script types and locations](https://create.roblox.com/docs/scripting/locations.md) *(확인일: 2026-12-02 · Script locations)*
- [R-HUD-TEXT · TextLabel](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) *(확인일: 2026-12-02 · Property: TextLabel.Text)*
- [R-RECORDS-ATTRIBUTES · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-02 · Methods: Instance:GetAttribute / Instance:SetAttribute)*

## [12장](../index.html#/12) · 확인한 기록 화면을 저장본에 담고 다음 교시에 두 클라이언트로 비교 범위를 넓힙니다.

15:50~15:55 · 저장 및 설명. 4일차 설정과 문구는 장소 파일에 남고, 실제 완주 결과는 관찰 기록으로 남긴다. 수업 게임은 현재 서버 세션의 기록을 메모리에 보관한다. “서버가 같은 규칙으로 시간과 보상을 계산하고 내 클라이언트는 이를 받아 보여 준다” 정도의 자기 문장을 확인한다. 다음 교시에는 같은 장소 파일에서 두 클라이언트를 띄운다.

15:55~16:00 · 휴식.

### 참고 자료
- [R-STUDIO-SOLO-SIDES · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-02 · Playtesting / Toggle client/server / Client Mode / Server Mode)*
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-01 · 로컬 사본 내보내기 / .rbxl 형식)*
- [R-CLIENT-SERVER · Client-server runtime](https://create.roblox.com/docs/projects/client-server.md) *(확인일: 2026-12-02 · Server / Client / Replication)*
