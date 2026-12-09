# 1회차 1교시 강사 노트

15:00~15:50 · 강의 50분 (1교시 맥락·공식 출처 포함) · [강의 슬라이드](../index.html)

## [2장](../index.html#/2) · 강사 소개

[맥락] 4일간 로블록스 개발을 함께할 강사 오현석(Jeff)의 현업 경력과 실제 제작·운영 중인 로블록스 게임 포트폴리오를 소개합니다.

15:00~15:02 · 강사 인사 및 소개. 강사 오현석(Jeff)은 현재 아주대학교 디지털미디어학과 겸임교수이자 (주)트리플엔게임즈 대표로서 다양한 로블록스 게임을 직접 개발·운영하고 있으며, 이전에는 원밀리언 CTO, 우아한형제들·스노우 시니어 엔지니어로 현업 서비스를 구축해 왔다. 왼쪽의 8개 작품(Tomato Splatter, Enchant a Weapon, Hunt a Slime, ASMR UGC Town, Loppy ASMR Tower, Archer Simulator, Tower Flood Race, Free UGC RNG)처럼 실제 라이브 게임을 만든 경험을 바탕으로 4일간 실전 중심의 개발 흐름을 안내한다.

이미지 출처: 강사 제공 · (주)트리플엔게임즈 제작 Roblox 게임 포트폴리오 8종 및 강사 Roblox 아바타
참고 문서(수업 설계): docs/phase-1/session-01-studio-building/README.md

## [3장](../index.html#/3) · 로블록스란?

15:00~15:02 · 1교시 도입. 오늘은 로블록스를 단순한 게임이 아니라 누구나 3D 세계를 만들고 공유하는 플랫폼 관점에서 살펴보고, 4일간 우리가 만들 게임과 2교시 첫 실습으로 연결한다.

## [4장](../index.html#/4) · 로블록스(Roblox)

[맥락] 로블록스는 하나의 게임이 아니라, 누구나 직접 3D 게임을 만들고 다른 사람들과 함께 즐길 수 있는 플랫폼입니다.

15:02~15:06 · 발표 가이드. 흔히 “로블록스 해 봤어?”라고 물으면 하나의 게임을 떠올리지만, 유튜브에 수많은 영상이 올라오듯 로블록스는 수많은 3D 게임이 모여 있는 플랫폼이다. 클라우드 기반 즉시 접속과 자동 매치메이킹 덕분에 친구들과 곧장 함께 놀 수 있으며, 오늘 수업은 이 플랫폼의 이용자에서 제작자로 넘어가는 첫걸음이다.

이미지 출처: 왼쪽 이미지는 Roblox 공식 기업 소개 페이지(about.roblox.com)의 대표 이미지(og:image).

### 참고 자료
- [R-IR-OVERVIEW · Roblox Investor Relations Overview](https://ir.roblox.com/overview/default.aspx) *(확인일: 2026-12-02 · Company Overview)*
- [R-ABOUT-HOME · About Roblox](https://about.roblox.com/) *(확인일: 2026-12-02 · 메인 소개 및 공식 대표 이미지(og:image))*
- [R-HOW-DIFFERENT · How is Roblox different from other platforms?](https://create.roblox.com/docs/get-started/how-is-roblox-different) *(확인일: 2026-12-02 · Frictionless play / Collaborate with your players)*

## [5장](../index.html#/5) · 20년의 시작과 성장

[맥락] 이 플랫폼은 2004년 데이비드 바주키와 에릭 캐슬이 개발을 시작해 2006년 공개한 이래, 20년 가까이 성장해 온 서비스입니다.

15:06~15:10 · 발표 가이드. 학생들이 물리 실험 프로그램으로 자동차와 벽돌 충돌 놀이를 만드는 모습에서 착안해, 아바타로 들어가 함께 노는 3D 온라인 세계를 구상했다. 2006년 공개와 Roblox Studio 출시 이후 올해(2026년 9월)로 꼭 20주년을 맞았다. 왼쪽 20주년 공식 이미지에서 초창기 블록형 아바타와 최신 아바타가 함께 등장하는 변화를 짚어 준다.

이미지 출처: 왼쪽 이미지는 Roblox 공식 뉴스룸(The Hunt: Roblox 20, 2026.09) 대표 이미지.

### 참고 자료
- [R-BLOXY-2026 · David Baszucki Sits Down with Bloxy News](https://about.roblox.com/newsroom/2026/11/david-baszucki-sits-down-with-bloxy-news) *(확인일: 2026-12-02 · Interactive Physics 회고 / 2006 초기 출시와 Roblox Studio 공개)*
- [R-ROBLOX-20TH · Play 20 Years of Roblox History (The Hunt: Roblox 20)](https://about.roblox.com/newsroom/2026/09/join-the-hunt-roblox-20) *(확인일: 2026-12-02 · Roblox 20th Anniversary)*
- [R-RDC-2026 · RDC 2026: The World Needs More Play](https://about.roblox.com/newsroom/2026/09/rdc-2026-the-world-needs-more-play) *(확인일: 2026-12-02 · Roblox at 20 / Transforming creator earnings)*

## [6장](../index.html#/6) · 글로벌 플랫폼 규모

[맥락] 그 결과 오늘날 로블록스는 매일 전 세계에서 1억 명이 넘는 사람들이 접속해 함께 게임을 즐기는 거대한 글로벌 플랫폼이 되었습니다.

15:10~15:15 · 발표 가이드. 가장 최근 발표된 2026년 3분기 실적(2026.10.29 발표) 기준 매일 1억 3,800만 명이 접속하고 한 분기 이용 시간만 약 340억 시간에 달한다. 특히 “어린이만 하는 게임”이라는 통념과 달리 연령 확인 이용자의 29%(미국은 37%)가 18세 이상이며 가장 빠르게 성장하는 층이라는 점을 짚는다.

이미지 출처: 왼쪽 차트는 Roblox Q3 2026 Shareholder Letter(2026.10.29 발표) 2쪽 공식 그래프 발췌.

### 참고 자료
- [R-Q3-2026 · Roblox Q3 2026 Shareholder Letter](https://s27.q4cdn.com/984876518/files/content_files/Q3-2026-Earnings-Shareholder-Letter.pdf) *(확인일: 2026-12-02 · 3Q26 Highlights (p.2), Scaled Distribution & O18 (p.4~5), Discovery (p.7), Data Set (p.8), Key Metrics & DevEx (p.11~12, 16))*
- [R-INFRA-2025 · The Infrastructure Supporting Record-Breaking Experiences](https://about.roblox.com/newsroom/2025/06/roblox-infrastructure-supporting-record-breaking-games) *(확인일: 2026-12-02 · Record-Breaking Scale / Edge & Core Data Centers)*

## [7장](../index.html#/7) · 공존하는 다양한 장르

[맥락] 이곳에서는 가벼운 점프 게임부터 친구와 협동하는 공포 게임, 나만의 공간을 키우는 시뮬레이터까지 수많은 장르의 게임이 공존합니다.

15:15~15:20 · 발표 가이드. Roblox는 15개 공식 대분류 장르를 운영하며, 2026년 12월 2일 실시간 차트만 보더라도 펫 육성(Adopt Me!), 액션 RPG(Blox Fruits), 협동 생존 공포(99 Nights in the Forest), 경쟁 FPS(RIVALS · 2026 이노베이션 어워드 Best Shooter)까지 완전히 다른 장르들이 동시에 수십만 동시접속을 기록한다.

이미지 출처: 왼쪽 4개 공식 대표 이미지는 각 게임의 Roblox 공식 페이지(og:image)에서 2026-12-02 수집·구성.

### 참고 자료
- [R-GENRES · Genres (Creator Hub)](https://create.roblox.com/docs/production/publishing/experience-genres) *(확인일: 2026-12-02 · Genre and subgenre descriptions)*
- [R-GAME-ADOPT-ME · Adopt Me! (Roblox 공식 게임 페이지)](https://www.roblox.com/games/920587237/Adopt-Me) *(확인일: 2026-12-02 · 공식 게임 페이지·대표 이미지(og:image) 및 Games API 실시간 조회)*
- [R-GAME-BLOX-FRUITS · Blox Fruits (Roblox 공식 게임 페이지)](https://www.roblox.com/games/2753915549/Blox-Fruits) *(확인일: 2026-12-02 · 공식 게임 페이지·대표 이미지(og:image) 및 Games API 실시간 조회)*
- [R-GAME-99-NIGHTS · 99 Nights in the Forest (Roblox 공식 게임 페이지)](https://www.roblox.com/games/79546208627805/99-Nights-in-the-Forest) *(확인일: 2026-12-02 · 공식 게임 페이지·대표 이미지(og:image) 및 Games API 실시간 조회)*
- [R-GAME-RIVALS · RIVALS (Roblox 공식 게임 페이지)](https://www.roblox.com/games/17625359962/RIVALS) *(확인일: 2026-12-02 · 공식 게임 페이지·대표 이미지(og:image) 및 Games API 실시간 조회)*
- [R-INNOVATION-2026 · 2026 Roblox Innovation Awards](https://about.roblox.com/newsroom/2026/09/2026-roblox-innovation-awards) *(확인일: 2026-12-02 · 2026 Winners)*

## [8장](../index.html#/8) · 아이디어 중심 인기작

[맥락] 실제로 전 세계 플레이어를 사로잡은 대표 게임들을 보면, 거창한 기술보다 아이디어 하나를 명확한 놀이 규칙으로 풀어낸 작품들이 많습니다.

15:20~15:26 · 발표 가이드. 2025~2026년에 폭발한 최신 흥행작 세 편을 짚는다. 2026년 7월 출시돼 4개월 만에 전체 2위(동접 40만+)에 오른 Steal An Egg, 씨앗을 심고 정원을 키우는 단순한 규칙으로 2,160만 동시접속 기네스 기록을 세운 Grow a Garden, 한 걸음마다 속도가 +1씩 빨라지며 키보드 코스를 탈출하는 +1 Speed Keyboard Escape(올해 1월 출시·67.6억 방문) 모두 복잡한 기술보다 “한 문장으로 설명되는 재미 규칙”이 핵심이다. 특히 성장+탈출 구조는 우리가 4일간 만들 게임과 맞닿아 있다.

이미지 출처: 왼쪽 3개 공식 대표 이미지는 각 게임의 Roblox 공식 페이지(og:image)에서 2026-12-02 수집·구성.

### 참고 자료
- [R-GAME-STEAL-EGG · Steal An Egg (Roblox 공식 게임 페이지)](https://www.roblox.com/games/107778070777162/Steal-An-Egg) *(확인일: 2026-12-02 · 공식 게임 페이지·대표 이미지(og:image) 및 Games API 실시간 조회)*
- [R-GAME-GROW-GARDEN · Grow a Garden (Roblox 공식 게임 페이지)](https://www.roblox.com/games/126884695634066/Grow-a-Garden) *(확인일: 2026-12-02 · 공식 게임 페이지·대표 이미지(og:image) 및 Games API 실시간 조회)*
- [R-GAME-SPEED-KB · +1 Speed Keyboard Escape (Roblox 공식 게임 페이지)](https://www.roblox.com/games/95082159892680/1-Speed-Keyboard-Escape-Candy-Chocolate) *(확인일: 2026-12-02 · 공식 게임 페이지·대표 이미지(og:image) 및 Games API 실시간 조회)*
- [R-INFRA-2025 · The Infrastructure Supporting Record-Breaking Experiences](https://about.roblox.com/newsroom/2025/06/roblox-infrastructure-supporting-record-breaking-games) *(확인일: 2026-12-02 · Record-Breaking Scale / Edge & Core Data Centers)*

## [9장](../index.html#/9) · 개인·소규모 크리에이터

[맥락] 더 놀라운 점은 이런 인기 게임들이 대형 게임사가 아니라, 평범한 이용자나 소규모 크리에이터 팀의 손에서 탄생했다는 사실입니다.

15:26~15:31 · 발표 가이드. 2026년 9월 경제 영향 보고서에 따르면 미국 설문 크리에이터의 83%가 거대 스튜디오가 아닌 개인 크리에이터이며, 지급액의 66%가 실리콘밸리 같은 IT 밀집 지역이 아닌 곳으로 분산됐다. 왼쪽 이미지 오른쪽의 Cat Battles처럼 3일 만에 프로토타입을 내고 플레이어 반응으로 키워낸 사례도 있고, 2026년 3분기 기준 주간 홈 추천 상위 100개 게임 중 약 40%가 최근 3개월 신작일 만큼 새로운 팀에게 문이 열려 있다.

이미지 출처: 왼쪽 이미지는 Roblox 공식 뉴스룸(New Standout Games, 2026.11) 대표 이미지.

### 참고 자료
- [R-GLOBAL-IMPACT-2026 · The Global Impact of Creation on Roblox](https://about.roblox.com/newsroom/2026/09/global-impact-of-creation-on-roblox) *(확인일: 2026-12-02 · Global Creator Earnings / Economic Impact Across the U.S.)*
- [R-GDC-2026 · Roblox at GDC 2026](https://about.roblox.com/newsroom/2026/03/roblox-gdc-2026) *(확인일: 2026-12-02 · The Next Wave of Game Development Is Small, Agile, Social, and Live)*
- [R-STANDOUT-NOV-2026 · New Standout Games to Check Out on Roblox This Month](https://about.roblox.com/newsroom/2026/11/new-standout-games-to-check-out-on-roblox-this-month) *(확인일: 2026-12-02 · Cat Battles / Evermore)*
- [R-Q3-2026 · Roblox Q3 2026 Shareholder Letter](https://s27.q4cdn.com/984876518/files/content_files/Q3-2026-Earnings-Shareholder-Letter.pdf) *(확인일: 2026-12-02 · 3Q26 Highlights (p.2), Scaled Distribution & O18 (p.4~5), Discovery (p.7), Data Set (p.8), Key Metrics & DevEx (p.11~12, 16))*

## [10장](../index.html#/10) · 무료 도구와 클라우드 지원

[맥락] 개인이나 소규모 팀도 도전할 수 있는 비결은, 무료 도구인 Roblox Studio로 게임을 만들고 서버나 배포 부담 없이 곧바로 전 세계에 공개할 수 있기 때문입니다.

15:31~15:36 · 발표 가이드. 보통 멀티플레이 게임을 만들려면 게임 엔진 비용, 서버 구축, 기기별 포팅이 큰 장벽이지만, Roblox는 무료 Roblox Studio와 전 세계 24개 엣지 데이터센터·2개 코어 데이터센터를 함께 제공한다. 크리에이터가 서버 용량을 걱정하지 않고 “재미있는 규칙” 자체에 집중할 수 있게 만든 구조다.

이미지 출처: 왼쪽 화면은 Roblox Creator Hub 공식 문서(Explore Studio UI)의 Studio 화면 이미지.

### 참고 자료
- [R-STUDIO-SETUP · Roblox Studio setup](https://create.roblox.com/docs/studio/setup) *(확인일: 2026-12-02 · 개요 / Updates)*
- [R-STUDIO-OVERVIEW · Studio interface](https://create.roblox.com/docs/studio/overview) *(확인일: 2026-12-02 · Toolbar and mezzanine / 3D viewport & Camera controls / Frequently-used tools)*
- [R-STUDIO-WINDOWS · Explore Studio UI](https://create.roblox.com/docs/tutorials/curriculums/studio/explore-ui.md) *(확인일: 2026-12-01 · Toolbar / 3D viewport / Explorer / Properties)*
- [R-INFRA-2025 · The Infrastructure Supporting Record-Breaking Experiences](https://about.roblox.com/newsroom/2025/06/roblox-infrastructure-supporting-record-breaking-games) *(확인일: 2026-12-02 · Record-Breaking Scale / Edge & Core Data Centers)*
- [R-CROSS-PLATFORM · Cross-platform development](https://create.roblox.com/docs/projects/cross-platform) *(확인일: 2026-12-02 · 개요 / Input)*

## [11장](../index.html#/11) · 크리에이터 경제와 기회

[맥락] 이렇게 공개한 게임이 플레이어의 사랑을 받으면, 크리에이터는 로블록스 안에서 실제 수익을 얻고 새로운 커리어로도 확장할 수 있습니다.

15:36~15:41 · 발표 가이드. 2026년 9월 RDC 2026 발표 기준 2013년 DevEx 도입 이후 크리에이터 누적 지급액이 50억 달러를 돌파했고, 최근 12개월 지급액만 약 17억 달러에 달한다(2026년 1~3분기 9개월만 11.89억 달러). 게임 패스·개발자 상품·구독·광고·Roblox Plus 등 다양한 채널이 있지만, 공식 문서가 강조하듯 수익이 자동 보장되는 것은 아니며 좋은 게임을 만들어 보는 경험 자체가 출발점임을 균형 있게 전한다.

이미지 출처: 왼쪽 이미지는 Roblox 공식 뉴스룸(The Global Impact of Creation on Roblox, 2026.09) 대표 이미지.

### 참고 자료
- [R-RDC-2026 · RDC 2026: The World Needs More Play](https://about.roblox.com/newsroom/2026/09/rdc-2026-the-world-needs-more-play) *(확인일: 2026-12-02 · Roblox at 20 / Transforming creator earnings)*
- [R-GLOBAL-IMPACT-2026 · The Global Impact of Creation on Roblox](https://about.roblox.com/newsroom/2026/09/global-impact-of-creation-on-roblox) *(확인일: 2026-12-02 · Global Creator Earnings / Economic Impact Across the U.S.)*
- [R-Q3-2026 · Roblox Q3 2026 Shareholder Letter](https://s27.q4cdn.com/984876518/files/content_files/Q3-2026-Earnings-Shareholder-Letter.pdf) *(확인일: 2026-12-02 · 3Q26 Highlights (p.2), Scaled Distribution & O18 (p.4~5), Discovery (p.7), Data Set (p.8), Key Metrics & DevEx (p.11~12, 16))*
- [R-MONETIZATION · Monetization (Creator Hub)](https://create.roblox.com/docs/production/monetization) *(확인일: 2026-12-02 · 개요 / Products)*
- [R-DEVEX-HELP · Developer Exchange (DevEx) Overview, How to Submit, Requirements](https://en.help.roblox.com/hc/en-us/articles/203314100-Developer-Exchange-DevEx-Overview-How-to-Submit-Requirements) *(확인일: 2026-12-02 · Overview / Requirements)*

## [12장](../index.html#/12) · 전체 교육 여정

[맥락] 우리도 이번 과정에서 먼저 4일 동안 게임 제작의 전 과정을 직접 경험하고, 그 기본기를 바탕으로 팀을 이루어 우리만의 게임을 완성해 보겠습니다.

15:41~15:44 · 발표 가이드. 코딩이나 3D 제작 경험이 없어도 따라올 수 있도록 1단계 4일은 제공 템플릿을 이해하고 직접 수정·검증하는 방식으로 진행한다. 4일간 전 과정을 한 번 완주한 뒤, 다음 주 2단계에서 4개 팀으로 나뉘어 역할을 맡고 해커톤까지 연결한다.

참고 문서(수업 설계): docs/project-overview.md (왼쪽 로드맵 도식은 본 교육 운영 일정표를 바탕으로 제작)

## [13장](../index.html#/13) · 4일간 만들 게임

[맥락] 앞으로 4일 동안 우리는 장애물 코스에 도전해 보상을 모으고, 점프 능력을 키워 더 어려운 코스와 기록 경쟁에 도전하는 멀티플레이 게임을 단계별로 완성합니다.

15:44~15:48 · 발표 가이드. 매일의 결과물이 하나의 게임(「점프업 타워 마을」)에 누적된다. 왼쪽 4개 화면처럼 오늘은 빈 Baseplate에서 기본 조작으로 첫 Obby를 완성하고, 내일부터 공통 마을 프로젝트에 아트·코인·점프 강화·심화 코스·2인 기록 비교와 게시를 차례로 얹는다. 이전 회차를 놓쳐도 일차별 시작 파일로 합류할 수 있음을 안내해 초심자의 불안을 줄인다.

참고 문서(수업 설계): docs/phase-1/game-spec.md, docs/phase-1/README.md (왼쪽 이미지는 1~4회차 실제 실습 프로젝트 실행 화면)

## [14장](../index.html#/14) · 오늘의 첫걸음

[맥락] 그 첫걸음으로 잠시 뒤 2교시부터는 Roblox Studio를 직접 열어, 기본 조작을 익히고 내 캐릭터가 뛰는 첫 번째 장애물 코스를 만들어 봅니다.

15:48~15:50 · 발표 가이드. 1교시 이론을 마무리하고 10분 휴식 뒤 16:00부터 바로 Studio 실습에 들어간다. 왼쪽 화면이 오늘 3교시에 각자 완성해 직접 밟아 볼 첫 Obby 도착 모습이며, 휴식 시간에 Roblox 계정 로그인과 Studio 실행 가능 여부를 미리 확인하도록 안내한다.

참고 문서(수업 설계): docs/phase-1/session-01-studio-building/README.md (왼쪽 이미지는 1회차 3교시 완성 예제 화면)
