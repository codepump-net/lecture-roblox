# 2회차 2교시 강사 노트

16:00~17:00 · 도입 5분 · 시연 15분 · Studio 실습 20분 · 검증·수정 10분 · 저장 5분 · 휴식 5분 · [강의 슬라이드](../index.html)

## [12장](../index.html#/12) · 이번에는 훈련장에서 행동을 코인 보상으로 연결합니다.

16:00~16:02 · 도입. 강사 화면에서 초록 훈련장까지 걸어가 보상 한 번으로 0코인이 5로 바뀌는 모습을 보인다. 세 번 성공하면 얼마가 되는지 묻는다. 강사용 Test는 끝내고 학생은 다음 장에서 훈련 사본을 연다.

## [13장](../index.html#/13) · 훈련이 성공했는지는 화면의 코인 잔액으로 확인합니다.

16:02~16:05 · 시작 파일 확인. [훈련 실습 시작 파일](Village-Training-Start.rbxlx)을 열어 편집 상태에서 Lighting → Properties의 ClockTime에 기록한 값을 입력한다. 먼저 1교시 값을 입력하게 하고, 값이 없는 학생은 파일에 들어 있는 시간대로 시작하게 한다. 개인 아트 사본은 Village-Art.rbxl에 있다. 학생의 첫 Test는 18장에서 진행한다.

### 참고 자료
- [R-LOCAL-OPEN · MicroProfiler walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md) *(확인일: 2026-12-01 · 도입의 Open from File / Identify the issue 첫 단계)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PROMPT-TRAINING · ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) *(확인일: 2026-12-02 · ActionText / KeyboardKeyCode / HoldDuration / Triggered)*
- [R-GLOBAL-LIGHT · Global lighting](https://create.roblox.com/docs/environment/lighting.md) *(확인일: 2026-12-02 · Intensity / Brightness, Environment / ClockTime and TimeOfDay)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*

## [14장](../index.html#/14) · 잔액을 변수에 담으면 보상을 더한 결과를 다시 저장할 수 있습니다.

16:05~16:11 · 변수·출력 시연 6분. ServerScriptService → TrainingMath를 두 번 클릭한다. Script를 선택해 Properties의 Enabled를 켜고 Window → Output을 연다. 3번째 줄을 0 + 5로 읽고 어디에 5가 남는지 먼저 묻는다. Test → Play로 실행해서 TrainingMath의 출력 5를 보여 주고 Stop한다. 연습 스크립트의 잔액이 화면 속 실제 플레이어 잔액에 연결되어 있지 않다는 점은 두 숫자를 동시에 보여 준다.

### 참고 자료
- [R-VARIABLES · Variables](https://create.roblox.com/docs/luau/variables.md) *(확인일: 2026-12-02 · Assign values / Change values)*
- [R-OPERATORS · Operators](https://create.roblox.com/docs/luau/operators.md) *(확인일: 2026-12-02 · Relational / Arithmetic / Compound assignment)*
- [R-SCRIPT-INTRO · Create a script](https://create.roblox.com/docs/tutorials/fundamentals/coding-1/create-a-script.md) *(확인일: 2026-12-02 · Create a script / Test output / Create variables)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*
- [R-SCRIPT-ENABLED · BaseScript](https://create.roblox.com/docs/reference/engine/classes/BaseScript.md) *(확인일: 2026-12-02 · Property: Enabled)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [15장](../index.html#/15) · 마을에서는 훈련 이벤트가 그 계산을 실행할 때를 알려 줍니다.

16:11~16:16 · 이벤트 읽기. Bootstrap에서 Training.ProximityPrompt.Triggered:Connect(Economy.Train)을 찾는다. Triggered는 실행 계기, Economy.Train은 그때 할 일이라고 부른다. 이벤트가 넘겨준 Player를 Economy.Train(player)가 받는 것을 짚는다. Economy에서 s.Coins += Config.TrainingReward를 찾고 이 예에서는 “잔액 = 잔액 + 보상”으로 읽는다. 실제 화면은 State.Sync(player) 뒤 갱신된다. 함수·조건을 직접 쓰는 실습은 뒤 교시의 범위다.

### 참고 자료
- [R-PROMPT-TRAINING · ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) *(확인일: 2026-12-02 · ActionText / KeyboardKeyCode / HoldDuration / Triggered)*
- [R-EVENT-CONNECT · Use parameters and events](https://create.roblox.com/docs/tutorials/fundamentals/coding-2/use-parameters-and-events.md) *(확인일: 2026-12-02 · Connect to an event / 이벤트 예제)*
- [R-OPERATORS · Operators](https://create.roblox.com/docs/luau/operators.md) *(확인일: 2026-12-02 · Relational / Arithmetic / Compound assignment)*

## [16장](../index.html#/16) · 보상 숫자와 화면 문구를 함께 맞춰야 안내한 만큼 코인이 들어옵니다.

16:16~16:20 · 강사 시연. 훈련장의 두 경로는 모두 Workspace → JumpUpWorld 안의 Village에서 시작한다. 강사는 보상 5를 두고 안내 숫자만 10으로 바꿔도 지급량은 5임을 짧게 보여 준 뒤 복원한다. 학생에게 5와 10 각각으로 세 번 성공하면 얼마가 늘어날지 적게 한다. 이어 훈련 기구 앞에서 E 입력을 떼고 잔액이 바뀐 뒤 약 3초를 기다리는 동작을 보여 준다. 다음 입력까지 기다리는 3초는 수업 게임의 2초 지급 간격을 넘기기 위한 실습 여유다.

### 참고 자료
- [R-PROMPT-TRAINING · ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) *(확인일: 2026-12-02 · ActionText / KeyboardKeyCode / HoldDuration / Triggered)*
- [R-TRAINING-SIGN · TextLabel](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) *(확인일: 2026-12-02 · Property: Text)*

## [17장](../index.html#/17) · 먼저 짧은 스크립트에서 보상을 두 배로 바꿔 결과를 예측합니다.

16:20~16:26 · 개인 실습 6분. 첫 2분은 Script와 Output 찾기, 다음 3분은 5와 10을 차례로 출력, 마지막 1분은 Stop과 Enabled 정리. 출력이 없으면 Explorer에서 정해진 Script를 골랐는지와 Enabled를 먼저 확인한다. 창에 이전 메시지가 남으면 최신 TrainingMath 줄을 읽는다. 문법 오류가 있으면 14장의 네 줄과 대조한다.

### 참고 자료
- [R-VARIABLES · Variables](https://create.roblox.com/docs/luau/variables.md) *(확인일: 2026-12-02 · Assign values / Change values)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*
- [R-SCRIPT-ENABLED · BaseScript](https://create.roblox.com/docs/reference/engine/classes/BaseScript.md) *(확인일: 2026-12-02 · Property: Enabled)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [18장](../index.html#/18) · 그다음 기본 보상으로 세 번 훈련해 비교 기준을 잡습니다.

16:26~16:31 · 기준 측정 5분. 자원 숫자는 화면의 코인 잔액으로 읽는다. E를 세 번 누르는 것보다 보상이 세 번 들어왔는지를 센다. 짧게 눌러 원이 도중에 끊겼거나 2초 지급 간격이 지나지 않았다면 확인하고 다시 누른다. 잔액을 적는 동안 공방 이용은 뒤 교시로 미룬다.

### 참고 자료
- [R-PROMPT-TRAINING · ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) *(확인일: 2026-12-02 · ActionText / KeyboardKeyCode / HoldDuration / Triggered)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [19장](../index.html#/19) · 보상과 안내를 10으로 맞추고 같은 훈련을 세 번 반복합니다.

16:31~16:40 · 개인 수정과 재시험 9분. 처음 6분 동안 학생이 각자 Config와 두 문구를 수정한다. 문구 경로를 놓친 학생은 16장의 경로를 다시 본다. 숫자를 10으로 입력하고 기존 쉼표는 유지한다. 새 Test에서는 실제 훈련 기구까지 걸어가고 변경한 안내를 읽은 뒤 잔액을 0 → 10 → 20 → 30 순서로 기록한다. 수정 전의 15와 비교하도록 20장으로 넘어간다.

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PROMPT-TRAINING · ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) *(확인일: 2026-12-02 · ActionText / KeyboardKeyCode / HoldDuration / Triggered)*
- [R-TRAINING-SIGN · TextLabel](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) *(확인일: 2026-12-02 · Property: Text)*

## [20장](../index.html#/20) · 두 번의 실습에서 늘어난 코인을 비교해 바뀐 보상을 확인합니다.

16:40~16:50 · 검증과 수정. 학생은 +15와 +30의 차이를 설명한다. 한 번의 지급량이 5 증가해 성공 3회에서 차이가 15가 되었다. 한 항목만 수정해 다시 실행하도록 돕는다. 먼저 끝난 학생은 추가 과제로 보상을 7로 바꾸면 세 번에 21이 되는지 예측·검증하고 화면 안내도 맞춘다. 모든 학생이 자신의 결과를 기록한 뒤 21장에서 기본 보상 5를 복원한다.

### 참고 자료
- [R-PROMPT-TRAINING · ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) *(확인일: 2026-12-02 · ActionText / KeyboardKeyCode / HoldDuration / Triggered)*
- [R-TRAINING-SIGN · TextLabel](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) *(확인일: 2026-12-02 · Property: Text)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [21장](../index.html#/21) · 훈련 기능을 저장하고 다음 교시에는 코인을 다시 모아 점프를 강화합니다.

16:50~16:55 · 저장. 변화 15 → 30을 먼저 기록한다. Stop 후 지급량과 프롬프트·표지 두 곳을 5로 복원하고 TrainingMath의 Enabled가 꺼졌는지 확인한다. Village-Training.rbxl에 저장한다. 장소에 훈련 설정과 조명은 남고 새 Test에서는 0코인부터 다시 모은다.

16:55~17:00 · 휴식.

### 참고 자료
- [R-VARIABLES · Variables](https://create.roblox.com/docs/luau/variables.md) *(확인일: 2026-12-02 · Assign values / Change values)*
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-01 · 로컬 사본 내보내기 / .rbxl 형식)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
