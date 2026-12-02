# 3회차 2교시 강사 노트

16:00~17:00 · 도입 5분 · 시연 10분 · Studio 실습 25분 · 검증·수정 10분 · 저장 5분 · 휴식 5분 · [강의 슬라이드](../index.html)

## [12장](../index.html#/12) · A에서 받은 보상으로 다음 도전을 준비합니다.

16:00~16:02 · 도입. 1교시에 별 발판을 다시 밟아도 추가 지급이 없었던 결과를 짚는다. 이번에는 한 번 받은 코인이 다음 점프 높이와 갈 수 있는 코스를 어떻게 바꾸는지 묻는다.

## [13장](../index.html#/13) · 완주 보상은 훈련으로 얻는 코인과 같은 잔액에 쌓입니다.

16:02~16:05 · 시작 파일 확인. 1교시에서 도착 연결을 완료하고 저장한 장소 파일을 사용한다. 저장본이 없거나 연결을 끝내지 못했으면 [공통 시작 파일](Village-Rewards-Start.rbxlx)을 연다. 이 파일은 1교시의 판정 연결을 완료한 A와 기존 마을을 제공한다. Explorer에서 Courses 아래 A를 찾고 판정용 이름이 들어 있는지 확인한다. B는 학생이 복제해 만든다.

### 참고 자료
- [R-LOCAL-OPEN · MicroProfiler walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md) *(확인일: 2026-12-01 · 도입의 Open from File / Identify the issue 첫 단계)*
- [R-PROMPT-TRAINING · ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) *(확인일: 2026-12-02 · ActionText / KeyboardKeyCode / HoldDuration / Triggered)*
- [R-STUDIO-EXPLORER · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · 소개 / Parent-child hierarchy / Object insertion)*

## [14장](../index.html#/14) · 게임은 완주한 코스의 보상을 찾아 한 번만 더합니다.

16:05~16:08 · 코드 읽기. Challenge.Finish에서 State.ClearRun(player) 뒤에 보상과 횟수를 더하는 순서를 짚는다. A와 B는 같은 함수에서 코스 이름으로 Reward를 읽는다.

### 참고 자료
- [R-LUAU-TABLES · Tables](https://create.roblox.com/docs/luau/tables.md) *(확인일: 2026-12-02 · Dictionaries)*
- [R-OPERATORS · Operators](https://create.roblox.com/docs/luau/operators.md) *(확인일: 2026-12-02 · Relational / Arithmetic / Compound assignment)*
- [R-LUAU-IF · Control structures](https://create.roblox.com/docs/luau/control-structures.md) *(확인일: 2026-12-02 · If statements)*

## [15장](../index.html#/15) · 모은 코인으로 점프 1단계를 사면 B에 도전할 수 있습니다.

16:08~16:11 · 경로 예측. 0단계 B 거절 → A 완주 +10 → 훈련 두 번으로 20 → 구매 → B 입장 순서로 예상한다. 같은 Test에서 이어가는 이유를 설명한다.

### 참고 자료
- [R-LUAU-IF · Control structures](https://create.roblox.com/docs/luau/control-structures.md) *(확인일: 2026-12-02 · If statements)*
- [R-OPERATORS · Operators](https://create.roblox.com/docs/luau/operators.md) *(확인일: 2026-12-02 · Relational / Arithmetic / Compound assignment)*
- [R-JUMP-HEIGHT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Properties: JumpHeight / UseJumpPower)*

## [16장](../index.html#/16) · B는 A의 판정 구조를 이어받고 더 높은 발판을 사용합니다.

16:11~16:15 · 강사 시연. 편집 상태에서 A를 복제해 B로 이름을 바꾸고 배치 보조 코드의 실행을 보여 준다. 준비된 B에서 Pad1의 Y 7→8, Edge1의 Y 7.76→8.76을 짚는다. 입장 1단계와 보상 20을 확인한다.

### 참고 자료
- [R-MODEL-TOOLS · Models](https://create.roblox.com/docs/parts/models.md) *(확인일: 2026-12-02 · Create models / Select models / Transform models)*
- [R-PART-POSITION · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Property: Position)*
- [R-PART-COLOR · Parts](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-01 · Color / Color Popup / Scale)*
- [R-JUMP-HEIGHT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Properties: JumpHeight / UseJumpPower)*

## [17장](../index.html#/17) · 먼저 A를 복제해 타워 반대편에 B를 배치합니다.

16:15~16:21 · 개인 복제와 배치 6분. 멀티라인 Command Bar를 수업 전에 확인한다. [B 배치 보조 코드](LayOutCourseB.luau) 전체를 열어 복사하고 편집 상태에서 실행한다. A는 왼쪽에 남고 B가 오른쪽에 놓여야 한다. 두 코스의 Start·Pad3·Finish를 확인한다.

### 참고 자료
- [R-OBBY-DUPLICATE · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · Duplicate and paste / Contextual options)*
- [R-INSTANCE-NAME · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-01 · Property: Instance.Name)*
- [R-STUDIO-COMMAND · Studio interface](https://create.roblox.com/docs/studio/overview.md) *(확인일: 2026-12-02 · Command Bar)*
- [R-B-LAYOUT-TOOLS · RunService](https://create.roblox.com/docs/reference/engine/classes/RunService.md) *(확인일: 2026-12-02 · Methods: IsEdit / IsRunning)*
- [R-INSTANCE-CLONE · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-02 · Method: Clone)*
- [R-PART-POSITION · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Property: Position)*

## [18장](../index.html#/18) · B의 첫 발판을 높이고 입구에서 필요한 단계와 보상을 확인합니다.

16:21~16:25 · 개인 변형 4분. 두 Y를 함께 올리고 입구와 Config의 값을 확인한다. 16:25까지 배치를 복구하기 어려우면 [B가 배치된 공통 파일](Village-Retry-Start.rbxlx)로 전환한다. 기본 1단계·20코인과 이미 높인 첫 발판을 확인하고 플레이한다. 개인 사본을 다시 열 수 있도록 보관한다. 공통 파일로 합류할 때는 파일에 반영한 범위와 내가 확인한 플레이 결과를 기록한다.

### 참고 자료
- [R-PART-POSITION · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Property: Position)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*
- [R-LUAU-TABLES · Tables](https://create.roblox.com/docs/luau/tables.md) *(확인일: 2026-12-02 · Dictionaries)*
- [R-LOCAL-OPEN · MicroProfiler walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md) *(확인일: 2026-12-01 · 도입의 Open from File / Identify the issue 첫 단계)*

## [19장](../index.html#/19) · 한 번의 플레이에서 A 완주부터 B 입장까지 이어 봅니다.

16:25~16:35 · 개인 플레이 10분. B Start에서 0단계 거절을 본 뒤 A를 완주한다. 정상에서 귀환 후 훈련을 두 번 성공하고 첫 강화를 구매한 뒤 같은 Test에서 B Start를 밟는다. A가 늦어지면 첫 점프와 ③ 통과부터 돕는다. A를 아직 완주하지 못한 학생은 확인한 지점까지 기록하고 기본 주행을 이어간다.

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PROMPT-TRAINING · ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) *(확인일: 2026-12-02 · ActionText / KeyboardKeyCode / HoldDuration / Triggered)*
- [R-PLAYER-CONTROLS · Input](https://create.roblox.com/docs/input.md) *(확인일: 2026-12-01 · Default bindings / Character)*
- [R-JUMP-HEIGHT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Properties: JumpHeight / UseJumpPower)*

## [20장](../index.html#/20) · B에서 완주한 뒤 정상에 다시 닿아도 같은 도전의 보상은 한 번만 받습니다.

16:35~16:40 · B 첫 주행 5분. 첫 점프에서 Start 끝 한 걸음 전에 먼저 뛰도록 돕는다. A에서 늦어진 학생은 B 입장부터 이어간다.

16:40~16:50 · 검증과 수정. 기본 보상 +20과 정상 재접촉 뒤 잔액을 먼저 확인한다. B에서 떨어지면 취소 뒤 현재 단계로 다시 출발한다. 편집 후 재시험하면 코인·강화가 초기화되므로 시간이 부족할 때는 검증을 이어 가고 필요한 수정을 기록한다. 먼저 끝난 학생은 Courses → B → Start → Label → TextLabel의 Text와 Config.Courses.B.Reward를 25로 바꿔 새 Test에서 지급을 확인할 수 있다.

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PLAYER-CONTROLS · Input](https://create.roblox.com/docs/input.md) *(확인일: 2026-12-01 · Default bindings / Character)*
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-LUAU-TABLES · Tables](https://create.roblox.com/docs/luau/tables.md) *(확인일: 2026-12-02 · Dictionaries)*
- [R-TRAINING-SIGN · TextLabel](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) *(확인일: 2026-12-02 · Property: Text)*

## [21장](../index.html#/21) · 이제 실패 이후의 재도전을 검증할 차례입니다.

16:50~16:55 · 저장과 설명. A에서 모은 코인이 강화와 B 입장에 어떻게 쓰였는지 연결한다. 기본 보상 20을 확인하고, 선택 변형을 한 학생만 Config와 표지를 복원한다. B 배치와 첫 발판을 포함해 Village-Course-AB.rbxl을 저장한다. 전환에 공통 사본을 사용했다면 확인한 범위를 남긴다.

16:55~17:00 · 휴식.

### 참고 자료
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-01 · 로컬 사본 내보내기 / .rbxl 형식)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-TRAINING-SIGN · TextLabel](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) *(확인일: 2026-12-02 · Property: Text)*
