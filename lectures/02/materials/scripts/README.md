# 2주차 실습 스크립트 & ObbySample 장애물 스크립트 안내

2주차 강의([슬라이드](../../index.html))에서 수강생이 직접 작성하는 **핵심 실습 스크립트 9종**과, 제공 예제(`ObbySample`) 내부에 들어 있는 **실제 장애물 스크립트 10종**을 한눈에 정리한 안내서다.

- 파일 확장자는 Rojo 표준 규칙(`.server.luau` = `Script`, `.client.luau` = `LocalScript`)을 따른다.
- Studio 내장 편집기로 실습할 때는 해당 파일을 열어 코드를 복사·붙여넣기하고, Rojo 사용자는 `src/` 폴더에 그대로 배치해 동기화할 수 있다.

---

## 1. 수강생 직접 작성 실습 스크립트 (9종)

| 번호 | 파일 | 슬라이드 | 유형 | Explorer 배치 위치 | 핵심 문법 · 확인 포인트 |
|---|---|---|---|---|---|
| 01 | [01-HelloScript.server.luau](01-HelloScript.server.luau) | [8장](../../index.html#/8) | `Script` | `ServerScriptService/HelloScript` | `print()`, `Output` 확인, 오타 복구 실습 |
| 02 | [02-ServerTest.server.luau](02-ServerTest.server.luau) | [26장](../../index.html#/26) | `Script` | `ServerScriptService/ServerTest` | `Output` `Show Context` → `Server` 확인 |
| 03 | [03-ClientTest.client.luau](03-ClientTest.client.luau) | [26장](../../index.html#/26) | `LocalScript` | `StarterPlayer/StarterPlayerScripts/ClientTest` | `Output` `Show Context` → `Client` 확인 |
| 04 | [04-BlinkScript.server.luau](04-BlinkScript.server.luau) | [27장](../../index.html#/27) | `Script` | `Workspace/BlinkPad/BlinkScript` | `script.Parent`, `while true do`, `task.wait(1)` |
| 05 | [05-ReactScript.server.luau](05-ReactScript.server.luau) | [28장](../../index.html#/28) | `Script` | `Workspace/TouchPad/ReactScript` | `Touched:Connect`, `Humanoid` 판별, `busy` debounce |
| 06 | [06-KillScript.server.luau](06-KillScript.server.luau) | [32장](../../index.html#/32) | `Script` | `Workspace/KillPart/KillScript` | `hum.Health = 0` 즉시 리스폰 |
| 07 | [07-FadeScript.server.luau](07-FadeScript.server.luau) | [33장](../../index.html#/33) | `Script` | `Workspace/FadePad/FadeScript` | `Transparency`, `CanCollide`, `task.wait()` 복구 |
| 08 | [08-BoostScript.server.luau](08-BoostScript.server.luau) | [34장](../../index.html#/34) | `Script` | `Workspace/BoostPad/BoostScript` | `UseJumpPower = false`, `JumpHeight` 일시 상승 |
| 09 | [09-ToggleUI.client.luau](09-ToggleUI.client.luau) | [39장](../../index.html#/39) | `LocalScript` | `StarterGui/TowerHud/HelpBtn/ToggleUI` | `Activated:Connect`, `not` 반전 토글, `if ~ else` |

---

## 2. `ObbySample` 실제 장애물 스크립트 비교 지도 (10종)

제공 예제(`ObbySample`, `Workspace.ObbySample.Obby`)에는 실제 타워 장애물을 구동하는 10종의 스크립트가 들어 있다. 수업에서 배운 기본 코드와 Studio 안의 실제 스크립트를 나란히 열어 비교하면 확장 원리를 빠르게 이해할 수 있다.

### A. 2주차 슬라이드와 직접 연결되는 추천 비교 스크립트 (4종)

| 스크립트 | Explorer 경로 (`Workspace.ObbySample.Obby.` 이하) | 연결 슬라이드 | 비교 학습 포인트 |
|---|---|---|---|
| `SfxPart.Script` | `Rest_1.SfxPart.Script` | [25장](../../index.html#/25) · [28장](../../index.html#/28) | 2교시 `local function onTouch(hit)` + `FindFirstChildOfClass("Humanoid")` + `isTouched` debounce + `task.wait(2)` 패턴의 실전 사운드 트리거 |
| `DamageBrick` | `Preview.Damage.DamageBrick` | [32장](../../index.html#/32) | 킬파트(`Health = 0`)와 대비되는 체력 감소형(`TakeDamage(20)` + 1초 debounce). 구버전 `wait(1)` → `task.wait(1)`, `hit.parent` → `hit.Parent` 개선 사례로도 활용 |
| `DisappearPart` | `Test_3.Sphere.DisappearPart` | [33장](../../index.html#/33) | 기본 `FadeScript`(즉시 `Transparency = 1`)의 심화 버전. `TweenService`로 1초 동안 서서히 투명해진 뒤 `CanCollide = false` → `task.wait(2)` → 부드럽게 복구 |
| `ConveyorBrick` | `Test_1.Conveyor.ConveyorBrick` | [24장](../../index.html#/24) · [35장](../../index.html#/35) | 3줄 초간단 컨베이어 벨트. 단, 구버전 `while wait() do`와 비권장 `Velocity` 대신 최신 `AssemblyLinearVelocity` + `task.wait()` 권장 안내 포인트 |

### B. 3교시 심화 · 복제 활용 가능 스크립트 (3종)

| 스크립트 | Explorer 경로 (`Workspace.ObbySample.Obby.` 이하) | 활용 시점 | 핵심 기믹과 사용 API |
|---|---|---|---|
| `RotatePart` | `Test_2.Normal.RotatePart` | [35장](../../index.html#/35) | `RunService.Heartbeat(dt)` + `CFrame.Angles`로 매 프레임 부드럽게 회전하는 장애물 |
| `ScalePart` | `Final_1.Normal.ScalePart` | [35장](../../index.html#/35) | `while true do` + `TweenService`(`Elastic`)로 크기가 커졌다 작아졌다 반복하는 발판 |
| `CelebrationTrigger` | `Final.VictoryTrigger.CelebrationTrigger` | [35장](../../index.html#/35) · [41장](../../index.html#/41) | 꼭대기 완주 축포. 플레이어별 쿨다운 테이블(`cooldowns[player]`), `Sound`, `ParticleEmitter`, `Debris` 조합 |

### C. 제공 에셋으로만 배치·복제 권장 (3종 · 3주차 이후 심화)

| 스크립트 | Explorer 경로 (`Workspace.ObbySample.Obby.` 이하) | 비고 |
|---|---|---|
| `ElevatorPart` | `Test_2.Elevator.ElevatorPart` | `AlignPosition` / `PrismaticConstraint` 물리 제약 기반 엘리베이터 |
| `MovingPlatformPhysics` | `Test_3.Normal.MovingPlatformPhysics` | `PrismaticConstraint` 기반 왕복 이동 발판 (87줄) |
| `TrollButton.Script` | `Troll_1.TrollButton.Script` | `RunService` + `TweenService` + `CollectionService` 기반 함정 버튼 (117줄) |

---

## 3. 구버전 API → 최신 Luau 현대화 메모

`ObbySample`처럼 기존 마켓플레이스/예제에서 가져온 스크립트에는 구버전 API가 섞여 있을 수 있다. 수업 중 수강생이 발견하면 아래 기준으로 최신화하도록 안내한다.

| 구버전 표현 (`ObbySample` 일부) | 최신 권장 표현 (2주차 기준) | 이유 |
|---|---|---|
| `wait(1)` / `while wait() do` | `task.wait(1)` / `while true do task.wait() end` | `task` 라이브러리가 엔진 스케줄러와 정확히 동기화됨 (`R-TASK-LIB`) |
| `hit.parent` (소문자) | `hit.Parent` (대문자) | 공식 속성 표기 일관성 및 자동 완성 호환 |
| `part.Velocity = Vector3.new(...)` | `part.AssemblyLinearVelocity = Vector3.new(...)` | `BasePart.Velocity`는 deprecated이며 공식 문서는 `AssemblyLinearVelocity` 권장 |
