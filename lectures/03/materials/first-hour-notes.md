# 3회차 1교시 강사 노트

15:00~16:00 · 도입 5분 · 시연 15분 · Studio 실습 20분 · 검증·수정 10분 · 저장 5분 · 휴식 5분 · [강의 슬라이드](../index.html)

## [2장](../index.html#/2) · 달려온 순서를 확인해 코스 완주를 판정합니다.

15:00~15:02 · 도입. 2회차에는 코인으로 점프를 강화했다. 오늘은 “별에 닿으면 누구나 같은 보상을 받아야 할까요?”라는 질문으로 시작한다. 출발 기록과 중간 확인이 있어야만 끝을 인정하는 코스 A를 사용한다.

## [3장](../index.html#/3) · 코스 A의 출발점과 ③번, 별 발판이 판정의 기준입니다.

15:02~15:05 · 사본 전환. 개인 Village-Upgrade.rbxl의 가격 15·높이 10 실험은 그 파일에 보관한다. [A 코스 판정 실습 시작 파일](Village-Course-Start.rbxlx)을 열고 첫 강화 기준 20·9를 알린다. 학생은 편집 상태의 Lighting → Properties에서 기록한 ClockTime을 가져온다. 값이 없으면 사본의 기본값으로 시작한다. 화면에서 A의 Start, Pad3, Finish를 짚는다. ③은 순서 확인 지점이며 부활 위치는 마을이다.

### 참고 자료
- [R-LOCAL-OPEN · MicroProfiler walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md) *(확인일: 2026-12-01 · 도입의 Open from File / Identify the issue 첫 단계)*
- [R-STUDIO-EXPLORER · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · 소개 / Parent-child hierarchy / Object insertion)*
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-GLOBAL-LIGHT · Global lighting](https://create.roblox.com/docs/environment/lighting.md) *(확인일: 2026-12-02 · Intensity / Brightness, Environment / ClockTime and TimeOfDay)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*

## [4장](../index.html#/4) · 발판에 닿으면 이벤트가 닿은 부품을 처리 함수에 넘깁니다.

15:05~15:10 · 접촉에서 함수까지. 2회차 훈련은 E로 Triggered가 발생했다. 이번에는 캐릭터의 Part와 발판이 물리적으로 닿으면 Touched가 발생한다. 준비된 onFinish의 playerFromHit를 따라가며 GetPlayerFromCharacter로 플레이어를 찾는 부분을 짚는다. 연결 줄은 7장에서 실제로 편집한다.

### 참고 자료
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-PLAYER-FROM-CHARACTER · Players](https://create.roblox.com/docs/reference/engine/classes/Players.md) *(확인일: 2026-12-02 · Method: GetPlayerFromCharacter)*
- [R-EVENT-CONNECT · Use parameters and events](https://create.roblox.com/docs/tutorials/fundamentals/coding-2/use-parameters-and-events.md) *(확인일: 2026-12-02 · Connect to an event / 이벤트 예제)*
- [R-PROMPT-TRAINING · ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) *(확인일: 2026-12-02 · ActionText / KeyboardKeyCode / HoldDuration / Triggered)*

## [5장](../index.html#/5) · 처리 함수는 그 플레이어의 출발과 중간 통과 기록을 확인합니다.

15:10~15:15 · 도전 상태 시연. 미도전 → A 진행 → ③ 통과 → 완주를 칠판에 순서대로 표시한다. ③ 앞에서 돌아서거나 별만 밟으면 무엇이 빠져 있는지 묻는다. Challenge.Start는 시작 시각을 기록하고, Challenge.Pad는 ③ 통과를 기록하며, Challenge.Finish는 플레이어, 같은 코스, 생존과 가까운 위치, ③ 통과와 경과 시간을 확인한다. 예외 재현에서는 Start 후 2초 이상 기다린 뒤 ③에 닿고, ③ 뒤 1초 이상 기다려 최소 시간 조건도 충족시킨다.

### 참고 자료
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-LUAU-IF · Control structures](https://create.roblox.com/docs/luau/control-structures.md) *(확인일: 2026-12-02 · If statements)*
- [R-SERVER-TIME · Workspace](https://create.roblox.com/docs/reference/engine/classes/Workspace.md) *(확인일: 2026-12-02 · Method: GetServerTimeNow)*

## [6장](../index.html#/6) · 유효한 도전은 종료를 먼저 기록해 보상을 한 번만 받습니다.

15:15~15:20 · 중복 비교. “1초 동안 막겠다”는 규칙을 가정하고 2초 뒤 다시 별을 밟는 장면을 묻는다. 수업 파일은 이미 완료한 도전을 종료하여 시간과 관계없이 한 도전의 중복 지급을 막는다. Challenge.Finish 앞부분에서 현재 course 검사, 뒤에서 State.ClearRun(player)가 s.Coins와 s.Clears보다 먼저인 점을 원본 코드에서 짚는다.

### 참고 자료
- [R-DEBOUNCE · Debounce patterns](https://create.roblox.com/docs/scripting/debounce) *(확인일: 2026-12-02 · Detect collisions)*
- [R-LUAU-IF · Control structures](https://create.roblox.com/docs/luau/control-structures.md) *(확인일: 2026-12-02 · If statements)*
- [R-OPERATORS · Operators](https://create.roblox.com/docs/luau/operators.md) *(확인일: 2026-12-02 · Relational / Arithmetic / Compound assignment)*

## [7장](../index.html#/7) · 이제 별 발판의 이벤트를 준비된 완주 처리 함수에 연결합니다.

15:20~15:25 · 개인 실습. 처음 2분은 Explorer의 정확한 Bootstrap Script를 찾고, 다음 2분은 연결 한 줄을 편집한다. 마지막 1분은 새 Test로 들어가 빨간 오류가 있는지 확인한다. COURSE FINISH가 붙은 설명 주석은 그대로 둔다. 출력 오류가 있으면 줄을 한 번만 연결했는지와 onFinish의 대소문자를 확인한다.

### 참고 자료
- [R-LUAU-COMMENTS · Comments](https://create.roblox.com/docs/luau/comments.md) *(확인일: 2026-12-02 · Single-line comments)*
- [R-EVENT-CONNECT · Use parameters and events](https://create.roblox.com/docs/tutorials/fundamentals/coding-2/use-parameters-and-events.md) *(확인일: 2026-12-02 · Connect to an event / 이벤트 예제)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [8장](../index.html#/8) · 출발이나 ③번을 건너뛰면 정상에 닿아도 완주가 늘지 않습니다.

15:25~15:31 · 예외 재현. 광장 쪽에서 파란 출발점 왼편의 보라색 표식에 다가가면 F 안내가 보인다. 발판은 밟지 않은 상태에서 먼저 누르게 한다. 두 번째에는 Start를 밟아 타이머가 뜨면 앞서 왔던 길로 한두 걸음 내려와 F를 누른다. 데크에서 별 위로 실제로 걸어야 Touched가 발생한다. 화면에서 무지급과 ③ 안내를 확인한다. 활동이 끝나면 정상 옆 귀환 기구의 E로 마을로 돌아간다.

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PROMPT-TRAINING · ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) *(확인일: 2026-12-02 · ActionText / KeyboardKeyCode / HoldDuration / Triggered)*
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-STUDIO-ONLY · RunService](https://create.roblox.com/docs/reference/engine/classes/RunService.md) *(확인일: 2026-12-02 · Method: IsStudio)*

## [9장](../index.html#/9) · 정상 순서로 완주하면 별을 다시 밟아도 보상은 한 번입니다.

15:31~15:40 · 정상 루트와 중복 확인. 시작 발판 가장자리에서 Space를 먼저 누르고, 올라갈 때 다음 파란 발판 쪽으로 이동한다. 지그재그 구간은 카메라를 위에서 살짝 내려다보도록 돌려 놓으면 다음 발판이 보인다. ③에서는 통과 안내를 보고 움직인다. ③을 막 밟은 직후에는 바로 정상으로 이동하지 않는다. 실습 파일의 최소 시간은 Start에서 3초, ③ 확인 뒤 0.7초다. 정상 완주 뒤 결과를 확인하고, 키보드로 데크까지 나갔다 다시 별을 밟는다. 귀환 버튼과 E는 재접촉을 마친 뒤 사용한다.

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PLAYER-CONTROLS · Input](https://create.roblox.com/docs/input.md) *(확인일: 2026-12-01 · Default bindings / Character)*
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-DEBOUNCE · Debounce patterns](https://create.roblox.com/docs/scripting/debounce) *(확인일: 2026-12-02 · Detect collisions)*
- [R-SERVER-TIME · Workspace](https://create.roblox.com/docs/reference/engine/classes/Workspace.md) *(확인일: 2026-12-02 · Method: GetServerTimeNow)*
- [R-SESSION-STATS · Leaderboards](https://create.roblox.com/docs/players/leaderboards.md) *(확인일: 2026-12-02 · Manage session leaderboards with leaderstats / Set up leaderstats / Add stats)*

## [10장](../index.html#/10) · 결과가 다르면 출발 기록부터 연결까지 차례로 확인합니다.

15:40~15:50 · 판정 확인과 복구. 처음 3분은 실습 결과를 위에서부터 확인하고, 4분은 멈춰서 연결이나 조작을 바로잡고, 3분은 새 Test로 재시험한다. 먼저 끝난 학생은 Start를 다시 밟아도 진행 중인 타이머가 초기화되지 않는지 확인하거나, 마을에 돌아가 새 도전을 완료해 두 번째 완주가 별도로 집계되는지 시험한다.

### 참고 자료
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-SERVER-TIME · Workspace](https://create.roblox.com/docs/reference/engine/classes/Workspace.md) *(확인일: 2026-12-02 · Method: GetServerTimeNow)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [11장](../index.html#/11) · 완주 판정을 확인한 A 코스는 다음 교시 보상 설계의 기준이 됩니다.

15:50~15:55 · 정리. 학생의 결과를 네 가지로 확인한다. “1초 뒤 다시 지급하는 제한으로 도전당 한 번을 보장할 수 있을까?”를 물어 상태가 먼저 종료되는 이유를 말하게 한다. 도착 연결이 들어간 장소를 저장한다. 코인과 완주 횟수는 플레이 테스트 세션 값이며 장소 파일에는 편집 상태가 남는다.

15:55~16:00 · 휴식.

### 참고 자료
- [R-DEBOUNCE · Debounce patterns](https://create.roblox.com/docs/scripting/debounce) *(확인일: 2026-12-02 · Detect collisions)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-01 · 로컬 사본 내보내기 / .rbxl 형식)*
