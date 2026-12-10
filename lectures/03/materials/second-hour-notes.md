# 3회차 2교시 강사 노트

16:00~17:00 · 도입 2분 · 핵심 개념 13분 · Studio 실습 40분 · 정리·휴식 5분 · [강의 슬라이드](../index.html)

## [14장](../index.html#/14) · 상점과 능력 강화 구현을 위한 원격 통신

[맥락] 2교시에서는 클라이언트와 서버의 네트워크 경계와 Roblox 이벤트 교환 방식을 먼저 이해한 뒤, RemoteEvent로 코인 상점과 점프·스피드 업그레이드 시스템을 구현합니다.

16:00~16:02 · 도입. 1교시에서 정상 완주로 코인이 쌓이기 시작했다. 이제 모은 코인을 점프와 스피드 강화에 쓰기 위해 클라이언트 UI와 서버 로직을 안전하게 연결한다.

참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md

## [15장](../index.html#/15) · 클라이언트와 서버의 역할

[맥락] 상점 버튼을 눌렀을 때 LocalScript에서 바로 Coins.Value -= 10을 쓰면 안 되는 이유를 이해하려면, 내 기기(클라이언트)와 Roblox 서버가 네트워크로 떨어진 별도 컴퓨터이며 복제(Replication)가 서버→클라이언트 한 방향으로만 자동 동작한다는 점을 먼저 알아야 합니다.

16:02~16:05 · 기초 네트워크 개념. 서버가 leaderstats.Coins를 바꾸면 엔진이 모든 클라이언트에 자동 복제해 HUD가 갱신되지만, 반대로 클라이언트 LocalScript에서 Coins를 바꿔도 서버에는 전혀 반영되지 않는다. 따라서 UI 입력을 서버에 전달할 공식 통로가 필요하다.

이미지 출처: Roblox 공식 Client-server runtime 문서 기반 클라이언트–서버 경계 및 복제 방향 교육용 도식

### 참고 자료
- [R-CLIENT-SERVER · Client-server runtime](https://create.roblox.com/docs/projects/client-server.md) *(확인일: 2026-12-09 · Server / Client / Replication)*
- [R-SCRIPT-LOCATIONS · Script types and locations](https://create.roblox.com/docs/scripting/locations.md) *(확인일: 2026-12-02 · Script locations)*

## [16장](../index.html#/16) · 로블록스 이벤트 교환 방식

[맥락] Roblox에서 스크립트끼리 신호를 주고받는 공식 객체는 크게 3가지입니다. 같은 쪽 내부 통신에는 BindableEvent, 네트워크 경계를 넘는 단방향 비동기 신호에는 RemoteEvent, 반환값을 기다리는 동기 호출에는 RemoteFunction을 사용합니다.

16:05~16:08 · 이벤트 교환 방식 비교. BindableEvent는 네트워크를 건너지 않으므로 상점에 쓸 수 없고, RemoteFunction은 응답 전까지 실행이 멈추며 서버→클라이언트 호출 시 클라이언트 미응답으로 서버가 멈출 위험이 있다. 따라서 상점 구매 요청과 결과 알림에는 실행이 멈추지 않는 RemoteEvent가 가장 적합하다.

이미지 출처: Roblox 공식 Remote/Bindable events and callbacks 문서 기반 3종 비교 교육용 도식

### 참고 자료
- [R-REMOTE-FINISH · Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote.md) *(확인일: 2026-12-02 · Remote events / Server → client)*
- [R-REMOTE-FUNCTION · Remote events and callbacks — RemoteFunction](https://create.roblox.com/docs/scripting/events/remote) *(확인일: 2026-12-10 · Remote functions / Client → server / Server → client)*
- [R-BINDABLE-EVENTS · Bindable events and callbacks](https://create.roblox.com/docs/scripting/events/bindable) *(확인일: 2026-12-10 · BindableEvent / BindableFunction)*

## [17장](../index.html#/17) · RemoteEvent 통신 구조

[맥락] RemoteEvent는 클라이언트와 서버 양쪽이 모두 볼 수 있는 ReplicatedStorage에 배치합니다. 클라이언트가 FireServer("Jump")로 1개만 보내도 Roblox 엔진이 맨 앞에 발신자 player를 자동 부착해 서버의 OnServerEvent(player, kind)로 전달하며, 서버는 FireClient(player, ...)로 해당 플레이어에게만 결과를 돌려줍니다.

16:08~16:12 · 핵심 동작 원리. 입문자가 가장 많이 헷갈리는 지점이 "보낼 때는 1개인데 받을 때는 왜 2개인가?"이므로, 여러 플레이어가 동시에 접속한 서버에서 누가 보냈는지 엔진이 이름표(player)를 붙여 준다는 점을 강조한다.

이미지 출처: Roblox 공식 RemoteEvent 문서 기반 ReplicatedStorage·FireServer·FireClient 양방향 흐름 교육용 도식

### 참고 자료
- [R-REMOTE-FINISH · Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote.md) *(확인일: 2026-12-02 · Remote events / Server → client)*
- [R-REMOTE-FIRE-SERVER · RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md) *(확인일: 2026-12-02 · Method: FireServer / Event: OnServerEvent)*
- [R-CLIENT-SERVER · Client-server runtime](https://create.roblox.com/docs/projects/client-server.md) *(확인일: 2026-12-09 · Server / Client / Replication)*

## [18장](../index.html#/18) · 실습 ① Remotes와 설정

[맥락] 이제 MyTowerDay3.rbxl을 열어 ReplicatedStorage에 Remotes 폴더와 BuyUpgrade·NotifyClient RemoteEvent를 만들고, GameConfig에 점프·스피드 단계별 가격과 능력치 표를 추가합니다.

16:15~16:23 · 개인 실습 ① (8분). 1교시에 저장한 MyTowerDay3.rbxl에서 이어간다. ReplicatedStorage 옆 + 버튼으로 Folder(Remotes)를 만들고, 그 안에 RemoteEvent 2개(BuyUpgrade, NotifyClient)를 추가한 뒤 GameConfig의 return GameConfig 위에 Upgrades 표를 붙인다.

참고: 코드는 ReplicatedStorage.GameConfig에 추가하는 업그레이드 표 발췌.

### 참고 자료
- [R-REMOTE-FIRE-SERVER · RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md) *(확인일: 2026-12-02 · Method: FireServer / Event: OnServerEvent)*
- [R-MODULE-SCRIPT · ModuleScript](https://create.roblox.com/docs/reference/engine/classes/ModuleScript.md) *(확인일: 2026-12-09 · Overview / Structure / require() / Server and client separation)*
- [R-LUAU-TABLES · Tables](https://create.roblox.com/docs/luau/tables.md) *(확인일: 2026-12-02 · Dictionaries)*

## [19장](../index.html#/19) · 서버 권한 검증

[맥락] 이때 클라이언트가 보낸 가격이나 잔액을 그대로 믿으면 조작에 취약해지므로, 실제 가격 조회와 잔액 비교(Coins >= Price), 차감, 능력 적용은 반드시 서버가 최종 확인하고 실행해야 합니다.

16:06~16:10 · 개념 설명. Roblox 보안의 제1원칙은 "클라이언트를 절대 신뢰하지 않는다(Never trust the client)"이다. 클라이언트는 버튼 클릭이라는 의도만 알리고, 실제 가격 조회·잔액 확인·차감과 능력치 변경은 모두 서버가 판단해야 치트를 막을 수 있다.

이미지 출처: Roblox 공식 Securing the client-server boundary 문서 기반 서버 권한 검증 비교 도식

### 참고 자료
- [R-CLIENT-SERVER-VALIDATION · Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary.md) *(확인일: 2026-12-02 · Validating remote inputs / Context/permission validation)*
- [R-REMOTE-FINISH · Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote.md) *(확인일: 2026-12-02 · Remote events / Server → client)*
- [R-CLIENT-SERVER · Client-server runtime](https://create.roblox.com/docs/projects/client-server.md) *(확인일: 2026-12-09 · Server / Client / Replication)*

## [20장](../index.html#/20) · 능력 강화와 부활 유지

[맥락] 점프 높이(JumpHeight)와 이동속도(WalkSpeed)의 단계별 가격과 목표 수치는 GameConfig에 정리해 두고, 구매 직후 즉시 반영하는 동시에 CharacterAdded에서도 다시 적용해야 캐릭터가 떨어져 부활한 뒤에도 강화 효과가 그대로 남습니다.

16:10~16:15 · 개념 설명. 캐릭터가 킬파트에 닿아 부활하면 엔진이 새 Humanoid를 기본값(높이 7.2, 속도 16)으로 생성한다. 따라서 플레이어별 현재 강화 단계를 서버에 기록해 두고, 구매 직후와 CharacterAdded 두 곳에서 같은 applyStats 함수를 호출해야 부활 후에도 강화가 유지된다.

이미지 출처: Humanoid 공식 속성(UseJumpPower·JumpHeight·WalkSpeed)과 수업용 0~3단계 성장 표 도식

### 참고 자료
- [R-HUMANOID-MOVEMENT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-09 · Properties: WalkSpeed / UseJumpPower / JumpHeight)*
- [R-CHARACTER-RESPAWN · Player](https://create.roblox.com/docs/reference/engine/classes/Player.md) *(확인일: 2026-12-02 · Event: CharacterAdded / Property: RespawnLocation)*
- [R-MODULE-SCRIPT · ModuleScript](https://create.roblox.com/docs/reference/engine/classes/ModuleScript.md) *(확인일: 2026-12-09 · Overview / Structure / require() / Server and client separation)*

## [21장](../index.html#/21) · 플레이어별 강화 기록 관리

[맥락] 여러 플레이어가 동시에 강화해도 서로 기록이 섞이지 않게 하려면, 플레이어마다 개인 기록 카드를 따로 보관하고 1번 칸부터 시작하는 가격표에서 현재 단계 + 1 칸을 조회하는 원리를 알아두어야 합니다.

16:13~16:17 · 핵심 개념 보강. 멀티플레이 게임에서 단일 변수를 쓰면 한 명이 점프를 강화할 때 전체 기록이 꼬인다. levels[player][kind]가 "누구의(player) 어떤 능력(kind) 단계"를 뜻함을 짚고, Luau 배열은 0이 아니라 1번부터 시작하므로 현재 0단계(lv=0)에서 다음 가격을 읽을 때 Costs[lv + 1]을 쓰며, 3단계에서는 Costs[4]가 nil이라 최대 단계를 자연스럽게 판별할 수 있음을 설명한다.

이미지 출처: Luau 중첩 테이블(levels[player][kind])과 1-based 배열 인덱스(Costs[lv + 1]) 원리 교육용 도식

### 참고 자료
- [R-LUAU-TABLES · Tables](https://create.roblox.com/docs/luau/tables.md) *(확인일: 2026-12-02 · Dictionaries)*
- [R-PLAYERS-LIFECYCLE · Players](https://create.roblox.com/docs/reference/engine/classes/Players) *(확인일: 2026-12-09 · Events: PlayerAdded / PlayerRemoving · Player.UserId)*

## [22장](../index.html#/22) · 실습 ② 서버 구매 검증

[맥락] 다음으로 ServerScriptService에서 BuyUpgrade.OnServerEvent를 받아 최대 단계와 잔액을 확인한 뒤 코인을 차감하고, 캐릭터 능력 적용과 부활 시 재적용, NotifyClient:FireClient 결과 알림까지 연결합니다.

16:23~16:35 · 개인 실습 ② (12분). 전체 실행 코드는 materials/scripts/06_UpgradeServer.luau로 제공한다. 코드 안의 ①→②→③→④ 주석을 따라가며 "조건이 안 맞으면 return으로 바로 빠져나온다"는 흐름을 짚어 준다.

참고: 코드는 ServerScriptService.UpgradeServer 핵심 검증 발췌 (materials/scripts/06_UpgradeServer.luau).

### 참고 자료
- [R-REMOTE-FIRE-SERVER · RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md) *(확인일: 2026-12-02 · Method: FireServer / Event: OnServerEvent)*
- [R-CLIENT-SERVER-VALIDATION · Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary.md) *(확인일: 2026-12-02 · Validating remote inputs / Context/permission validation)*
- [R-HUMANOID-MOVEMENT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-09 · Properties: WalkSpeed / UseJumpPower / JumpHeight)*
- [R-CHARACTER-RESPAWN · Player](https://create.roblox.com/docs/reference/engine/classes/Player.md) *(확인일: 2026-12-02 · Event: CharacterAdded / Property: RespawnLocation)*

## [23장](../index.html#/23) · 실습 ③ 상점 UI와 배너

[맥락] 수업 시간 내 UI 배치 부담을 줄이기 위해 StarterGui → TowerHUD에 미리 구성해 둔 상점 UI와 배너를 확인하고, 역할별로 분리된 LocalScript 2종(ShopClient · BannerClient)을 연결합니다.

16:35~16:47 · 개인 실습 ③ (12분). ShopFrame의 초기 Visible은 false로 두고 ShopBtn.Activated에서 ShopFrame.Visible = not ShopFrame.Visible로 토글한다. 상점 버튼 요청(07_ShopClient.luau)과 결과 배너 표시(08_BannerClient.luau)를 각각 독립된 LocalScript로 연결한다.

이미지 출처: Day3 스튜디오 프로젝트(117904026355869) Play 실행 중 TowerHUD 상점 UI 캡처

### 참고 자료
- [R-UI-SCREENGUI · On-screen UI containers](https://create.roblox.com/docs/ui/on-screen-containers.md) *(확인일: 2026-12-09 · 개요 / StarterGui to PlayerGui / Enabled / Access player UI)*
- [R-UI-BUTTONS · Text & image buttons](https://create.roblox.com/docs/ui/buttons.md) *(확인일: 2026-12-09 · Buttons on the screen / Button appearance (FontFace, Text, TextSize, TextColor3, Image) / Script buttons (Activated))*
- [R-REMOTE-FIRE-SERVER · RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md) *(확인일: 2026-12-02 · Method: FireServer / Event: OnServerEvent)*

## [24장](../index.html#/24) · 성장 루프 동작 확인

[맥락] 모든 연결이 끝나면 한 번의 플레이 테스트 안에서 잔액 부족 거절부터 정상 완주로 코인 모으기, 업그레이드 구매, 점프·스피드 체감, 킬파트 사망 후 능력 유지까지 전 구간을 확인합니다.

16:47~16:55 · 통합 검증 (8분). 5단계 중 가장 놓치기 쉬운 5번(킬파트 사망 후 강화 유지)을 꼭 확인하게 한다. 부활 후 점프가 7.2로 되돌아갔다면 ServerScript의 CharacterAdded 안에서 applyStats를 호출하고 있는지 점검한다.

이미지 출처: 한 번의 Test 세션에서 점검할 5단계 성장 루프 검증 시나리오 표

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-HUMANOID-MOVEMENT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-09 · Properties: WalkSpeed / UseJumpPower / JumpHeight)*
- [R-CHARACTER-RESPAWN · Player](https://create.roblox.com/docs/reference/engine/classes/Player.md) *(확인일: 2026-12-02 · Event: CharacterAdded / Property: RespawnLocation)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*
