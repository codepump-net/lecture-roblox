# 3회차 2교시 강사 노트

16:00~17:00 · 도입 2분 · 핵심 개념 13분 · Studio 실습 40분 · 정리·휴식 5분 · [강의 슬라이드](../index.html)

## [12장](../index.html#/12) · 통신과 능력 업그레이드

[맥락] 2교시에서는 RemoteEvent로 클라이언트 UI와 서버 로직을 연결해, 코인으로 점프력과 이동속도를 강화하는 상점·업그레이드 시스템을 만듭니다.

16:00~16:02 · 2교시 도입. 1교시에서 정상 완주로 코인이 쌓이기 시작했다. 이제 모은 코인을 점프와 스피드 강화에 쓰도록 클라이언트 상점 UI와 서버 검증 로직을 연결한다.

참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md

## [13장](../index.html#/13) · RemoteEvent 통신

[맥락] 2일차에 만든 LocalScript의 UI 버튼 클릭만으로는 서버의 코인이나 캐릭터 능력을 안전하게 바꿀 수 없기 때문에, ReplicatedStorage에 둔 RemoteEvent로 클라이언트는 요청(FireServer)을 보내고 서버는 처리 결과(FireClient)를 돌려줍니다.

16:02~16:06 · 개념 강의. RemoteEvent는 클라이언트와 서버 경계를 넘는 단방향 통신 채널이다. 양쪽에서 모두 접근할 수 있는 ReplicatedStorage에 배치하며, 클라이언트가 FireServer("Jump")를 호출하면 서버의 OnServerEvent 첫 번째 인수로 요청한 player가 엔진에 의해 자동 전달된다는 점을 강조한다.

이미지 출처: Roblox 공식 RemoteEvent 문서 기반 Client↔Server 양방향 통신 교육용 와이드 도식

### 참고 자료
- [R-REMOTE-FINISH · Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote.md) *(확인일: 2026-12-02 · Remote events / Server → client)*
- [R-REMOTE-FIRE-SERVER · RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md) *(확인일: 2026-12-02 · Method: FireServer / Event: OnServerEvent)*
- [R-CLIENT-SERVER · Client-server runtime](https://create.roblox.com/docs/projects/client-server.md) *(확인일: 2026-12-09 · Server / Client / Replication)*

## [14장](../index.html#/14) · 서버 권한 검증

[맥락] 이때 클라이언트가 보낸 가격이나 잔액을 그대로 믿으면 조작에 취약해지므로, 실제 가격 조회와 잔액 비교(Coins >= Price), 차감, 능력 적용은 반드시 서버가 최종 확인하고 실행해야 합니다.

16:06~16:10 · 개념 설명. Roblox 보안의 제1원칙은 "클라이언트를 절대 신뢰하지 않는다(Never trust the client)"이다. 클라이언트는 버튼 클릭이라는 의도만 알리고, 실제 가격 조회·잔액 확인·차감과 능력치 변경은 모두 서버가 판단해야 치트를 막을 수 있다.

이미지 출처: Roblox 공식 Securing the client-server boundary 문서 기반 서버 권한 검증 비교 도식

### 참고 자료
- [R-CLIENT-SERVER-VALIDATION · Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary.md) *(확인일: 2026-12-02 · Validating remote inputs / Context/permission validation)*
- [R-REMOTE-FINISH · Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote.md) *(확인일: 2026-12-02 · Remote events / Server → client)*
- [R-CLIENT-SERVER · Client-server runtime](https://create.roblox.com/docs/projects/client-server.md) *(확인일: 2026-12-09 · Server / Client / Replication)*

## [15장](../index.html#/15) · 능력 강화와 부활 유지

[맥락] 점프 높이(JumpHeight)와 이동속도(WalkSpeed)의 단계별 가격과 목표 수치는 GameConfig에 정리해 두고, 구매 직후 즉시 반영하는 동시에 CharacterAdded에서도 다시 적용해야 캐릭터가 떨어져 부활한 뒤에도 강화 효과가 그대로 남습니다.

16:10~16:15 · 개념 설명. 캐릭터가 킬파트에 닿아 부활하면 엔진이 새 Humanoid를 기본값(높이 7.2, 속도 16)으로 생성한다. 따라서 플레이어별 현재 강화 단계를 서버에 기록해 두고, 구매 직후와 CharacterAdded 두 곳에서 같은 applyStats 함수를 호출해야 부활 후에도 강화가 유지된다.

이미지 출처: Humanoid 공식 속성(UseJumpPower·JumpHeight·WalkSpeed)과 수업용 0~3단계 성장 표 도식

### 참고 자료
- [R-HUMANOID-MOVEMENT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-09 · Properties: WalkSpeed / UseJumpPower / JumpHeight)*
- [R-CHARACTER-RESPAWN · Player](https://create.roblox.com/docs/reference/engine/classes/Player.md) *(확인일: 2026-12-02 · Event: CharacterAdded / Property: RespawnLocation)*
- [R-MODULE-SCRIPT · ModuleScript](https://create.roblox.com/docs/reference/engine/classes/ModuleScript.md) *(확인일: 2026-12-09 · Overview / Structure / require() / Server and client separation)*

## [16장](../index.html#/16) · 실습 ① Remotes와 설정

[맥락] 이제 MyTowerDay3.rbxl을 열어 ReplicatedStorage에 Remotes 폴더와 BuyUpgrade·NotifyClient RemoteEvent를 만들고, GameConfig에 점프·스피드 단계별 가격과 능력치 표를 추가합니다.

16:15~16:23 · 개인 실습 ① (8분). 1교시에 저장한 MyTowerDay3.rbxl에서 이어간다. RemoteEvent 이름이 한 글자라도 다르면 서버와 클라이언트가 서로 찾지 못하므로 Explorer에서 정확한 철자를 확인하게 한다.

참고: 코드는 ReplicatedStorage.GameConfig에 추가하는 업그레이드 표 발췌.

### 참고 자료
- [R-REMOTE-FIRE-SERVER · RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md) *(확인일: 2026-12-02 · Method: FireServer / Event: OnServerEvent)*
- [R-MODULE-SCRIPT · ModuleScript](https://create.roblox.com/docs/reference/engine/classes/ModuleScript.md) *(확인일: 2026-12-09 · Overview / Structure / require() / Server and client separation)*
- [R-LUAU-TABLES · Tables](https://create.roblox.com/docs/luau/tables.md) *(확인일: 2026-12-02 · Dictionaries)*

## [17장](../index.html#/17) · 실습 ② 서버 구매 검증

[맥락] 다음으로 ServerScriptService에서 BuyUpgrade.OnServerEvent를 받아 최대 단계와 잔액을 확인한 뒤 코인을 차감하고, 캐릭터 능력 적용과 부활 시 재적용, NotifyClient:FireClient 결과 알림까지 연결합니다.

16:23~16:35 · 개인 실습 ② (12분). 코드의 분기 순서(허용 항목 확인 → 최대 단계 확인 → 잔액 부족 거절 → 차감·단계 갱신·적용·알림)를 칠판에 짚어 주며 작성하게 한다. 코인이 부족할 때 return으로 함수를 바로 빠져나오는 조기 반환(Early Return) 패턴을 강조한다.

참고: 코드는 ServerScriptService.UpgradeServer 핵심 검증 발췌.

### 참고 자료
- [R-REMOTE-FIRE-SERVER · RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md) *(확인일: 2026-12-02 · Method: FireServer / Event: OnServerEvent)*
- [R-CLIENT-SERVER-VALIDATION · Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary.md) *(확인일: 2026-12-02 · Validating remote inputs / Context/permission validation)*
- [R-HUMANOID-MOVEMENT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-09 · Properties: WalkSpeed / UseJumpPower / JumpHeight)*
- [R-CHARACTER-RESPAWN · Player](https://create.roblox.com/docs/reference/engine/classes/Player.md) *(확인일: 2026-12-02 · Event: CharacterAdded / Property: RespawnLocation)*

## [18장](../index.html#/18) · 실습 ③ 상점 UI와 배너

[맥락] 이어서 2일차 ScreenGui에 상점 열기·닫기 버튼과 점프·스피드 구매 버튼을 추가하고, LocalScript에서 FireServer 구매 요청과 NotifyClient.OnClientEvent 결과 배너 표시를 연결합니다.

16:35~16:47 · 개인 실습 ③ (12분). ShopFrame의 초기 Visible은 false로 두고 ShopBtn.Activated에서 ShopFrame.Visible = not ShopFrame.Visible로 토글한다. 상단 알림 배너는 성공(초록)과 부족(주황/빨강)의 배경색을 달리하면 피드백이 한눈에 읽힌다.

이미지 출처: 2일차 HUD 위에 상점 패널(ShopFrame)과 결과 알림 배너를 배치한 실습 ③ UI 구성도

### 참고 자료
- [R-UI-SCREENGUI · On-screen UI containers](https://create.roblox.com/docs/ui/on-screen-containers.md) *(확인일: 2026-12-09 · 개요 / StarterGui to PlayerGui / Enabled / Access player UI)*
- [R-UI-BUTTONS · Text & image buttons](https://create.roblox.com/docs/ui/buttons.md) *(확인일: 2026-12-09 · Buttons on the screen / Button appearance (FontFace, Text, TextSize, TextColor3, Image) / Script buttons (Activated))*
- [R-REMOTE-FIRE-SERVER · RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md) *(확인일: 2026-12-02 · Method: FireServer / Event: OnServerEvent)*

## [19장](../index.html#/19) · 실습 ④ 성장 루프 검증

[맥락] 모든 연결이 끝나면 한 번의 플레이 테스트 안에서 잔액 부족 거절부터 정상 완주로 코인 모으기, 업그레이드 구매, 점프·스피드 체감, 킬파트 사망 후 능력 유지까지 전 구간을 확인합니다.

16:47~16:55 · 통합 검증 (8분). 5단계 중 가장 놓치기 쉬운 5번(킬파트 사망 후 강화 유지)을 꼭 확인하게 한다. 부활 후 점프가 7.2로 되돌아갔다면 ServerScript의 CharacterAdded 안에서 applyStats를 호출하고 있는지 점검한다.

이미지 출처: 한 번의 Test 세션에서 점검할 5단계 성장 루프 검증 시나리오 표

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-HUMANOID-MOVEMENT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-09 · Properties: WalkSpeed / UseJumpPower / JumpHeight)*
- [R-CHARACTER-RESPAWN · Player](https://create.roblox.com/docs/reference/engine/classes/Player.md) *(확인일: 2026-12-02 · Event: CharacterAdded / Property: RespawnLocation)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*

## [20장](../index.html#/20) · 2교시 정리와 저장

[맥락] 이렇게 보상과 성장이 맞물린 결과를 MyTowerDay3.rbxl에 저장하고, 잘 동작하는 시스템을 플레이하고 싶은 게임으로 끌어올릴 3교시 사운드·연출 폴리싱으로 넘어갑니다.

16:55~16:57 · 정리 및 저장. 16:57~17:00 · 짧은 휴식 후 3교시 사운드·파티클·TweenService·조명·QA로 마무리한다.

이미지 출처: 2교시 완성 항목과 3교시 폴리싱 계획을 연결한 교육용 로드맵 도식
참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md

### 참고 자료
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-01 · 로컬 사본 내보내기 / .rbxl 형식)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
