# 3회차 1교시 강사 노트

15:00~16:00 · 도입 2분 · 핵심 개념 15분 · Studio 실습 35분 · 정리·저장 3분 · 휴식 5분 · [강의 슬라이드](../index.html)

## [2장](../index.html#/2) · 게임 루프와 진행 시스템

[맥락] 1교시에서는 2일차에 만든 타워 맵(MyTowerDay2.rbxl)에 리더보드·체크포인트·완주 보상을 더해, 시작부터 완주와 재도전까지 하나로 이어지는 게임 루프를 완성합니다.

15:00~15:02 · 1교시 도입. 2일차에는 80×80 타워 맵에 킬파트·사라지는 발판·부스트 패드와 화면 HUD를 붙였다. 3일차 1교시에서는 이 타워에 진행 단계·정상 완주·보상 규칙을 더해 실제 게임으로 완성하는 첫 단계를 밟는다.

참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md

## [3장](../index.html#/3) · 코어 게임 루프

[맥락] 기믹과 HUD만 있는 맵은 아직 놀이터에 가깝지만, 도전·진행·완주·보상·재도전이 자연스럽게 순환하는 코어 게임 루프가 갖춰져야 비로소 하나의 게임이 됩니다.

15:02~15:05 · 개념 강의. 2일차 결과물은 뛰고 반응하는 기믹과 화면 표시가 있어 재미있는 놀이터 단계다. 여기에 "어디까지 올랐는가(진행)", "정상에 서면 무엇을 얻는가(보상)", "얻은 보상으로 무엇을 할까(성장·재도전)"가 순환 구조로 이어질 때 비로소 플레이어가 반복해서 도전하는 게임이 된다.

이미지 출처: 5단계 코어 게임 루프와 2일차·3일차 상태를 비교한 교육용 와이드 도식
참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md

## [4장](../index.html#/4) · leaderstats 구조

[맥락] 이 진행 기록을 관리하기 위해 Roblox에서는 Players.PlayerAdded 시점에 leaderstats 폴더와 IntValue 값 객체를 만들어, 우측 상단 기본 리더보드에 스테이지·코인·완주 횟수가 자동으로 표시되게 합니다.

15:05~15:08 · 개념 설명. Roblox는 플레이어 아래에 정확히 소문자 leaderstats 폴더가 있으면 별도 UI 코딩 없이 우측 상단 기본 플레이어 목록에 자동으로 열을 띄워 준다. 대소문자가 틀리면(예: LeaderStats) 표시되지 않으며, 반드시 서버 Script에서 생성해야 모든 클라이언트에 안전하게 복제된다.

이미지 출처: Roblox 공식 In-experience leaderboards 문서 기반 Explorer 계층 및 리더보드 UI 교육용 도식

### 참고 자료
- [R-SESSION-STATS · Leaderboards](https://create.roblox.com/docs/players/leaderboards.md) *(확인일: 2026-12-02 · Manage session leaderboards with leaderstats / Set up leaderstats / Add stats)*
- [R-INTVALUE-CHANGED · IntValue](https://create.roblox.com/docs/reference/engine/classes/IntValue.md) *(확인일: 2026-12-09 · Property: Value / Event: Changed)*
- [R-PLAYER-FROM-CHARACTER · Players](https://create.roblox.com/docs/reference/engine/classes/Players.md) *(확인일: 2026-12-02 · Method: GetPlayerFromCharacter)*

## [5장](../index.html#/5) · GameConfig 모듈

[맥락] 이때 완주 보상이나 구간 수처럼 여러 스크립트가 함께 쓰는 수치는 ReplicatedStorage의 ModuleScript(GameConfig) 한곳에 모아 두어야 나중에 밸런스를 수정하기 쉽습니다.

15:08~15:11 · 개념 회수. 2일차에 개념만 다룬 ModuleScript를 실전에서 회수하는 장면이다. 완주 보상을 서버 스크립트와 클라이언트 UI에 따로 숫자 10으로 적어 두면 나중에 20으로 바꿀 때 불일치가 생긴다. GameConfig 한곳에서 숫자를 관리하면 2교시 상점 가격표도 같은 파일에 깔끔하게 확장할 수 있다.

참고: 코드는 ReplicatedStorage.GameConfig(ModuleScript) 수업용 기준 발췌.

### 참고 자료
- [R-MODULE-SCRIPT · ModuleScript](https://create.roblox.com/docs/reference/engine/classes/ModuleScript.md) *(확인일: 2026-12-09 · Overview / Structure / require() / Server and client separation)*
- [R-LUAU-TABLES · Tables](https://create.roblox.com/docs/luau/tables.md) *(확인일: 2026-12-02 · Dictionaries)*
- [R-CLIENT-SERVER · Client-server runtime](https://create.roblox.com/docs/projects/client-server.md) *(확인일: 2026-12-09 · Server / Client / Replication)*

## [6장](../index.html#/6) · 체크포인트와 리스폰

[맥락] 진행 단계가 준비되면 타워 층별 체크포인트에 닿았을 때(Touched) 현재 Stage보다 높은 번호인 경우에만 기록을 올리고, 캐릭터가 떨어져 부활(CharacterAdded)할 때 마지막 체크포인트 위치로 돌아오게 만듭니다.

15:11~15:14 · 개념 설명. 체크포인트가 없으면 3층에서 떨어질 때마다 바닥부터 다시 올라가야 해 플레이어가 쉽게 지친다. 부활 직후에는 캐릭터 부품이 아직 다 생성되지 않았을 수 있으므로 WaitForChild("HumanoidRootPart") 뒤 character:PivotTo(cp.CFrame + GameConfig.RespawnOffset)으로 살짝 띄워 이동시키는 것이 안정적이다.

이미지 출처: Touched 진행 갱신과 CharacterAdded·PivotTo 부활 복귀를 정리한 교육용 흐름 도식

### 참고 자료
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-CHARACTER-RESPAWN · Player](https://create.roblox.com/docs/reference/engine/classes/Player.md) *(확인일: 2026-12-02 · Event: CharacterAdded / Property: RespawnLocation)*
- [R-MODEL-PIVOTTO · PVInstance](https://create.roblox.com/docs/reference/engine/classes/PVInstance.md) *(확인일: 2026-12-09 · Method: PivotTo)*
- [R-PLAYER-FROM-CHARACTER · Players](https://create.roblox.com/docs/reference/engine/classes/Players.md) *(확인일: 2026-12-02 · Method: GetPlayerFromCharacter)*

## [7장](../index.html#/7) · 정상 완주와 중복 방지

[맥락] 이어서 정상 완주 패드(Finish)에서는 debounce와 완주 상태를 함께 확인해 한 번의 완주에 보상이 중복 지급되지 않도록 막고, 코인과 완주 횟수를 올린 뒤 출발점으로 돌려보내 다음 도전으로 이어지게 합니다.

15:14~15:17 · 개념 설명. Touched는 캐릭터의 양발과 다리가 닿으며 0.1초 안에 여러 번 발생할 수 있다. 단일 boolean 변수를 쓰면 한 명이 완주할 때 다른 플레이어까지 막히므로 clearing[player]처럼 플레이어별 테이블로 잠그고, 출발점으로 되돌린 뒤 task.wait()를 거쳐 잠금을 해제한다.

참고: 코드는 서버 정상 완주 처리 스크립트의 핵심 발췌.

### 참고 자료
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-DEBOUNCE · Debounce patterns](https://create.roblox.com/docs/scripting/debounce) *(확인일: 2026-12-02 · Detect collisions)*
- [R-TASK-LIB · task](https://create.roblox.com/docs/reference/engine/libraries/task.md) *(확인일: 2026-12-09 · Description / task.wait / task.spawn / task.defer)*
- [R-MODEL-PIVOTTO · PVInstance](https://create.roblox.com/docs/reference/engine/classes/PVInstance.md) *(확인일: 2026-12-09 · Method: PivotTo)*

## [8장](../index.html#/8) · 실습 ① 설정과 리더보드

[맥락] 이제 직접 MyTowerDay2.rbxl을 열어 GameConfig와 PlayerAdded 스크립트를 작성하고, 플레이 테스트에서 우측 상단 리더보드에 Stage · Coins · Clears가 정상적으로 뜨는지 확인합니다.

15:17~15:29 · 개인 실습 ① (12분). 2일차 저장본이 없는 수강생은 기준 파일을 열어 합류한다. 가장 흔한 실수는 leaderstats 대소문자 오타와 LocalScript에 작성하는 경우이므로, 리더보드가 안 뜨면 Explorer에서 Players → 내 이름 아래 폴더 이름과 Script 위치를 먼저 확인하게 한다.

이미지 출처: 실습 ① Explorer 배치 위치와 Test 실행 시 리더보드 기대 결과를 정리한 교육용 안내 도식

### 참고 자료
- [R-SESSION-STATS · Leaderboards](https://create.roblox.com/docs/players/leaderboards.md) *(확인일: 2026-12-02 · Manage session leaderboards with leaderstats / Set up leaderstats / Add stats)*
- [R-MODULE-SCRIPT · ModuleScript](https://create.roblox.com/docs/reference/engine/classes/ModuleScript.md) *(확인일: 2026-12-09 · Overview / Structure / require() / Server and client separation)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*

## [9장](../index.html#/9) · 실습 ② 체크포인트와 완주

[맥락] 다음으로 타워 층별 체크포인트와 정상 Finish 파트를 배치해 서버 스크립트를 연결하고, 떨어졌을 때 마지막 체크포인트에서 부활하는지와 정상 도착 시 보상 지급·출발점 귀환이 잘 동작하는지 검증합니다.

15:29~15:44 · 개인 실습 ② (15분). 모든 체크포인트와 Finish 파트는 Anchored=true, CanTouch=true 상태여야 한다. CP2를 밟은 뒤 일부러 2일차 킬파트에 닿거나 떨어져 CP2 위로 정확히 복귀하는지 확인하고, 정상 Finish에 닿았을 때 Coins +10, Clears +1, Stage 0 초기화와 출발점 귀환을 모두 관찰한다.

이미지 출처: 80×80 타워의 TowerCheckpoints(CP1~CP3)와 정상 Finish 배치 및 검증 동선 도식

### 참고 자료
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-CHARACTER-RESPAWN · Player](https://create.roblox.com/docs/reference/engine/classes/Player.md) *(확인일: 2026-12-02 · Event: CharacterAdded / Property: RespawnLocation)*
- [R-MODEL-PIVOTTO · PVInstance](https://create.roblox.com/docs/reference/engine/classes/PVInstance.md) *(확인일: 2026-12-09 · Method: PivotTo)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [10장](../index.html#/10) · 실습 ③ HUD 연동과 검증

[맥락] 마지막으로 2일차 ScreenGui HUD가 leaderstats의 .Changed 이벤트를 받아 코인과 스테이지를 실시간으로 갱신하게 연결하고, 정상 패드를 다시 밟아도 보상이 중복 지급되지 않는지 확인합니다.

15:44~15:52 · 개인 실습 ③ (8분). IntValue.Changed는 바뀐 새 숫자 값을 콜백 인수로 바로 넘겨주므로 매 프레임 반복문 없이도 HUD가 깔끔하게 갱신된다. 초기 표시(0)를 먼저 한 번 반영한 뒤 .Changed를 연결하는 습관을 강조한다.

참고: 코드는 StarterGui HUD LocalScript의 실시간 갱신 핵심 발췌.

### 참고 자료
- [R-INTVALUE-CHANGED · IntValue](https://create.roblox.com/docs/reference/engine/classes/IntValue.md) *(확인일: 2026-12-09 · Property: Value / Event: Changed)*
- [R-UI-SCREENGUI · On-screen UI containers](https://create.roblox.com/docs/ui/on-screen-containers.md) *(확인일: 2026-12-09 · 개요 / StarterGui to PlayerGui / Enabled / Access player UI)*
- [R-UI-LABELS · Text & image labels](https://create.roblox.com/docs/ui/labels.md) *(확인일: 2026-12-09 · Create labels on the screen / Create labels on part faces / Adjust ImageLabel properties)*
- [R-DEBOUNCE · Debounce patterns](https://create.roblox.com/docs/scripting/debounce) *(확인일: 2026-12-02 · Detect collisions)*

## [11장](../index.html#/11) · 1교시 정리와 저장

[맥락] 이렇게 체크포인트·완주·HUD 연동까지 마친 프로젝트를 MyTowerDay3.rbxl로 중간 저장하고, 모은 코인을 어디에 쓸지 고민하며 2교시 상점·능력 업그레이드로 넘어갑니다.

15:52~15:55 · 정리 및 저장. 반드시 Stop 상태에서 저장하도록 안내한다. 15:55~16:00 · 5분 휴식 후 2교시 RemoteEvent와 능력 업그레이드 상점으로 이어간다.

이미지 출처: 1교시 완성 항목과 2교시 확장 계획을 연결한 교육용 로드맵 도식
참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md

### 참고 자료
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-01 · 로컬 사본 내보내기 / .rbxl 형식)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
