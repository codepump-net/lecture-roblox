# 4회차 3교시 강사 노트

17:00~18:00 · 도입 5분 · 시연 15분 · 게시·접속·업데이트 20분 · 확인·개인 회고 10분 · 인계 5분 · 마무리 5분 · [강의 슬라이드](../index.html)

## [24장](../index.html#/24) · 완성한 게임을 게시하고 다른 플레이어가 접속할 수 있는지 확인합니다.

17:00~17:02 · 도입. 2교시에는 두 Studio 창에서 완주와 보상을 비교했다. 이번에는 그 장소를 Roblox에 저장하고, 허용된 계정으로 게임을 실제 실행했는지 확인한다. 마지막에는 각자 바꾼 기능과 다음 팀 프로젝트에서 맡아 볼 작업을 적는다.

## [25장](../index.html#/25) · 먼저 두 클라이언트로 검증한 장소와 수업에서 사용할 테스트 범위를 확인합니다.

17:02~17:05 · 준비. Village-Multiplayer.rbxl을 연다. 저장본을 열 수 없으면 [공통 시작 파일](Village-Records-Start.rbxlx)을 쓰고, 자신이 확인한 테스트 결과를 그대로 기록한다. 수업 전 운영팀은 Studio의 Publish 메뉴와 Creator Dashboard의 경로, 시연 계정과 초대·접속 가능 여부를 최신 공식 문서와 화면으로 확인한다. 콘텐츠 등급이나 공개 조건이 필요한 시연용 게임은 사전에 준비한다. 3교시 중 인증·설문이 길어지면 로컬 검증과 개인 회고를 예정 시간에 진행한다.

### 참고 자료
- [R-LOCAL-OPEN · MicroProfiler walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md) *(확인일: 2026-12-01 · 도입의 Open from File / Identify the issue 첫 단계)*
- [R-STUDIO-MULTICLIENT · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation) *(확인일: 2026-12-02 · Multi-client simulation)*
- [R-PUBLISH-PLAYTEST · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#invite-early-testers) *(확인일: 2026-12-02 · Invite early testers / Target audience의 Playtest)*

## [26장](../index.html#/26) · 로컬 파일을 저장한 뒤 클라우드에 게시하고 이용자 접근 범위를 설정합니다.

17:05~17:08 · 개념 설명. 수업에서 사용하는 게시라는 말은 첫 클라우드 저장을 포함하고, 공개는 이용자 범위를 넓히는 동작이라고 구분한다. 링크가 있어도 계정과 대상 설정에 따라 플레이 가능 여부가 달라진다. 제작자 계정의 접속과 준비된 테스트 계정의 접속을 구분해 기록한다.

### 참고 자료
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-01 · 로컬 사본 내보내기 / .rbxl 형식)*
- [R-PUBLISH-CREATE · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#publish-games) *(확인일: 2026-12-02 · Publish games / Game name / Game description)*
- [R-PUBLISH-AUDIENCE · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#target-audience) *(확인일: 2026-12-02 · Release games / Target audience)*
- [R-PUBLISH-DETAIL-LINK · Configure games and places](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link) *(확인일: 2026-12-02 · Copy landing page link: Creator Dashboard)*

## [27장](../index.html#/27) · 첫 게시에서는 이름과 설명으로 플레이어가 할 일을 알려 줍니다.

17:08~17:12 · 메타데이터 시연. Name·Genre·Description을 찾아 예시를 입력하고, Studio가 이미지 입력을 요구하면 수업 전에 준비한 게임 이미지로 진행한다. 첫 저장 후 표시되는 Publish 화면의 테스트 초대와 공개 항목을 짚는다. 그림은 Roblox Creator Hub의 Publish games 절에 실린 Game details 예시에서 입력부를 발췌했다. 예시의 이름과 설명은 수강생이 제작한 장소에 맞게 바꾼다.

### 참고 자료
- [R-PUBLISH-CREATE · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#publish-games) *(확인일: 2026-12-02 · Publish games / Game name / Game description)*

## [28장](../index.html#/28) · 게시한 게임의 콘텐츠 등급과 계정 요건을 확인해 접속 대상을 정합니다.

17:12~17:16 · 조건 확인 시연. Content ratings의 질문은 실제 게임 콘텐츠에 맞춰 답한다. 학습자가 등급을 임의로 고르지 않으며 전체 설문에 걸리는 시간은 공식 문서에서 15분~1시간으로 안내한다. 16세 이상 및 Trusted Friends 공개에는 정상 상태의 생성 2일 이상 계정, 연령 확인, 콘텐츠 관련 응답이 필요하다. 전 연령에는 별도 인증·2단계 인증·구독 또는 수수료 선택·평가·전체 설문 요건이 추가된다. 조건은 강의 직전 다시 확인한다. 계정 인증과 유료 절차는 수업 전 확인 범위이며, 수강생의 필수 실습은 준비된 범위에서 게시·테스트하는 것이다.

### 참고 자료
- [R-PUBLISH-RATINGS · Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings#generate-ratings) *(확인일: 2026-12-02 · Generate ratings)*
- [R-PUBLISH-AUDIENCE · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#target-audience) *(확인일: 2026-12-02 · Release games / Target audience)*
- [R-PUBLISH-REQUIREMENTS · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#release-requirements) *(확인일: 2026-12-02 · Release requirements)*

## [29장](../index.html#/29) · 허용된 별도 계정이 게임 페이지에서 Play를 눌러 마을에 들어오는지 확인합니다.

17:16~17:20 · 접속 시연. 수업 전에 운영팀이 테스트 접근을 준비한 시연용 게임과 별도 계정을 사용한다. Early testers 기능을 쓸 경우 File → Invite early testers 경로와 플랫폼이 허용하는 초대 대상을 보여 준다. 초대가 이미 준비됐으면 그 계정으로 링크에서 Play를 눌러 마을에 등장하고 움직이는 장면을 보여 준다. 링크 열림, Play 가능 여부, 실제 등장 여부를 각각 확인한다. 접속을 막는 안내가 뜨면 대상 설정과 콘텐츠 등급, 계정 조건을 대조한다.

### 참고 자료
- [R-PUBLISH-DETAIL-LINK · Configure games and places](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link) *(확인일: 2026-12-02 · Copy landing page link: Creator Dashboard)*
- [R-PUBLISH-PLAYTEST · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#invite-early-testers) *(확인일: 2026-12-02 · Invite early testers / Target audience의 Playtest)*
- [R-PUBLISH-AUDIENCE · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#target-audience) *(확인일: 2026-12-02 · Release games / Target audience)*
- [R-PLAYER-CONTROLS · Input](https://create.roblox.com/docs/input.md) *(확인일: 2026-12-01 · Default bindings / Character)*

## [30장](../index.html#/30) · 이 흐름대로 각자 검증한 장소를 자신의 게임으로 게시합니다.

17:20~17:26 · 개인 실습. 3분에 이름·장르·설명을 쓰고 3분에 게시 확인과 링크 기록을 한다. 자신의 게임과 소유 계정을 확인한다. 이미 같은 수업 게임을 게시했다면 새 이름으로 중복 생성할 필요 없이 그 게임의 최신 저장 상태와 링크를 확인한다. 계정이나 네트워크 문제로 멈춘 경우 로컬 사본을 사용해 접속 시연과 HUD 재검증으로 이어 간다.

### 참고 자료
- [R-PUBLISH-CREATE · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#publish-games) *(확인일: 2026-12-02 · Publish games / Game name / Game description)*
- [R-PUBLISH-DETAIL-LINK · Configure games and places](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link) *(확인일: 2026-12-02 · Copy landing page link: Creator Dashboard)*
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-01 · 로컬 사본 내보내기 / .rbxl 형식)*

## [31장](../index.html#/31) · 준비된 계정으로 링크를 열어 설정한 접근 범위에서 실제로 플레이되는지 확인합니다.

17:26~17:34 · 개인 접속 검증. 3분에 접근 범위, 4분에 별도 계정의 Play와 마을 도착, 1분에 개선점을 확인한다. 새 초대가 필요하면 미리 준비한 대상만 사용한다. 17:34까지 접속이 풀리지 않으면 메시지와 확인 대기 상태를 적고 로컬 Studio에서 첫 화면을 확인해 HUD 수정으로 넘어간다.

### 참고 자료
- [R-PUBLISH-AUDIENCE · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#target-audience) *(확인일: 2026-12-02 · Release games / Target audience)*
- [R-PUBLISH-PLAYTEST · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#invite-early-testers) *(확인일: 2026-12-02 · Invite early testers / Target audience의 Playtest)*
- [R-PUBLISH-DETAIL-LINK · Configure games and places](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link) *(확인일: 2026-12-02 · Copy landing page link: Creator Dashboard)*
- [R-STUDIO-SOLO-SIDES · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-02 · Playtesting / Toggle client/server / Client Mode / Server Mode)*

## [32장](../index.html#/32) · 첫 화면에서 발견한 개선점 하나를 수정해 같은 게임의 새 버전으로 반영합니다.

17:34~17:40 · 수정 및 업데이트. StarterPlayer → StarterPlayerScripts → JumpUpClient를 열어 “첫 강화에 필요한”이 있는 줄에서 문구를 찾는다. 줄바꿈과 뒤에 연결된 Config는 유지한다. 같은 게임의 시작 장소를 편집 중인지 확인한다. 업데이트가 허용되면 File → Publish 창에서 Publish를 고르고 버전 이름을 입력한다. 이미 클라우드에 저장한 장소에서 업데이트 게시가 제한되면 가능한 경우 Save to Roblox with Notes로 저장하고, 클라우드 이용이 막히면 로컬 사본으로 남긴다. 새 버전이 나타나도 이전 서버가 유지될 수 있으므로, 접속할 수 있을 때 최신 세션에서 확인한다.

### 참고 자료
- [R-HUD-TEXT · TextLabel](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) *(확인일: 2026-12-02 · Property: TextLabel.Text)*
- [R-SCRIPT-LOCATIONS · Script types and locations](https://create.roblox.com/docs/scripting/locations.md) *(확인일: 2026-12-02 · Script locations)*
- [R-STUDIO-SOLO-SIDES · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-02 · Playtesting / Toggle client/server / Client Mode / Server Mode)*
- [R-PUBLISH-VERSION · Version History](https://create.roblox.com/docs/projects/version-history) *(확인일: 2026-12-02 · Create a save with version notes / Publish with version notes)*
- [R-PUBLISH-UPDATES · Update games](https://create.roblox.com/docs/projects/update-games) *(확인일: 2026-12-02 · 소개 / Restart servers)*
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-01 · 로컬 사본 내보내기 / .rbxl 형식)*

## [33장](../index.html#/33) · 수정한 기능을 설명하고 예상했던 변화와 실제 결과를 연결합니다.

17:40~17:45 · 결과 확인. 서버를 이용할 수 있으면 최신 세션에서 바뀐 첫 화면을 확인한다. 업데이트 상태는 Studio의 Window → Version History와 새 Test에서 확인한다. 별도 계정으로 실제 본 화면과 접속이 보류된 항목을 기록한다.

17:45~17:50 · 개인 회고. 접속이나 업데이트 확인이 남아도 정시에 회고를 시작한다. 직접 변형한 HUD, 또는 앞 회차의 훈련 보상·점프·장애물·기록 UI 중 하나를 선택한다. 기능이 하는 일과 바꾼 위치, 예상, 재실행에서 본 결과를 자신의 문장으로 남긴다.

### 참고 자료
- [R-STUDIO-SOLO-SIDES · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-02 · Playtesting / Toggle client/server / Client Mode / Server Mode)*
- [R-HUD-TEXT · TextLabel](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) *(확인일: 2026-12-02 · Property: TextLabel.Text)*
- [R-PUBLISH-VERSION · Version History](https://create.roblox.com/docs/projects/version-history) *(확인일: 2026-12-02 · Create a save with version notes / Publish with version notes)*
- [R-PUBLISH-UPDATES · Update games](https://create.roblox.com/docs/projects/update-games) *(확인일: 2026-12-02 · 소개 / Restart servers)*

## [34장](../index.html#/34) · 확인 결과와 맡아 보고 싶은 작업을 남겨 다음 팀 프로젝트에 연결합니다.

17:50~17:55 · 전달 및 저장. 각자 작성한 기록과 희망 역할을 남기고 필요한 경우 편집 상태에서 최신 장소 파일을 로컬로 저장한다. 링크가 있으면 실제 접근 결과도 함께 기록한다. 운영팀은 개인 기록을 다음 주 네 팀의 편성 및 역할 계획에 활용한다.

17:55~18:00 · 저장 위치와 남은 확인 항목을 점검하고 1단계를 마무리한다.

### 참고 자료
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-01 · 로컬 사본 내보내기 / .rbxl 형식)*
- [R-PUBLISH-DETAIL-LINK · Configure games and places](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link) *(확인일: 2026-12-02 · Copy landing page link: Creator Dashboard)*
- [R-PUBLISH-AUDIENCE · Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places#target-audience) *(확인일: 2026-12-02 · Release games / Target audience)*
