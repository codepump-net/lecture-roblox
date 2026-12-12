# 4회차 로블록스 게임 출시와 운영

웹 슬라이드: [4회차 강의 슬라이드](../../../lectures/04/index.html) · [편집 원본](../../../lectures/04/lesson.py) · [내용 검증 기록](../../../lectures/04/materials/verification.md)

2026-12-11(금) 15:00~18:00 · 입문·이론 중심 · [공식 자료](official-resources.md) · [전체 설계](../README.md)

목표는 3회차에 완성한 `MyTowerDay3.rbxl`(80×80 타워 Obby · 코어 게임 루프 · `leaderstats` · `RemoteEvent` 상점 · Game Feel 연출 · 6대 QA 통과)을 기반으로, **클라우드 첫 게시 · `DataStoreService` 영구 저장 · 2인 멀티플레이 검증**을 거쳐 출시 가능한 상태(`MyTowerDay4.rbxl`)로 마무리한 뒤, **Creator Dashboard 기반 공개·판매(수익화)·분석·운영(LiveOps)·홍보**의 라이브 서비스 전 과정을 2026년 최신 공식 기준에 맞춰 이해하고 2단계 팀 프로젝트로 연결하는 것이다.

---

## 슬라이드 작성 지침 (1회차 동일 기준)

4회차 모든 교시 슬라이드는 [슬라이드 작성 안내](../../../lectures/authoring/README.md)와 1회차(`lectures/01/lesson.py`)에 적용된 아래 6대 지침을 그대로 따른다.

1. **5단계 제작 워크플로우 준수:** ① 구 기획·미사용 자료 초기화(완료) → ② 교시별 맥락 1문단·장별 1문장 확정 → ③ 2026년 최신 Roblox 1차 공식 원문 검증(`official-sources.json` 등록) → ④ 모든 본문 장 시각 자료(공식 화면·도식·실행 캡처) 확보 → ⑤ `lesson.py` 작성 → `npm run build` · `npm test` · `npm run test:layout` · 육안 검수 → 본 문서 슬라이드 번호·딥링크(`#/N`) 동기화.
2. **명사구·개조식 문체 통일:** 슬라이드 화면 텍스트는 짧은 명사구·명사형 개조식으로 작성하고 마침표(`.`)를 생략한다.
   - 표지 제목 15자 이내 / 표지 부제 35자 이내(1줄) / 챕터 제목(`TOPICS` 100% 일치) 15자 이내
   - 본문 제목 16자 이내(1줄 권장) / 본문 리드 35자 이내(1줄 명사형 요약)
   - 단계·포인트 소제목 12자 이내 / 본문 40자 이내(1~2줄), 장당 3~4항목, 표 최대 3~4열 × 4행
3. **스토리와 화면 분리 (1슬라이드 1메시지):** 확정된 서술형 맥락 문장은 강사 노트(`note`)의 `[맥락]` 항목에만 기록하고, 슬라이드 본문에 그대로 복사하지 않는다.
4. **강사 노트 4단 표준 형식:** `[맥락]` 원문 → `HH:MM~HH:MM · 발표 가이드` → `이미지 출처:` → `참고 문서(수업 설계):` (기술 `verified` 장은 `source_ids`로 `### 참고 자료` 자동 출력).
5. **빈 공간 최소화·시각 자료 필수 배치:** 모든 본문 장에 근거 있는 시각 자료(Creator Hub 공식 화면, Studio 실행 캡처, `#256747` 톤 구조·흐름 도식)를 배치한다. 도식 자체가 핵심 내용을 모두 담고 있으면 `body=None` 단일 와이드 이미지(`1280×580` 내외)로 중복 본문과 캡션을 생략한다.
6. **2026년 최신 공식 자료 검증:** 구 `Engagement-Based Payouts(EBP)` 등 폐지된 명칭·정책을 사용하지 않고, 2026년 12월 기준 Roblox Creator Hub 최신 공식 원문(**Creator Rewards**, **접근 대상·공개 요건 및 Content Ratings/IARC**, **Analytics**, **Events & Updates**, **Version History와 Server management**, **Home Recommendations**, **16:9 Ads Manager & Thumbnail Personalization**)을 직접 확인해 근거와 확인일을 기록한다.

---

## 15시 출시 준비와 영구 저장

> **난이도·방식:** 입문자 난이도 · 개념 이해 + 제공 스크립트 핵심 연결·확인 중심

**교시 맥락 1문단**
> 3주차에 완성한 `MyTowerDay3.rbxl`이 로컬 파일 상태에서는 재접속 시 데이터가 사라지고 혼자만 테스트할 수 있다는 한계를 확인한 뒤, `Publish to Roblox`로 클라우드에 첫 게시를 하고 `Experience Settings`에서 `Enable Studio Access to API Services`를 활성화한다. 이어 `DataStoreService`가 Key–Value 방식으로 플레이어 데이터를 클라우드에 보관하고 `pcall`로 네트워크 오류를 방어하는 원리를 입문 수준에서 이해한 뒤, 제공된 저장 스크립트의 핵심 지점(`PlayerAdded` 불러오기 · `PlayerRemoving`·`BindToClose` 저장)을 연결해 재접속 유지 여부를 확인하고, Studio `Server & Clients`(2인) 테스트로 두 플레이어의 기록·상점이 섞이지 않음을 검증해 `MyTowerDay4.rbxl`을 완성한다.

| 시간 | 슬라이드 | 핵심 내용 | 상태 |
|---|---|---|---|
| 15:00~15:07 | [2~3장](../../../lectures/04/index.html#/2) | 1교시 도입, 로컬 완성작(`MyTowerDay3.rbxl`)의 두 가지 한계(재접속 초기화·1인 테스트 한계) | 완료 |
| 15:07~15:29 | [4~6장](../../../lectures/04/index.html#/4) | `DataStoreService` Key–Value 원리, 저장 시점, 첫 게시와 `Enable Studio Access to API Services` | 완료 |
| 15:29~15:42 | [7~10장](../../../lectures/04/index.html#/7) | `pcall`을 활용한 불러오기·저장 코드, 강화 속성 연동, 재접속 검증 | 완료 |
| 15:42~15:43 | [11장](../../../lectures/04/index.html#/11) | 선택 시연 · 실제 TOP 10 게시판과 저장·조회·표시 개요 | 완료 |
| 15:43~15:44 | [12장](../../../lectures/04/index.html#/12) | 일반 DataStore와 OrderedDataStore 비교 | 완료 |
| 15:44~15:46 | [13장](../../../lectures/04/index.html#/13) | 후속 코드 해설 · 사용자 ID에 완주 횟수 4회 저장 | 완료 |
| 15:46~15:48 | [14장](../../../lectures/04/index.html#/14) | 후속 코드 해설 · 상위 기록을 조회해 게시판에 한 줄씩 표시 | 완료 |
| 15:48~15:49 | [15장](../../../lectures/04/index.html#/15) | Studio에서 Server & Clients 2인 시험을 실행·종료하는 방법 | 완료 |
| 15:49~15:51 | [16장](../../../lectures/04/index.html#/16) | 한 명만 완주한 2인 시험에서 두 플레이어의 코인·완주 횟수 비교 · 각자 화면의 체크포인트 색 비교 | 완료 |
| 15:51~15:55 | [17장](../../../lectures/04/index.html#/17) | 제한 배포 시연 · Save to Roblox 저장 → Publish to Roblox 게시 → 테스트 권한 → 다른 계정에서 링크 접속·변경점 확인 | 완료 |

[1교시 챕터 슬라이드](../../../lectures/04/index.html#/2) · [강사 노트](../../../lectures/04/materials/first-hour-notes.md) · [공식 출처와 검증 기록](../../../lectures/04/materials/verification.md)

---

## 16시 대시보드 공개와 판매

[18~45장 공식 가이드와 이미지·코드 조사표](official-materials-audit.md)

> **난이도·방식:** 이론 위주 · Creator Dashboard 구조 이해 및 수익화 설계 중심

**교시 맥락 1문단**
> 17장에서 확인한 제한 배포와 일반 공개를 구분한다. 이어 소개 화면을 준비하고 패스·개발자 상품의 차이, 플랫폼 보상과 환전의 구분, 상품 등록과 서버 지급의 연결 순서, 게임 속 광고의 방식과 자격을 다룬다.

| 시간 | 슬라이드 | 핵심 내용 | 상태 |
|---|---|---|---|
| 16:00~16:13 | [18~20장](../../../lectures/04/index.html#/18) | 2교시 안내, 저장·게시·공개 구분, 공개 대상과 접근 조건 | 완료 |
| 16:13~16:23 | [21~22장](../../../lectures/04/index.html#/21) | 콘텐츠 등급 설문, 게임 이름·설명·썸네일·링크 | 완료 |
| 16:23~16:34 | [23~24장](../../../lectures/04/index.html#/23) | 패스와 개발자 상품의 차이, 크리에이터 보상과 DevEx | 완료 |
| 16:34~16:44 | [25~30장](../../../lectures/04/index.html#/25) | 스프링 게임 패스 준비, 서버 지급, 프롬프트 구매, 팔 착용·핫바, 착용 중 최대 능력치 | 완료 |
| 16:44~16:52 | [31~32장](../../../lectures/04/index.html#/31) | 게임 속 광고판, 보상형 영상 광고와 송출 자격 | 완료 |
| 16:52~16:55 | [33장](../../../lectures/04/index.html#/33) | 공정한 상품 설계 | 완료 |

[2교시 챕터 슬라이드](../../../lectures/04/index.html#/18) · [강사 노트](../../../lectures/04/materials/second-hour-notes.md) · [공식 출처와 검증 기록](../../../lectures/04/materials/verification.md)

---

## 17시 분석·운영·홍보와 2단계

> **난이도·방식:** 이론 위주 · 데이터 기반 의사결정과 라이브 서비스 전략 중심

**교시 맥락 1문단**
> 유입·재방문·결제·오류 자료를 읽고, 타워에 퍼널 이벤트를 붙여 개선 후보를 찾는다. 새 버전 게시와 서버 재시작, 이벤트 공지, 자연 추천과 광고의 차이를 알아본 뒤 친구 초대 버튼과 초대 보상을 연결한다.

| 시간 | 슬라이드 | 핵심 내용 | 상태 |
|---|---|---|---|
| 17:00~17:12 | [34~36장](../../../lectures/04/index.html#/34) | 3교시 안내, 운영 질문, 대시보드 지표 읽기 | 완료 |
| 17:12~17:19 | [37~38장](../../../lectures/04/index.html#/37) | 퍼널 이벤트 코드 연결과 View Events 수집 확인 | 완료 |
| 17:19~17:27 | [39~40장](../../../lectures/04/index.html#/39) | 지표로 개선할 곳 찾기, 버전 기록과 서버 재시작 | 완료 |
| 17:27~17:35 | [41~42장](../../../lectures/04/index.html#/41) | 이벤트·커뮤니티·공지, 홈 추천과 썸네일 | 완료 |
| 17:35~17:40 | [43장](../../../lectures/04/index.html#/43) | 광고와 외부 홍보 | 완료 |
| 17:40~17:52 | [44~45장](../../../lectures/04/index.html#/44) | 친구 초대 버튼과 초대 보상 | 완료 |

[3교시 챕터 슬라이드](../../../lectures/04/index.html#/34) · [강사 노트](../../../lectures/04/materials/third-hour-notes.md) · [공식 출처와 검증 기록](../../../lectures/04/materials/verification.md)

---

## 강사 준비와 2단계 연결

- 1교시 `DataStoreService`는 `File > Publish to Roblox` 후 `Experience Settings > Security > Enable Studio Access to API Services`가 켜져 있어야 Studio에서 동작한다. 계정 제한 등으로 클라우드 게시가 어려운 학생은 로컬 `Server & Clients` 2인 검증과 강사 시연으로 이어 간다.
- TOP 10 게시판 GUI는 `Workspace.Top10Board` 안에 `BoardGui`라는 `SurfaceGui`로 두고, 코드는 [GlobalLeaderboardServer](../../../lectures/04/materials/scripts/GlobalLeaderboardServer.server.lua)를 쓴다. 완주 직후 바로 갱신하고 표시 이름을 보여 준다. Workspace의 `SurfaceGui`는 스크롤 입력을 받지 않으므로(2026-12-11 Studio Play 확인) 게시판에 10줄이 모두 들어가도록 상위 10명만 조회한다.
- 4일차에 새로 만들거나 고친 Day4 스크립트의 전체 원본은 [`lectures/04/materials/scripts`](../../../lectures/04/materials/scripts/)에 둔다. 3일차 스크립트 중 4일차에 고친 것은 [DataStoreServer](../../../lectures/04/materials/scripts/DataStoreServer.server.lua)(새로 추가) · [UpgradeServer](../../../lectures/04/materials/scripts/UpgradeServer.server.lua)(강화 단계 속성 · 스프링 최대치) · [FinishServer](../../../lectures/04/materials/scripts/FinishServer.server.lua)(완주 신호) · [HudClient](../../../lectures/04/materials/scripts/HudClient.client.lua)(완주 효과음 · 체크포인트 색) · [CheckpointServer](../../../lectures/04/materials/scripts/CheckpointServer.server.lua)(색칠을 HudClient로 이동)이다. 체크포인트 색을 서버에서 바꾸면 2인 테스트에서 한 사람의 진행이 다른 사람 화면에도 보이고, 누군가 완주하면 모두의 색이 초기화되므로 4일차 Day4에서는 각자의 화면에서 칠한다.
- 2·3교시는 공식 화면에 한글 안내를 붙인 시연 중심으로 운영한다. 25~30장의 스프링 패스 예제([서버 지급](../../../lectures/04/materials/scripts/SpringPass.server.lua) · [구매 창](../../../lectures/04/materials/scripts/SpringShop.client.lua) · [착용](../../../lectures/04/materials/scripts/SpringEquip.server.lua) · [능력치](../../../lectures/04/materials/scripts/UpgradeServer.server.lua))는 시연용 패스 `스프링 점프`(ID `2116657637`, 1 Robux)를 Day4 게임에 등록했으므로 `SpringPass`와 `SpringShop`의 `PASS_ID`에 이 값을 넣는다. 학생은 자기 패스 번호를 쓴다. 패스가 없으면 E로 구매 창이 열리고, 있으면 핫바에 스프링 칸이 생기고 액세서리를 오른팔에 끼운다. 숫자 1이나 핫바 칸으로 해제·착용한다. 착용 중에는 점프 높이 13·이동 속도 28이고 해제하면 상점 강화 단계로 돌아간다. 능력치는 `UpgradeServer` 한 곳에서만 정한다. Day4 장소에는 `SpringShop`·`SpringEquip`을 넣고 `UpgradeServer`에 스프링 줄을 더했으며 `ActionText`를 `착용`으로 바꿨다. 이전 `SpringJump`와 `SpringBoost`는 지웠다. 제작자 계정의 Studio Play에서 팔 착용, 핫바 착용·해제, 미소유 상태를 흉내 낸 구매 창 열림을 확인했다(2026-12-11). 실제 미소유 계정의 테스트 구매 확인은 이전 코드 기준이다. 제작자 계정은 패스를 이미 소유하므로 구매 시연은 Server & Clients 테스트 플레이어로 한다.
- 1단계 마무리 시 각 수강생의 게임 링크와 2단계 희망 역할(월드·아트 / 스크립팅 / UI·운영·홍보)을 취합해 다음 주 4팀 편성에 반영한다.
