# 3회차 1교시 강사 노트

15:00~16:00 · 도입 2분 · 핵심 개념 15분 · Studio 실습 35분 · 정리·저장 3분 · 휴식 5분 · [강의 슬라이드](../index.html)

## [2장](../index.html#/2) · 게임 루프와 진행 시스템

[맥락] 1교시에서는 2일차 타워 맵에 코어 게임 루프의 뼈대인 진행 기록(leaderstats), 체크포인트, 정상 완주 보상을 구현해, 도전·진행·완주·재도전이 자연스럽게 이어지는 게임 구조를 완성합니다.

15:00~15:02 · 1교시 도입. 2일차에는 80×80 타워 맵에 킬파트·사라지는 발판·부스트 패드와 화면 HUD를 붙였다. 3일차 1교시에서는 이 타워에 진행 기록·체크포인트·정상 완주 보상을 연결해 실제 게임의 뼈대를 완성한다.

참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md

## [3장](../index.html#/3) · 코어 게임 루프

[맥락] 2일차에 기믹과 HUD를 붙여 타워가 살아 움직이게 만들었지만, 로블록스 공식 가이드가 정의하듯 분 단위 상호작용(Explore)·핵심 반복 행동(Fight)·진행 엔진(Upgrade)이 순환하는 코어 게임 루프가 갖춰져야 비로소 하나의 게임이 됩니다.

15:02~15:05 · 개념 강의. Roblox 공식 Core loops 문서는 코어 루프를 ① 분 단위 상호작용(Explore) ② 가장 반복되는 핵심 행동(Fight) ③ 진행 엔진(Upgrade) 세 단계로 정의한다. 진행 엔진이 빠지면 게임이 금세 단조로워지므로, 1교시에서는 진행·완주·보상의 뼈대를 만들고 2교시에서 Upgrade(능력 강화)로 순환을 완성한다.

이미지 출처: Roblox Creator Hub 공식 Core loops 문서 도식(core-loops3.png, 2026-12-10 확인)

### 참고 자료
- [R-CORE-LOOPS · Core loops](https://create.roblox.com/docs/production/game-design/core-loops) *(확인일: 2026-12-10 · Minute to minute player interaction / Most repeated set of actions / Progression engine)*

## [4장](../index.html#/4) · 타워 게임 코어 루프

[맥락] 이 3단계 코어 루프를 우리 타워 게임에 적용하려면 ① 기록 그릇과 규칙(leaderstats·GameConfig), ② 진행과 부활 복귀(체크포인트), ③ 완주 보상과 귀환(Finish), ④ 상점과 능력 강화(2교시 Upgrade) 네 가지 기능을 순서대로 만들어야 합니다.

15:05~15:07 · 설계도 제시. 공식 이론에서 곧장 코드로 뛰지 않고, 오늘 1·2교시에 걸쳐 만들 4가지 기능의 지도를 먼저 펼쳐 보여 준다. 1교시에서는 ①→②→③ 순서로 진행·보상 뼈대를 완성하고, 2교시에서 ④ 상점·능력 강화로 코어 루프를 완성한다. 바로 다음 장부터 첫 번째 요소인 ① 기록 그릇(leaderstats)을 만든다.

이미지 출처: 우리 타워 코어 루프 구현용 4단계 제작 로드맵 교육용 와이드 도식
참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md

## [5장](../index.html#/5) · leaderstats 구조

[맥락] 우리 타워에서 이 순환 구조를 실제로 굴리려면 각 플레이어가 지금 몇 층(Stage)에 있고, 코인(Coins)을 얼마나 모았으며, 몇 번 완주(Clears)했는지를 기록할 그릇이 필요한데, Roblox에서는 Players.PlayerAdded 시점에 소문자 leaderstats 폴더와 IntValue를 만들기만 하면 우측 상단 기본 리더보드까지 자동으로 연동됩니다.

15:05~15:08 · 개념 설명. 코어 루프가 돌아가려면 진행·보상·완주 수치를 보관할 그릇이 먼저 필요하다. 폴더 이름 대소문자가 틀리면(예: LeaderStats) 리더보드에 표시되지 않으며, 반드시 서버 Script에서 생성해야 모든 클라이언트에 안전하게 복제된다.

이미지 출처: Roblox 공식 In-experience leaderboards 문서 기반 Explorer 계층 및 리더보드 UI 교육용 도식

### 참고 자료
- [R-SESSION-STATS · Leaderboards](https://create.roblox.com/docs/players/leaderboards.md) *(확인일: 2026-12-02 · Manage session leaderboards with leaderstats / Set up leaderstats / Add stats)*
- [R-INTVALUE-CHANGED · IntValue](https://create.roblox.com/docs/reference/engine/classes/IntValue.md) *(확인일: 2026-12-09 · Property: Value / Event: Changed)*
- [R-PLAYER-FROM-CHARACTER · Players](https://create.roblox.com/docs/reference/engine/classes/Players.md) *(확인일: 2026-12-02 · Method: GetPlayerFromCharacter)*

## [6장](../index.html#/6) · GameConfig 모듈

[맥락] 이렇게 플레이어별 기록 그릇을 만들었으니, 이제 층 수나 정상 완주 시 지급할 코인 보상처럼 여러 스크립트가 함께 참고할 게임 규칙 숫자를 ReplicatedStorage의 ModuleScript(GameConfig) 한곳에 정리해 두어 나중에 밸런스를 쉽게 바꿀 수 있게 합니다.

15:08~15:11 · 개념 회수. 2일차에 개념만 다룬 ModuleScript를 실전에서 회수하는 장면이다. 완주 보상을 여러 스크립트에 흩어 적어 두면 밸런스를 바꿀 때 불일치가 생기므로, GameConfig 한곳에서 숫자를 관리한다.

참고: 코드는 ReplicatedStorage.GameConfig(ModuleScript) 수업용 기준 발췌.

### 참고 자료
- [R-MODULE-SCRIPT · ModuleScript](https://create.roblox.com/docs/reference/engine/classes/ModuleScript.md) *(확인일: 2026-12-09 · Overview / Structure / require() / Server and client separation)*
- [R-LUAU-TABLES · Tables](https://create.roblox.com/docs/luau/tables.md) *(확인일: 2026-12-02 · Dictionaries)*
- [R-CLIENT-SERVER · Client-server runtime](https://create.roblox.com/docs/projects/client-server.md) *(확인일: 2026-12-09 · Server / Client / Replication)*

## [7장](../index.html#/7) · 실습 ① 설정·리더보드 구현

[맥락] 지금까지 설계한 구조를 직접 타워에 적용하기 위해, 먼저 MyTowerDay2.rbxl을 열어 GameConfig와 leaderstats 스크립트를 작성하고 플레이 테스트에서 우측 상단 리더보드에 Stage · Coins · Clears가 정상 표시되는지 확인합니다.

15:13~15:22 · 개인 실습 ① (9분). 학생용 따라하기 가이드(materials/PRACTICE-GUIDE.md)와 scripts/01_GameConfig.luau · 02_LeaderstatsSetup.luau를 함께 제공한다. 가장 흔한 실수는 leaderstats 대소문자 오타와 LocalScript에 작성하는 경우이므로, 리더보드가 안 뜨면 Explorer에서 Players → 내 이름 아래 폴더 이름과 Script 위치를 먼저 확인하게 한다.

참고: 코드는 ServerScriptService.LeaderstatsSetup 전체 실행 코드 발췌 (materials/scripts/02_LeaderstatsSetup.luau).

### 참고 자료
- [R-SESSION-STATS · Leaderboards](https://create.roblox.com/docs/players/leaderboards.md) *(확인일: 2026-12-02 · Manage session leaderboards with leaderstats / Set up leaderstats / Add stats)*
- [R-MODULE-SCRIPT · ModuleScript](https://create.roblox.com/docs/reference/engine/classes/ModuleScript.md) *(확인일: 2026-12-09 · Overview / Structure / require() / Server and client separation)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*

## [8장](../index.html#/8) · 리스폰 위치 조정

[맥락] 기록 그릇과 규칙 숫자가 준비되었으니 첫 번째 순환 단계인 진행을 구현할 차례인데, 타워를 오르다 떨어졌을 때 마지막 체크포인트 위로 캐릭터를 안전하게 되돌려 놓으려면 위치(Vector3)와 바라보는 방향을 함께 담는 CFrame, 그리고 발판에 끼지 않게 위로 살짝 띄우는 + Vector3.new(0, 4, 0) 원리를 먼저 이해해야 합니다.

15:11~15:14 · 핵심 개념 보강. 2일차까지 Position만 봤던 입문자에게 CFrame을 수학적으로 외우게 하지 말고, "Vector3는 위치(x, y, z), CFrame은 위치+방향, 그리고 + Vector3.new(0, 4, 0)은 발판 위로 살짝 띄우는 안전 여백"이라는 직관으로 짚어 준다.

이미지 출처: Roblox 공식 CFrames 문서 기반 Vector3·CFrame 비교 및 발판 위 +4 스터드 오프셋 교육용 도식

### 참고 자료
- [R-CFRAME-VECTOR3 · CFrames](https://create.roblox.com/docs/workspace/cframes.md) *(확인일: 2026-12-10 · Position and Orientation / CFrame + Vector3 offset)*
- [R-MODEL-PIVOTTO · PVInstance](https://create.roblox.com/docs/reference/engine/classes/PVInstance.md) *(확인일: 2026-12-09 · Method: PivotTo)*

## [9장](../index.html#/9) · 체크포인트와 리스폰

[맥락] 이 CFrame 이동 원리를 바탕으로, 층별 체크포인트에 닿았을 때(Touched) 현재 Stage보다 높은 번호인 경우에만 진행도를 올리고, 캐릭터가 떨어져 부활(CharacterAdded)할 때 character:PivotTo()로 마지막 체크포인트 위에 복귀하게 만듭니다.

15:14~15:17 · 개념 설명. 체크포인트가 없으면 3층에서 떨어질 때마다 바닥부터 다시 올라가야 해 플레이어가 쉽게 지친다. 부활 직후에는 캐릭터 부품이 아직 다 생성되지 않았을 수 있으므로 WaitForChild("HumanoidRootPart") 뒤 character:PivotTo(cp.CFrame + GameConfig.RespawnOffset)으로 안전하게 이동시킨다.

이미지 출처: Touched 진행 갱신과 CharacterAdded·PivotTo 부활 복귀를 정리한 교육용 흐름 도식

### 참고 자료
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-CHARACTER-RESPAWN · Player](https://create.roblox.com/docs/reference/engine/classes/Player.md) *(확인일: 2026-12-02 · Event: CharacterAdded / Property: RespawnLocation)*
- [R-MODEL-PIVOTTO · PVInstance](https://create.roblox.com/docs/reference/engine/classes/PVInstance.md) *(확인일: 2026-12-09 · Method: PivotTo)*
- [R-PLAYER-FROM-CHARACTER · Players](https://create.roblox.com/docs/reference/engine/classes/Players.md) *(확인일: 2026-12-02 · Method: GetPlayerFromCharacter)*

## [10장](../index.html#/10) · 실습 ② 체크포인트 구현

[맥락] 체크포인트와 완주 기능은 역할이 다르므로 하나의 스크립트에 섞지 않고 각각 독립된 서버 스크립트로 분리합니다. 먼저 Workspace → TowerCheckpoints 폴더에 CP1~CP3를 배치하고 CheckpointServer만 작성해 진행·색상 전환·부활 복귀를 검증합니다.

15:31~15:38 · 개인 실습 ② (7분). 전체 코드는 materials/scripts/03_CheckpointServer.luau로 제공한다. 체크포인트는 도달 전 빨간색에서 도달 시 초록색으로 바뀌며, 나중에 FinishServer가 Stage를 0으로 초기화하면 Stage.Changed 이벤트를 감지해 자동으로 빨간색으로 복원한다.

참고: 코드는 ServerScriptService.CheckpointServer 핵심 발췌 (materials/scripts/03_CheckpointServer.luau).

### 참고 자료
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-CHARACTER-RESPAWN · Player](https://create.roblox.com/docs/reference/engine/classes/Player.md) *(확인일: 2026-12-02 · Event: CharacterAdded / Property: RespawnLocation)*
- [R-MODEL-PIVOTTO · PVInstance](https://create.roblox.com/docs/reference/engine/classes/PVInstance.md) *(확인일: 2026-12-09 · Method: PivotTo)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [11장](../index.html#/11) · 정상 완주와 중복 방지

[맥락] 체크포인트로 중간 진행이 안정되었다면 이제 정상 완주 패드(Finish)에서 코인과 완주 횟수를 지급하고 출발점으로 돌려보낼 차례이며, 이때 한 사람의 연속 접촉이나 동시 완주가 겹치지 않도록 플레이어별 clearing[player] 테이블로 중복 보상을 막습니다.

15:17~15:20 · 개념 설명. Touched는 캐릭터의 양발과 다리가 닿으며 0.1초 안에 여러 번 발생할 수 있다. 단일 boolean 변수를 쓰면 한 명이 완주할 때 다른 플레이어까지 막히므로 clearing[player]처럼 플레이어별 테이블로 잠그고, 출발점으로 되돌린 뒤 task.wait()를 거쳐 잠금을 해제한다.

참고: 코드는 서버 정상 완주 처리 스크립트의 핵심 발췌.

### 참고 자료
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-DEBOUNCE · Debounce patterns](https://create.roblox.com/docs/scripting/debounce) *(확인일: 2026-12-02 · Detect collisions)*
- [R-TASK-LIB · task](https://create.roblox.com/docs/reference/engine/libraries/task.md) *(확인일: 2026-12-09 · Description / task.wait / task.spawn / task.defer)*
- [R-MODEL-PIVOTTO · PVInstance](https://create.roblox.com/docs/reference/engine/classes/PVInstance.md) *(확인일: 2026-12-09 · Method: PivotTo)*

## [12장](../index.html#/12) · 실습 ③ 정상 완주 구현

[맥락] 체크포인트가 정상 동작하면 이제 정상 완주 전용 스크립트(FinishServer)를 별도로 추가합니다. 두 스크립트는 서로 직접 참조하지 않고 leaderstats.Stage 값을 매개로 깔끔하게 연동됩니다.

15:38~15:44 · 개인 실습 ③ (6분). 전체 코드는 materials/scripts/04_FinishServer.luau로 제공한다. Workspace → TowerCheckpoints → Finish 패드에 닿았을 때 Coins +10, Clears +1, Stage 0 초기화, 체크포인트 빨간색 복원 및 출발점 귀환이 한 번만 실행되는지 확인한다.

참고: 코드는 ServerScriptService.FinishServer 핵심 실행 코드 (materials/scripts/04_FinishServer.luau).

### 참고 자료
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-DEBOUNCE · Debounce patterns](https://create.roblox.com/docs/scripting/debounce) *(확인일: 2026-12-02 · Detect collisions)*
- [R-MODEL-PIVOTTO · PVInstance](https://create.roblox.com/docs/reference/engine/classes/PVInstance.md) *(확인일: 2026-12-09 · Method: PivotTo)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [13장](../index.html#/13) · 실습 ④ HUD 연동과 검증

[맥락] 서버에서 Stage와 Coins가 정확히 바뀌는 것을 확인했으니, 이제 2일차에 만든 ScreenGui HUD가 IntValue.Changed 이벤트를 받아 화면 숫자를 실시간으로 갱신하게 연결하고 정상 패드를 다시 밟아도 보상이 중복 지급되지 않는지 최종 검증합니다.

15:44~15:52 · 개인 실습 ③ (8분). IntValue.Changed는 바뀐 새 숫자 값을 콜백 인수로 바로 넘겨주므로 매 프레임 반복문 없이도 HUD가 깔끔하게 갱신된다. 초기 표시(0)를 먼저 한 번 반영한 뒤 .Changed를 연결하는 습관을 강조한다.

참고: 코드는 StarterGui HUD LocalScript의 실시간 갱신 핵심 발췌.

### 참고 자료
- [R-INTVALUE-CHANGED · IntValue](https://create.roblox.com/docs/reference/engine/classes/IntValue.md) *(확인일: 2026-12-09 · Property: Value / Event: Changed)*
- [R-UI-SCREENGUI · On-screen UI containers](https://create.roblox.com/docs/ui/on-screen-containers.md) *(확인일: 2026-12-09 · 개요 / StarterGui to PlayerGui / Enabled / Access player UI)*
- [R-UI-LABELS · Text & image labels](https://create.roblox.com/docs/ui/labels.md) *(확인일: 2026-12-09 · Create labels on the screen / Create labels on part faces / Adjust ImageLabel properties)*
- [R-DEBOUNCE · Debounce patterns](https://create.roblox.com/docs/scripting/debounce) *(확인일: 2026-12-02 · Detect collisions)*
