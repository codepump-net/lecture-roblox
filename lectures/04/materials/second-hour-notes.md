# 4회차 2교시 강사 노트

16:00~17:00 · Creator Dashboard 공개 설정과 판매(수익화) 이론 · [강의 슬라이드](../index.html)

## [11장](../index.html#/11) · 대시보드 공개와 판매

16:00~16:02 · 2교시 도입. 1교시에서 클라우드에 올린 게임을 실제 이용자에게 공개하는 절차와 Roblox의 최신 수익화 구조를 Creator Dashboard 중심으로 살펴본다.

## [12장](../index.html#/12) · 게시와 공개의 3단계

[맥락] 1교시에서 클라우드에 게임을 게시했다고 해서 곧바로 전 세계 이용자에게 열리는 것은 아니며, 로컬 파일 저장(.rbxl), 클라우드 게시(Publish), 그리고 이용자 접근 권한을 여는 공개(Manage Audience)는 확인 증거가 서로 다른 별개 단계입니다.

16:02~16:08 · 발표 가이드. 입문자가 가장 자주 헷갈리는 지점이 "Publish 눌렀는데 왜 친구가 못 들어오나요?"다. 클라우드 업로드는 창고에 올린 상태이고, Manage Audience에서 문을 열어야 외부 플레이어가 입장할 수 있음을 3단계로 명확히 구분해 준다.

이미지 출처: 자체 제작 도식 · 로컬 저장·클라우드 게시·이용자 공개 3단계 파이프라인

### 참고 자료
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-01 · 로컬 사본 내보내기 / .rbxl 형식)*
- [R-PUBLISH-CREATE · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#publish-games) *(확인일: 2026-12-02 · Publish games / Game name / Game description)*
- [R-PUBLISH-AUDIENCE · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#target-audience) *(확인일: 2026-12-02 · Release games / Target audience)*

## [13장](../index.html#/13) · 공개 티어와 계정 요건

[맥락] Creator Dashboard의 Manage Audience에서는 비공개 플레이테스트(Playtest), 생성 2일 이상·연령 확인(Age Check)을 마친 16세 이상 및 Trusted Friends 공개, 그리고 2단계 인증(2FA)과 게시 요건까지 충족해야 열리는 전 연령(All Ages · Roblox Kids/Select 포함) 공개의 3단계 티어로 접근 대상을 구분합니다.

16:08~16:15 · 발표 가이드. Roblox는 안전한 플랫폼 운영을 위해 공개 범위가 넓어질수록 계정 요건을 단계적으로 적용한다. 수업 중 개인 계정이 전 연령 요건을 당장 못 채우더라도 Playtest나 16+ 단계까지 정상적으로 경험하고, 공개 요건은 수업 직전 최신 정책을 확인하는 습관을 안내한다.

이미지 출처: 자체 제작 도식 · 2026년 Roblox Manage Audience 3단계 공개 티어 비교

### 참고 자료
- [R-PUBLISH-AUDIENCE · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#target-audience) *(확인일: 2026-12-02 · Release games / Target audience)*
- [R-PUBLISH-REQUIREMENTS · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#release-requirements) *(확인일: 2026-12-02 · Release requirements)*
- [R-PUBLISH-PLAYTEST · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#invite-early-testers) *(확인일: 2026-12-02 · Invite early testers / Target audience의 Playtest)*

## [14장](../index.html#/14) · 콘텐츠 등급과 IARC

[맥락] 특히 16세 미만 전 연령 공개나 광고 집행을 위해서는 실제 게임 내용을 바탕으로 Content ratings 설문을 완료해 Roblox Content Maturity 등급(Minimal · Mild · Moderate 등)과 국제 연령 등급 연합(IARC) 등급을 부여받아야 합니다.

16:15~16:22 · 발표 가이드. 등급은 크리에이터가 임의로 고르는 것이 아니라 설문 응답으로 자동 산출된다. 설문을 허위로 작성하면 게임 비공개 조치나 계정 제재를 받을 수 있으므로 실제 게임에 들어 있는 요소 그대로 답해야 함을 강조한다.

이미지 출처: 자체 제작 도식 · Content ratings 설문에서 Content Maturity 및 IARC 등급 매핑 구조

### 참고 자료
- [R-PUBLISH-RATINGS · Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings#generate-ratings) *(확인일: 2026-12-02 · Generate ratings)*
- [R-PUBLISH-REQUIREMENTS · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#release-requirements) *(확인일: 2026-12-02 · Release requirements)*

## [15장](../index.html#/15) · 대시보드 기본 구성

[맥락] 공개 설정과 함께 Creator Dashboard에서는 플레이어가 처음 마주하는 게임 이름·장르·설명·16:9 커스텀 썸네일을 관리하고, 게임 타일의 Copy URL로 상세 페이지 접속 링크를 공유해 외부 접속을 점검할 수 있습니다.

16:22~16:28 · 발표 가이드. 대시보드의 기본 정보는 단순 행정 절차가 아니라 플레이어가 클릭할지 말지를 결정하는 첫 진열대다. 특히 기본 자동 캡처 대신 16:9 커스텀 썸네일을 올려야 홈 추천 대상에 포함된다는 점을 짚고 3교시 홍보 파트와 연결한다.

이미지 출처: 자체 제작 도식 · Creator Dashboard 메타데이터·16:9 썸네일·Copy URL 구성

### 참고 자료
- [R-PUBLISH-CREATE · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#publish-games) *(확인일: 2026-12-02 · Publish games / Game name / Game description)*
- [R-PUBLISH-DETAIL-LINK · Configure games and places](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link) *(확인일: 2026-12-02 · Copy landing page link: Creator Dashboard)*

## [16장](../index.html#/16) · 패스와 개발자 상품 비교

[맥락] 게임이 공개되면 수익화(Monetization) 설계가 이어지며, 가장 기본이 되는 직접 판매 모델은 1회 구매로 영구 혜택을 주는 Passes(VIP·2배 코인 등)와 반복 구매가 가능한 소비형 Developer Products(코인 팩·스테이지 스킵 등)로 나뉘고, 게임 내 직접 판매 시 크리에이터는 결제 Robux의 70%를 수익으로 분배받습니다.

16:28~16:36 · 발표 가이드. "내 타워 게임에 2배 코인은 패스일까요, 개발자 상품일까요?"처럼 퀴즈로 두 모델의 차이를 각인시킨다. 영구 소유는 Pass, 여러 번 다시 사는 소모품은 Developer Product라는 기준과 70% 수익 분배 비율을 정리한다.

이미지 출처: 자체 제작 도식 · Passes vs Developer Products 및 70% 수익 분배 구조

### 참고 자료
- [R-MONETIZATION-PASSES · Passes](https://create.roblox.com/docs/production/monetization/passes) *(확인일: 2026-12-09 · Overview / Create a Pass / MarketplaceService Integration)*
- [R-MONETIZATION-PRODUCTS · Developer Products](https://create.roblox.com/docs/production/monetization/developer-products) *(확인일: 2026-12-09 · Overview / Create a Developer Product / ProcessReceipt)*

## [17장](../index.html#/17) · 크리에이터 보상과 DevEx

[맥락] 직접 결제 외에도 2025년 7월 구 Engagement-Based Payouts(EBP)를 대체한 Creator Rewards를 통해 활성 지출 이용자의 10분 이상 플레이(Daily Engagement)와 신규·복귀 유입(Audience Expansion)만으로 자동 보상을 얻을 수 있으며, Subscriptions·아바타 아이템을 포함해 누적된 Robux는 자격 요건을 충족하면 Developer Exchange(DevEx)로 현금 정산할 수 있습니다.

16:36~16:44 · 발표 가이드. 예전 자료에 나오는 Premium Payouts/EBP는 2025년 7월 Creator Rewards로 개편되었음을 최신 정보로 명확히 짚어 준다. 과금 상품을 하나도 안 팔아도 재미있는 게임으로 10분 이상 플레이를 끌어내면 자동 수익이 발생하는 구조가 Roblox의 큰 강점이다.

이미지 출처: 자체 제작 도식 · Creator Rewards 2대 보상 축과 DevEx 현금 정산 흐름

### 참고 자료
- [R-CREATOR-REWARDS · Creator Rewards](https://create.roblox.com/docs/production/monetization/creator-rewards) *(확인일: 2026-12-09 · Overview / Daily Engagement Rewards / Audience Expansion Rewards)*
- [R-DEVEX-PROGRAM · Developer Exchange (DevEx)](https://create.roblox.com/docs/production/monetization/devex) *(확인일: 2026-12-09 · Overview / Eligibility Requirements)*

## [18장](../index.html#/18) · 상품 등록과 연동 원리

[맥락] 실제 수익화 상품은 Creator Dashboard의 Monetization 메뉴에서 생성해 고유 ID를 발급받은 뒤, 클라이언트 UI가 MarketplaceService로 구매 창을 띄우고 서버가 결제 완료를 검증해 혜택을 지급하는 서버 권한 구조로 연결됩니다.

16:44~16:50 · 발표 가이드. 3일차 2교시에서 배운 코인 상점의 서버 권한 검증(Server Authority)과 완전히 똑같은 철학이다. Studio 테스트 결제에서는 실제 Robux가 차감되지 않으므로 안전하게 결제 흐름을 검증할 수 있다는 점도 함께 안내한다.

이미지 출처: 자체 제작 도식 · Creator Dashboard ID 발급에서 MarketplaceService 서버 검증까지 4단계 흐름

### 참고 자료
- [R-MONETIZATION-PASSES · Passes](https://create.roblox.com/docs/production/monetization/passes) *(확인일: 2026-12-09 · Overview / Create a Pass / MarketplaceService Integration)*
- [R-MONETIZATION-PRODUCTS · Developer Products](https://create.roblox.com/docs/production/monetization/developer-products) *(확인일: 2026-12-09 · Overview / Create a Developer Product / ProcessReceipt)*
- [R-CLIENT-SERVER-VALIDATION · Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary.md) *(확인일: 2026-12-02 · Validating remote inputs / Context/permission validation)*

## [19장](../index.html#/19) · 건강한 수익화 설계 원칙

[맥락] 마지막으로 억지 과금(Pay-to-Win)은 초반 이탈과 평점 하락을 부르므로, 무료 플레이만으로도 충분히 재미있는 코어 루프를 먼저 완성하고 시간 단축·꾸미기·편의성처럼 플레이어가 납득할 수 있는 가치 제안을 설계하는 것이 장기 매출의 핵심입니다.

16:50~16:55 · 발표 가이드. "재미 → 유지(Retention) → 수익화(Monetization)" 순서를 강조한다. 초반 이탈이 늘면 다음 교시에서 볼 홈 추천 알고리즘 노출까지 함께 떨어지므로, 건강한 수익화가 곧 성장 전략임을 짚고 3교시 분석·운영·홍보로 연결한다.

16:55~17:00 · 휴식.

이미지 출처: 자체 제작 도식 · Pay-to-Win 함정과 건강한 가치 제안 루프 비교
참고 문서(수업 설계): docs/phase-1/session-04-multiplayer-publishing/README.md
