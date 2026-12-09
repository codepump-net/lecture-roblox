# 3일차 슬라이드 내용 검증

표지의 시간표는 교수 설계이며, 미작성 본문은 draft로 표시한다.

| 화면 | 제목 | 상태 | 공식 근거 |
|---|---|---|---|
| 1 | 타워 게임 완성하기 | curriculum | — |
| 2 | 게임 루프와 진행 시스템 | curriculum | — |
| 3 | 코어 게임 루프 | curriculum | — |
| 4 | leaderstats 구조 | verified | [R-SESSION-STATS](https://create.roblox.com/docs/players/leaderboards.md), [R-INTVALUE-CHANGED](https://create.roblox.com/docs/reference/engine/classes/IntValue.md), [R-PLAYER-FROM-CHARACTER](https://create.roblox.com/docs/reference/engine/classes/Players.md) |
| 5 | GameConfig 모듈 | verified | [R-MODULE-SCRIPT](https://create.roblox.com/docs/reference/engine/classes/ModuleScript.md), [R-LUAU-TABLES](https://create.roblox.com/docs/luau/tables.md), [R-CLIENT-SERVER](https://create.roblox.com/docs/projects/client-server.md) |
| 6 | 체크포인트와 리스폰 | verified | [R-PART-TOUCHED](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-CHARACTER-RESPAWN](https://create.roblox.com/docs/reference/engine/classes/Player.md), [R-MODEL-PIVOTTO](https://create.roblox.com/docs/reference/engine/classes/PVInstance.md), [R-PLAYER-FROM-CHARACTER](https://create.roblox.com/docs/reference/engine/classes/Players.md) |
| 7 | 정상 완주와 중복 방지 | verified | [R-PART-TOUCHED](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-DEBOUNCE](https://create.roblox.com/docs/scripting/debounce), [R-TASK-LIB](https://create.roblox.com/docs/reference/engine/libraries/task.md), [R-MODEL-PIVOTTO](https://create.roblox.com/docs/reference/engine/classes/PVInstance.md) |
| 8 | 실습 ① 설정과 리더보드 | verified | [R-SESSION-STATS](https://create.roblox.com/docs/players/leaderboards.md), [R-MODULE-SCRIPT](https://create.roblox.com/docs/reference/engine/classes/ModuleScript.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-STUDIO-OUTPUT](https://create.roblox.com/docs/studio/output.md) |
| 9 | 실습 ② 체크포인트와 완주 | verified | [R-PART-TOUCHED](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-CHARACTER-RESPAWN](https://create.roblox.com/docs/reference/engine/classes/Player.md), [R-MODEL-PIVOTTO](https://create.roblox.com/docs/reference/engine/classes/PVInstance.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md) |
| 10 | 실습 ③ HUD 연동과 검증 | verified | [R-INTVALUE-CHANGED](https://create.roblox.com/docs/reference/engine/classes/IntValue.md), [R-UI-SCREENGUI](https://create.roblox.com/docs/ui/on-screen-containers.md), [R-UI-LABELS](https://create.roblox.com/docs/ui/labels.md), [R-DEBOUNCE](https://create.roblox.com/docs/scripting/debounce) |
| 11 | 1교시 정리와 저장 | verified | [R-PLACE-FILE](https://create.roblox.com/docs/projects/place-files.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md) |
| 12 | 통신과 능력 업그레이드 | curriculum | — |
| 13 | RemoteEvent 통신 | verified | [R-REMOTE-FINISH](https://create.roblox.com/docs/scripting/events/remote.md), [R-REMOTE-FIRE-SERVER](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md), [R-CLIENT-SERVER](https://create.roblox.com/docs/projects/client-server.md) |
| 14 | 서버 권한 검증 | verified | [R-CLIENT-SERVER-VALIDATION](https://create.roblox.com/docs/scripting/security/client-server-boundary.md), [R-REMOTE-FINISH](https://create.roblox.com/docs/scripting/events/remote.md), [R-CLIENT-SERVER](https://create.roblox.com/docs/projects/client-server.md) |
| 15 | 능력 강화와 부활 유지 | verified | [R-HUMANOID-MOVEMENT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md), [R-CHARACTER-RESPAWN](https://create.roblox.com/docs/reference/engine/classes/Player.md), [R-MODULE-SCRIPT](https://create.roblox.com/docs/reference/engine/classes/ModuleScript.md) |
| 16 | 실습 ① Remotes와 설정 | verified | [R-REMOTE-FIRE-SERVER](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md), [R-MODULE-SCRIPT](https://create.roblox.com/docs/reference/engine/classes/ModuleScript.md), [R-LUAU-TABLES](https://create.roblox.com/docs/luau/tables.md) |
| 17 | 실습 ② 서버 구매 검증 | verified | [R-REMOTE-FIRE-SERVER](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md), [R-CLIENT-SERVER-VALIDATION](https://create.roblox.com/docs/scripting/security/client-server-boundary.md), [R-HUMANOID-MOVEMENT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md), [R-CHARACTER-RESPAWN](https://create.roblox.com/docs/reference/engine/classes/Player.md) |
| 18 | 실습 ③ 상점 UI와 배너 | verified | [R-UI-SCREENGUI](https://create.roblox.com/docs/ui/on-screen-containers.md), [R-UI-BUTTONS](https://create.roblox.com/docs/ui/buttons.md), [R-REMOTE-FIRE-SERVER](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md) |
| 19 | 실습 ④ 성장 루프 검증 | verified | [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-HUMANOID-MOVEMENT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md), [R-CHARACTER-RESPAWN](https://create.roblox.com/docs/reference/engine/classes/Player.md), [R-STUDIO-OUTPUT](https://create.roblox.com/docs/studio/output.md) |
| 20 | 2교시 정리와 저장 | verified | [R-PLACE-FILE](https://create.roblox.com/docs/projects/place-files.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md) |
| 21 | 사운드·연출과 게임 완성 | curriculum | — |
| 22 | Game Feel 3요소 | curriculum | — |
| 23 | 사운드 배치와 재생 범위 | verified | [R-SOUND-AUDIO](https://create.roblox.com/docs/reference/engine/classes/Sound.md) |
| 24 | 파티클과 Tween 연출 | verified | [R-PARTICLE-EMITTER](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter.md), [R-TWEEN-SERVICE](https://create.roblox.com/docs/reference/engine/classes/TweenService.md) |
| 25 | 조명과 분위기 마감 | verified | [R-GLOBAL-LIGHT](https://create.roblox.com/docs/environment/lighting.md), [R-SKY-ATMOSPHERE](https://create.roblox.com/docs/environment/atmosphere.md) |
| 26 | 실습 ① 사운드와 파티클 | verified | [R-SOUND-AUDIO](https://create.roblox.com/docs/reference/engine/classes/Sound.md), [R-PARTICLE-EMITTER](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md) |
| 27 | 실습 ② Tween과 조명 마감 | verified | [R-TWEEN-SERVICE](https://create.roblox.com/docs/reference/engine/classes/TweenService.md), [R-UI-UDIM2](https://create.roblox.com/docs/ui/position-and-size.md), [R-GLOBAL-LIGHT](https://create.roblox.com/docs/environment/lighting.md), [R-SKY-ATMOSPHERE](https://create.roblox.com/docs/environment/atmosphere.md) |
| 28 | 실습 ③ 6대 QA 체크리스트 | verified | [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-STUDIO-OUTPUT](https://create.roblox.com/docs/studio/output.md), [R-UI-UDIM2](https://create.roblox.com/docs/ui/position-and-size.md) |
| 29 | 3일차 완성과 4일차 로드맵 | verified | [R-PLACE-FILE](https://create.roblox.com/docs/projects/place-files.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md) |

## R-CHARACTER-RESPAWN · Player
확인일: 2026-12-02 / 확인 범위: Event: CharacterAdded / Property: RespawnLocation

CharacterAdded는 캐릭터가 처음 생성되거나 부활할 때 발생한다. 수업은 마을의 SpawnLocation을 RespawnLocation으로 지정하고 캐릭터가 생길 때 현재 점프 단계를 적용한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Player.md)

## R-CLIENT-SERVER · Client-server runtime
확인일: 2026-12-09 / 확인 범위: Server / Client / Replication

Roblox 게임은 기본 멀티플레이 클라이언트–서버 모델로 동작한다. 서버가 게임 상태의 최종 권한을 가지며 복제(Replication)로 모든 클라이언트를 동기화하고, 클라이언트는 3D 월드 렌더링·로컬 UI·입력과 로컬 스크립트를 실행한다.

[공식 문서](https://create.roblox.com/docs/projects/client-server.md)

## R-CLIENT-SERVER-VALIDATION · Securing the client-server boundary
확인일: 2026-12-02 / 확인 범위: Validating remote inputs / Context/permission validation

서버는 클라이언트 입력을 사용하기 전에 검증한다. 보상이나 진행 상태에 영향을 주는 요청의 검증이 필요한 이유를 설명하는 데 사용하며, 시간·보상 규칙은 수업 구현을 따른다.

[공식 문서](https://create.roblox.com/docs/scripting/security/client-server-boundary.md)

## R-DEBOUNCE · Debounce patterns
확인일: 2026-12-02 / 확인 범위: Detect collisions

물리 접촉에서 Touched가 짧은 시간에 여러 번 발생할 수 있다. 공식 예시는 일정 시간 동안 처리 빈도를 제한한다. 코스의 중간 확인 및 도전당 한 번 지급은 별도 게임 상태 규칙이다.

[공식 문서](https://create.roblox.com/docs/scripting/debounce)

## R-GLOBAL-LIGHT · Global lighting
확인일: 2026-12-02 / 확인 범위: Intensity / Brightness, Environment / ClockTime and TimeOfDay

Lighting.Brightness는 햇빛·달빛의 조명 강도에 영향을 준다. ClockTime은 시간을 숫자로 나타내며 TimeOfDay와 연동된다. 비교를 위해 시점·밝기를 고정하고 13.5와 18.25를 적용한 것은 수업 설계다.

[공식 문서](https://create.roblox.com/docs/environment/lighting.md)

## R-HUMANOID-MOVEMENT · Humanoid
확인일: 2026-12-09 / 확인 범위: Properties: WalkSpeed / UseJumpPower / JumpHeight

Humanoid.WalkSpeed(기본 16 studs/s)는 이동 속도를 제어하며, UseJumpPower=false로 설정하면 JumpPower 대신 JumpHeight(기본 7.2 studs)로 정확한 점프 높이를 제어한다. 캐릭터 재생성 시 새 Humanoid가 생성되므로 CharacterAdded에서 강화 수치를 다시 적용해야 한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md)

## R-INTVALUE-CHANGED · IntValue
확인일: 2026-12-09 / 확인 범위: Property: Value / Event: Changed

IntValue는 64비트 정수를 저장하는 값 객체로 leaderstats 폴더 안에 배치해 리더보드 열을 구성한다. IntValue.Changed 이벤트는 일반 Instance.Changed와 달리 Value가 변경될 때마다 새 정수 값(number)을 인수로 직접 전달한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/IntValue.md)

## R-LUAU-TABLES · Tables
확인일: 2026-12-02 / 확인 범위: Dictionaries

딕셔너리는 이름으로 값을 찾는 테이블이다. 문자열 키는 .key 또는 ["key"]로 읽을 수 있다. 수업 게임은 코스 이름 A·B로 보상과 입장 요구 단계를 찾는다.

[공식 문서](https://create.roblox.com/docs/luau/tables.md)

## R-MODEL-PIVOTTO · PVInstance
확인일: 2026-12-09 / 확인 범위: Method: PivotTo

Model과 BasePart가 상속하는 PVInstance:PivotTo(targetCFrame) 메서드는 모델의 모든 하위 부품을 피벗 기준으로 새 월드 좌표 CFrame으로 일괄 이동시킨다. 캐릭터 리스폰 이동 시 HumanoidRootPart 로드 후 호출하면 안전하게 텔레포트할 수 있다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/PVInstance.md)

## R-MODULE-SCRIPT · ModuleScript
확인일: 2026-12-09 / 확인 범위: Overview / Structure / require() / Server and client separation

ModuleScript는 테이블·함수·상수를 반환해 여러 Script와 LocalScript가 require()로 재사용하는 스크립트다. ReplicatedStorage에 두면 서버와 클라이언트 양쪽에서 불러올 수 있으며, 최초 require() 시 1회 실행 후 반환값을 캐시하고 서버·클라이언트 메모리 공간은 독립적으로 유지된다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/ModuleScript.md)

## R-PART-TOUCHED · BasePart
확인일: 2026-12-02 / 확인 범위: Event: Touched / Property: CanTouch

물리 이동으로 두 Part가 접촉하면 Touched가 발생하고 닿은 상대 Part가 전달된다. CFrame 변경으로 두 Part를 겹치기만 하면 이벤트가 발생하지 않는다. CanTouch가 접촉 이벤트 여부에 관여한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/BasePart.md)

## R-PARTICLE-EMITTER · ParticleEmitter
확인일: 2026-12-09 / 확인 범위: Properties: Rate / Lifetime / Enabled · Method: Emit

ParticleEmitter는 2D 이미지 파티클을 방출하는 시각 효과 객체다. Enabled=true일 때 Rate(초당 방출 수)로 지속 방출하며, Emit(count) 메서드를 호출하면 완주 폭죽처럼 원하는 순간에 지정 개수를 한꺼번에 방출할 수 있다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter.md)

## R-PLACE-FILE · Place files
확인일: 2026-12-01 / 확인 범위: 로컬 사본 내보내기 / .rbxl 형식

File 메뉴의 Save to File 또는 Download a Copy로 로컬 사본을 만들 수 있다. .rbxl은 바이너리 장소 파일이다.

[공식 문서](https://create.roblox.com/docs/projects/place-files.md)

## R-PLAYER-FROM-CHARACTER · Players
확인일: 2026-12-02 / 확인 범위: Method: GetPlayerFromCharacter

캐릭터 Model에 연결된 Player를 찾고 대응하는 Player가 없으면 nil을 반환한다. 수업의 playerFromHit은 상대 Part의 조상 Model을 이 메서드에 전달한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Players.md)

## R-REMOTE-FINISH · Remote events and callbacks
확인일: 2026-12-02 / 확인 범위: Remote events / Server → client

RemoteEvent는 응답을 기다리지 않는 단방향 전달을 제공한다. FireClient의 첫 인자는 대상 Player이고 나머지 인자는 대상 클라이언트의 OnClientEvent가 받는다. 수업의 Finish 메시지와 전달 데이터는 제공 코드에 정의되어 있다.

[공식 문서](https://create.roblox.com/docs/scripting/events/remote.md)

## R-REMOTE-FIRE-SERVER · RemoteEvent
확인일: 2026-12-02 / 확인 범위: Method: FireServer / Event: OnServerEvent

FireServer는 클라이언트에서 서버의 OnServerEvent를 일으키고 서버에서는 호출한 Player를 함께 받는다. 수업의 취소 요청에서 서버가 해당 플레이어의 도전 상태를 초기화한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md)

## R-SESSION-STATS · Leaderboards
확인일: 2026-12-02 / 확인 범위: Manage session leaderboards with leaderstats / Set up leaderstats / Add stats

Player 아래 소문자 leaderstats 폴더에 정수 값 등을 두어 세션 통계를 표시한다. 수업에서는 State.Sync가 완주 IntValue를 업데이트한다.

[공식 문서](https://create.roblox.com/docs/players/leaderboards.md)

## R-SKY-ATMOSPHERE · Atmospheric effects & Skyboxes
확인일: 2026-12-09 / 확인 범위: Lighting / Atmosphere (Density, Offset, Color) / Sky

Lighting 서비스 아래에 Sky(스카이박스·태양·달·별)와 Atmosphere(대기 산란·안개·밀도·원경 블렌딩)를 추가하고 ClockTime·Brightness를 조합해 월드의 시간대와 분위기를 완성한다.

[공식 문서](https://create.roblox.com/docs/environment/atmosphere.md)

## R-SOUND-AUDIO · Sound
확인일: 2026-12-09 / 확인 범위: Properties: SoundId / Volume / Looped / Playing · Methods: Play / Stop · 3D Positional Audio

Sound를 SoundService나 클라이언트 UI 아래에 두면 거리와 무관한 2D 사운드(BGM·UI 효과음)로 재생되고, BasePart나 Attachment 아래에 두면 거리에 따라 볼륨이 감쇠하는 3D 위치 기반 오디오로 동작한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Sound.md)

## R-STUDIO-OUTPUT · Output window
확인일: 2026-12-02 / 확인 범위: 소개 / Toolbar

Window 메뉴와 Script 탭에서 Output을 열 수 있다. 스크립트 오류와 print 호출의 출력이 보인다.

[공식 문서](https://create.roblox.com/docs/studio/output.md)

## R-TASK-LIB · task
확인일: 2026-12-09 / 확인 범위: Description / task.wait / task.spawn / task.defer

task 라이브러리는 엔진 스케줄러와 함수·스레드를 조율한다. 무한 반복(while true do) 안에 task.wait()를 반드시 포함해야 게임 멈춤과 Studio 정지를 방지할 수 있다.

[공식 문서](https://create.roblox.com/docs/reference/engine/libraries/task.md)

## R-TEST-MODE · Studio testing modes
확인일: 2026-12-01 / 확인 범위: Playtesting: Test, Play, Stop / Toggle client/server: Client Mode

Test를 고른 뒤 Play를 누르면 아바타가 등장한다. Stop은 시뮬레이션을 끝내고 편집 상태로 복귀한다. 첫 테스트의 도구 화면은 공식 문서의 Mezzanine-Testing-Mode-Test.png를 그대로 사용해 Test와 Play 위치를 보여준다.

[공식 문서](https://create.roblox.com/docs/studio/testing-modes.md)

## R-TWEEN-SERVICE · TweenService
확인일: 2026-12-09 / 확인 범위: Method: Create / TweenInfo.new / Play

TweenService:Create(instance, tweenInfo, propertyTable)는 숫자·Vector3·CFrame·UDim2·Color3 등의 속성을 TweenInfo(시간·EasingStyle·EasingDirection·반복·역재생)에 따라 부드럽게 보간하는 Tween을 생성하고 :Play()로 실행한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/TweenService.md)

## R-UI-BUTTONS · Text & image buttons
확인일: 2026-12-09 / 확인 범위: Buttons on the screen / Button appearance (FontFace, Text, TextSize, TextColor3, Image) / Script buttons (Activated)

TextButton과 ImageButton은 FontFace·Text·TextColor3·Image 속성으로 스타일을 정하며, LocalScript에서 크로스플랫폼 클릭/탭 이벤트인 Activated:Connect()로 동작을 연결한다.

[공식 문서](https://create.roblox.com/docs/ui/buttons.md)

## R-UI-LABELS · Text & image labels
확인일: 2026-12-09 / 확인 범위: Create labels on the screen / Create labels on part faces / Adjust ImageLabel properties

TextLabel은 스타일 가능한 텍스트를, ImageLabel은 업로드된 이미지 에셋을 ScreenGui 또는 SurfaceGui에 표시한다. BackgroundTransparency=1로 이미지 배경 사각형을 숨길 수 있다.

[공식 문서](https://create.roblox.com/docs/ui/labels.md)

## R-UI-SCREENGUI · On-screen UI containers
확인일: 2026-12-09 / 확인 범위: 개요 / StarterGui to PlayerGui / Enabled / Access player UI

ScreenGui는 플레이어 화면에 2D GuiObject(Frame·Label·Button)를 표시하는 컨테이너다. StarterGui에 배치하면 플레이어 입장 시 PlayerGui로 복제되며 클라이언트 LocalScript로 제어한다.

[공식 문서](https://create.roblox.com/docs/ui/on-screen-containers.md)

## R-UI-UDIM2 · UI positioning and sizing
확인일: 2026-12-09 / 확인 범위: UDim2 / Scale vs Offset

GuiObject의 Position과 Size는 UDim2.new(scaleX, offsetX, scaleY, offsetY)로 지정한다. Scale(0~1 비율)은 다양한 화면 해상도에 맞춰 자동 확대·축소되고, Offset은 고정 픽셀 단위로 유지된다.

[공식 문서](https://create.roblox.com/docs/ui/position-and-size.md)
