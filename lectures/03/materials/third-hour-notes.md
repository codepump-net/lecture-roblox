# 3회차 3교시 강사 노트

17:00~18:00 · 도입 5분 · 시연 15분 · Studio 실습 20분 · 수정·재시험 10분 · 저장 5분 · 퇴실 준비 5분 · [강의 슬라이드](../index.html)

## [22장](../index.html#/22) · 플레이어가 실패해도 다시 도전할 수 있게 만듭니다.

17:00~17:02 · 도입. 2교시에 B의 입장과 주행을 시험했다. 이제 떨어졌거나 스스로 도전을 그만둔 플레이어가 어디로 돌아가고 무엇을 가지고 다시 시작할지 묻는다.

## [23장](../index.html#/23) · 먼저 플레이어가 발을 딛기 전에 위험 구역을 알아야 합니다.

17:02~17:05 · 시작 파일 확인. 2교시에서 저장한 Village-Course-AB.rbxl을 연다. B 제작을 마치지 못했다면 [공통 재도전 시작 파일](Village-Retry-Start.rbxlx)을 사용한다. 이 사본에는 A와 B, 보상 10·20, B의 Pad1 높이 8, A의 용암이 들어 있다. B 용암과 경고 표지는 학생이 배치한다. 예시 사진에서 보라색 Start, 주황색 바닥, 입구 옆 표지를 짚는다.

### 참고 자료
- [R-LOCAL-OPEN · MicroProfiler walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md) *(확인일: 2026-12-01 · 도입의 Open from File / Identify the issue 첫 단계)*
- [R-PART-COLOR · Parts](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-01 · Color / Color Popup / Scale)*
- [R-VILLAGE-MATERIALS · Materials](https://create.roblox.com/docs/parts/materials.md) *(확인일: 2026-12-02 · 소개 / Apply materials / Material widget / Base materials)*
- [R-LAVA-TOUCH · Deadly lava](https://create.roblox.com/docs/tutorials/use-case-tutorials/scripting/basic-scripting/deadly-lava.md) *(확인일: 2026-12-02 · Connect to an event / Check the humanoid / Set character health)*

## [24장](../index.html#/24) · 용암에 닿으면 접촉 이벤트가 캐릭터의 체력을 0으로 만듭니다.

17:05~17:10 · 원리 시연. Bootstrap에서 World.Hazards:GetChildren() 아래의 Touched 연결과 playerFromHit, State.AliveNear, Health = 0을 가리킨다. 공식 용암 예제와 같은 접촉→체력 처리의 흐름을 설명한다. 파일의 임의 Part나 장식용 표지가 닿아도 이 루프에 들어가려면 Hazards 아래여야 한다. 27장에서 새로 배치하는 부품은 Play 전에 이 폴더에 둔다.

### 참고 자료
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-LAVA-TOUCH · Deadly lava](https://create.roblox.com/docs/tutorials/use-case-tutorials/scripting/basic-scripting/deadly-lava.md) *(확인일: 2026-12-02 · Connect to an event / Check the humanoid / Set character health)*
- [R-HUMANOID-DEATH · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Property: Health / Event: Died)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [25장](../index.html#/25) · 사망과 취소는 모두 이번 도전의 진행을 초기화합니다.

17:10~17:15 · 예외 비교. State.ClearRun의 Course, Started, Checkpoint, Progress를 가리킨다. 사망은 Humanoid.Died를 거쳐 진행을 지우고 Player.CharacterAdded에서 새 캐릭터에 현재 점프 높이를 적용한다. 마을 Spawn으로 부활한다. 취소는 화면의 버튼에서 서버에 요청을 보내 Challenge.Cancel에서 도전을 정리하고 현재 캐릭터를 마을로 돌려보낸다. 실패와 취소 모두 완주 수와 코인 잔액은 그대로다.

### 참고 자료
- [R-HUMANOID-DEATH · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Property: Health / Event: Died)*
- [R-CHARACTER-RESPAWN · Player](https://create.roblox.com/docs/reference/engine/classes/Player.md) *(확인일: 2026-12-02 · Event: CharacterAdded / Property: RespawnLocation)*
- [R-JUMP-HEIGHT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Properties: JumpHeight / UseJumpPower)*
- [R-GUI-ACTIVATED · GuiButton](https://create.roblox.com/docs/reference/engine/classes/GuiButton.md) *(확인일: 2026-12-02 · Event: Activated)*
- [R-REMOTE-FIRE-SERVER · RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md) *(확인일: 2026-12-02 · Method: FireServer / Event: OnServerEvent)*

## [26장](../index.html#/26) · 낙하와 취소를 먼저 검증한 뒤 발판 간격을 바꿔 착지를 비교할 수 있습니다.

17:15~17:20 · 검증 순서 확인. 낙하와 취소에서 타이머·코인·단계가 어떻게 바뀔지 묻는다. 간격 비교는 두 경로를 검증한 학생의 선택 과제로 안내한다. 짧게 시연한다면 X만 바꾸고 새 Test에서 다시 1단계를 구매해 같은 조건에서 뛰는 이유를 말한다.

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PART-POSITION · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Property: Position)*
- [R-JUMP-HEIGHT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Properties: JumpHeight / UseJumpPower)*
- [R-PLAYER-CONTROLS · Input](https://create.roblox.com/docs/input.md) *(확인일: 2026-12-01 · Default bindings / Character)*

## [27장](../index.html#/27) · A의 용암과 경고를 복제해 B의 위험 구역을 만듭니다.

17:20~17:26 · 개인 제작. 첫 3분은 용암을 복제하고 위치 변경에, 다음 2분은 경고 표지와 기둥을 옮기는 데, 마지막 1분은 폴더와 속성을 확인하는 데 쓴다. Position은 Properties에서 화살표를 펼치고 X만 수정한다. 기준 LavaB는 (33, 0.3, -27), 크기 (36, 0.4, 60)이다. 표지 제목이 깨진 기존 개인 파일을 쓰는 학생은 DangerBBoard의 SurfaceGui 아래 TextLabel을 골라 Text를 “! 낙하 주의”, 보조 문구를 “실패해도 성장 유지”로 입력한다.

### 참고 자료
- [R-OBBY-DUPLICATE · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · Duplicate and paste / Contextual options)*
- [R-PART-POSITION · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Property: Position)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-01 · Properties: Anchored / CanCollide)*
- [R-TRAINING-SIGN · TextLabel](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) *(확인일: 2026-12-02 · Property: Text)*

## [28장](../index.html#/28) · 용암에 떨어져도 얻어 둔 코인과 강화는 남습니다.

17:26~17:33 · 낙하 시험 7분. 성공 사이에 약 3초를 두고 훈련 다섯 번 후 1단계를 산다. B의 첫 발판에서 주황색 용암 쪽으로 떨어지고, 부활하면 타이머가 사라졌는지와 코인 5·1단계·높이 9가 남았는지 확인한다. 같은 Test를 유지한다. 접촉해도 살아 있으면 편집 상태에서 Hazards와 CanTouch를 확인한다.

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PROMPT-TRAINING · ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) *(확인일: 2026-12-02 · ActionText / KeyboardKeyCode / HoldDuration / Triggered)*
- [R-HUMANOID-DEATH · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Property: Health / Event: Died)*
- [R-CHARACTER-RESPAWN · Player](https://create.roblox.com/docs/reference/engine/classes/Player.md) *(확인일: 2026-12-02 · Event: CharacterAdded / Property: RespawnLocation)*
- [R-JUMP-HEIGHT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Properties: JumpHeight / UseJumpPower)*

## [29장](../index.html#/29) · 도전 중에는 시설을 잠그고 취소를 누르면 마을로 돌아갑니다.

17:33~17:40 · 취소와 재출발 7분. 부활 후 같은 세션에서 B를 시작하고 훈련장으로 돌아온다. E로 도전 중 안내를 확인하고 취소 버튼을 누른다. 코인과 단계가 남고 타이머가 사라지는지 확인한 뒤 B Start에서 새 타이머를 띄운다. 시간이 빠듯한 학생은 시설 확인을 줄이고 취소와 재출발을 먼저 확인한다.

### 참고 자료
- [R-GUI-ACTIVATED · GuiButton](https://create.roblox.com/docs/reference/engine/classes/GuiButton.md) *(확인일: 2026-12-02 · Event: Activated)*
- [R-REMOTE-FIRE-SERVER · RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md) *(확인일: 2026-12-02 · Method: FireServer / Event: OnServerEvent)*
- [R-PROMPT-TRAINING · ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) *(확인일: 2026-12-02 · ActionText / KeyboardKeyCode / HoldDuration / Triggered)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [30장](../index.html#/30) · 두 가지 재도전을 확인했으면 ①에서 ②로 뛰는 기준을 잡을 수 있습니다.

17:40~17:43 · 핵심 결과 확인. 낙하 뒤와 취소 뒤에 코인·점프 단계가 유지되고 이전 타이머가 사라지는지 확인한다. 이어서 새 Start의 타이머를 확인한다. 모두 마친 학생만 선택으로 X=40에서 ①→②를 뛰고 높이 9와 착지 결과를 적는다. 늦어진 학생은 낙하와 취소를 다시 확인한다.

### 참고 자료
- [R-PLAYER-CONTROLS · Input](https://create.roblox.com/docs/input.md) *(확인일: 2026-12-01 · Default bindings / Character)*
- [R-JUMP-HEIGHT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Properties: JumpHeight / UseJumpPower)*
- [R-PART-POSITION · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Property: Position)*

## [31장](../index.html#/31) · ②번을 한 스터드 옮긴 뒤 같은 조건에서 다시 뜁니다.

17:43~17:50 · 핵심 검증을 끝내지 못한 학생은 같은 세션에서 낙하·취소와 새 출발을 재확인한다. 이미 기준을 기록한 학생은 선택으로 Pad2와 Edge2의 X를 39로 옮긴 뒤 새 Test에서 같은 단계로 맞추고 착지 위치를 비교한다. 17:50에는 모두 저장 단계로 넘어간다.

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PART-POSITION · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Property: Position)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*
- [R-JUMP-HEIGHT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Properties: JumpHeight / UseJumpPower)*
- [R-PLAYER-CONTROLS · Input](https://create.roblox.com/docs/input.md) *(확인일: 2026-12-01 · Default bindings / Character)*

## [32장](../index.html#/32) · 다음 회차에는 다시 도전한 결과를 기록으로 비교합니다.

17:50~17:55 · 정리와 저장. 낙하·취소 때 유지된 값, 초기화된 타이머, 다시 시작한 증거를 적는다. 선택 간격 비교가 끝났다면 결과도 함께 적는다. Village-Retry.rbxl에 장애물과 현재 발판 배치를 저장한다. 다음 회차는 같은 장소에서 완주 기록 기능을 켠다.

17:55~18:00 · 저장 위치와 기록을 확인하고 퇴실을 준비한다.

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-01 · 로컬 사본 내보내기 / .rbxl 형식)*
