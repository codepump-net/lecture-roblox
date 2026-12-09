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
6. **2026년 최신 공식 자료 검증:** 구 `Engagement-Based Payouts(EBP)` 등 폐지된 명칭·정책을 사용하지 않고, 2026년 12월 기준 Roblox Creator Hub 최신 공식 원문(**Creator Rewards**, **Publish 3단계 티어 & Content Maturity/IARC**, **Analytics**, **Events & Updates**, **Migrate to Latest Update**, **Home Recommendations**, **16:9 Ads Manager & Thumbnail Personalization**)을 직접 확인해 근거와 확인일을 기록한다.

---

## 15시 출시 준비와 영구 저장

> **난이도·방식:** 입문자 난이도 · 개념 이해 + 제공 스크립트 핵심 연결·확인 중심

**교시 맥락 1문단**
> 3주차에 완성한 `MyTowerDay3.rbxl`이 로컬 파일 상태에서는 재접속 시 데이터가 사라지고 혼자만 테스트할 수 있다는 한계를 확인한 뒤, `Publish to Roblox`로 클라우드에 첫 게시를 하고 `Experience Settings`에서 `Enable Studio Access to API Services`를 활성화한다. 이어 `DataStoreService`가 Key–Value 방식으로 플레이어 데이터를 클라우드에 보관하고 `pcall`로 네트워크 오류를 방어하는 원리를 입문 수준에서 이해한 뒤, 제공된 저장 스크립트의 핵심 지점(`PlayerAdded` 불러오기 · `PlayerRemoving`·`BindToClose` 저장)을 연결해 재접속 유지 여부를 확인하고, Studio `Server & Clients`(2인) 테스트로 두 플레이어의 기록·상점이 섞이지 않음을 검증해 `MyTowerDay4.rbxl`을 완성한다.

| 시간 | 슬라이드 | 핵심 내용 | 상태 |
|---|---|---|---|
| 15:00~15:07 | [2~3장](../../../lectures/04/index.html#/2) | 1교시 도입, 로컬 완성작(`MyTowerDay3.rbxl`)의 두 가지 한계(재접속 초기화·1인 테스트 한계) | 완료 |
| 15:07~15:27 | [4~6장](../../../lectures/04/index.html#/4) | 첫 게시와 `Enable Studio Access to API Services`, `DataStoreService` Key–Value 원리, `pcall` 안전 호출 | 완료 |
| 15:27~15:43 | [7~8장](../../../lectures/04/index.html#/7) | `PlayerAdded`/`PlayerRemoving`/`BindToClose` 수명 주기, 재접속 검증과 라이브·테스트 환경 분리 | 완료 |
| 15:43~15:55 | [9~10장](../../../lectures/04/index.html#/9) | Studio `Server & Clients` 2인 멀티플레이 검증, `MyTowerDay4.rbxl` 최종 게시와 Creator Dashboard 등록 확인 | 완료 |

[1교시 챕터 슬라이드](../../../lectures/04/index.html#/2) · [강사 노트](../../../lectures/04/materials/first-hour-notes.md) · [공식 출처와 검증 기록](../../../lectures/04/materials/verification.md)

---

## 16시 대시보드 공개와 판매

> **난이도·방식:** 이론 위주 · Creator Dashboard 구조 이해 및 수익화 설계 중심

**교시 맥락 1문단**
> 클라우드 게시가 곧 전 세계 공개를 뜻하지 않음을 짚고, Creator Dashboard의 게임 메타데이터 구성과 3단계 공개 티어(Playtest · 16세 이상 · 전 연령), 그리고 Roblox Content Maturity 및 IARC 등급 설문(`Content ratings`) 요건을 최신 정책 기준으로 정리한다. 이어 Roblox 수익화의 4대 축인 **Passes(Game Passes)**·**Developer Products**(크리에이터 70% 분배), 2025년 7월 EBP를 대체한 **Creator Rewards**(일일 참여·유저 확장 보상), 그리고 구독·아바타 아이템과 **DevEx** 현금화 구조를 비교하고, 대시보드 상품 등록부터 `MarketplaceService` 연동 원리와 건강한 수익화 설계 원칙까지 이론 중심으로 익힌다.

| 시간 | 슬라이드 | 핵심 내용 | 상태 |
|---|---|---|---|
| 16:00~16:15 | [11~13장](../../../lectures/04/index.html#/11) | 2교시 도입, 저장·게시·공개 3단계 구분, `Manage Audience` 3단계 공개 티어(Playtest·16+·All Ages)와 계정 요건 | 완료 |
| 16:15~16:28 | [14~15장](../../../lectures/04/index.html#/14) | `Content ratings` 설문 기반 Content Maturity·IARC 등급, Creator Dashboard 메타데이터·16:9 썸네일·`Copy URL` | 완료 |
| 16:28~16:44 | [16~17장](../../../lectures/04/index.html#/16) | Passes vs Developer Products(70% 분배), 2025년 7월 EBP를 대체한 Creator Rewards와 DevEx 현금 정산 | 완료 |
| 16:44~16:55 | [18~19장](../../../lectures/04/index.html#/18) | 대시보드 상품 ID·`MarketplaceService` 서버 검증 연동 원리, Pay-to-Win 회피와 건강한 수익화 설계 원칙 | 완료 |

[2교시 챕터 슬라이드](../../../lectures/04/index.html#/11) · [강사 노트](../../../lectures/04/materials/second-hour-notes.md) · [공식 출처와 검증 기록](../../../lectures/04/materials/verification.md)

---

## 17시 분석·운영·홍보와 2단계

> **난이도·방식:** 이론 위주 · 데이터 기반 의사결정과 라이브 서비스 전략 중심

**교시 맥락 1문단**
> 게임은 게시가 끝이 아니라 라이브 운영의 시작임을 짚고, Creator Dashboard의 **Analytics** 4대 축(Acquisition · Retention · Monetization · Error Report)과 데이터 개방 기준(10 DAU·10시간 7일 연속 등)을 이해하며 지표 하락 시 원인을 찾는 진단 프레임워크를 익힌다. 이어 `Version History`와 무중단 전환(`Migrate to Latest Update`), `Events & Updates` 알림과 커뮤니티 기반 운영(LiveOps) 전략을 살펴보고, **Home Recommendations** 2단계 추천 알고리즘(Retrieval → Ranking)과 6대 핵심 신호, **16:9 Thumbnail Personalization(A/B 최적화)**, **Roblox Ads Manager** 및 외부 채널 홍보 전략을 정리한 뒤 2단계 팀 프로젝트 역할 공유로 1단계를 마무리한다.

| 시간 | 슬라이드 | 핵심 내용 | 상태 |
|---|---|---|---|
| 17:00~17:15 | [20~22장](../../../lectures/04/index.html#/20) | 3교시 도입, 라이브 게임 4대 성장 축(획득·유지·수익화·안정성), Creator Dashboard Analytics 핵심 지표와 10 DAU 개방 기준 | 완료 |
| 17:15~17:28 | [23~24장](../../../lectures/04/index.html#/23) | 지표 하락 시 병목 진단·처방 매트릭스, `Version History`와 `Migrate to Latest Update` 무중단 서버 전환 | 완료 |
| 17:28~17:42 | [25~26장](../../../lectures/04/index.html#/25) | `Events & Updates` `Notify Me` 알림·그룹 피드백 LiveOps, 홈 추천 2단계 알고리즘(Retrieval→Ranking)·6대 신호·16:9 썸네일 개인화 | 완료 |
| 17:42~17:55 | [27~28장](../../../lectures/04/index.html#/27) | Roblox Ads Manager 16:9 스폰서 광고·외부 채널 홍보, 1단계 `MyTowerDay4` 마무리와 2단계 4팀 프로젝트 역할 공유 | 완료 |

[3교시 챕터 슬라이드](../../../lectures/04/index.html#/20) · [강사 노트](../../../lectures/04/materials/third-hour-notes.md) · [공식 출처와 검증 기록](../../../lectures/04/materials/verification.md)

---

## 강사 준비와 2단계 연결

- 1교시 `DataStoreService`는 `File > Publish to Roblox` 후 `Experience Settings > Security > Enable Studio Access to API Services`가 켜져 있어야 Studio에서 동작한다. 계정 제한 등으로 클라우드 게시가 어려운 학생은 로컬 `Server & Clients` 2인 검증과 강사 시연으로 이어 간다.
- 2·3교시는 코딩 부담을 줄이고 Creator Dashboard 실제 화면과 2026년 최신 정책·알고리즘·수익화 구조를 명확히 전달하는 이론·시연 중심으로 운영한다.
- 1단계 마무리 시 각 수강생의 게임 링크(또는 로컬 파일)와 2단계 희망 역할(월드·아트 / 스크립팅 / UI·운영·홍보)을 취합해 다음 주 4팀 편성에 반영한다.
