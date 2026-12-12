# 4일차 슬라이드 내용 검증

표지의 시간표는 교수 설계이며, 미작성 본문은 draft로 표시한다.

| 화면 | 제목 | 상태 | 공식 근거 |
|---|---|---|---|
| 1 | 로블록스 게임 출시와 운영 | curriculum | — |
| 2 | 출시 준비와 영구 저장 | curriculum | — |
| 3 | 3일차 제작 결과의 한계 | curriculum | — |
| 4 | 영구 저장의 원리 | verified | [R-DATASTORE-BASICS](https://create.roblox.com/docs/cloud-services/data-stores), [R-PLAYERS-LIFECYCLE](https://create.roblox.com/docs/reference/engine/classes/Players) |
| 5 | 불러오기와 저장 시점 | verified | [R-DATASTORE-BASICS](https://create.roblox.com/docs/cloud-services/data-stores), [R-PLAYERS-LIFECYCLE](https://create.roblox.com/docs/reference/engine/classes/Players), [R-DATAMODEL-BINDTOCLOSE](https://create.roblox.com/docs/reference/engine/classes/DataModel) |
| 6 | 실습 ① 게시와 API 권한 켜기 | verified | [R-PUBLISH-CREATE](https://create.roblox.com/docs/production/publishing/publish-games-and-places#publish-games), [R-DATASTORE-BASICS](https://create.roblox.com/docs/cloud-services/data-stores) |
| 7 | DataStore 불러오기 코드 | verified | [R-DATASTORE-BASICS](https://create.roblox.com/docs/cloud-services/data-stores), [R-LUAU-PCALL](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals), [R-PLAYERS-LIFECYCLE](https://create.roblox.com/docs/reference/engine/classes/Players) |
| 8 | DataStore 저장 코드 | verified | [R-DATASTORE-BASICS](https://create.roblox.com/docs/cloud-services/data-stores), [R-LUAU-PCALL](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals), [R-PLAYERS-LIFECYCLE](https://create.roblox.com/docs/reference/engine/classes/Players), [R-DATAMODEL-BINDTOCLOSE](https://create.roblox.com/docs/reference/engine/classes/DataModel) |
| 9 | 강화 단계 속성 연동 | verified | [R-RECORDS-ATTRIBUTES](https://create.roblox.com/docs/reference/engine/classes/Instance.md), [R-HUMANOID-MOVEMENT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) |
| 10 | 실습 ② 저장 구현과 재접속 검증 | verified | [R-DATASTORE-BASICS](https://create.roblox.com/docs/cloud-services/data-stores), [R-STUDIO-OUTPUT](https://create.roblox.com/docs/studio/output.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md), [R-RECORDS-ATTRIBUTES](https://create.roblox.com/docs/reference/engine/classes/Instance.md) |
| 11 | 확장 · 전 세계 TOP 10 | verified | [R-DATASTORE-BASICS](https://create.roblox.com/docs/cloud-services/data-stores), [R-ORDERED-DATASTORE](https://create.roblox.com/docs/reference/engine/classes/OrderedDataStore), [R-UI-SURFACEGUI](https://create.roblox.com/docs/ui/in-experience-containers.md), [R-RECORDS-ATTRIBUTES](https://create.roblox.com/docs/reference/engine/classes/Instance.md) |
| 12 | OrderedDataStore | verified | [R-DATASTORE-BASICS](https://create.roblox.com/docs/cloud-services/data-stores), [R-ORDERED-DATASTORE](https://create.roblox.com/docs/reference/engine/classes/OrderedDataStore), [R-DATASTORE-LIMITS](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits) |
| 13 | 완주 기록의 순위 저장 | verified | [R-DATASTORE-BASICS](https://create.roblox.com/docs/cloud-services/data-stores), [R-ORDERED-DATASTORE](https://create.roblox.com/docs/reference/engine/classes/OrderedDataStore), [R-RECORDS-ATTRIBUTES](https://create.roblox.com/docs/reference/engine/classes/Instance.md), [R-LUAU-PCALL](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals) |
| 14 | 순위 조회와 게시판 표시 | verified | [R-ORDERED-DATASTORE](https://create.roblox.com/docs/reference/engine/classes/OrderedDataStore), [R-PAGES-CURRENT](https://create.roblox.com/docs/reference/engine/classes/Pages#GetCurrentPage), [R-USER-INFOS](https://create.roblox.com/docs/reference/engine/classes/UserService#GetUserInfosByUserIdsAsync), [R-DISPLAY-NAME](https://create.roblox.com/docs/reference/engine/classes/Player#DisplayName), [R-UI-LABELS](https://create.roblox.com/docs/ui/labels.md), [R-LUAU-PCALL](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals) |
| 15 | 2인 테스트 실행 방법 | verified | [R-STUDIO-MULTICLIENT](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation) |
| 16 | 2인 멀티플레이 검증 | verified | [R-STUDIO-MULTICLIENT](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation), [R-MULTICLIENT-PLAYERLIST](https://create.roblox.com/docs/players/leaderboards.md), [R-CLIENT-SERVER](https://create.roblox.com/docs/projects/client-server.md) |
| 17 | 저장과 배포 | verified | [R-PLACE-FILE](https://create.roblox.com/docs/projects/place-files.md), [R-PUBLISH-CREATE](https://create.roblox.com/docs/production/publishing/publish-games-and-places#publish-games), [R-PUBLISH-START-PLACE](https://create.roblox.com/docs/projects/configure-games#allow-copying), [R-PUBLISH-VERSION](https://create.roblox.com/docs/projects/version-history), [R-PUBLISH-AUDIENCE](https://create.roblox.com/docs/production/publishing/publish-games-and-places#target-audience), [R-PUBLISH-PLAYTEST](https://create.roblox.com/docs/production/publishing/publish-games-and-places#invite-early-testers), [R-PUBLISH-DETAIL-LINK](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link), [R-PUBLISH-REQUIREMENTS](https://create.roblox.com/docs/production/publishing/publish-games-and-places#release-requirements), [R-PUBLISH-UPDATES](https://create.roblox.com/docs/projects/update-games) |
| 18 | 대시보드 공개와 판매 | curriculum | — |
| 19 | 저장·게시·공개 구분 | verified | [R-PLACE-FILE](https://create.roblox.com/docs/projects/place-files.md), [R-PUBLISH-CREATE](https://create.roblox.com/docs/production/publishing/publish-games-and-places#publish-games), [R-PUBLISH-AUDIENCE](https://create.roblox.com/docs/production/publishing/publish-games-and-places#target-audience), [R-PUBLISH-VERSION](https://create.roblox.com/docs/projects/version-history), [R-PUBLISH-DETAIL-LINK](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link) |
| 20 | 공개 대상과 요건 | verified | [R-PUBLISH-AUDIENCE](https://create.roblox.com/docs/production/publishing/publish-games-and-places#target-audience), [R-PUBLISH-PLAYTEST](https://create.roblox.com/docs/production/publishing/publish-games-and-places#invite-early-testers), [R-PUBLISH-REQUIREMENTS](https://create.roblox.com/docs/production/publishing/publish-games-and-places#release-requirements) |
| 21 | 콘텐츠 등급 설문 | verified | [R-PUBLISH-RATINGS](https://create.roblox.com/docs/production/promotion/content-ratings#generate-ratings), [R-PUBLISH-REQUIREMENTS](https://create.roblox.com/docs/production/publishing/publish-games-and-places#release-requirements) |
| 22 | 게임 소개 화면 꾸미기 | verified | [R-PUBLISH-RATINGS](https://create.roblox.com/docs/production/promotion/content-ratings#generate-ratings), [R-PUBLISH-DETAIL-LINK](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link), [R-PUBLISH-THUMBNAILS](https://create.roblox.com/docs/production/publishing/thumbnails), [R-PUBLISH-START-PLACE](https://create.roblox.com/docs/projects/configure-games#allow-copying) |
| 23 | 패스와 개발자 상품 | verified | [R-MONETIZATION-PASSES](https://create.roblox.com/docs/production/monetization/passes), [R-MONETIZATION-PRODUCTS](https://create.roblox.com/docs/production/monetization/developer-products), [R-MONETIZATION-SALE-SHARE](https://create.roblox.com/docs/get-started/monetization) |
| 24 | 크리에이터 보상과 DevEx | verified | [R-CREATOR-REWARDS](https://create.roblox.com/docs/creator-rewards), [R-DEVEX-PROGRAM](https://en.help.roblox.com/hc/en-us/articles/203314100-Developer-Exchange-DevEx-Overview-How-to-Submit-Requirements), [R-DEVEX-EARNED-ROBUX](https://en.help.roblox.com/hc/en-us/articles/27984458742676-Earned-Robux-Earned-Robux-Balance-and-DevEx-Rates) |
| 25 | 스프링 패스 준비 | verified | [R-MONETIZATION-PASSES](https://create.roblox.com/docs/production/monetization/passes), [R-PROXIMITY-PROMPT](https://create.roblox.com/docs/ui/proximity-prompts.md) |
| 26 | 패스 확인과 지급 | verified | [R-MONETIZATION-PASSES](https://create.roblox.com/docs/production/monetization/passes), [R-RECORDS-ATTRIBUTES](https://create.roblox.com/docs/reference/engine/classes/Instance.md), [R-LUAU-PCALL](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals) |
| 27 | 스프링 구매 창 | verified | [R-MONETIZATION-PASSES](https://create.roblox.com/docs/production/monetization/passes), [R-PROXIMITY-PROMPT](https://create.roblox.com/docs/ui/proximity-prompts.md), [R-PROXIMITY-PROMPT-CLASS](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md), [R-CLIENT-SERVER-VALIDATION](https://create.roblox.com/docs/scripting/security/client-server-boundary.md) |
| 28 | 팔에 끼우는 스프링 | verified | [R-ACCESSORY](https://create.roblox.com/docs/reference/engine/classes/Accessory.md), [R-HUMANOID-ADDACCESSORY](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md), [R-ACCESSORY-POINTS](https://create.roblox.com/docs/avatar/rigid-accessories/specifications.md), [R-CLIENT-SERVER](https://create.roblox.com/docs/projects/client-server.md) |
| 29 | 핫바로 착용·해제 | verified | [R-TOOL-HOTBAR](https://create.roblox.com/docs/reference/engine/classes/Tool.md), [R-HUMANOID-EQUIP](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md), [R-PROXIMITY-PROMPT-CLASS](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) |
| 30 | 착용 중 최대 능력치 | verified | [R-HUMANOID-MOVEMENT](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md), [R-CHILD-EVENTS](https://create.roblox.com/docs/reference/engine/classes/Instance.md), [R-RECORDS-ATTRIBUTES](https://create.roblox.com/docs/reference/engine/classes/Instance.md) |
| 31 | 게임 속 광고판 | verified | [R-ADS-IMMERSIVE](https://create.roblox.com/docs/production/monetization/immersive-ads.md) |
| 32 | 보상형 영상 광고 | verified | [R-ADS-REWARDED](https://create.roblox.com/docs/production/promotion/rewarded-video-ads.md) |
| 33 | 공정한 판매 상품 설계 | verified | [R-MONETIZATION-GUIDELINES](https://create.roblox.com/docs/production/monetization#guidelines), [R-MONETIZATION-PASSES](https://create.roblox.com/docs/production/monetization/passes) |
| 34 | 분석·운영·홍보와 2단계 | curriculum | — |
| 35 | 공개 후 운영 질문 | verified | [R-ANALYTICS-HOME](https://create.roblox.com/docs/production/analytics), [R-ANALYTICS-DASHBOARD](https://create.roblox.com/docs/production/analytics/analytics-dashboard), [R-ANALYTICS-ACQUISITION](https://create.roblox.com/docs/production/analytics/acquisition), [R-ANALYTICS-RETENTION](https://create.roblox.com/docs/production/analytics/retention), [R-ANALYTICS-SALES-METRICS](https://create.roblox.com/docs/production/analytics/monetization), [R-ANALYTICS-ERROR-REPORT](https://create.roblox.com/docs/production/analytics/error-report) |
| 36 | 핵심 지표 읽기 | verified | [R-ANALYTICS-DASHBOARD](https://create.roblox.com/docs/production/analytics/analytics-dashboard), [R-ANALYTICS-ACQUISITION](https://create.roblox.com/docs/production/analytics/acquisition), [R-ANALYTICS-RETENTION](https://create.roblox.com/docs/production/analytics/retention), [R-ANALYTICS-SALES-METRICS](https://create.roblox.com/docs/production/analytics/monetization), [R-ANALYTICS-ERROR-REPORT](https://create.roblox.com/docs/production/analytics/error-report) |
| 37 | 퍼널 이벤트 붙이기 | verified | [R-ANALYTICS-FUNNEL](https://create.roblox.com/docs/production/analytics/funnel-events), [R-ANALYTICS-FUNNEL-API](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService.md) |
| 38 | 이벤트 수집 확인 | verified | [R-ANALYTICS-EVENT-CHECK](https://create.roblox.com/docs/production/analytics/event-types.md), [R-ANALYTICS-FUNNEL](https://create.roblox.com/docs/production/analytics/funnel-events) |
| 39 | 지표로 개선점 찾기 | verified | [R-ANALYTICS-FUNNEL](https://create.roblox.com/docs/production/analytics/funnel-events), [R-ANALYTICS-RETENTION](https://create.roblox.com/docs/production/analytics/retention) |
| 40 | 새 버전과 서버 재시작 | verified | [R-PUBLISH-VERSION](https://create.roblox.com/docs/projects/version-history), [R-PUBLISH-UPDATES](https://create.roblox.com/docs/projects/update-games) |
| 41 | 이벤트와 업데이트 공지 | verified | [R-EXPERIENCE-EVENTS](https://create.roblox.com/docs/production/promotion/experience-events) |
| 42 | 홈 추천과 썸네일 | verified | [R-HOME-DISCOVERY](https://create.roblox.com/docs/discovery), [R-PUBLISH-THUMBNAILS](https://create.roblox.com/docs/production/publishing/thumbnails) |
| 43 | 광고와 외부 홍보 | verified | [R-ADS-MANAGER](https://create.roblox.com/docs/production/promotion/ads-manager), [R-ANALYTICS-ACQUISITION](https://create.roblox.com/docs/production/analytics/acquisition), [R-SOCIAL-LINKS-HELP](https://en.help.roblox.com/hc/en-us/articles/360000910966-Social-Media-Links-for-Experiences-Communities), [R-HOME-DISCOVERY](https://create.roblox.com/docs/discovery), [R-PUBLISH-DETAIL-LINK](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link) |
| 44 | 친구 초대 버튼 | verified | [R-INVITE-PROMPT](https://create.roblox.com/docs/production/promotion/invite-prompts.md) |
| 45 | 친구 초대 보상 | verified | [R-REFERRAL](https://create.roblox.com/docs/production/promotion/referral-system.md), [R-DATASTORE-UPDATEASYNC](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore.md) |

## R-ACCESSORY · Accessory
확인일: 2026-12-11 / 확인 범위: Description

Accessory는 캐릭터가 착용하는 항목이며 Handle 안에 Attachment를 둔다. 캐릭터 신체의 Attachment와 이름이 같으면 서로 결합한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Accessory.md)

## R-ACCESSORY-POINTS · Rigid accessory specifications
확인일: 2026-12-11 / 확인 범위: Attachment points

Shoulder 액세서리가 쓸 수 있는 부착점에 RightShoulderAttachment가 있다.

[공식 문서](https://create.roblox.com/docs/avatar/rigid-accessories/specifications.md)

## R-ADS-IMMERSIVE · Immersive ads
확인일: 2026-12-11 / 확인 범위: Insert ad units / Billboards / Publisher eligibility

Block Part(8×4.5~32×18 studs)에 AdGui를 추가하고 Face를 지정하며 EnableVideoAds로 영상 광고를 허용한다. 송출에는 공개 게임, 13세 이상, 본인 인증·2단계 인증, 승인된 설문, 월 순 방문자 2,000명 등이 필요하며 송출은 보장되지 않는다.

[공식 문서](https://create.roblox.com/docs/production/monetization/immersive-ads.md)

## R-ADS-MANAGER · Ads Manager & Sponsored Experiences
확인일: 2026-12-11 / 확인 범위: Ad campaign components / Create an ad campaign / Advanced join options / Reporting table

현재 목표는 Plays, 제한된 Earnings, Qualify for Kids and Select다. 광고 소재는 16:9로 표시되며 캠페인당 최대 열 개가 균등 배포된다고 안내한다. 공식 리포트 화면과 선택 LaunchData 예제가 있다. 실제 캠페인은 만들거나 집행하지 않았다.

[공식 문서](https://create.roblox.com/docs/production/promotion/ads-manager)

## R-ADS-REWARDED · Rewarded video ads
확인일: 2026-12-11 / 확인 범위: Implement rewarded video ads / Video ad setup / Eligibility requirements

보상은 개발자 상품이다. Monetization > Ads > Settings에서 Serving enabled를 켜고 클라이언트의 가용성 확인, 서버의 ShowRewardedVideoAdAsync, ProcessReceipt 지급으로 구현한다. 시청 강요·Robux·무작위 보상은 금지되며 월 순 방문자 2,000명 등의 자격이 있다.

[공식 문서](https://create.roblox.com/docs/production/promotion/rewarded-video-ads.md)

## R-ANALYTICS-ACQUISITION · Acquisition
확인일: 2026-12-11 / 확인 범위: Acquisition sources / Acquisition attribution

신규 이용자가 어느 경로에서 발견하고 플레이했는지 읽는다. 소스별 퍼널 캡처를 활용할 수 있다.

[공식 문서](https://create.roblox.com/docs/production/analytics/acquisition)

## R-ANALYTICS-DASHBOARD · Analytics dashboard
확인일: 2026-12-11 / 확인 범위: Set up analytics dashboard / Explore / Benchmarking

전체 KPI 접근 자격은 공식 문서의 일일 활성 사용자 10명 초과와 플레이 시간 10시간 기준을 7일 연속 충족하는 게임이다. 오너 계정의 이메일 인증·2단계 인증과 활성화 절차도 필요하다. Explore와 재방문 비교 그래프가 있으며, 자체 수업 데이터의 수집·확인과는 별개다.

[공식 문서](https://create.roblox.com/docs/production/analytics/analytics-dashboard)

## R-ANALYTICS-ERROR-REPORT · Error Report
확인일: 2026-12-11 / 확인 범위: Monitor errors and warnings / View the stack trace

오류·경고의 시계열 그래프와 오류 목록 화면을 제공한다. 기간·장소·심각도·플랫폼·OS 등으로 좁히고 스택 추적을 열어 문제를 살필 수 있다. Error Report를 Analytics의 공식 네 번째 KPI 탭이라고 설명하지 않는다.

[공식 문서](https://create.roblox.com/docs/production/analytics/error-report)

## R-ANALYTICS-EVENT-CHECK · Event types
확인일: 2026-12-11 / 확인 범위: Validate your event tracking

퍼널 차트는 보통 24시간 뒤 나타난다. Analytics의 Funnel 페이지에서 View Events를 누르면 거의 실시간의 최근 이벤트 목록을 보고 새로고침할 수 있다.

[공식 문서](https://create.roblox.com/docs/production/analytics/event-types.md)

## R-ANALYTICS-FUNNEL · Funnel events
확인일: 2026-12-11 / 확인 범위: Track one-time funnels / Use funnels to grow your game

단계별 이탈을 읽는 Plant Game 차트와 한 번만 일어나는 퍼널 이벤트 서버 예제가 있다. 실습 사례의 이탈 원인을 차트 한 장으로 단정하지 않는다.

[공식 문서](https://create.roblox.com/docs/production/analytics/funnel-events)

## R-ANALYTICS-FUNNEL-API · AnalyticsService
확인일: 2026-12-11 / 확인 범위: LogOnboardingFunnelStepEvent

서명은 (player, step, stepName, customFields?)이며 단계는 1~100이고 건너뛴 중간 단계는 완료로 간주한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService.md)

## R-ANALYTICS-HOME · Analytics
확인일: 2026-12-11 / 확인 범위: Analytics Home / Monitor games / Grow your game with analytics

게임 목록과 통계 예시가 있다. 유입·재방문·결제·오류는 이 강의의 비교 질문이며 공식 대시보드 네 탭 명칭은 아니다.

[공식 문서](https://create.roblox.com/docs/production/analytics)

## R-ANALYTICS-RETENTION · Retention
확인일: 2026-12-11 / 확인 범위: View retention metrics / Understand your new user cohorts / Improve day 1 retention

재방문 차트의 기준일은 최초 플레이 날짜다. 관측일이 충분히 지나지 않으면 7일·30일 자료가 비어 있을 수 있다. 공식 비교 그래프와 첫 이용 경험 개선 가이드를 읽었다.

[공식 문서](https://create.roblox.com/docs/production/analytics/retention)

## R-ANALYTICS-SALES-METRICS · Monetization analytics
확인일: 2026-12-11 / 확인 범위: View monetization metrics / Improve payer conversion rate / Improve average revenue per paying user

결제 전환율과 결제자당 평균 수익을 구분한다. 전체 유입 또는 모든 이용자를 분모로 둔 지표로 바꾸어 설명하지 않는다.

[공식 문서](https://create.roblox.com/docs/production/analytics/monetization)

## R-CHILD-EVENTS · Instance
확인일: 2026-12-11 / 확인 범위: Event: ChildAdded / Event: ChildRemoved

ChildAdded는 객체가 이 Instance의 자식이 된 뒤, ChildRemoved는 자식이 빠진 뒤 발생한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Instance.md)

## R-CLIENT-SERVER · Client-server runtime
확인일: 2026-12-09 / 확인 범위: Server / Client / Replication

Roblox 게임은 기본 멀티플레이 클라이언트–서버 모델로 동작한다. 서버가 게임 상태의 최종 권한을 가지며 복제(Replication)로 모든 클라이언트를 동기화하고, 클라이언트는 3D 월드 렌더링·로컬 UI·입력과 로컬 스크립트를 실행한다.

[공식 문서](https://create.roblox.com/docs/projects/client-server.md)

## R-CLIENT-SERVER-VALIDATION · Securing the client-server boundary
확인일: 2026-12-02 / 확인 범위: Validating remote inputs / Context/permission validation

서버는 클라이언트 입력을 사용하기 전에 검증한다. 보상이나 진행 상태에 영향을 주는 요청의 검증이 필요한 이유를 설명하는 데 사용하며, 시간·보상 규칙은 수업 구현을 따른다.

[공식 문서](https://create.roblox.com/docs/scripting/security/client-server-boundary.md)

## R-CREATOR-REWARDS · Creator Rewards
확인일: 2026-12-11 / 확인 범위: Daily Engagement Rewards / Audience Expansion Rewards / Access reward data

일일 참여 보상과 신규·복귀 유입 보상은 서로 다른 조건을 따른다. 10분 플레이만으로 지급을 보장하지 않는다. 경험별 Creator Rewards와 공유 링크 통계를 확인하는 공식 화면이 있다.

[공식 문서](https://create.roblox.com/docs/creator-rewards)

## R-DATAMODEL-BINDTOCLOSE · DataModel
확인일: 2026-12-09 / 확인 범위: Methods: BindToClose

game:BindToClose(callback)은 게임 서버가 종료되기 직전에 실행할 정리 함수를 등록해 최대 약 30초 유예 시간 동안 남은 플레이어 데이터 저장을 마무리할 수 있게 한다. Studio 테스트 시 RunService:IsStudio() 분기를 함께 고려한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/DataModel)

## R-DATASTORE-BASICS · Data Stores
확인일: 2026-12-09 / 확인 범위: Enable Studio Access / Accessing a Data Store / Reading and Writing Data / Best Practices

DataStoreService는 서버 스크립트에서 Key-Value 형태로 플레이어 데이터를 클라우드에 영구 저장한다. Studio 테스트에는 게임이 클라우드에 게시되어 있고 Experience Settings > Security의 Enable Studio Access to API Services가 켜져 있어야 하며, 라이브 데이터 오염을 막기 위해 테스트 장소 분리를 권장한다.

[공식 문서](https://create.roblox.com/docs/cloud-services/data-stores)

## R-DATASTORE-LIMITS · Data store error codes and limits
확인일: 2026-12-11 / 확인 범위: Error codes — PageSizeGreater / PageSizeLesser

OrderedDataStore의 페이지 크기는 최소 1, 최대 100이다.

[공식 문서](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits)

## R-DATASTORE-UPDATEASYNC · GlobalDataStore
확인일: 2026-12-11 / 확인 범위: UpdateAsync

UpdateAsync는 쓰기 전에 현재 값을 읽어 변환 함수에 전달하므로 여러 서버의 갱신에 SetAsync보다 안전하다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore.md)

## R-DEVEX-EARNED-ROBUX · Earned Robux, Earned Robux Balance and DevEx Rates
확인일: 2026-12-11 / 확인 범위: What is Earned Robux?

직접 구매한 Robux와 기프트 카드 사용으로 받은 Robux는 DevEx에 적격하지 않다. 추정 Earned Robux 잔액과 실제 승인 결과는 구분한다. 환율은 수업에 제시하지 않는다.

[공식 문서](https://en.help.roblox.com/hc/en-us/articles/27984458742676-Earned-Robux-Earned-Robux-Balance-and-DevEx-Rates)

## R-DEVEX-PROGRAM · Developer Exchange (DevEx) Overview, How to Submit, Requirements
확인일: 2026-12-11 / 확인 범위: Overview / DevEx Eligibility Requirements

DevEx는 자격을 충족한 크리에이터가 적격 Earned Robux를 실제 통화로 교환하는 프로그램이다. 신청 자격과 심사를 구분한다. 수업에서 환율이나 수익을 약속하지 않는다.

[공식 문서](https://en.help.roblox.com/hc/en-us/articles/203314100-Developer-Exchange-DevEx-Overview-How-to-Submit-Requirements)

## R-DISPLAY-NAME · Player — DisplayName
확인일: 2026-12-11 / 확인 범위: DisplayName / Usage Notes

DisplayName은 다른 사람에게 보이는 이름이며 고유하지 않아 같은 서버의 두 플레이어가 같은 이름을 쓸 수 있다. 플레이어를 고유하게 식별할 때는 UserId를 사용한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Player#DisplayName)

## R-EXPERIENCE-EVENTS · Experience Events & Updates
확인일: 2026-12-11 / 확인 범위: Create events / Experience detail page / Group page / Stream/push notifications / Announce experience updates

Engagement → Events & Updates에 이벤트 목록 화면이 있다. 플레이어는 예정 이벤트에 Notify Me를 선택할 수 있다. 알림을 신청한 사람의 동작과 별도 업데이트 공지 경로를 구분한다. 입장 이벤트 ID를 읽는 GetJoinData 예제는 선택 자료다. 그룹에서 만든 이벤트는 그룹 Events 탭에서도 확인 가능하다.

[공식 문서](https://create.roblox.com/docs/production/promotion/experience-events)

## R-HOME-DISCOVERY · Discovery & Home Recommendations
확인일: 2026-12-11 / 확인 범위: How recommendation works / Key signals / Issues that limit exposure

홈 추천은 후보 선택과 순위 결정으로 나뉜다. 공식 도식과 행동 신호 표가 있다. 홈 추천 노출에 커스텀 썸네일이 필요하며 기본 썸네일만으로는 대상이 되지 않는다. 화면 비율과 개인화 조작은 별도 Thumbnails 가이드를 따른다.

[공식 문서](https://create.roblox.com/docs/discovery)

## R-HUMANOID-ADDACCESSORY · Humanoid
확인일: 2026-12-11 / 확인 범위: Method: Humanoid:AddAccessory

AddAccessory는 Handle의 Attachment와 이름이 같은 캐릭터 Attachment를 찾아 Handle을 그 부위에 연결하고 두 Attachment의 위치를 일치시킨다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md)

## R-HUMANOID-EQUIP · Humanoid
확인일: 2026-12-11 / 확인 범위: Method: Humanoid:EquipTool

EquipTool은 지정한 Tool을 장착시키며 먼저 장착 중인 도구를 모두 해제한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md)

## R-HUMANOID-MOVEMENT · Humanoid
확인일: 2026-12-09 / 확인 범위: Properties: WalkSpeed / UseJumpPower / JumpHeight

Humanoid.WalkSpeed(기본 16 studs/s)는 이동 속도를 제어하며, UseJumpPower=false로 설정하면 JumpPower 대신 JumpHeight(기본 7.2 studs)로 정확한 점프 높이를 제어한다. 캐릭터 재생성 시 새 Humanoid가 생성되므로 CharacterAdded에서 강화 수치를 다시 적용해야 한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md)

## R-INVITE-PROMPT · Player invite prompts
확인일: 2026-12-11 / 확인 범위: Prompt an invite

CanSendGameInviteAsync를 pcall로 확인한 뒤 PromptGameInvite로 초대 창을 연다.

[공식 문서](https://create.roblox.com/docs/production/promotion/invite-prompts.md)

## R-LUAU-PCALL · Lua Globals — pcall
확인일: 2026-12-09 / 확인 범위: pcall

pcall(f, ...)은 함수를 보호 모드에서 호출해 (성공 여부 boolean, 반환값 또는 오류 메시지)를 돌려준다. DataStoreService의 GetAsync·SetAsync 같은 네트워크 호출을 pcall로 감싸면 일시적 장애 시 스크립트 전체가 중단되는 것을 막을 수 있다.

[공식 문서](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals)

## R-MONETIZATION-GUIDELINES · Monetization guidelines
확인일: 2026-12-11 / 확인 범위: Guidelines / Presenting products

상품의 안내는 투명하고 정직해야 하며 이용자에게 구매 압박을 주는 표현을 구분한다. 타워 예시의 무료 완주와 꾸미기 상품 원칙은 수업 설계다.

[공식 문서](https://create.roblox.com/docs/production/monetization#guidelines)

## R-MONETIZATION-PASSES · Passes
확인일: 2026-12-11 / 확인 범위: Create a pass / Get the pass ID / Sell a pass / Assign pass privileges

패스는 한 번 구매하는 혜택이다. 대시보드의 Copy Asset ID 화면, 구매 창 호출과 서버 혜택 지급 예제가 있다. 지속 소유와 무료 체험 등 구매 창 종료의 의미는 구분한다. 일반 수익 분배는 별도 문서를 따른다.

[공식 문서](https://create.roblox.com/docs/production/monetization/passes)

## R-MONETIZATION-PRODUCTS · Developer Products
확인일: 2026-12-11 / 확인 범위: Create a developer product / Get the developer product ID / Handle a developer product purchase

개발자 상품은 반복 구매할 수 있다. 상품 ID 복사와 실제 구매 창 예시, 서버 ProcessReceipt 샘플이 있다. PromptProductPurchaseFinished를 실제 구매 처리로 쓰지 않는다. 공식 코드와 수업 프로젝트 실행 검증은 별개다.

[공식 문서](https://create.roblox.com/docs/production/monetization/developer-products)

## R-MONETIZATION-SALE-SHARE · How do I make money?
확인일: 2026-12-11 / 확인 범위: In-app purchases

반복 구매 상품과 일회 구매 패스를 구분하고, 인앱 상품 일반 수익 분배와 DevEx가 별개라고 안내한다. 다른 판매 채널·제휴·라이선스의 분배율로 확대하지 않는다.

[공식 문서](https://create.roblox.com/docs/get-started/monetization)

## R-MULTICLIENT-PLAYERLIST · Leaderboards
확인일: 2026-12-02 / 확인 범위: Leaderboard views / Manage session leaderboards with leaderstats / Update stats

기본 PlayerList의 Here는 현재 서버의 leaderstats 값을 보여 준다. 값 객체의 Value를 바꾸어 통계를 갱신하며, Friends와 Global의 영구 순위에는 별도의 등록된 저장소가 필요하다. 수업의 코스별 시간 목록은 제공 HUD가 별도로 표시한다.

[공식 문서](https://create.roblox.com/docs/players/leaderboards.md)

## R-ORDERED-DATASTORE · OrderedDataStore
확인일: 2026-12-11 / 확인 범위: Description / OrderedDataStore Basics / GetSortedAsync

OrderedDataStore는 GlobalDataStore 계열이며 저장 값은 정수여야 한다. 버전 관리와 메타데이터를 지원하지 않는다. GetSortedAsync는 정렬된 항목을 DataStorePages로 반환하며, 첫 인수가 false이면 높은 값부터 정렬하고 두 번째 인수 pagesize는 한 페이지의 항목 수로 기본값은 50, 최대값은 100이다. 해당 페이지가 반드시 그 수만큼 채워지는 것은 아니다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/OrderedDataStore)

## R-PAGES-CURRENT · Pages — GetCurrentPage
확인일: 2026-12-11 / 확인 범위: GetCurrentPage

GetCurrentPage()는 현재 페이지의 항목 배열을 반환한다. 이 예제는 GetSortedAsync로 결과를 받은 직후 호출하므로 첫 페이지의 항목만 읽는다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Pages#GetCurrentPage)

## R-PLACE-FILE · Place files
확인일: 2026-12-11 / 확인 범위: 도입부: 클라우드 저장·게시 / 로컬 사본 내보내기 / .rbxl 형식

File 메뉴에서 Roblox에 저장하거나 게시하면 장소 데이터가 Roblox 서버에 업로드된다. File 메뉴의 Save to File 또는 Download a Copy로 로컬 사본을 만들 수 있다. .rbxl은 바이너리 장소 파일이다.

[공식 문서](https://create.roblox.com/docs/projects/place-files.md)

## R-PLAYERS-LIFECYCLE · Players
확인일: 2026-12-09 / 확인 범위: Events: PlayerAdded / PlayerRemoving · Player.UserId

Players.PlayerAdded는 플레이어 입장 시, Players.PlayerRemoving은 퇴장 직전 발생한다. 닉네임은 바뀔 수 있으므로 플레이어 영구 저장 키에는 변하지 않는 고유 정수 Player.UserId를 사용한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Players)

## R-PROXIMITY-PROMPT · Proximity prompts
확인일: 2026-12-11 / 확인 범위: Create proximity prompts / Customize proximity prompts

ProximityPrompt를 Part·Model·Attachment의 자식으로 추가한다. ObjectText·ActionText·RequiresLineOfSight를 설정할 수 있고 사용자가 키를 누르면 Triggered가 발생한다.

[공식 문서](https://create.roblox.com/docs/ui/proximity-prompts.md)

## R-PROXIMITY-PROMPT-CLASS · ProximityPrompt
확인일: 2026-12-11 / 확인 범위: Property: KeyboardKeyCode / ActionText · Event: Triggered

KeyboardKeyCode의 기본값은 E다. ActionText는 사용자에게 보이는 행동 문구이며 Triggered는 프롬프트를 누른 Player를 전달한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md)

## R-PUBLISH-AUDIENCE · Create and publish games and places
확인일: 2026-12-11 / 확인 범위: Release games / Target audience

Creator Dashboard에서 게임을 선택하고 Publish settings → Manage Audience → Manage access에서 접근 범위를 설정한 뒤 Save Changes를 누른다. Playtest의 Early testers 범위는 항상 적용되며, Playtesters를 켜면 Playtest 권한이 있는 계정도 들어갈 수 있다. Public은 별도이며 연령·지역 제한이 적용될 수 있다.

[공식 문서](https://create.roblox.com/docs/production/publishing/publish-games-and-places#target-audience)

## R-PUBLISH-CREATE · Create and publish games and places
확인일: 2026-12-11 / 확인 범위: Publish games / Game details

첫 File → Publish에서 이름·장르·설명 등을 입력하고 Save하면 클라우드에 게시된다. 새 게임의 기본 접근 범위는 제작자·Edit 권한 및 해당 그룹 역할이며, 공개는 다른 절차다. 공식 Games-Details.png와 Publish.png는 게시 입력 화면 참고용이다.

[공식 문서](https://create.roblox.com/docs/production/publishing/publish-games-and-places#publish-games)

## R-PUBLISH-DETAIL-LINK · Configure games and places
확인일: 2026-12-11 / 확인 범위: Copy landing page link: Creator Dashboard

게시 후 Creator Dashboard 게임 타일의 ⋯ → Copy URL로 상세 페이지 주소를 얻는다. 상세 페이지에 Play 버튼이 있으며 계정의 실제 플레이 가능 범위는 게임의 접근 설정을 따른다.

[공식 문서](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link)

## R-PUBLISH-PLAYTEST · Create and publish games and places
확인일: 2026-12-11 / 확인 범위: Invite early testers / Target audience의 Playtest

Studio에서 File → Invite early testers로 플랫폼 조건에 맞는 친구를 테스트에 초대할 수 있다. 친구 관계, 연령 확인, 콘텐츠 제한이 적용될 수 있다. 일반 공개 요건과 별도로 준비된 테스트 계정의 접근 범위를 확인한다.

[공식 문서](https://create.roblox.com/docs/production/publishing/publish-games-and-places#invite-early-testers)

## R-PUBLISH-RATINGS · Content ratings
확인일: 2026-12-11 / 확인 범위: International Age Rating Coalition / Generate ratings / Questionnaire categories

Publish settings → Content ratings에서 안내에 따라 설문과 Preview를 확인한다. 게임에서 만날 수 있는 가장 높은 콘텐츠 수준을 기준으로 답하고, Roblox 등급과 IARC 지역 등급을 나누어 읽는다. Roblox Kids·Select의 검토자 사전 입력·수락 경로와 최초 16세 이상 공개 질문은 별도로 취급한다.

[공식 문서](https://create.roblox.com/docs/production/promotion/content-ratings#generate-ratings)

## R-PUBLISH-REQUIREMENTS · Create and publish games and places
확인일: 2026-12-11 / 확인 범위: Release requirements

16세 이상 및 Trusted Friends 공개에는 정상 상태의 생성 2일 이상 계정, 연령 확인과 콘텐츠 관련 응답이 필요하다. 전 연령 공개에는 추가 인증·2단계 인증·구독 또는 수수료 선택·평가·전체 설문 요건이 적용된다. 첫 공개, 공개된 게임의 업데이트 및 대상 변경에 적용되는 공개 요건만 설명에 쓴다.

[공식 문서](https://create.roblox.com/docs/production/publishing/publish-games-and-places#release-requirements)

## R-PUBLISH-START-PLACE · Configure games and places — Identify the start place
확인일: 2026-12-11 / 확인 범위: Allow copying, steps 1–4: start place marker

Creator Dashboard에서 게임을 고른 뒤 Configurations → Places로 들어가면 별 아이콘이 있는 장소가 시작 장소다. 수업에서는 게시 대상을 식별하는 데만 이 절을 사용하며 복사 권한은 변경하지 않는다.

[공식 문서](https://create.roblox.com/docs/projects/configure-games#allow-copying)

## R-PUBLISH-THUMBNAILS · Thumbnails
확인일: 2026-12-11 / 확인 범위: Manage thumbnails / Images / Home page personalization

대시보드의 Thumbnails 및 Home Page 화면이 포함된다. 올릴 이미지는 16:9이며 권장 해상도는 1920×1080이다. 개인화는 활성 썸네일이 두 개 이상일 때 시작한다.

[공식 문서](https://create.roblox.com/docs/production/publishing/thumbnails)

## R-PUBLISH-UPDATES · Release game updates
확인일: 2026-12-11 / 확인 범위: Introduction / Restart servers / Notifications on servers

새 버전을 게시해도 현재 이용자가 즉시 옮겨지지 않는다. Configurations → Server management → Restart Servers에서 장소를 선택하고 구버전만 재시작하거나 재시작을 늦출 수 있다. 대상 이용자는 최신 버전 서버로 이동하지만 일시 재접속 가능성이 있어 무중단을 보장하지 않는다. 15장에서는 게시 확인에만 쓴다.

[공식 문서](https://create.roblox.com/docs/projects/update-games)

## R-PUBLISH-VERSION · Version History
확인일: 2026-12-11 / 확인 범위: Version History / Publish with version notes / Through the Creator Dashboard

이전 버전 복원은 자동 게시가 아니며, 공개 버전을 바꾸려면 별도 게시가 필요하다. Version History는 장소의 저장·게시 버전을 구분해 볼 수 있으며 시간 범위나 게시 여부로 필터링할 수 있다. Studio의 File → Publish에서 게시 버전 이름을 입력하며, Creator Dashboard에서는 Creations에서 게임을 선택한 뒤 Configurations → Places → 해당 장소 → Version History로 기록을 연다.

[공식 문서](https://create.roblox.com/docs/projects/version-history)

## R-RECORDS-ATTRIBUTES · Instance
확인일: 2026-12-02 / 확인 범위: Methods: Instance:GetAttribute / Instance:SetAttribute

GetAttribute는 이름으로 속성값을 읽고 SetAttribute는 해당 값을 설정한다. State.Sync는 플레이어의 BestA와 BestB를 설정하며 JumpUpClient는 현재 탭의 값을 읽는다. 0은 이 게임의 초기값이다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Instance.md)

## R-REFERRAL · Friend referral system
확인일: 2026-12-11 / 확인 범위: Set up a referral event / Create a reward banner / Prevent referral system abuse

Player:GetJoinData().ReferredByPlayerId로 초대자를 확인한다. 일회 보상 기록을 권장하며 Engagement > Referral Rewards에서 보상 배너를 게시한다.

[공식 문서](https://create.roblox.com/docs/production/promotion/referral-system.md)

## R-SOCIAL-LINKS-HELP · Social Media Links for Experiences & Communities
확인일: 2026-12-11 / 확인 범위: Who’s Eligible / Where to Update

경험과 커뮤니티의 소셜 링크는 지정된 설정에서 관리한다. 연령 확인 16세 이상 및 지역 조건으로 노출되는 이용자가 제한된다. 게임 안에서 직접 공유하는 링크로 가르치지 않는다.

[공식 문서](https://en.help.roblox.com/hc/en-us/articles/360000910966-Social-Media-Links-for-Experiences-Communities)

## R-STUDIO-MULTICLIENT · Studio testing modes
확인일: 2026-12-11 / 확인 범위: Multi-client simulation

실행 조작은 Studio 상단 왼쪽(mezzanine)에 있다. 드롭다운에서 Server & Clients를 고르고 클라이언트 수(최대 8)를 정한 뒤 Play 또는 F7을 누르면 서버 한 개와 지정한 클라이언트 세션이 실행된다. 아무 세션에서나 End Session을 누르면 서버와 모든 클라이언트가 닫힌다. 그림은 Mezzanine-Testing-Controls, -Mode-Server-Clients, -End-Session.png의 왼쪽 조작부를 발췌했다.

[공식 문서](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation)

## R-STUDIO-OUTPUT · Output window
확인일: 2026-12-02 / 확인 범위: 소개 / Toolbar

Window 메뉴와 Script 탭에서 Output을 열 수 있다. 스크립트 오류와 print 호출의 출력이 보인다.

[공식 문서](https://create.roblox.com/docs/studio/output.md)

## R-TEST-MODE · Studio testing modes
확인일: 2026-12-01 / 확인 범위: Playtesting: Test, Play, Stop / Toggle client/server: Client Mode

Test를 고른 뒤 Play를 누르면 아바타가 등장한다. Stop은 시뮬레이션을 끝내고 편집 상태로 복귀한다. 첫 테스트의 도구 화면은 공식 문서의 Mezzanine-Testing-Mode-Test.png를 그대로 사용해 Test와 Play 위치를 보여준다.

[공식 문서](https://create.roblox.com/docs/studio/testing-modes.md)

## R-TOOL-HOTBAR · Tool
확인일: 2026-12-11 / 확인 범위: Description / Property: RequiresHandle / Event: Equipped · Unequipped

Backpack의 도구는 화면 아래 아이콘으로 보이고 장착하면 캐릭터로 옮겨진다. RequiresHandle이 false면 Handle이 없어도 된다. Equipped는 장착할 때, Unequipped는 Backpack에 넣을 때 발생한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Tool.md)

## R-UI-LABELS · Text & image labels
확인일: 2026-12-09 / 확인 범위: Create labels on the screen / Create labels on part faces / Adjust ImageLabel properties

TextLabel은 스타일 가능한 텍스트를, ImageLabel은 업로드된 이미지 에셋을 ScreenGui 또는 SurfaceGui에 표시한다. BackgroundTransparency=1로 이미지 배경 사각형을 숨길 수 있다.

[공식 문서](https://create.roblox.com/docs/ui/labels.md)

## R-UI-SURFACEGUI · In-game UI containers
확인일: 2026-12-11 / 확인 범위: Surface UI (Face, Size, Warning) / Billboard UI

SurfaceGui는 3D BasePart의 지정 면(Face)에 UI를 평면 표시하고, BillboardGui는 3D 공간에서 항상 카메라를 바라보는 UI를 표시한다. SurfaceGui 안의 버튼 같은 대화형 UI는 플레이어의 PlayerGui 안에 있을 때만 입력을 받는다.

[공식 문서](https://create.roblox.com/docs/ui/in-experience-containers.md)

## R-USER-INFOS · UserService — GetUserInfosByUserIdsAsync
확인일: 2026-12-11 / 확인 범위: GetUserInfosByUserIdsAsync

GetUserInfosByUserIdsAsync는 사용자 ID 배열을 받아 사용자 정보 배열을 반환하며 순서가 입력과 다를 수 있어 Id로 대조한다. 유효하지 않은 ID는 결과에서 빠질 수 있다. 표시 이름이 없으면 DisplayName에 계정 이름이 들어가고, 이름은 바뀔 수 있다. 외부 웹 요청이라 대기하고 실패할 수 있으므로 pcall로 감싸며, 분당 250개 결과 제한이 있다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/UserService#GetUserInfosByUserIdsAsync)
