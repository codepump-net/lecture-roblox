# 2회차 3교시 강사 노트

17:00~18:00 · 도입 5분 · 시연 15분 · Studio 실습 20분 · 검증·수정 10분 · 저장 5분 · 퇴실 준비 5분 · [강의 슬라이드](../index.html)

## [22장](../index.html#/22) · 이제 훈련으로 모은 코인으로 점프를 강화합니다.

17:00~17:02 · 도입. 2교시에는 보상을 더했다. 이제 모은 값을 가격과 비교하고 쓸 차례다. 20코인이 있으면 첫 강화를 살 수 있는지 먼저 묻는다. 학생은 2교시에 저장한 Village-Training.rbxl을 연다. 저장본이 없으면 [공통 훈련 시작 파일](Village-Training-Start.rbxlx)을 사용한다.

## [23장](../index.html#/23) · 점프 공방에서 강화를 누르면 게임이 잔액과 가격을 확인합니다.

17:02~17:05 · 시작 상태 확인. 새 Test는 0코인과 0단계에서 시작한다. 저장한 것은 장소와 Script 설정이다. 광장 오른쪽의 노란 공방을 찾아 E를 누르고 부족 안내를 보여 준 뒤 체험대를 가리킨다. 2교시 실습에서 바꾼 훈련 보상이 남아 있으면 편집 모드에서 5로 되돌려 이후의 예시와 맞춘다.

### 참고 자료
- [R-LOCAL-OPEN · MicroProfiler walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md) *(확인일: 2026-12-01 · 도입의 Open from File / Identify the issue 첫 단계)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PROMPT-TRAINING · ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) *(확인일: 2026-12-02 · ActionText / KeyboardKeyCode / HoldDuration / Triggered)*
- [R-JUMP-HEIGHT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Properties: JumpHeight / UseJumpPower)*

## [24장](../index.html#/24) · Luau의 조건문은 비교 결과에 따라 실행할 줄을 고릅니다.

17:05~17:10 · 비교식과 조건문. 가격 15에서 10 < 15, 15 < 15를 차례로 물어본다. 앞서 배운 =는 왼쪽 이름에 값을 저장하고, <와 ==는 참 또는 거짓을 만든다. 강사는 Script 탭의 Command Bar에서 편집 모드로 코드 블록을 실행해 첫 출력이 부족, coins를 15로 바꿨을 때 구매 가능임을 Output으로 본다. 이 코드는 분기를 읽기 위한 독립 예제다.

### 참고 자료
- [R-LUAU-IF · Control structures](https://create.roblox.com/docs/luau/control-structures.md) *(확인일: 2026-12-02 · If statements)*
- [R-VARIABLES · Variables](https://create.roblox.com/docs/luau/variables.md) *(확인일: 2026-12-02 · Assign values / Change values)*
- [R-OPERATORS · Operators](https://create.roblox.com/docs/luau/operators.md) *(확인일: 2026-12-02 · Relational / Arithmetic / Compound assignment)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*
- [R-STUDIO-COMMAND · Studio interface](https://create.roblox.com/docs/studio/overview.md) *(확인일: 2026-12-02 · Command Bar)*

## [25장](../index.html#/25) · 공방은 코인이 부족하면 구매를 끝내고 충분하면 비용을 차감합니다.

17:10~17:15 · 실제 코드 읽기. Economy.Buy에서 local price = Config.UpgradeCosts[s.Level + 1] 아래의 잔액 비교를 찾는다. 가격이 15일 때 잔액 10은 return에 이르고, 잔액 15는 그 줄을 건너뛴다. 실제 소스의 긴 안내 문구와 화면 갱신은 발췌에서 생략했다. State.ApplyJump(player)는 캐릭터의 Humanoid에 UseJumpPower=false와 현재 단계의 JumpHeight를 적용한다. 학생이 읽을 순서는 확인 → 차감 → 적용이다.

### 참고 자료
- [R-LUAU-IF · Control structures](https://create.roblox.com/docs/luau/control-structures.md) *(확인일: 2026-12-02 · If statements)*
- [R-LUAU-FUNCTIONS · Functions](https://create.roblox.com/docs/luau/functions.md) *(확인일: 2026-12-02 · Basic functions / Return)*
- [R-OPERATORS · Operators](https://create.roblox.com/docs/luau/operators.md) *(확인일: 2026-12-02 · Relational / Arithmetic / Compound assignment)*
- [R-JUMP-HEIGHT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Properties: JumpHeight / UseJumpPower)*

## [26장](../index.html#/26) · 가격은 필요한 훈련 횟수를, 강화 높이는 닿을 수 있는 곳을 바꿉니다.

17:15~17:20 · 설정 시연과 가설. 기본값으로 15코인에서 거절, 20코인에서 0코인과 높이 9가 되는 것을 보여 준다. 이 장의 가격 배열 첫 값이 0단계에서 1단계로 가는 비용이다. 높이 배열은 0단계 높이부터 시작하므로 1단계 높이는 두 번째 값이다. Config를 열어 값 두 곳을 가리킨다. 체험대의 이름 Practice8과 높이 8을 보여 준다. 체험대의 타워 쪽 잔디에서 가장자리와 약 3스터드 떨어진 자리를 보여 준다. Space로 제자리에서 먼저 뛰고 거의 정점에서 앞으로 움직인다. 수강생이 0단계와 1단계에서 각각 무슨 일이 일어날지 말한 뒤 다음 장에서 편집한다.

### 참고 자료
- [R-JUMP-HEIGHT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Properties: JumpHeight / UseJumpPower)*
- [R-OPERATORS · Operators](https://create.roblox.com/docs/luau/operators.md) *(확인일: 2026-12-02 · Relational / Arithmetic / Compound assignment)*
- [R-PLAYER-CONTROLS · Input](https://create.roblox.com/docs/input.md) *(확인일: 2026-12-01 · Default bindings / Character)*

## [27장](../index.html#/27) · 실습에서는 바꾼 가격과 높이를 공방 표지에도 표시합니다.

17:20~17:27 · 개인 편집. 설정 두 값에 3분, 공방 표지에 4분을 쓴다. Config는 UpgradeCosts = {15, 40, 80}, JumpHeights = {7, 10, 11, 13}으로 바꾼다. 두 TextLabel의 이름이 같으면 Text가 “1단계부터 B 코스 해금”인 아랫줄을 고른다. 색 변경은 구매와 착지 확인을 모두 마친 경우에 선택으로 진행한다.

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-TRAINING-SIGN · TextLabel](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) *(확인일: 2026-12-02 · Property: Text)*
- [R-PART-COLOR · Parts](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-01 · Color / Color Popup / Scale)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*
- [R-JUMP-HEIGHT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Properties: JumpHeight / UseJumpPower)*

## [28장](../index.html#/28) · 잔액 10과 15에서 각각 요청해 구매 조건의 경계를 확인합니다.

17:27~17:35 · 두 구매 시도. 3분은 훈련 두 번과 첫 요청, 2분은 체험대 0단계 시도, 3분은 세 번째 훈련과 구매에 사용한다. 체험대는 공방 오른쪽의 동쪽 잔디 위에 있다. 타워 쪽 잔디에서 체험대의 옆면까지 약 3스터드 떨어진 자리를 짚어 둔다. 시간에 맞춰 체험대의 기준 사진이 있는 29장을 잠시 보여 준다. 성공 후 같은 Test를 유지한 채 29장으로 진행한다. 확실한 비교를 위해 구매는 15코인에서 한 번만 한다.

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PROMPT-TRAINING · ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) *(확인일: 2026-12-02 · ActionText / KeyboardKeyCode / HoldDuration / Triggered)*
- [R-JUMP-HEIGHT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Properties: JumpHeight / UseJumpPower)*

## [29장](../index.html#/29) · 같은 체험대에서 강화 전후의 착지를 비교하고 적용된 높이는 HUD에서 확인합니다.

17:35~17:40 · 개인 점프 테스트. 강화 전과 같은 출발 자리에서 다시 뛰어 0단계와 1단계의 착지를 비교한다. 너무 일찍 앞으로 움직이면 벽에 닿으므로 살짝 떨어진 자리에서 먼저 뛴다. 체험대는 강화 전후(높이 7과 10)를 비교하는 곳이다. 설정이 실제로 높이 10을 적용했는지는 HUD에서 읽는다. 해당 시험은 같은 Test를 유지한다.

### 참고 자료
- [R-JUMP-HEIGHT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Properties: JumpHeight / UseJumpPower)*
- [R-PLAYER-CONTROLS · Input](https://create.roblox.com/docs/input.md) *(확인일: 2026-12-01 · Default bindings / Character)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [30장](../index.html#/30) · 잔액·단계·착지를 함께 보면 어느 부분을 고칠지 알 수 있습니다.

17:40~17:50 · 결과 확인과 재시험. 잔액 10에서 거절, 15에서 차감과 1단계 높이 10을 먼저 확인한다. 값과 표시가 다르면 27장으로 돌아가 수정하고 새 Test로 다시 측정한다. 모두 마친 학생은 선택으로 금색을 조정하거나, 가격 12에서 15코인으로 구매한 뒤 3코인이 남는지 확인한다. 가격을 바꾼 경우 표지와 함께 15로 복원한다.

### 참고 자료
- [R-JUMP-HEIGHT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Properties: JumpHeight / UseJumpPower)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PLAYER-CONTROLS · Input](https://create.roblox.com/docs/input.md) *(확인일: 2026-12-01 · Default bindings / Character)*
- [R-OPERATORS · Operators](https://create.roblox.com/docs/luau/operators.md) *(확인일: 2026-12-02 · Relational / Arithmetic / Compound assignment)*

## [31장](../index.html#/31) · 강화 결과를 저장하고 다음 회차에는 공통 설정에서 코스 도전을 시작합니다.

17:50~17:55 · 정리와 저장. 구매 거절과 성공 결과를 적고 실습 설정 15·10이 든 Village-Upgrade.rbxl을 보관한다. 오늘 고른 ClockTime을 다시 확인한다. 다음 회차에는 판정 코드가 준비된 공통 사본의 가격 20·높이 9를 사용하며, 학생은 기록한 시간대를 가져간다. 새 Test의 코인과 단계는 초기 상태에서 시작한다.

17:55~18:00 · 저장 위치를 확인하고 퇴실을 준비한다.

### 참고 자료
- [R-VARIABLES · Variables](https://create.roblox.com/docs/luau/variables.md) *(확인일: 2026-12-02 · Assign values / Change values)*
- [R-OPERATORS · Operators](https://create.roblox.com/docs/luau/operators.md) *(확인일: 2026-12-02 · Relational / Arithmetic / Compound assignment)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-01 · 로컬 사본 내보내기 / .rbxl 형식)*
- [R-GLOBAL-LIGHT · Global lighting](https://create.roblox.com/docs/environment/lighting.md) *(확인일: 2026-12-02 · Intensity / Brightness, Environment / ClockTime and TimeOfDay)*
