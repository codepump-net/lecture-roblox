# 4회차 3교시 강사 노트

17:00~18:00 · 대시보드 분석 · 운영(LiveOps) · 홍보와 2단계 연결 · [강의 슬라이드](../index.html)

## [34장](../index.html#/34) · 분석·운영·홍보와 2단계

[맥락] 공개 후에는 수치에서 문제 후보를 찾고, 작은 변경을 반영한 뒤 다시 확인하는 순서가 필요하다.

17:00~17:02 · 발표 가이드. 완주가 어려웠다는 친구의 한마디에서 시작한다. 지표로 어느 구간을 의심할 수 있는지, 코드가 아니라 운영 도구로 할 일은 무엇인지 연결한다.

참고 문서(수업 설계): docs/phase-1/session-04-multiplayer-publishing/README.md

## [35장](../index.html#/35) · 공개 후 운영 질문

[맥락] 지표 이름을 외우기 전에 답하고 싶은 운영 질문을 정하면 어떤 메뉴가 필요한지 알 수 있다.

17:02~17:06 · 발표 가이드. Analytics Home의 게임 목록에서 프로젝트를 고르는 모습을 보여 준다. 화면은 Roblox 문서에 있는 예시다. 유입·재방문·결제는 이용 행동, Error Report는 실행 오류와 경고에 대한 도구다. 이 네 줄을 대시보드의 공식 탭 분류나 필수 지표 목록으로 소개하지 않는다.

이미지 출처: https://prod.docsiteassets.roblox.com/assets/analytics/overview/watchlist.png (게임 목록 발췌) · 확인 2026-12-11

### 참고 자료
- [R-ANALYTICS-HOME · Analytics](https://create.roblox.com/docs/production/analytics) *(확인일: 2026-12-11 · Analytics Home / Monitor games / Grow your game with analytics)*
- [R-ANALYTICS-DASHBOARD · Analytics dashboard](https://create.roblox.com/docs/production/analytics/analytics-dashboard) *(확인일: 2026-12-11 · Set up analytics dashboard / Explore / Benchmarking)*
- [R-ANALYTICS-ACQUISITION · Acquisition](https://create.roblox.com/docs/production/analytics/acquisition) *(확인일: 2026-12-11 · Acquisition sources / Acquisition attribution)*
- [R-ANALYTICS-RETENTION · Retention](https://create.roblox.com/docs/production/analytics/retention) *(확인일: 2026-12-11 · View retention metrics / Understand your new user cohorts / Improve day 1 retention)*
- [R-ANALYTICS-SALES-METRICS · Monetization analytics](https://create.roblox.com/docs/production/analytics/monetization) *(확인일: 2026-12-11 · View monetization metrics / Improve payer conversion rate / Improve average revenue per paying user)*
- [R-ANALYTICS-ERROR-REPORT · Error Report](https://create.roblox.com/docs/production/analytics/error-report) *(확인일: 2026-12-11 · Monitor errors and warnings / View the stack trace)*

## [36장](../index.html#/36) · 핵심 지표 읽기

[맥락] 숫자는 누구를 어떤 기간에 집계했는지 파악한 다음 비교해야 한다.

17:06~17:12 · 발표 가이드. 왼쪽 차트는 공식 재방문 예시다. 100명이 처음 플레이하고 다음 날 24명이 돌아왔다면 1일 재방문율은 24%다. 이 숫자는 설명용이며 화면 속 수치나 수업 결과가 아니다. Error Report에서는 같은 기간과 장소를 고른 뒤 경고와 오류를 구분한다. 전체 KPI의 공식 자격은 일일 활성 사용자 10명 초과와 플레이 시간 10시간을 7일 연속 충족하는 것이고, 소유자는 이메일 인증·2단계 인증 및 활성화를 확인한다. 조건을 충족하지 않은 신작은 공식 예시로 읽기 실습을 한다.

이미지 출처: https://prod.docsiteassets.roblox.com/assets/analytics/retention/AnalyticsRetentionChart.png (상단 그래프 발췌) / https://prod.docsiteassets.roblox.com/assets/analytics/error-report/error-report-table.png · 확인 2026-12-11

### 참고 자료
- [R-ANALYTICS-DASHBOARD · Analytics dashboard](https://create.roblox.com/docs/production/analytics/analytics-dashboard) *(확인일: 2026-12-11 · Set up analytics dashboard / Explore / Benchmarking)*
- [R-ANALYTICS-ACQUISITION · Acquisition](https://create.roblox.com/docs/production/analytics/acquisition) *(확인일: 2026-12-11 · Acquisition sources / Acquisition attribution)*
- [R-ANALYTICS-RETENTION · Retention](https://create.roblox.com/docs/production/analytics/retention) *(확인일: 2026-12-11 · View retention metrics / Understand your new user cohorts / Improve day 1 retention)*
- [R-ANALYTICS-SALES-METRICS · Monetization analytics](https://create.roblox.com/docs/production/analytics/monetization) *(확인일: 2026-12-11 · View monetization metrics / Improve payer conversion rate / Improve average revenue per paying user)*
- [R-ANALYTICS-ERROR-REPORT · Error Report](https://create.roblox.com/docs/production/analytics/error-report) *(확인일: 2026-12-11 · Monitor errors and warnings / View the stack trace)*

## [37장](../index.html#/37) · 퍼널 이벤트 붙이기

[맥락] 단계를 통과하는 순간 서버에서 AnalyticsService를 호출해야 대시보드의 퍼널에 데이터가 쌓인다.

17:12~17:17 · 발표 가이드. Explorer에서 ServerScriptService에 Script를 추가하고 이름을 TowerFunnel로 바꾼 뒤 코드를 붙여 넣는다. 부품 이름이 3일차와 다르면 CP1과 Finish를 자기 이름으로 바꾼다. LogOnboardingFunnelStepEvent는 처음 시작하는 과정처럼 이용자당 한 번 보는 퍼널용이며 단계 번호는 1부터 순서대로 붙인다. 뒤 단계를 기록하면 건너뛴 앞 단계도 통과한 것으로 집계된다. 상점처럼 반복되는 과정은 LogFunnelStepEvent를 사용한다. 클라이언트와 Studio에서는 이벤트가 전송되지 않으므로 다음 장에서 게시 후 확인한다.

참고 문서(수업 설계): docs/phase-1/session-04-multiplayer-publishing/README.md

### 참고 자료
- [R-ANALYTICS-FUNNEL · Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events) *(확인일: 2026-12-11 · Track one-time funnels / Use funnels to grow your game)*
- [R-ANALYTICS-FUNNEL-API · AnalyticsService](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService.md) *(확인일: 2026-12-11 · LogOnboardingFunnelStepEvent)*

## [38장](../index.html#/38) · 이벤트 수집 확인

[맥락] 퍼널 그래프는 늦게 나타나므로 당일에는 View Events의 최근 이벤트 목록으로 연결을 확인한다.

17:17~17:19 · 발표 가이드. 게시한 게임을 Roblox 앱에서 열어 첫 체크포인트를 밟고 완주한다. 대시보드에서 게임을 고르고 Analytics의 Funnel 페이지 위쪽 View Events를 누른 뒤 새로고침한다. 이벤트가 없으면 게시 여부, 스크립트 위치, 부품 이름, Error Report를 차례로 확인한다. 그림은 Economy 페이지의 공식 예시라 목록의 이벤트 종류가 다르며, Funnel 페이지에서도 같은 View Events 버튼을 쓴다. Funnel 페이지는 게임이 퍼널 이벤트를 보내기 시작한 뒤 열리므로 수업 전에 시연용 게임에서 한 번 보내 둔다.

이미지 출처: https://prod.docsiteassets.roblox.com/assets/analytics/event-types/Event-Tracking.png · 확인 2026-12-11

### 참고 자료
- [R-ANALYTICS-EVENT-CHECK · Event types](https://create.roblox.com/docs/production/analytics/event-types.md) *(확인일: 2026-12-11 · Validate your event tracking)*
- [R-ANALYTICS-FUNNEL · Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events) *(확인일: 2026-12-11 · Track one-time funnels / Use funnels to grow your game)*

## [39장](../index.html#/39) · 지표로 개선점 찾기

[맥락] 퍼널에서 많이 이탈하는 지점은 조사 시작점이며 그것만으로 원인을 확정할 수 없다.

17:19~17:23 · 발표 가이드. 공식 식물 게임에서 농장 입장과 씨앗 심기 사이에 이용자가 많이 줄어든 두 줄을 찾는다. 타워에서는 첫 발판을 찾기 어렵다는 가설을 세운 뒤 직접 관찰한다. 첫 발판 간격이 문제인지, 가는 방향을 모르는 것인지 분리해 본다. 시연 데이터는 실제 게임의 결과가 아니다. 타워의 세 단계 데이터는 앞의 두 장에서 붙인 이벤트로 모은다.

이미지 출처: https://prod.docsiteassets.roblox.com/assets/analytics/event-types/Plant-Game-Funnel.png (단계와 이탈률 발췌) · 확인 2026-12-11

참고 문서(수업 설계): docs/phase-1/session-04-multiplayer-publishing/README.md

### 참고 자료
- [R-ANALYTICS-FUNNEL · Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events) *(확인일: 2026-12-11 · Track one-time funnels / Use funnels to grow your game)*
- [R-ANALYTICS-RETENTION · Retention](https://create.roblox.com/docs/production/analytics/retention) *(확인일: 2026-12-11 · View retention metrics / Understand your new user cohorts / Improve day 1 retention)*

## [40장](../index.html#/40) · 새 버전과 서버 재시작

[맥락] 새 버전이 올라갔다고 기존 서버가 즉시 바뀌지는 않으므로 게시 확인과 서버 전환을 분리한다.

17:23~17:27 · 발표 가이드. Studio에서 File > Publish to Roblox로 게시한 버전 기록을 확인하고, 대시보드에서는 장소 선택 → Restart Servers → Restart only servers with outdated versions를 확인한다. 필요하면 Delay server restart를 사용할 수 있지만 이용자가 일시적으로 끊길 수 있다. 재시작하지 않으면 기존 서버는 플레이어가 나갈 때까지 구버전을 계속 제공할 수 있다. 바로 이전 버전을 복원해도 자동으로 게시되는 것은 아니다. 두 캡처는 다른 공식 예시이며, 수업은 확인 창까지 시연하고 실제 운영 서버의 재시작을 요구하지 않는다.

이미지 출처: https://prod.docsiteassets.roblox.com/assets/studio/general/Version-History.png (상단 발췌) / https://devforum.roblox.com/t/introducing-server-management/3941907 (Roblox 발표의 Confirm Server Restart 화면 발췌) · 확인 2026-12-11

### 참고 자료
- [R-PUBLISH-VERSION · Version History](https://create.roblox.com/docs/projects/version-history) *(확인일: 2026-12-11 · Version History / Publish with version notes / Through the Creator Dashboard)*
- [R-PUBLISH-UPDATES · Release game updates](https://create.roblox.com/docs/projects/update-games) *(확인일: 2026-12-11 · Introduction / Restart servers / Notifications on servers)*

## [41장](../index.html#/41) · 이벤트와 업데이트 공지

[맥락] 플레이어가 특정 시간에 참여할 일정과 이미 바뀐 내용을 알려 주는 공지를 구분한다.

17:27~17:31 · 발표 가이드. 공식 캡처의 예정 이벤트에서 Notify Me를 찾아 본다. 이 버튼을 누른 사람에게 이벤트가 시작될 때 Roblox 알림이 간다. 이미 시작했다면 Join Event가 표시될 수 있다. 수업 예시인 주말 타워 경주는 가상의 시연이며 Create로 실제 공개하지 않는다. 업데이트 소식은 별도 옵션으로, 이용자가 알림을 구독했을 때 전달된다.

이미지 출처: https://prod.docsiteassets.roblox.com/assets/creator-dashboard/Creations-Events-Example.png / https://prod.docsiteassets.roblox.com/assets/promotion/experience-events/Experience-Page-Promotion.png · 확인 2026-12-11

### 참고 자료
- [R-EXPERIENCE-EVENTS · Experience Events & Updates](https://create.roblox.com/docs/production/promotion/experience-events) *(확인일: 2026-12-11 · Create events / Experience detail page / Group page / Stream/push notifications / Announce experience updates)*

## [42장](../index.html#/42) · 홈 추천과 썸네일

[맥락] 추천 노출을 약속할 수는 없지만 실제 플레이를 잘 보여 주는 커스텀 이미지를 준비할 수 있다.

17:31~17:35 · 발표 가이드. 기본 썸네일만 쓰는 게임은 홈 추천 노출 대상이 되지 않는다고 공식 문서는 안내한다. 업로드만 하면 추천이 반드시 늘어나는 것은 아니다. 시작 장소의 Home Page 탭에서 활성 이미지를 두 장 이상 설정하고, 세팅 뒤 해당 탭의 Thumbnail Performance 지표를 본다. 22장에서 다룬 Experience Detail Page 탭과 화면 위치가 다르다. 타워의 첫 발판과 정상 도전 장면처럼 실제 서로 다른 플레이 장면을 후보로 고른다.

이미지 출처: https://prod.docsiteassets.roblox.com/assets/publishing/experience-metadata/Thumbnail-Home-Page-Tab.png (설정 위치 발췌) · 확인 2026-12-11

### 참고 자료
- [R-HOME-DISCOVERY · Discovery & Home Recommendations](https://create.roblox.com/docs/discovery) *(확인일: 2026-12-11 · How recommendation works / Key signals / Issues that limit exposure)*
- [R-PUBLISH-THUMBNAILS · Thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails) *(확인일: 2026-12-11 · Manage thumbnails / Images / Home page personalization)*

## [43장](../index.html#/43) · 광고와 외부 홍보

[맥락] 광고에 돈을 쓰는 방법과 링크를 공유하는 방법은 다르며, 광고 결과가 홈 추천 순위를 보장하지 않는다.

17:35~17:40 · 발표 가이드. 캠페인 표에서 Plays와 CPP를 찾는다. CPP는 전체 광고비를 광고로 시작된 플레이로 나눈 값이다. 현행 광고 목표는 문서의 Plays, 제한 제공 Earnings, Qualify for Kids and Select를 참고한다. 이름이나 성과를 외우기보다 목표에 맞는 지표 하나를 고른다. 소셜 링크는 연령 확인 16세 이상·지역 등 조건이 적용되므로 게임 안에 외부 링크를 직접 넣지 않는다. 광고비 결제 없이 예시 리포트 읽기로 실습한다.

이미지 출처: https://prod.docsiteassets.roblox.com/assets/promotion/ads-manager/AdsManagerReportingTable.png · 확인 2026-12-11

### 참고 자료
- [R-ADS-MANAGER · Ads Manager & Sponsored Experiences](https://create.roblox.com/docs/production/promotion/ads-manager) *(확인일: 2026-12-11 · Ad campaign components / Create an ad campaign / Advanced join options / Reporting table)*
- [R-ANALYTICS-ACQUISITION · Acquisition](https://create.roblox.com/docs/production/analytics/acquisition) *(확인일: 2026-12-11 · Acquisition sources / Acquisition attribution)*
- [R-SOCIAL-LINKS-HELP · Social Media Links for Experiences & Communities](https://en.help.roblox.com/hc/en-us/articles/360000910966-Social-Media-Links-for-Experiences-Communities) *(확인일: 2026-12-11 · Who’s Eligible / Where to Update)*
- [R-HOME-DISCOVERY · Discovery & Home Recommendations](https://create.roblox.com/docs/discovery) *(확인일: 2026-12-11 · How recommendation works / Key signals / Issues that limit exposure)*
- [R-PUBLISH-DETAIL-LINK · Configure games and places](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link) *(확인일: 2026-12-11 · Copy landing page link: Creator Dashboard)*

## [44장](../index.html#/44) · 친구 초대 버튼

[맥락] 초대할 수 있는지 먼저 확인한 뒤 초대 창을 열면 플레이어가 게임 안에서 친구를 부를 수 있다.

17:40~17:45 · 발표 가이드. Explorer에서 StarterGui에 ScreenGui를 넣고 그 안에 TextButton을 만든다. 버튼 글자는 친구 초대로 바꾸고 화면에서 잘 보이는 곳에 둔다. 버튼에 LocalScript를 추가해 코드를 붙여 넣는다. 플랫폼이나 계정에 따라 초대를 보낼 수 없을 수 있으므로 CanSendGameInviteAsync를 pcall로 감싼다. 게시한 게임에 접속해 초대 창이 열리는지 확인한다.

### 참고 자료
- [R-INVITE-PROMPT · Player invite prompts](https://create.roblox.com/docs/production/promotion/invite-prompts.md) *(확인일: 2026-12-11 · Prompt an invite)*

## [45장](../index.html#/45) · 친구 초대 보상

[맥락] 초대로 들어온 사람의 입장 정보에서 초대자를 확인하면 두 사람에게 보상을 한 번 지급할 수 있다.

17:45~17:52 · 발표 가이드. 3일차 코인과 4일차 DataStoreServer를 그대로 쓴다. 저장 데이터를 불러오기 전에 코인을 더하면 덮어써지므로 DataLoaded를 기다린다. 코인 10과 계정당 1회는 이 수업의 설계다. 이 예제는 초대한 사람이 같은 서버에 있을 때만 두 사람에게 지급한다. 다른 서버에 있거나 나간 경우까지 지급하려면 대기 보상을 저장하는 추가 설계가 필요하다. 지급 기록을 남긴 직후 퇴장하면 보상이 누락될 수 있는 단순 예제다. 부계정 악용도 고려한다. 대시보드 Engagement → Referral Rewards의 Add Reward Details에서 배너를 작성하고 Publish하되 실제 구현과 같은 내용을 적는다. 확인은 게시한 게임에서 다른 계정이 초대를 받아 입장해야 한다.

참고 문서(수업 설계): docs/phase-1/session-04-multiplayer-publishing/README.md

### 참고 자료
- [R-REFERRAL · Friend referral system](https://create.roblox.com/docs/production/promotion/referral-system.md) *(확인일: 2026-12-11 · Set up a referral event / Create a reward banner / Prevent referral system abuse)*
- [R-DATASTORE-UPDATEASYNC · GlobalDataStore](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore.md) *(확인일: 2026-12-11 · UpdateAsync)*
