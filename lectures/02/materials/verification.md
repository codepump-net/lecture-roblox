# 2일차 슬라이드 내용 검증

표지의 시간표는 교수 설계이며, 미작성 본문은 draft로 표시한다.

| 화면 | 제목 | 상태 | 공식 근거 |
|---|---|---|---|
| 1 | 로블록스 개발의 핵심 개념 배우기 | curriculum | — |
| 2 | 타워 입구를 쉽게 찾을 수 있는 마을을 만듭니다. | curriculum | — |
| 3 | 광장에서 길을 찾으려면 타워와 첫 갈림길이 함께 보여야 합니다. | verified | [R-LOCAL-OPEN](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-STUDIO-WINDOWS](https://create.roblox.com/docs/tutorials/curriculums/studio/explore-ui.md) |
| 4 | 두 집을 길 양옆으로 옮기면 광장에서 갈림길이 드러납니다. | verified | [R-MODEL-TOOLS](https://create.roblox.com/docs/parts/models.md), [R-PART-TOOLS](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md), [R-STUDIO-EXPLORER](https://create.roblox.com/docs/studio/explorer.md) |
| 5 | 길과 출발 발판의 색과 재질을 달리하면 어디서 점프할지 보입니다. | verified | [R-VILLAGE-MATERIALS](https://create.roblox.com/docs/parts/materials.md), [R-PART-COLOR](https://create.roblox.com/docs/parts.md), [R-STUDIO-PROPERTIES](https://create.roblox.com/docs/studio/properties.md) |
| 6 | 같은 길도 해가 기울면 눈에 띄는 단서가 달라집니다. | verified | [R-GLOBAL-LIGHT](https://create.roblox.com/docs/environment/lighting.md) |
| 7 | 갈림길에 놓을 소품은 모양과 표면을 따로 살펴 고릅니다. | verified | [R-STUDS](https://create.roblox.com/docs/reference/engine/enums/SurfaceType.md), [R-MESH](https://create.roblox.com/docs/reference/engine/classes/MeshPart.md), [R-MODEL-TOOLS](https://create.roblox.com/docs/parts/models.md), [R-OBBY-DUPLICATE](https://create.roblox.com/docs/studio/explorer.md) |
| 8 | 먼저 두 건물과 바닥을 배치해 광장에서 입구까지 길을 잇습니다. | verified | [R-MODEL-TOOLS](https://create.roblox.com/docs/parts/models.md), [R-PART-TOOLS](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md), [R-STUDIO-PROPERTIES](https://create.roblox.com/docs/studio/properties.md), [R-PART-COLOR](https://create.roblox.com/docs/parts.md), [R-VILLAGE-MATERIALS](https://create.roblox.com/docs/parts/materials.md) |
| 9 | 그 길에 어울리는 시간대를 고르면 입구가 어떻게 보이는지 확인할 수 있습니다. | verified | [R-GLOBAL-LIGHT](https://create.roblox.com/docs/environment/lighting.md), [R-OBBY-DUPLICATE](https://create.roblox.com/docs/studio/explorer.md), [R-MODEL-TOOLS](https://create.roblox.com/docs/parts/models.md), [R-INSTANCE-NAME](https://create.roblox.com/docs/reference/engine/classes/Instance.md) |
| 10 | 직접 걸어 보면 위에서 놓친 가림과 끊긴 길을 찾을 수 있습니다. | verified | [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-PLAYER-CONTROLS](https://create.roblox.com/docs/input.md), [R-MODEL-TOOLS](https://create.roblox.com/docs/parts/models.md), [R-PART-TOOLS](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) |
| 11 | 마을을 저장하고 고른 시간대를 다음 교시의 훈련 마을로 가져갑니다. | verified | [R-GLOBAL-LIGHT](https://create.roblox.com/docs/environment/lighting.md), [R-STUDIO-PROPERTIES](https://create.roblox.com/docs/studio/properties.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-PLACE-FILE](https://create.roblox.com/docs/projects/place-files.md) |
| 12 | 이번에는 훈련장에서 행동을 코인 보상으로 연결합니다. | curriculum | — |
| 13 | 훈련이 성공했는지는 화면의 코인 잔액으로 확인합니다. | verified | [R-LOCAL-OPEN](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-PROMPT-TRAINING](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md), [R-GLOBAL-LIGHT](https://create.roblox.com/docs/environment/lighting.md), [R-STUDIO-PROPERTIES](https://create.roblox.com/docs/studio/properties.md) |
| 14 | 잔액을 변수에 담으면 보상을 더한 결과를 다시 저장할 수 있습니다. | verified | [R-VARIABLES](https://create.roblox.com/docs/luau/variables.md), [R-OPERATORS](https://create.roblox.com/docs/luau/operators.md), [R-SCRIPT-INTRO](https://create.roblox.com/docs/tutorials/fundamentals/coding-1/create-a-script.md), [R-STUDIO-OUTPUT](https://create.roblox.com/docs/studio/output.md), [R-SCRIPT-ENABLED](https://create.roblox.com/docs/reference/engine/classes/BaseScript.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md) |
| 15 | 마을에서는 훈련 이벤트가 그 계산을 실행할 때를 알려 줍니다. | verified | [R-PROMPT-TRAINING](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md), [R-EVENT-CONNECT](https://create.roblox.com/docs/tutorials/fundamentals/coding-2/use-parameters-and-events.md), [R-OPERATORS](https://create.roblox.com/docs/luau/operators.md) |
| 16 | 보상 숫자와 화면 문구를 함께 맞춰야 안내한 만큼 코인이 들어옵니다. | verified | [R-PROMPT-TRAINING](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md), [R-TRAINING-SIGN](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) |
| 17 | 먼저 짧은 스크립트에서 보상을 두 배로 바꿔 결과를 예측합니다. | verified | [R-VARIABLES](https://create.roblox.com/docs/luau/variables.md), [R-STUDIO-OUTPUT](https://create.roblox.com/docs/studio/output.md), [R-SCRIPT-ENABLED](https://create.roblox.com/docs/reference/engine/classes/BaseScript.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md) |
| 18 | 그다음 기본 보상으로 세 번 훈련해 비교 기준을 잡습니다. | verified | [R-PROMPT-TRAINING](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md) |
| 19 | 보상과 안내를 10으로 맞추고 같은 훈련을 세 번 반복합니다. | verified | [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-PROMPT-TRAINING](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md), [R-TRAINING-SIGN](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) |
| 20 | 두 번의 실습에서 늘어난 코인을 비교해 바뀐 보상을 확인합니다. | verified | [R-PROMPT-TRAINING](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md), [R-TRAINING-SIGN](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md) |
| 21 | 훈련 기능을 저장하고 다음 교시에는 코인을 다시 모아 점프를 강화합니다. | verified | [R-VARIABLES](https://create.roblox.com/docs/luau/variables.md), [R-PLACE-FILE](https://create.roblox.com/docs/projects/place-files.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md) |
| 22 | 이제 훈련으로 모은 코인으로 점프를 강화합니다. | curriculum | — |
| 23 | 점프 공방에서 강화를 누르면 게임이 잔액과 가격을 확인합니다. | verified | [R-LOCAL-OPEN](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-PROMPT-TRAINING](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md), [R-JUMP-HEIGHT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) |
| 24 | Luau의 조건문은 비교 결과에 따라 실행할 줄을 고릅니다. | verified | [R-LUAU-IF](https://create.roblox.com/docs/luau/control-structures.md), [R-VARIABLES](https://create.roblox.com/docs/luau/variables.md), [R-OPERATORS](https://create.roblox.com/docs/luau/operators.md), [R-STUDIO-OUTPUT](https://create.roblox.com/docs/studio/output.md), [R-STUDIO-COMMAND](https://create.roblox.com/docs/studio/overview.md) |
| 25 | 공방은 코인이 부족하면 구매를 끝내고 충분하면 비용을 차감합니다. | verified | [R-LUAU-IF](https://create.roblox.com/docs/luau/control-structures.md), [R-LUAU-FUNCTIONS](https://create.roblox.com/docs/luau/functions.md), [R-OPERATORS](https://create.roblox.com/docs/luau/operators.md), [R-JUMP-HEIGHT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) |
| 26 | 가격은 필요한 훈련 횟수를, 강화 높이는 닿을 수 있는 곳을 바꿉니다. | verified | [R-JUMP-HEIGHT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md), [R-OPERATORS](https://create.roblox.com/docs/luau/operators.md), [R-PLAYER-CONTROLS](https://create.roblox.com/docs/input.md) |
| 27 | 실습에서는 바꾼 가격과 높이를 공방 표지에도 표시합니다. | verified | [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-TRAINING-SIGN](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md), [R-PART-COLOR](https://create.roblox.com/docs/parts.md), [R-STUDIO-PROPERTIES](https://create.roblox.com/docs/studio/properties.md), [R-JUMP-HEIGHT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) |
| 28 | 잔액 10과 15에서 각각 요청해 구매 조건의 경계를 확인합니다. | verified | [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-PROMPT-TRAINING](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md), [R-JUMP-HEIGHT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) |
| 29 | 같은 체험대에서 강화 전후의 착지를 비교하고 적용된 높이는 HUD에서 확인합니다. | verified | [R-JUMP-HEIGHT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md), [R-PLAYER-CONTROLS](https://create.roblox.com/docs/input.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md) |
| 30 | 잔액·단계·착지를 함께 보면 어느 부분을 고칠지 알 수 있습니다. | verified | [R-JUMP-HEIGHT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-PLAYER-CONTROLS](https://create.roblox.com/docs/input.md), [R-OPERATORS](https://create.roblox.com/docs/luau/operators.md) |
| 31 | 강화 결과를 저장하고 다음 회차에는 공통 설정에서 코스 도전을 시작합니다. | verified | [R-VARIABLES](https://create.roblox.com/docs/luau/variables.md), [R-OPERATORS](https://create.roblox.com/docs/luau/operators.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-PLACE-FILE](https://create.roblox.com/docs/projects/place-files.md), [R-GLOBAL-LIGHT](https://create.roblox.com/docs/environment/lighting.md) |

## R-EVENT-CONNECT · Use parameters and events
확인일: 2026-12-02 / 확인 범위: Connect to an event / 이벤트 예제

Connect로 이벤트에 실행할 함수를 연결한다. 이벤트에서 전달하는 인수를 함수 매개변수에서 사용할 수 있다.

[공식 문서](https://create.roblox.com/docs/tutorials/fundamentals/coding-2/use-parameters-and-events.md)

## R-GLOBAL-LIGHT · Global lighting
확인일: 2026-12-02 / 확인 범위: Intensity / Brightness, Environment / ClockTime and TimeOfDay

Lighting.Brightness는 햇빛·달빛의 조명 강도에 영향을 준다. ClockTime은 시간을 숫자로 나타내며 TimeOfDay와 연동된다. 비교를 위해 시점·밝기를 고정하고 13.5와 18.25를 적용한 것은 수업 설계다.

[공식 문서](https://create.roblox.com/docs/environment/lighting.md)

## R-INSTANCE-NAME · Instance
확인일: 2026-12-01 / 확인 범위: Property: Instance.Name

Name은 객체를 가리키는 읽기·쓰기 가능한 이름이며 고유할 필요가 없다. 수업에서는 삽입한 블록 하나를 다시 찾기 위한 이름으로 사용한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Instance.md)

## R-JUMP-HEIGHT · Humanoid
확인일: 2026-12-02 / 확인 범위: Properties: JumpHeight / UseJumpPower

JumpHeight는 점프 높이를 스터드 단위로 설정한다. UseJumpPower가 false이면 JumpHeight가 사용된다. 단계별 설정값과 높이 8의 체험대는 수업 프로젝트의 설계다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md)

## R-LOCAL-OPEN · MicroProfiler walkthrough
확인일: 2026-12-01 / 확인 범위: 도입의 Open from File / Identify the issue 첫 단계

Studio의 Open from File로 로컬 장소를 연 뒤 Play 또는 F5로 실행하는 단계를 확인했다. 이 수업에서는 로컬 파일 열기와 실행만 사용한다.

[공식 문서](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md)

## R-LUAU-FUNCTIONS · Functions
확인일: 2026-12-02 / 확인 범위: Basic functions / Return

함수 본문에서 return은 결과를 반환하고 그 함수의 실행을 끝낸다. Economy.Buy는 잔액이 부족하면 false를 반환하여 차감 줄에 도달하지 않는다.

[공식 문서](https://create.roblox.com/docs/luau/functions.md)

## R-LUAU-IF · Control structures
확인일: 2026-12-02 / 확인 범위: If statements

if는 조건이 참일 때 then의 블록을 실행한다. 선택 사항인 else는 앞선 조건이 거짓일 때 실행된다. 실습 게임은 잔액 부족 시 return으로 나가고, 통과하면 아래의 차감 단계로 이어진다.

[공식 문서](https://create.roblox.com/docs/luau/control-structures.md)

## R-MESH · MeshPart
확인일: 2026-12-02 / 확인 범위: Description / MeshId / TextureID

MeshPart는 사용자 정의 형태의 BasePart다. MeshId는 메시 형상을 가리키고 TextureID는 메시 표면 이미지의 참조다. TextureID를 비우면 해당 텍스처가 적용되지 않는다. 이 예제는 제공된 MeshPart를 사용하며 MeshId는 읽어서 비교한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/MeshPart.md)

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

## R-PART-TOOLS · Work with parts
확인일: 2026-12-01 / 확인 범위: Insert parts / Customize course / Anchor platforms

Home의 Part 메뉴에서 블록을 넣고 축 손잡이로 위치·크기·방향을 바꾼다. F로 초점, 우클릭 드래그로 카메라 회전, 여러 각도에서 점프 거리 확인을 설명한다. 공식 그림 assets/modeling/parts/Transform-Rotate-SM.png의 고리와 축 표기를 사용한다.

[공식 문서](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md)

## R-PLACE-FILE · Place files
확인일: 2026-12-01 / 확인 범위: 로컬 사본 내보내기 / .rbxl 형식

File 메뉴의 Save to File 또는 Download a Copy로 로컬 사본을 만들 수 있다. .rbxl은 바이너리 장소 파일이다.

[공식 문서](https://create.roblox.com/docs/projects/place-files.md)

## R-PLAYER-CONTROLS · Input
확인일: 2026-12-01 / 확인 범위: Default bindings / Character

기본 캐릭터의 키보드 조작에서 W·A·S·D는 이동, Space는 점프다. 강의는 PC에서 새 Baseplate로 진행한다.

[공식 문서](https://create.roblox.com/docs/input.md)

## R-PROMPT-TRAINING · ProximityPrompt
확인일: 2026-12-02 / 확인 범위: ActionText / KeyboardKeyCode / HoldDuration / Triggered

ActionText는 표시되는 행동 문구다. 키 입력과 HoldDuration 조건을 충족하면 Triggered가 발생하고 해당 Player가 전달된다. 2초의 지급 간격은 수업 게임의 별도 규칙이다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md)

## R-SCRIPT-ENABLED · BaseScript
확인일: 2026-12-02 / 확인 범위: Property: Enabled

Enabled로 해당 Script의 실행 여부를 정한다. 연습 Script만 켜고 끄는 절차에 적용한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/BaseScript.md)

## R-SCRIPT-INTRO · Create a script
확인일: 2026-12-02 / 확인 범위: Create a script / Test output / Create variables

ServerScriptService의 Script를 편집하고 테스트하여 Output에서 print 결과를 확인한 뒤 Stop으로 돌아온다.

[공식 문서](https://create.roblox.com/docs/tutorials/fundamentals/coding-1/create-a-script.md)

## R-STUDIO-COMMAND · Studio interface
확인일: 2026-12-02 / 확인 범위: Command Bar

Script 탭 또는 Window → Script 메뉴에서 Command Bar를 열어 Luau를 바로 실행할 수 있다. 실습 예제에서는 출력만 확인한다.

[공식 문서](https://create.roblox.com/docs/studio/overview.md)

## R-STUDIO-EXPLORER · Explorer window
확인일: 2026-12-01 / 확인 범위: 소개 / Parent-child hierarchy / Object insertion

Window 메뉴 또는 Home에서 Explorer를 열 수 있으며, Workspace 아래에 3D 물체가 놓인다. 부모 행 옆의 화살표로 자식 항목을 펼친다.

[공식 문서](https://create.roblox.com/docs/studio/explorer.md)

## R-STUDIO-OUTPUT · Output window
확인일: 2026-12-02 / 확인 범위: 소개 / Toolbar

Window 메뉴와 Script 탭에서 Output을 열 수 있다. 스크립트 오류와 print 호출의 출력이 보인다.

[공식 문서](https://create.roblox.com/docs/studio/output.md)

## R-STUDIO-PROPERTIES · Properties window
확인일: 2026-12-01 / 확인 범위: 선택 대상과 창 제목 / 좌표 입력 / Property filter

Window 또는 Home에서 여는 Properties는 선택한 대상의 이름·클래스를 표시한다. 속성 필드에서 값을 편집하며 Size의 X·Y·Z 성분을 한꺼번에 또는 따로 입력할 수 있다.

[공식 문서](https://create.roblox.com/docs/studio/properties.md)

## R-STUDIO-WINDOWS · Explore Studio UI
확인일: 2026-12-01 / 확인 범위: Toolbar / 3D viewport / Explorer / Properties

Home의 Part 도구, F로 선택 대상에 초점 맞추기, 카메라 회전, Explorer 계층과 선택 대상에 따라 바뀌는 Properties의 역할을 확인했다. 공식 예시 이미지 assets/tutorials/studio-lesson/Explorer.jpg에서 격자 바닥의 출발 패드와 오른쪽 Explorer 위치를 보여준다.

[공식 문서](https://create.roblox.com/docs/tutorials/curriculums/studio/explore-ui.md)

## R-STUDS · SurfaceType
확인일: 2026-12-02 / 확인 범위: Items: Smooth / Studs / Inlet

Studs는 표면에 사각 스터드를 표시한다. Smooth는 표면 세부 무늬를 추가하지 않는다. Inlet은 스터드 위치에 대응하는 사각 홈을 표시한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/enums/SurfaceType.md)

## R-TEST-MODE · Studio testing modes
확인일: 2026-12-01 / 확인 범위: Playtesting: Test, Play, Stop / Toggle client/server: Client Mode

Test를 고른 뒤 Play를 누르면 아바타가 등장한다. Stop은 시뮬레이션을 끝내고 편집 상태로 복귀한다. 첫 테스트의 도구 화면은 공식 문서의 Mezzanine-Testing-Mode-Test.png를 그대로 사용해 Test와 Play 위치를 보여준다.

[공식 문서](https://create.roblox.com/docs/studio/testing-modes.md)

## R-TRAINING-SIGN · TextLabel
확인일: 2026-12-02 / 확인 범위: Property: Text

Text는 TextLabel에 표시하는 문자열이다. 연결된 수업용 표지의 RewardText를 바꾸는 경로를 시작 파일에서 확인했다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md)

## R-VARIABLES · Variables
확인일: 2026-12-02 / 확인 범위: Assign values / Change values

local로 만든 이름에 값을 대입하고, 같은 이름에 새 값을 저장할 수 있다. 변수는 숫자나 문자열을 담을 수 있다.

[공식 문서](https://create.roblox.com/docs/luau/variables.md)

## R-VILLAGE-MATERIALS · Materials
확인일: 2026-12-02 / 확인 범위: 소개 / Apply materials / Material widget / Base materials

Part에 기본 재질을 적용하면 표면 외형과 재질에 따른 물리적 성질이 정해진다. 길의 Cobblestone과 입구의 WoodPlanks는 수업에서 비교할 선택이다.

[공식 문서](https://create.roblox.com/docs/parts/materials.md)
