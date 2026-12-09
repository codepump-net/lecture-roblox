# 4회차 3교시 강사 노트

17:00~18:00 · 대시보드 분석 · 운영(LiveOps) · 홍보와 2단계 연결 · [강의 슬라이드](../index.html)

## [20장](../index.html#/20) · 분석·운영·홍보와 2단계

17:00~17:02 · 3교시 도입. 게임을 공개한 뒤 실제로 성장시키는 분석·운영(LiveOps)·홍보 전략을 Creator Dashboard 기준으로 정리하고, 2단계 팀 프로젝트로 연결한다.

## [21장](../index.html#/21) · 라이브 게임의 4대 성장 축

[맥락] 게임은 공개가 끝이 아니라 라이브 서비스의 시작이며, 출시 이후의 성장은 획득(Acquisition) → 유지(Retention) → 수익화(Monetization) → 안정성(Error Report)의 네 가지 축이 순환하는 구조로 관리합니다.

17:02~17:08 · 발표 가이드. 흔히 게임을 올리면 끝이라고 생각하지만, 인기 로블록스 게임은 대부분 출시 후 데이터와 피드백을 보며 2주~1개월 단위로 다듬어 성장한다. 4대 축의 순서를 먼저 머릿속 지도로 그려 준다.

이미지 출처: 자체 제작 도식 · 라이브 게임 4대 성장 축(획득·유지·수익화·안정성) 순환 구조

### 참고 자료
- [R-ANALYTICS-DASHBOARD · Analytics dashboard](https://create.roblox.com/docs/production/analytics/analytics-dashboard) *(확인일: 2026-12-09 · Acquisition / Retention / Monetization / Eligibility)*
- [R-ANALYTICS-ERROR-REPORT · Error Report](https://create.roblox.com/docs/production/analytics/error-report) *(확인일: 2026-12-09 · Monitoring / Server and Client Luau Errors)*

## [22장](../index.html#/22) · 대시보드 핵심 지표 읽기

[맥락] Creator Dashboard의 Analytics에서는 유입 경로와 클릭 후 진입률(qPTR), 1일·7일 재방문율(D1/D7 Retention)과 초반 이탈률(Bounce Rate), 결제 전환율·ARPPU, 그리고 서버·클라이언트 Luau 오류를 추적하는 Error Report까지 한눈에 확인할 수 있으며, 전체 KPI 대시보드는 7일 연속 10 DAU·10 플레이 시간 기준을 충족하면 개방됩니다.

17:08~17:15 · 발표 가이드. 처음 게임을 올렸을 때 Analytics 탭이 비어 있어도 오류가 아니다. 개인정보 보호와 통계 신뢰도를 위해 7일 연속 10 DAU·10시간 조건이 있으며, Error Report는 출시 직후부터 바로 패치 버그를 잡는 데 쓸 수 있다.

이미지 출처: 자체 제작 도식 · Creator Dashboard Analytics 4대 탭 핵심 지표와 개방 기준

### 참고 자료
- [R-ANALYTICS-DASHBOARD · Analytics dashboard](https://create.roblox.com/docs/production/analytics/analytics-dashboard) *(확인일: 2026-12-09 · Acquisition / Retention / Monetization / Eligibility)*
- [R-ANALYTICS-ERROR-REPORT · Error Report](https://create.roblox.com/docs/production/analytics/error-report) *(확인일: 2026-12-09 · Monitoring / Server and Client Luau Errors)*

## [23장](../index.html#/23) · 지표 하락 시 진단과 처방

[맥락] 데이터는 숫자를 보는 데서 그치지 않고 행동으로 이어져야 하므로, qPTR이 낮으면 썸네일과 제목을, 초반 이탈률이 높으면 첫 1분 온보딩과 초반 난이도를, D1·D7이 낮으면 보상·목표 루프를, 오류가 급증하면 최신 패치를 즉시 점검하는 진단 기준을 적용합니다.

17:15~17:22 · 발표 가이드. "사람이 안 들어온다"를 막연히 고민하지 않고, 썸네일(클릭) → 첫 1분(온보딩) → 다음 날(보상 루프) → 오류(안정성) 중 어디가 막혔는지 숫자로 좁히는 습관이 프로 크리에이터와 초심자의 차이다.

이미지 출처: 자체 제작 도식 · 4대 핵심 지표 하락 시 원인 진단 및 우선 처방 매트릭스
참고 문서(수업 설계): docs/phase-1/session-04-multiplayer-publishing/README.md

## [24장](../index.html#/24) · 안전 업데이트와 무중단 전환

[맥락] 개선 사항을 반영할 때는 Version History로 이전 버전을 안전하게 기록하면서 새 버전을 게시하고, 기존 서버를 강제로 끊어 플레이어를 튕겨내는 대신 Migrate to Latest Update를 활용해 접속 중인 이용자를 최신 버전 서버로 부드럽게 전환합니다.

17:22~17:28 · 발표 가이드. 동시접속자가 있을 때 "Shutdown All Servers"를 누르면 플레이어가 튕겨 나가 다시 안 돌아올 수 있다. Migrate to Latest Update를 쓰면 트래픽 손실 없이 안전하게 새 패치를 적용할 수 있음을 짚는다.

이미지 출처: 자체 제작 도식 · Version History 버전 관리 및 Migrate to Latest Update 무중단 전환 흐름

### 참고 자료
- [R-PUBLISH-VERSION · Version History](https://create.roblox.com/docs/projects/version-history) *(확인일: 2026-12-02 · Create a save with version notes / Publish with version notes)*
- [R-PUBLISH-UPDATES · Update games](https://create.roblox.com/docs/projects/update-games) *(확인일: 2026-12-02 · 소개 / Restart servers)*

## [25장](../index.html#/25) · 이벤트와 커뮤니티 운영

[맥락] 정기적인 업데이트와 시즌 이벤트는 Creator Dashboard의 Events & Updates에 일정과 전용 썸네일을 등록해 Notify Me 알림으로 복귀를 이끌고, 그룹 커뮤니티에서 플레이어 피드백과 버그 제보를 수렴하는 라이브 운영(LiveOps) 루프로 이어 갑니다.

17:28~17:34 · 발표 가이드. 주말 2배 코인 이벤트나 신규 타워 층 추가처럼 작은 업데이트라도 Events에 미리 등록해 두면 "Notify Me"를 누른 플레이어들이 시작 시점에 한꺼번에 들어와 동시접속과 추천 신호를 함께 끌어올린다.

이미지 출처: 자체 제작 도식 · Events & Updates Notify Me 알림과 Roblox Groups 피드백 루프

### 참고 자료
- [R-EXPERIENCE-EVENTS · Experience Events & Updates](https://create.roblox.com/docs/production/promotion/experience-events) *(확인일: 2026-12-09 · Engagement > Events & Updates / Notifications)*

## [26장](../index.html#/26) · 홈 추천과 썸네일 개인화

[맥락] 무료 오가닉 성장의 핵심인 홈 추천(Recommended for You)은 후보 추출(Retrieval)과 개인화 순위(Ranking)의 2단계로 동작하며 qPTR·초반 이탈·7일 방문 일수·친구 동시 플레이(Co-Play)를 중시하므로, 여러 장의 16:9 커스텀 썸네일을 올려 Thumbnail Personalization 자동 최적화를 활용하되 초반 이탈을 부르는 낚시 썸네일은 피해야 합니다.

17:34~17:42 · 발표 가이드. 외부 광고나 링크 유입은 홈 추천 랭킹 점수에 직접 섞이지 않는다. 홈 추천에서 살아남으려면 "클릭하게 만드는 솔직한 16:9 썸네일 + 들어왔을 때 바로 재밌는 초반 1분 + 친구와 같이하고 싶은 구조"가 핵심이다.

이미지 출처: 자체 제작 도식 · Home Recommendations 2단계 알고리즘과 6대 신호·썸네일 개인화

### 참고 자료
- [R-HOME-DISCOVERY · Discovery & Home Recommendations](https://create.roblox.com/docs/production/promotion/discovery) *(확인일: 2026-12-09 · Two-Stage Recommendation / Ranking Signals / Thumbnail Personalization)*

## [27장](../index.html#/27) · Ads Manager와 외부 홍보

[맥락] 초기 유입을 가속할 때는 Roblox Ads Manager에서 16:9 스폰서 광고의 캠페인 목표(Maximize Plays · Acquire New Users · Drive Retention)와 최대 10개 썸네일 자동 최적화·Launch Data를 활용하고, YouTube·TikTok 숏폼과 Discord 커뮤니티 같은 외부 채널을 병행해 브랜드 팬층을 넓힙니다.

17:42~17:49 · 발표 가이드. 광고는 "완성된 게임의 연료"이지 "재미없는 게임의 치료제"가 아니다. D1 리텐션과 초반 이탈률을 먼저 안정시킨 뒤 소액으로 Ads Manager 썸네일을 테스트하고, 숏폼 영상과 Discord로 팬을 모으는 순서를 강조한다.

이미지 출처: 자체 제작 도식 · Roblox Ads Manager 16:9 스폰서 광고와 외부 홍보 채널 비교

### 참고 자료
- [R-ADS-MANAGER · Ads Manager & Sponsored Experiences](https://create.roblox.com/docs/production/promotion/ads-manager) *(확인일: 2026-12-09 · Sponsored Experiences / Campaign Objectives / Automated Thumbnail Optimization / Launch Data)*

## [28장](../index.html#/28) · 1단계 마무리와 2단계 연결

[맥락] 마지막으로 4일간 완성한 MyTowerDay4.rbxl의 출시·운영 설계를 돌아보고, 각자의 2단계 팀 프로젝트 희망 역할(월드·아트 / 스크립팅 / UI·운영·홍보)을 공유하며 1단계 기술교육을 마무리합니다.

17:49~17:55 · 발표 가이드. 4일 전 빈 Baseplate에서 시작해 이제는 영구 저장·멀티플레이·대시보드 운영까지 아는 크리에이터로 성장했음을 격려한다. 각자의 희망 역할과 2단계에서 만들고 싶은 게임 아이디어를 공유하고 퇴실을 준비한다.

17:55~18:00 · 정리 및 퇴실.

이미지 출처: 자체 제작 도식 · 1단계 4일 완성 로드맵과 2단계 4팀 프로젝트 역할 연결
참고 문서(수업 설계): docs/phase-1/session-04-multiplayer-publishing/README.md
