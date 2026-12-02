# 3일차 슬라이드 내용 검증

표지의 시간표는 교수 설계이며, 미작성 본문은 draft로 표시한다.

| 화면 | 제목 | 상태 | 공식 근거 |
|---|---|---|---|
| 1 | 로블록스 게임 설계하기 | curriculum | — |
| 2 | 달려온 순서를 확인해 코스 완주를 판정합니다. | curriculum | — |
| 3 | 코스 A의 출발점과 ③번, 별 발판이 판정의 기준입니다. | verified | [R-LOCAL-OPEN](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md), [R-STUDIO-EXPLORER](https://create.roblox.com/docs/studio/explorer.md), [R-PART-TOUCHED](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-GLOBAL-LIGHT](https://create.roblox.com/docs/environment/lighting.md), [R-STUDIO-PROPERTIES](https://create.roblox.com/docs/studio/properties.md) |
| 4 | 발판에 닿으면 이벤트가 닿은 부품을 처리 함수에 넘깁니다. | verified | [R-PART-TOUCHED](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-PLAYER-FROM-CHARACTER](https://create.roblox.com/docs/reference/engine/classes/Players.md), [R-EVENT-CONNECT](https://create.roblox.com/docs/tutorials/fundamentals/coding-2/use-parameters-and-events.md), [R-PROMPT-TRAINING](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) |
| 5 | 처리 함수는 그 플레이어의 출발과 중간 통과 기록을 확인합니다. | verified | [R-PART-TOUCHED](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-LUAU-IF](https://create.roblox.com/docs/luau/control-structures.md), [R-SERVER-TIME](https://create.roblox.com/docs/reference/engine/classes/Workspace.md) |
| 6 | 유효한 도전은 종료를 먼저 기록해 보상을 한 번만 받습니다. | verified | [R-DEBOUNCE](https://create.roblox.com/docs/scripting/debounce), [R-LUAU-IF](https://create.roblox.com/docs/luau/control-structures.md), [R-OPERATORS](https://create.roblox.com/docs/luau/operators.md) |
| 7 | 이제 별 발판의 이벤트를 준비된 완주 처리 함수에 연결합니다. | verified | [R-LUAU-COMMENTS](https://create.roblox.com/docs/luau/comments.md), [R-EVENT-CONNECT](https://create.roblox.com/docs/tutorials/fundamentals/coding-2/use-parameters-and-events.md), [R-STUDIO-OUTPUT](https://create.roblox.com/docs/studio/output.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md) |
| 8 | 출발이나 ③번을 건너뛰면 정상에 닿아도 완주가 늘지 않습니다. | verified | [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-PROMPT-TRAINING](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md), [R-PART-TOUCHED](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-STUDIO-ONLY](https://create.roblox.com/docs/reference/engine/classes/RunService.md) |
| 9 | 정상 순서로 완주하면 별을 다시 밟아도 보상은 한 번입니다. | verified | [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-PLAYER-CONTROLS](https://create.roblox.com/docs/input.md), [R-PART-TOUCHED](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-DEBOUNCE](https://create.roblox.com/docs/scripting/debounce), [R-SERVER-TIME](https://create.roblox.com/docs/reference/engine/classes/Workspace.md), [R-SESSION-STATS](https://create.roblox.com/docs/players/leaderboards.md) |
| 10 | 결과가 다르면 출발 기록부터 연결까지 차례로 확인합니다. | verified | [R-PART-TOUCHED](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-SERVER-TIME](https://create.roblox.com/docs/reference/engine/classes/Workspace.md), [R-STUDIO-OUTPUT](https://create.roblox.com/docs/studio/output.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md) |
| 11 | 완주 판정을 확인한 A 코스는 다음 교시 보상 설계의 기준이 됩니다. | verified | [R-DEBOUNCE](https://create.roblox.com/docs/scripting/debounce), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-PLACE-FILE](https://create.roblox.com/docs/projects/place-files.md) |
| 12 | A에서 받은 보상으로 다음 도전을 준비합니다. | curriculum | — |
| 13 | 완주 보상은 훈련으로 얻는 코인과 같은 잔액에 쌓입니다. | verified | [R-LOCAL-OPEN](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md), [R-PROMPT-TRAINING](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md), [R-STUDIO-EXPLORER](https://create.roblox.com/docs/studio/explorer.md) |
| 14 | 게임은 완주한 코스의 보상을 찾아 한 번만 더합니다. | verified | [R-LUAU-TABLES](https://create.roblox.com/docs/luau/tables.md), [R-OPERATORS](https://create.roblox.com/docs/luau/operators.md), [R-LUAU-IF](https://create.roblox.com/docs/luau/control-structures.md) |
| 15 | 모은 코인으로 점프 1단계를 사면 B에 도전할 수 있습니다. | verified | [R-LUAU-IF](https://create.roblox.com/docs/luau/control-structures.md), [R-OPERATORS](https://create.roblox.com/docs/luau/operators.md), [R-JUMP-HEIGHT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) |
| 16 | B는 A의 판정 구조를 이어받고 더 높은 발판을 사용합니다. | verified | [R-MODEL-TOOLS](https://create.roblox.com/docs/parts/models.md), [R-PART-POSITION](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-PART-COLOR](https://create.roblox.com/docs/parts.md), [R-JUMP-HEIGHT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) |
| 17 | 먼저 A를 복제해 타워 반대편에 B를 배치합니다. | verified | [R-OBBY-DUPLICATE](https://create.roblox.com/docs/studio/explorer.md), [R-INSTANCE-NAME](https://create.roblox.com/docs/reference/engine/classes/Instance.md), [R-STUDIO-COMMAND](https://create.roblox.com/docs/studio/overview.md), [R-B-LAYOUT-TOOLS](https://create.roblox.com/docs/reference/engine/classes/RunService.md), [R-INSTANCE-CLONE](https://create.roblox.com/docs/reference/engine/classes/Instance.md), [R-PART-POSITION](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) |
| 18 | B의 첫 발판을 높이고 입구에서 필요한 단계와 보상을 확인합니다. | verified | [R-PART-POSITION](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-STUDIO-PROPERTIES](https://create.roblox.com/docs/studio/properties.md), [R-LUAU-TABLES](https://create.roblox.com/docs/luau/tables.md), [R-LOCAL-OPEN](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md) |
| 19 | 한 번의 플레이에서 A 완주부터 B 입장까지 이어 봅니다. | verified | [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-PROMPT-TRAINING](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md), [R-PLAYER-CONTROLS](https://create.roblox.com/docs/input.md), [R-JUMP-HEIGHT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) |
| 20 | B에서 완주한 뒤 정상에 다시 닿아도 같은 도전의 보상은 한 번만 받습니다. | verified | [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-PLAYER-CONTROLS](https://create.roblox.com/docs/input.md), [R-PART-TOUCHED](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-LUAU-TABLES](https://create.roblox.com/docs/luau/tables.md), [R-TRAINING-SIGN](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) |
| 21 | 이제 실패 이후의 재도전을 검증할 차례입니다. | verified | [R-PLACE-FILE](https://create.roblox.com/docs/projects/place-files.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-TRAINING-SIGN](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) |
| 22 | 플레이어가 실패해도 다시 도전할 수 있게 만듭니다. | curriculum | — |
| 23 | 먼저 플레이어가 발을 딛기 전에 위험 구역을 알아야 합니다. | verified | [R-LOCAL-OPEN](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md), [R-PART-COLOR](https://create.roblox.com/docs/parts.md), [R-VILLAGE-MATERIALS](https://create.roblox.com/docs/parts/materials.md), [R-LAVA-TOUCH](https://create.roblox.com/docs/tutorials/use-case-tutorials/scripting/basic-scripting/deadly-lava.md) |
| 24 | 용암에 닿으면 접촉 이벤트가 캐릭터의 체력을 0으로 만듭니다. | verified | [R-PART-TOUCHED](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-LAVA-TOUCH](https://create.roblox.com/docs/tutorials/use-case-tutorials/scripting/basic-scripting/deadly-lava.md), [R-HUMANOID-DEATH](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md) |
| 25 | 사망과 취소는 모두 이번 도전의 진행을 초기화합니다. | verified | [R-HUMANOID-DEATH](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md), [R-CHARACTER-RESPAWN](https://create.roblox.com/docs/reference/engine/classes/Player.md), [R-JUMP-HEIGHT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md), [R-GUI-ACTIVATED](https://create.roblox.com/docs/reference/engine/classes/GuiButton.md), [R-REMOTE-FIRE-SERVER](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md) |
| 26 | 낙하와 취소를 먼저 검증한 뒤 발판 간격을 바꿔 착지를 비교할 수 있습니다. | verified | [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-PART-POSITION](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-JUMP-HEIGHT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md), [R-PLAYER-CONTROLS](https://create.roblox.com/docs/input.md) |
| 27 | A의 용암과 경고를 복제해 B의 위험 구역을 만듭니다. | verified | [R-OBBY-DUPLICATE](https://create.roblox.com/docs/studio/explorer.md), [R-PART-POSITION](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-STUDIO-PROPERTIES](https://create.roblox.com/docs/studio/properties.md), [R-PART-TOUCHED](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-PART-PHYSICS](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-TRAINING-SIGN](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) |
| 28 | 용암에 떨어져도 얻어 둔 코인과 강화는 남습니다. | verified | [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-PROMPT-TRAINING](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md), [R-HUMANOID-DEATH](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md), [R-CHARACTER-RESPAWN](https://create.roblox.com/docs/reference/engine/classes/Player.md), [R-JUMP-HEIGHT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) |
| 29 | 도전 중에는 시설을 잠그고 취소를 누르면 마을로 돌아갑니다. | verified | [R-GUI-ACTIVATED](https://create.roblox.com/docs/reference/engine/classes/GuiButton.md), [R-REMOTE-FIRE-SERVER](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md), [R-PROMPT-TRAINING](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md) |
| 30 | 두 가지 재도전을 확인했으면 ①에서 ②로 뛰는 기준을 잡을 수 있습니다. | verified | [R-PLAYER-CONTROLS](https://create.roblox.com/docs/input.md), [R-JUMP-HEIGHT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md), [R-PART-POSITION](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) |
| 31 | ②번을 한 스터드 옮긴 뒤 같은 조건에서 다시 뜁니다. | verified | [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-PART-POSITION](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-STUDIO-PROPERTIES](https://create.roblox.com/docs/studio/properties.md), [R-JUMP-HEIGHT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md), [R-PLAYER-CONTROLS](https://create.roblox.com/docs/input.md) |
| 32 | 다음 회차에는 다시 도전한 결과를 기록으로 비교합니다. | verified | [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-PLACE-FILE](https://create.roblox.com/docs/projects/place-files.md) |

## R-B-LAYOUT-TOOLS · RunService
확인일: 2026-12-02 / 확인 범위: Methods: IsEdit / IsRunning

IsEdit는 Studio 편집 상태인지 알려 준다. 제공 배치 보조 파일은 편집 상태에서 복제한 B 오브젝트를 정렬한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/RunService.md)

## R-CHARACTER-RESPAWN · Player
확인일: 2026-12-02 / 확인 범위: Event: CharacterAdded / Property: RespawnLocation

CharacterAdded는 캐릭터가 처음 생성되거나 부활할 때 발생한다. 수업은 마을의 SpawnLocation을 RespawnLocation으로 지정하고 캐릭터가 생길 때 현재 점프 단계를 적용한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Player.md)

## R-DEBOUNCE · Debounce patterns
확인일: 2026-12-02 / 확인 범위: Detect collisions

물리 접촉에서 Touched가 짧은 시간에 여러 번 발생할 수 있다. 공식 예시는 일정 시간 동안 처리 빈도를 제한한다. 코스의 중간 확인 및 도전당 한 번 지급은 별도 게임 상태 규칙이다.

[공식 문서](https://create.roblox.com/docs/scripting/debounce)

## R-EVENT-CONNECT · Use parameters and events
확인일: 2026-12-02 / 확인 범위: Connect to an event / 이벤트 예제

Connect로 이벤트에 실행할 함수를 연결한다. 이벤트에서 전달하는 인수를 함수 매개변수에서 사용할 수 있다.

[공식 문서](https://create.roblox.com/docs/tutorials/fundamentals/coding-2/use-parameters-and-events.md)

## R-GLOBAL-LIGHT · Global lighting
확인일: 2026-12-02 / 확인 범위: Intensity / Brightness, Environment / ClockTime and TimeOfDay

Lighting.Brightness는 햇빛·달빛의 조명 강도에 영향을 준다. ClockTime은 시간을 숫자로 나타내며 TimeOfDay와 연동된다. 비교를 위해 시점·밝기를 고정하고 13.5와 18.25를 적용한 것은 수업 설계다.

[공식 문서](https://create.roblox.com/docs/environment/lighting.md)

## R-GUI-ACTIVATED · GuiButton
확인일: 2026-12-02 / 확인 범위: Event: Activated

클라이언트의 GuiButton.Activated는 버튼 클릭이나 해당 입력으로 활성화될 때 호출된다. 수업의 취소 버튼은 이 시점에 서버에 취소 요청을 보낸다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/GuiButton.md)

## R-HUMANOID-DEATH · Humanoid
확인일: 2026-12-02 / 확인 범위: Property: Health / Event: Died

Health는 현재 체력이다. Died는 Humanoid가 사망했을 때 발생한다. 수업의 Bootstrap은 진행 중 사망을 받아 도전 상태를 초기화한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md)

## R-INSTANCE-CLONE · Instance
확인일: 2026-12-02 / 확인 범위: Method: Clone

Clone은 Archivable인 객체와 자손을 복제하고 복제본의 Parent는 처음에 nil이다. 제공 코드는 ApproachA를 복제한 뒤 ApproachB를 Village 아래에 둔다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Instance.md)

## R-INSTANCE-NAME · Instance
확인일: 2026-12-01 / 확인 범위: Property: Instance.Name

Name은 객체를 가리키는 읽기·쓰기 가능한 이름이며 고유할 필요가 없다. 수업에서는 삽입한 블록 하나를 다시 찾기 위한 이름으로 사용한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Instance.md)

## R-JUMP-HEIGHT · Humanoid
확인일: 2026-12-02 / 확인 범위: Properties: JumpHeight / UseJumpPower

JumpHeight는 점프 높이를 스터드 단위로 설정한다. UseJumpPower가 false이면 JumpHeight가 사용된다. 단계별 설정값과 높이 8의 체험대는 수업 프로젝트의 설계다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md)

## R-LAVA-TOUCH · Deadly lava
확인일: 2026-12-02 / 확인 범위: Connect to an event / Check the humanoid / Set character health

공식 예제는 용암 Part에 Touched를 연결해 닿은 캐릭터의 Humanoid를 찾고 Health를 0으로 설정한다. 수업 템플릿은 Hazards 아래의 부품에 미리 같은 이벤트 처리 흐름을 연결한다.

[공식 문서](https://create.roblox.com/docs/tutorials/use-case-tutorials/scripting/basic-scripting/deadly-lava.md)

## R-LOCAL-OPEN · MicroProfiler walkthrough
확인일: 2026-12-01 / 확인 범위: 도입의 Open from File / Identify the issue 첫 단계

Studio의 Open from File로 로컬 장소를 연 뒤 Play 또는 F5로 실행하는 단계를 확인했다. 이 수업에서는 로컬 파일 열기와 실행만 사용한다.

[공식 문서](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md)

## R-LUAU-COMMENTS · Comments
확인일: 2026-12-02 / 확인 범위: Single-line comments

문자열 밖에서 --로 시작한 부분은 줄 끝까지 주석이다. 준비된 도착 이벤트 연결 줄에서 --를 제거하면 실행 코드로 바뀐다.

[공식 문서](https://create.roblox.com/docs/luau/comments.md)

## R-LUAU-IF · Control structures
확인일: 2026-12-02 / 확인 범위: If statements

if는 조건이 참일 때 then의 블록을 실행한다. 선택 사항인 else는 앞선 조건이 거짓일 때 실행된다. 실습 게임은 잔액 부족 시 return으로 나가고, 통과하면 아래의 차감 단계로 이어진다.

[공식 문서](https://create.roblox.com/docs/luau/control-structures.md)

## R-LUAU-TABLES · Tables
확인일: 2026-12-02 / 확인 범위: Dictionaries

딕셔너리는 이름으로 값을 찾는 테이블이다. 문자열 키는 .key 또는 ["key"]로 읽을 수 있다. 수업 게임은 코스 이름 A·B로 보상과 입장 요구 단계를 찾는다.

[공식 문서](https://create.roblox.com/docs/luau/tables.md)

## R-MODEL-TOOLS · Models
확인일: 2026-12-02 / 확인 범위: Create models / Select models / Transform models

Model로 여러 부품을 묶을 수 있고 선택한 Model 전체에 이동·회전·크기 조절 도구를 적용할 수 있다. 두 건물을 한 채씩 편집하도록 묶은 것은 시작 파일의 구성이다.

[공식 문서](https://create.roblox.com/docs/parts/models.md)

## R-OBBY-DUPLICATE · Explorer window
확인일: 2026-12-01 / 확인 범위: Duplicate and paste / Contextual options

Duplicate는 Explorer에서 선택한 대상을 같은 부모 아래 복제한다. Windows는 Ctrl+D, Mac은 ⌘D이며 대상의 우클릭 메뉴에서도 Duplicate를 선택할 수 있다. 복제 직후 Move로 착지 위치를 벌리고 이름을 확인하는 것은 수업 절차다.

[공식 문서](https://create.roblox.com/docs/studio/explorer.md)

## R-OPERATORS · Operators
확인일: 2026-12-02 / 확인 범위: Relational / Arithmetic / Compound assignment

+와 -는 수의 덧셈과 뺄셈이다. <와 ==는 비교하여 참·거짓을 구한다. 단순 필드 s.Coins를 갱신하는 예에서 +=와 -=는 계산한 결과를 기존 필드에 다시 저장한다.

[공식 문서](https://create.roblox.com/docs/luau/operators.md)

## R-PART-COLOR · Parts
확인일: 2026-12-01 / 확인 범위: Color / Color Popup / Scale

Properties의 Color 옆 색상 칸에서 선택한 Part의 색을 바꿀 수 있다. Scale은 선택한 축 방향으로 크기를 조절한다. 넓고 노란 도착판은 수업용 표식이다.

[공식 문서](https://create.roblox.com/docs/parts.md)

## R-PART-PHYSICS · BasePart
확인일: 2026-12-01 / 확인 범위: Properties: Anchored / CanCollide

Anchored는 중력과 물리적 힘에 의한 이동을 막고 CanCollide는 다른 물체와의 물리 충돌을 정한다. 고정·충돌을 독립적으로 바꾸는 실험은 기본 충돌 그룹·단일 블록·충돌 가능한 바닥에서 설명한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/BasePart.md)

## R-PART-POSITION · BasePart
확인일: 2026-12-02 / 확인 범위: Property: Position

Position은 Part의 X·Y·Z 위치를 나타낸다. 수업에서는 B의 Pad1과 흰 가장자리 Edge1의 Y를 같은 양만큼 높인다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/BasePart.md)

## R-PART-TOUCHED · BasePart
확인일: 2026-12-02 / 확인 범위: Event: Touched / Property: CanTouch

물리 이동으로 두 Part가 접촉하면 Touched가 발생하고 닿은 상대 Part가 전달된다. CFrame 변경으로 두 Part를 겹치기만 하면 이벤트가 발생하지 않는다. CanTouch가 접촉 이벤트 여부에 관여한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/BasePart.md)

## R-PLACE-FILE · Place files
확인일: 2026-12-01 / 확인 범위: 로컬 사본 내보내기 / .rbxl 형식

File 메뉴의 Save to File 또는 Download a Copy로 로컬 사본을 만들 수 있다. .rbxl은 바이너리 장소 파일이다.

[공식 문서](https://create.roblox.com/docs/projects/place-files.md)

## R-PLAYER-CONTROLS · Input
확인일: 2026-12-01 / 확인 범위: Default bindings / Character

기본 캐릭터의 키보드 조작에서 W·A·S·D는 이동, Space는 점프다. 강의는 PC에서 새 Baseplate로 진행한다.

[공식 문서](https://create.roblox.com/docs/input.md)

## R-PLAYER-FROM-CHARACTER · Players
확인일: 2026-12-02 / 확인 범위: Method: GetPlayerFromCharacter

캐릭터 Model에 연결된 Player를 찾고 대응하는 Player가 없으면 nil을 반환한다. 수업의 playerFromHit은 상대 Part의 조상 Model을 이 메서드에 전달한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Players.md)

## R-PROMPT-TRAINING · ProximityPrompt
확인일: 2026-12-02 / 확인 범위: ActionText / KeyboardKeyCode / HoldDuration / Triggered

ActionText는 표시되는 행동 문구다. 키 입력과 HoldDuration 조건을 충족하면 Triggered가 발생하고 해당 Player가 전달된다. 2초의 지급 간격은 수업 게임의 별도 규칙이다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md)

## R-REMOTE-FIRE-SERVER · RemoteEvent
확인일: 2026-12-02 / 확인 범위: Method: FireServer / Event: OnServerEvent

FireServer는 클라이언트에서 서버의 OnServerEvent를 일으키고 서버에서는 호출한 Player를 함께 받는다. 수업의 취소 요청에서 서버가 해당 플레이어의 도전 상태를 초기화한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md)

## R-SERVER-TIME · Workspace
확인일: 2026-12-02 / 확인 범위: Method: GetServerTimeNow

서버 기준 시각을 얻을 수 있다. 수업의 도전 로직은 출발·중간 확인 때의 시각으로 경과 시간을 비교한다. 최소 시간은 수업 게임 설정이다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Workspace.md)

## R-SESSION-STATS · Leaderboards
확인일: 2026-12-02 / 확인 범위: Manage session leaderboards with leaderstats / Set up leaderstats / Add stats

Player 아래 소문자 leaderstats 폴더에 정수 값 등을 두어 세션 통계를 표시한다. 수업에서는 State.Sync가 완주 IntValue를 업데이트한다.

[공식 문서](https://create.roblox.com/docs/players/leaderboards.md)

## R-STUDIO-COMMAND · Studio interface
확인일: 2026-12-02 / 확인 범위: Command Bar

Script 탭 또는 Window → Script 메뉴에서 Command Bar를 열어 Luau를 바로 실행할 수 있다. 실습 예제에서는 출력만 확인한다.

[공식 문서](https://create.roblox.com/docs/studio/overview.md)

## R-STUDIO-EXPLORER · Explorer window
확인일: 2026-12-01 / 확인 범위: 소개 / Parent-child hierarchy / Object insertion

Window 메뉴 또는 Home에서 Explorer를 열 수 있으며, Workspace 아래에 3D 물체가 놓인다. 부모 행 옆의 화살표로 자식 항목을 펼친다.

[공식 문서](https://create.roblox.com/docs/studio/explorer.md)

## R-STUDIO-ONLY · RunService
확인일: 2026-12-02 / 확인 범위: Method: IsStudio

IsStudio는 실행 환경이 Studio인지 반환한다. 배포한 수업용 파일에서 검증 이동 지점의 생성과 입력 처리를 Studio에서만 실행하도록 감쌌다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/RunService.md)

## R-STUDIO-OUTPUT · Output window
확인일: 2026-12-02 / 확인 범위: 소개 / Toolbar

Window 메뉴와 Script 탭에서 Output을 열 수 있다. 스크립트 오류와 print 호출의 출력이 보인다.

[공식 문서](https://create.roblox.com/docs/studio/output.md)

## R-STUDIO-PROPERTIES · Properties window
확인일: 2026-12-01 / 확인 범위: 선택 대상과 창 제목 / 좌표 입력 / Property filter

Window 또는 Home에서 여는 Properties는 선택한 대상의 이름·클래스를 표시한다. 속성 필드에서 값을 편집하며 Size의 X·Y·Z 성분을 한꺼번에 또는 따로 입력할 수 있다.

[공식 문서](https://create.roblox.com/docs/studio/properties.md)

## R-TEST-MODE · Studio testing modes
확인일: 2026-12-01 / 확인 범위: Playtesting: Test, Play, Stop / Toggle client/server: Client Mode

Test를 고른 뒤 Play를 누르면 아바타가 등장한다. Stop은 시뮬레이션을 끝내고 편집 상태로 복귀한다. 첫 테스트의 도구 화면은 공식 문서의 Mezzanine-Testing-Mode-Test.png를 그대로 사용해 Test와 Play 위치를 보여준다.

[공식 문서](https://create.roblox.com/docs/studio/testing-modes.md)

## R-TRAINING-SIGN · TextLabel
확인일: 2026-12-02 / 확인 범위: Property: Text

Text는 TextLabel에 표시하는 문자열이다. 연결된 수업용 표지의 RewardText를 바꾸는 경로를 시작 파일에서 확인했다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md)

## R-VILLAGE-MATERIALS · Materials
확인일: 2026-12-02 / 확인 범위: 소개 / Apply materials / Material widget / Base materials

Part에 기본 재질을 적용하면 표면 외형과 재질에 따른 물리적 성질이 정해진다. 길의 Cobblestone과 입구의 WoodPlanks는 수업에서 비교할 선택이다.

[공식 문서](https://create.roblox.com/docs/parts/materials.md)
