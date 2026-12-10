# 3일차 타워 게임 완성 따라하기 실습 가이드

2일차 결과물 `MyTowerDay2.rbxl`을 열어, 아래 7개 실습을 순서대로 따라 하면 **진행·체크포인트·완주 보상·상점 업그레이드·사운드·이펙트·조명**이 모두 동작하는 완성본 `MyTowerDay3.rbxl`을 만들 수 있습니다.

> **공통 원칙:** 모든 편집은 반드시 **Stop 상태**에서 진행하고, 매 단계마다 **Test → Play**와 **Window → Output**에서 빨간 오류가 없는지 확인합니다.

---

## 실습 ① 설정(`GameConfig`)과 리더보드(`leaderstats`)

### 1. Explorer에서 스크립트 2개 생성
1. `MyTowerDay2.rbxl`을 엽니다.
2. **ReplicatedStorage** 옆 `+` 클릭 → **ModuleScript** 추가 → 이름을 `GameConfig`로 변경합니다.
3. **ServerScriptService** 옆 `+` 클릭 → **Script** 추가 → 이름을 `LeaderstatsSetup`으로 변경합니다.

### 2. 코드 입력
- `GameConfig`: [scripts/01_GameConfig.luau](scripts/01_GameConfig.luau) 전체 복사·붙여넣기
- `LeaderstatsSetup`: [scripts/02_LeaderstatsSetup.luau](scripts/02_LeaderstatsSetup.luau) 전체 복사·붙여넣기

### 3. 실행 확인 (Test → Play)
- 화면 우측 상단 기본 리더보드에 **`Stage` · `Coins` · `Clears`** 열이 모두 `0`으로 뜨는지 확인합니다.
- **안 뜰 때 확인:** 폴더 이름이 소문자 `leaderstats`인지, `LocalScript`가 아니라 `ServerScriptService` 안의 `Script`인지 확인합니다.

---

## 실습 ② 체크포인트(`CheckpointServer`)와 정상 완주(`FinishServer`)

> **설계 원칙:** 체크포인트(진행·부활)와 정상 완주(보상·귀환)는 역할이 다르므로 두 개의 독립된 서버 스크립트로 분리합니다.

### 1. 타워에 체크포인트와 정상 패드 배치
1. **Workspace** 옆 `+` → **Folder** 추가 → 이름을 `TowerCheckpoints`로 변경합니다.
2. `TowerCheckpoints` 안에 발판 **Part 4개**를 넣고 이름을 각각 **`CP1`**, **`CP2`**, **`CP3`**, **`Finish`**로 바꾼 뒤 타워 1·2·3층과 정상에 배치합니다.
3. `CP1`, `CP2`, `CP3`, `Finish` 4개 모두 **Properties**에서 아래 2가지를 확인합니다.
   - `Anchored = true` (체크)
   - `CanTouch = true` (체크)

### 2. 서버 스크립트 2종 분리 연결
1. **ServerScriptService**에 **Script** **`CheckpointServer`** 추가 → [scripts/03_CheckpointServer.luau](scripts/03_CheckpointServer.luau) 붙여넣기
2. **ServerScriptService**에 **Script** **`FinishServer`** 추가 → [scripts/04_FinishServer.luau](scripts/04_FinishServer.luau) 붙여넣기

### 3. 실행 확인 (Test → Play)
- `CP1` → `CP2`를 밟아 빨간색→초록색 전환과 리더보드 `Stage 1 → 2`를 확인합니다.
- 일부러 킬파트에 닿거나 바닥으로 떨어져 사망한 뒤, **`CP2` 위에서 부활**하는지 확인합니다.
- 정상 `Finish`에 닿았을 때 **`Coins +10` · `Clears +1` · `Stage 0` · 체크포인트 빨간색 복원 · 출발점 귀환**을 확인합니다.

---

## 실습 ③ HUD 실시간 연동과 중복 방지 검증

### 1. HUD 레이블 이름 확인
- **StarterGui** 아래 2일차 `ScreenGui` 이름을 **`TowerHUD`**로 맞춥니다.
- `TowerHUD` 안에 `TextLabel` 2개가 있는지 확인하고 이름을 **`StageLabel`**, **`CoinLabel`**로 맞춥니다.

### 2. HUD LocalScript 연결
1. `TowerHUD` 옆 `+` → **LocalScript** 추가 → 이름을 `HudClient`로 변경합니다.
2. [scripts/05_HudClient.luau](scripts/05_HudClient.luau) 전체를 복사해 붙여넣습니다.

### 3. 실행 확인 및 중간 저장
- `CP1` 도달 시 `StageLabel`이 즉시 `STAGE 1`로, 정상 완주 시 `CoinLabel`이 `COINS 10`으로 바뀌는지 확인합니다.
- 정상 `Finish`에 여러 번 닿아도 한 번의 완주에 코인이 10만 증가하는지 확인합니다.
- **Stop** 후 **File → Save to File**로 **`MyTowerDay3.rbxl`**을 저장합니다.

---

## 실습 ④ `Remotes` 폴더와 업그레이드 설정

### 1. RemoteEvent 2종 생성
1. **ReplicatedStorage** 옆 `+` → **Folder** 추가 → 이름을 **`Remotes`**로 변경합니다.
2. `Remotes` 안에 **RemoteEvent 2개**를 추가하고 이름을 정확히 **`BuyUpgrade`**, **`NotifyClient`**로 변경합니다.
3. `ReplicatedStorage → GameConfig`에 `Upgrades`(Jump·Speed의 `Costs`, `Values`)가 들어 있는지 확인합니다. *(실습 ①에서 `01_GameConfig.luau`를 그대로 넣었다면 이미 포함되어 있습니다.)*

---

## 실습 ⑤ 서버 구매 검증 (`UpgradeServer`)

### 1. 서버 스크립트 작성
1. **ServerScriptService** 옆 `+` → **Script** 추가 → 이름을 **`UpgradeServer`**로 변경합니다.
2. [scripts/06_UpgradeServer.luau](scripts/06_UpgradeServer.luau) 전체를 복사해 붙여넣습니다.

### 2. 핵심 확인 포인트
- 클라이언트가 보낸 `kind`가 `"Jump"` 또는 `"Speed"`인지 서버가 확인합니다.
- `Costs[lv + 1]`로 다음 가격을 읽고 `Coins.Value < price`이면 차감 없이 거절 알림을 보냅니다.
- 구매 직후와 `CharacterAdded` 두 곳에서 `applyStats`를 호출해 사망·부활 후에도 강화가 유지됩니다.

---

## 실습 ⑥ 상점 UI·알림 배너 연결과 5단계 검증

### 1. 최소 구성 상점 UI 배치 (`StarterGui → TowerHUD` 아래)
1. **TextButton** 추가 → 이름 **`ShopBtn`**, Text `"상점"` (화면 우측 상단 배치, `Scale` 사용 권장)
2. **Frame** 추가 → 이름 **`ShopFrame`**, `Visible = false` (화면 중앙 배치)
   - `ShopFrame` 안에 **TextButton 2개** 추가:
     - 이름 **`JumpBtn`**, Text `"점프 강화 (10 Coins)"`
     - 이름 **`SpeedBtn`**, Text `"스피드 강화 (10 Coins)"`
3. **TextLabel** 추가 → 이름 **`BannerLabel`**, Properties 설정:
   - `AnchorPoint = 0.5, 0`
   - `Position = {0.5, 0}, {-0.1, 0}` *(화면 위 숨김 위치)*
   - `Size = {0.4, 0}, {0.07, 0}`

### 2. 클라이언트 스크립트 2종 분리 연결
1. `TowerHUD`에 **LocalScript** **`ShopClient`** 추가 → [scripts/07_ShopClient.luau](scripts/07_ShopClient.luau) 붙여넣기 *(상점 토글·구매 요청)*
2. `TowerHUD`에 **LocalScript** **`BannerClient`** 추가 → [scripts/08_BannerClient.luau](scripts/08_BannerClient.luau) 붙여넣기 *(결과 알림 배너)*

### 3. 한 세션 5단계 검증 (Test → Play)
1. **0코인 거절:** 상점 열기 → 점프 강화 클릭 → `"코인이 부족합니다"` 빨간 배너 확인
2. **완주 보상:** 정상 `Finish` 도달 → `Coins 0 → 10` 확인
3. **구매 성공:** 상점 열기 → 점프 강화 클릭 → `Coins 10 → 0` · 초록 성공 배너 확인
4. **효과 체감:** 점프 높이가 7.2 → 9로 높아졌는지 발판에서 직접 확인
5. **사망 유지:** 킬파트에 닿아 사망·부활한 뒤에도 높아진 점프가 유지되는지 확인

---

## 실습 ⑦ 사운드·파티클·조명 마감과 6대 QA

### 1. 사운드와 정상 폭죽 파티클 추가
1. **SoundService** 아래에 **Sound 4개**를 추가하고 이름을 **`BGM`**, **`CheckpointSFX`**, **`BuySFX`**, **`ClearSFX`**로 맞춥니다.
   - Toolbox → **Audio**에서 **Roblox 공식 무료 오디오**의 Asset ID를 각 `SoundId`에 입력합니다.
   - `BGM`은 `Looped = true`, `Volume = 0.35`로 설정합니다.
2. **StarterPlayer → StarterPlayerScripts**에 **LocalScript** `BgmClient`를 추가하고 [scripts/09_BgmClient.luau](scripts/09_BgmClient.luau)를 붙여넣습니다.
3. **Workspace → TowerCheckpoints → Finish** 아래에 **ParticleEmitter**를 추가하고 이름을 **`ClearParticles`**, `Enabled = false`로 설정합니다. *(완주 시 `04_FinishServer.luau`가 자동으로 `Emit(40)`을 실행합니다.)*

### 2. 조명 테마 마감 & 선택 왕복 발판
- **Lighting**의 `ClockTime`·`Brightness`와 `Sky`·`Atmosphere`를 조정해 낮(13.5)·노을(17.8)·야경(21.5) 중 원하는 테마를 적용하고, Play 시점에서 발판 경계가 잘 보이는지 확인합니다.
- *(선택)* 왕복 이동 발판을 넣고 싶다면 `MovingPad` Part 안에 Server `Script`를 추가해 [scripts/10_MovingPad.luau](scripts/10_MovingPad.luau)를 적용합니다.

### 3. 6대 최종 QA 점검 및 최종 저장
1. 신규 입장 시 `Stage 0 · Coins 0 · Clears 0`, BGM 재생, Output 오류 0건
2. 2일차 기믹 동작 및 `CP2` 통과 후 낙하 시 `CP2` 위 부활
3. 정상 `Finish` 도달 시 `+10` · 폭죽 · 효과음 · 출발점 귀환, 재접촉 추가 지급 0
4. `0코인` 구매 거절 배너, `10코인` 구매 차감·성공 배너·효과음
5. 강화 후 킬파트 사망·부활해도 점프·스피드 유지
6. Test 탭 **Device Emulator**로 PC·모바일 전환 시 UI 겹침·잘림 없음 (`UDim2` `Scale` 확인)

모든 항목을 통과하면 **Stop** 후 **File → Save to File**로 **`MyTowerDay3.rbxl`** 최종 완성본을 저장합니다.
