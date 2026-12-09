# 4회차 공식 학습자료 (2026년 최신화 조사 기준)

4회차 전면 재설계(2026-12-09 기준)에 맞춰 본문 작성 전 원문을 직접 확인하고 `lectures/authoring/official-sources.json`에 등록할 공식 문서 목록이다. 각 교시 본문 작성 시 실제 URL·절·확인일·근거 요약을 원문 대조해 검증 완료(`verified`) 처리한다.

## 1교시 · 출시 준비와 영구 저장

| ID | 공식 문서 주제 | 확인할 핵심 내용 | 수업 적용 |
|---|---|---|---|
| S4-01 | Data Stores (`DataStoreService`, `GetAsync`/`SetAsync`, `pcall`) | Key–Value 구조, 오류 방어(`pcall`), `PlayerRemoving`·`BindToClose` 저장 패턴 | 1교시 영구 저장 개념·연결 |
| S4-02 | Enable Studio Access to API Services | 미게시 장소 차단, `Experience Settings > Security` 활성화, 라이브/테스트 분리 원칙 | 1교시 첫 게시 후 API 설정 |
| S4-03 | Studio Testing Modes (`Server & Clients`) | 2인 클라이언트 시뮬레이션, 플레이어별 상태·`leaderstats` 독립성 확인 | 1교시 2인 멀티 검증 |

## 2교시 · 대시보드 공개와 판매(수익화)

| ID | 공식 문서 주제 | 확인할 핵심 내용 | 수업 적용 |
|---|---|---|---|
| S4-04 | Create and Publish Games and Places | 로컬 저장 vs 클라우드 게시 vs `Manage Audience` 3단계 공개 티어(Playtest · 16+ · All Ages) 및 계정 요건 | 2교시 게시·공개 구분 |
| S4-05 | Content Maturity & Ratings (`Content ratings`) | Roblox Content Maturity 등급, IARC 연동, 설문 응답 의무 및 정책 | 2교시 등급 요건 이해 |
| S4-06 | Passes & Developer Products (`MarketplaceService`) | 1회 영구 혜택(Passes) vs 반복 소비형(Developer Products), 70% 수익 분배, `PromptGamePassPurchase` 연동 흐름 | 2교시 직접 판매 구조 |
| S4-07 | Creator Rewards & DevEx | 2025년 7월 EBP 폐지 후 **Creator Rewards**(Daily Engagement · Audience Expansion) 전환, Subscriptions, DevEx 정산 | 2교시 참여 기반 보상·정산 |

## 3교시 · 분석 · 운영(LiveOps) · 홍보

| ID | 공식 문서 주제 | 확인할 핵심 내용 | 수업 적용 |
|---|---|---|---|
| S4-08 | Creator Dashboard Analytics | Acquisition · Retention(D1/D7) · Monetization(ARPPU/전환율) · Error Report, 10 DAU·7일 개방 기준 | 3교시 지표 읽기·진단 |
| S4-09 | Version History & Update Games (`Migrate to Latest Update`) | 버전 관리, 구 서버 강제 종료 없이 최신 버전으로 전환하는 무중단 업데이트 | 3교시 안전 업데이트 |
| S4-10 | Experience Events & Updates | `Engagement > Events & Updates` 일정·전용 썸네일·알림(`Notify Me`) 운영 | 3교시 LiveOps 운영 |
| S4-11 | Experience Discovery & Home Recommendations | 2단계 추천(Retrieval → Ranking), 6대 신호(qPTR·이탈률·7일 방문일·플레이타임·Co-Play·결제), 16:9 `Thumbnail Personalization` | 3교시 추천·썸네일 전략 |
| S4-12 | Ads Manager & Sponsored Experiences | 16:9 스폰서 광고, 캠페인 목표(Maximize Plays·Acquire New Users·Drive Retention), 최대 10개 썸네일 자동 최적화, Launch Data | 3교시 광고·외부 홍보 |
