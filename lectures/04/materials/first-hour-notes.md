# 4회차 1교시 강사 노트

15:00~16:00 · 출시 준비(첫 게시 · DataStore 영구 저장 · 2인 멀티플레이 검증) · [강의 슬라이드](../index.html)

## [2장](../index.html#/2) · 출시 준비와 영구 저장

15:00~15:02 · 1교시 도입. 3일차까지 만든 MyTowerDay3.rbxl을 실제 출시 가능한 게임으로 넘기기 위해 영구 저장과 2인 멀티플레이 검증을 순서대로 마무리한다.

## [3장](../index.html#/3) · 로컬 완성작의 두 가지 한계

[맥락] 3일차에 완성한 MyTowerDay3.rbxl은 코어 게임 루프와 상점·연출을 모두 갖추었지만, 로컬 파일 상태에서는 재접속할 때마다 코인과 업그레이드가 초기화되고 혼자서만 테스트할 수 있다는 두 가지 출시 전 한계가 남아 있습니다.

15:02~15:07 · 발표 가이드. 3일차 완성작의 6대 QA 통과 성과를 짚은 뒤, "지금 게임을 껐다 다시 켜면 내 코인과 점프 강화는 어떻게 될까요?"라고 질문하며 영구 저장과 2인 멀티 검증의 필요성을 자연스럽게 꺼낸다.

이미지 출처: 자체 제작 도식 · MyTowerDay3 로컬 완성작과 MyTowerDay4 출시 준비본 비교 구조
참고 문서(수업 설계): docs/phase-1/session-04-multiplayer-publishing/README.md

## [4장](../index.html#/4) · 첫 게시와 API 권한 설정

[맥락] 이러한 한계를 해결하려면 먼저 File > Publish to Roblox로 내 타워를 클라우드에 게시하고, Experience Settings > Security에서 Enable Studio Access to API Services를 활성화해야 Studio 테스트 환경에서 Roblox 클라우드 데이터 서비스와 통신할 수 있습니다.

15:07~15:14 · 발표 가이드. 왜 로컬 파일에서 바로 DataStoreService를 쓰면 HTTP 403 오류가 나는지 설명한다. 라이브 데이터 보호를 위해 기본값이 꺼져 있으며, 클라우드 게시 → Security 탭 → API 접근 켜기 → Save 순서를 강사 화면으로 먼저 보여 주고 따라 하게 한다.

이미지 출처: 자체 제작 도식 · Roblox 공식 Data Stores 문서 기반 3단계 API 설정 흐름

### 참고 자료
- [R-PUBLISH-CREATE · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#publish-games) *(확인일: 2026-12-02 · Publish games / Game name / Game description)*
- [R-DATASTORE-BASICS · Data Stores](https://create.roblox.com/docs/cloud-services/data-stores) *(확인일: 2026-12-09 · Enable Studio Access / Accessing a Data Store / Reading and Writing Data / Best Practices)*

## [5장](../index.html#/5) · DataStore 저장 원리

[맥락] 클라우드 연결이 열리면 DataStoreService가 플레이어 고유 ID(UserId)를 키(Key)로 삼아 코인·클리어·강화 단계를 값(Value)으로 보관하며, 외부 네트워크 요청은 일시적으로 실패할 수 있으므로 반드시 pcall 안전 호출로 감싸 오류로부터 게임을 보호해야 합니다.

15:14~15:21 · 발표 가이드. 사물함 번호(Key)와 사물함 내용물(Value) 비유로 Key–Value 구조를 설명한다. 특히 "왜 플레이어 이름 대신 UserId를 키로 쓰는가?"를 묻고, 닉네임을 바꾸면 기록이 사라지는 문제를 짚어 준다.

이미지 출처: 자체 제작 도식 · Player.UserId 키와 Luau 프로필 테이블 매핑 구조

### 참고 자료
- [R-DATASTORE-BASICS · Data Stores](https://create.roblox.com/docs/cloud-services/data-stores) *(확인일: 2026-12-09 · Enable Studio Access / Accessing a Data Store / Reading and Writing Data / Best Practices)*
- [R-PLAYERS-LIFECYCLE · Players](https://create.roblox.com/docs/reference/engine/classes/Players) *(확인일: 2026-12-09 · Events: PlayerAdded / PlayerRemoving · Player.UserId)*

## [6장](../index.html#/6) · pcall 안전 호출

[맥락] 클라우드 연결이 열리면 DataStoreService가 플레이어 고유 ID(UserId)를 키(Key)로 삼아 코인·클리어·강화 단계를 값(Value)으로 보관하며, 외부 네트워크 요청은 일시적으로 실패할 수 있으므로 반드시 pcall 안전 호출로 감싸 오류로부터 게임을 보호해야 합니다.

15:21~15:27 · 발표 가이드. 일반 함수 호출에서 오류가 나면 그 아래 줄이 전부 멈추지만, pcall로 감싸면 success가 false로 돌아올 뿐 서버 스크립트가 죽지 않는다. 입문자 단계에서는 pcall 문법 자체를 외우기보다 "외부 클라우드 호출은 항상 pcall로 감싼다"는 원칙만 확실히 잡는다.

### 참고 자료
- [R-LUAU-PCALL · Lua Globals — pcall](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals) *(확인일: 2026-12-09 · pcall)*
- [R-DATASTORE-BASICS · Data Stores](https://create.roblox.com/docs/cloud-services/data-stores) *(확인일: 2026-12-09 · Enable Studio Access / Accessing a Data Store / Reading and Writing Data / Best Practices)*

## [7장](../index.html#/7) · 불러오기와 저장 시점

[맥락] 실제 게임에서는 플레이어가 입장하는 PlayerAdded 시점에 GetAsync로 기존 기록을 불러와 leaderstats와 캐릭터 능력에 복원하고, 퇴장하는 PlayerRemoving과 서버 종료 직전 game:BindToClose 시점에 SetAsync로 최신 상태를 저장하는 흐름으로 영구 저장을 완성합니다.

15:27~15:35 · 발표 가이드. "코인을 1개 먹을 때마다 클라우드에 저장하면 안 되나요?"라는 질문으로 API 요청 제한(Throttling)을 직관적으로 설명한다. 입장 시 1회 읽기 → 메모리에서 빠르게 갱신 → 퇴장·종료 시 저장하는 3단계 주기를 강조하며, 제공 스크립트에서 세 이벤트 연결 지점을 함께 확인한다.

이미지 출처: 자체 제작 도식 · PlayerAdded·메모리 캐시·PlayerRemoving/BindToClose 수명 주기

### 참고 자료
- [R-DATASTORE-BASICS · Data Stores](https://create.roblox.com/docs/cloud-services/data-stores) *(확인일: 2026-12-09 · Enable Studio Access / Accessing a Data Store / Reading and Writing Data / Best Practices)*
- [R-PLAYERS-LIFECYCLE · Players](https://create.roblox.com/docs/reference/engine/classes/Players) *(확인일: 2026-12-09 · Events: PlayerAdded / PlayerRemoving · Player.UserId)*
- [R-DATAMODEL-BINDTOCLOSE · DataModel](https://create.roblox.com/docs/reference/engine/classes/DataModel) *(확인일: 2026-12-09 · Methods: BindToClose)*

## [8장](../index.html#/8) · 재접속 검증과 환경 분리

[맥락] 제공된 저장 스크립트의 핵심 연결을 마친 뒤 Studio Test에서 코인을 얻고 업그레이드한 다음 재실행해 데이터가 그대로 유지되는지 Output 로그와 함께 확인하며, 실제 서비스 단계에서는 라이브 데이터 오염을 막기 위해 테스트용 장소를 분리해 운영하는 원칙도 함께 익힙니다.

15:35~15:43 · 발표 가이드. 제공된 DataStore 스크립트 연결 후 1차 실행 → Stop → 2차 실행으로 데이터가 살아 돌아오는 장면을 함께 확인한다. 마지막으로 실무에서 Studio API를 라이브 게임에 켜 둔 채 테스트하다 실제 유저 데이터를 덮어쓰는 사고를 경고하며 테스트 장소 분리 원칙을 짚는다.

이미지 출처: 자체 제작 도식 · 재접속 3단계 검증 루프와 테스트/라이브 환경 분리 비교

### 참고 자료
- [R-DATASTORE-BASICS · Data Stores](https://create.roblox.com/docs/cloud-services/data-stores) *(확인일: 2026-12-09 · Enable Studio Access / Accessing a Data Store / Reading and Writing Data / Best Practices)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [9장](../index.html#/9) · 2인 멀티플레이 검증

[맥락] 이어 혼자 플레이할 때는 놓치기 쉬운 데이터 섞임이나 중복 보상 문제를 잡아내기 위해 Studio의 Server & Clients 모드로 2인 클라이언트를 동시에 실행하고, 두 플레이어의 leaderstats·체크포인트·상점 구매가 서로 간섭 없이 독립적으로 동작하는지 검증합니다.

15:43~15:51 · 발표 가이드. 1인 테스트에서는 전역 변수 실수가 숨겨지지만, 2인 창을 띄우면 P1의 코인이나 강화가 P2에게 번지는 버그가 즉시 드러난다. 강사 시연 또는 각자 2인 실행으로 P1만 행동했을 때 P2 화면이 흔들리지 않는지 확인하고 End Session으로 깔끔하게 닫는다.

이미지 출처: 자체 제작 도식 · Studio Server & Clients 2인 독립 상태 검증 구조

### 참고 자료
- [R-STUDIO-MULTICLIENT · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation) *(확인일: 2026-12-02 · Multi-client simulation)*
- [R-MULTICLIENT-PLAYERLIST · Leaderboards](https://create.roblox.com/docs/players/leaderboards.md) *(확인일: 2026-12-02 · Leaderboard views / Manage session leaderboards with leaderstats / Update stats)*
- [R-CLIENT-SERVER · Client-server runtime](https://create.roblox.com/docs/projects/client-server.md) *(확인일: 2026-12-09 · Server / Client / Replication)*

## [10장](../index.html#/10) · 최종 게시와 대시보드 확인

[맥락] 마지막으로 영구 저장과 2인 멀티플레이 검증을 모두 통과한 최종본 MyTowerDay4.rbxl을 클라우드에 업데이트하고 Creator Dashboard에 내 게임이 정상 등록된 것을 확인함으로써, 2교시 대시보드 기반 공개 설정과 수익화 단계로 나아갈 준비를 마칩니다.

15:51~15:55 · 발표 가이드. 1교시 완료 체크(영구 저장 재접속 OK · 2인 독립 동작 OK · 클라우드 업데이트 OK)를 함께 점검한다. 이제 Studio 안에서의 제작을 넘어, 2교시부터는 Creator Dashboard라는 "게임 운영 관제실"로 시야를 넓힌다고 예고한다.

15:55~16:00 · 휴식.

이미지 출처: 자체 제작 도식 · MyTowerDay4 최종 업데이트 및 Creator Dashboard 연결 흐름

### 참고 자료
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-01 · 로컬 사본 내보내기 / .rbxl 형식)*
- [R-PUBLISH-CREATE · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#publish-games) *(확인일: 2026-12-02 · Publish games / Game name / Game description)*
- [R-PUBLISH-UPDATES · Update games](https://create.roblox.com/docs/projects/update-games) *(확인일: 2026-12-02 · 소개 / Restart servers)*
