# 4일차 슬라이드 내용 검증

표지의 시간표는 교수 설계이며, 미작성 본문은 draft로 표시한다.

| 화면 | 제목 | 상태 | 공식 근거 |
|---|---|---|---|
| 1 | 로블록스 게임의 출시 | curriculum | — |
| 2 | A 코스에서 받은 보상과 기록이 내 화면에 어떻게 나타나는지 따라갑니다. | curriculum | — |
| 3 | 기록 기능을 켜면 지난 시간에 만든 두 코스를 그대로 사용할 수 있습니다. | verified | [R-LOCAL-OPEN](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md), [R-STUDIO-EXPLORER](https://create.roblox.com/docs/studio/explorer.md), [R-TEST-MODE](https://create.roblox.com/docs/studio/testing-modes.md) |
| 4 | 플레이 중 서버는 완주와 보상을 확정하고 클라이언트는 결과를 표시합니다. | verified | [R-CLIENT-SERVER](https://create.roblox.com/docs/projects/client-server.md), [R-SCRIPT-LOCATIONS](https://create.roblox.com/docs/scripting/locations.md), [R-CLIENT-SERVER-VALIDATION](https://create.roblox.com/docs/scripting/security/client-server-boundary.md), [R-SERVER-TIME](https://create.roblox.com/docs/reference/engine/classes/Workspace.md) |
| 5 | 서버가 보낸 완주 메시지는 해당 플레이어의 결과 카드를 엽니다. | verified | [R-REMOTE-FINISH](https://create.roblox.com/docs/scripting/events/remote.md), [R-SCRIPT-LOCATIONS](https://create.roblox.com/docs/scripting/locations.md), [R-HUD-TEXT](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) |
| 6 | 서버는 0.1초 단위로 같은 코스의 시간을 비교해 가장 빠른 기록을 남깁니다. | verified | [R-RECORDS-ROUNDING](https://create.roblox.com/docs/reference/engine/libraries/math.md) |
| 7 | Studio의 Client와 Server 보기를 전환하면 표시와 처리 위치를 함께 확인할 수 있습니다. | verified | [R-STUDIO-SOLO-SIDES](https://create.roblox.com/docs/studio/testing-modes.md), [R-SCRIPT-LOCATIONS](https://create.roblox.com/docs/scripting/locations.md), [R-STUDIO-EXPLORER](https://create.roblox.com/docs/studio/explorer.md), [R-STUDIO-ATTRIBUTES](https://create.roblox.com/docs/studio/properties.md), [R-RECORDS-ATTRIBUTES](https://create.roblox.com/docs/reference/engine/classes/Instance.md), [R-STUDIO-DOCKS](https://create.roblox.com/docs/studio/overview.md), [R-REMOTE-FIRE-SERVER](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md), [R-REMOTE-FINISH](https://create.roblox.com/docs/scripting/events/remote.md) |
| 8 | 클라이언트의 목표와 완주 문구를 고쳐 플레이할 때 읽을 안내를 만듭니다. | verified | [R-STUDIO-SOLO-SIDES](https://create.roblox.com/docs/studio/testing-modes.md), [R-SCRIPT-LOCATIONS](https://create.roblox.com/docs/scripting/locations.md), [R-STUDIO-EXPLORER](https://create.roblox.com/docs/studio/explorer.md), [R-HUD-TEXT](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md) |
| 9 | A를 완주한 뒤 두 탭을 열어 같은 플레이어의 A와 B 기록을 비교합니다. | verified | [R-STUDIO-SOLO-SIDES](https://create.roblox.com/docs/studio/testing-modes.md), [R-PLAYER-CONTROLS](https://create.roblox.com/docs/input.md), [R-RECORDS-ATTRIBUTES](https://create.roblox.com/docs/reference/engine/classes/Instance.md), [R-RECORDS-ROUNDING](https://create.roblox.com/docs/reference/engine/libraries/math.md), [R-REMOTE-FINISH](https://create.roblox.com/docs/scripting/events/remote.md) |
| 10 | 서버가 계산한 값과 화면의 결과를 맞춰 보면 어느 단계가 동작했는지 설명할 수 있습니다. | verified | [R-RECORDS-ATTRIBUTES](https://create.roblox.com/docs/reference/engine/classes/Instance.md), [R-STUDIO-SOLO-SIDES](https://create.roblox.com/docs/studio/testing-modes.md), [R-HUD-TEXT](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md), [R-RECORDS-ROUNDING](https://create.roblox.com/docs/reference/engine/libraries/math.md) |
| 11 | 값과 표시가 어긋나면 서버 기록에서 클라이언트 표시까지 차례로 확인합니다. | verified | [R-STUDIO-SOLO-SIDES](https://create.roblox.com/docs/studio/testing-modes.md), [R-STUDIO-OUTPUT](https://create.roblox.com/docs/studio/output.md), [R-SCRIPT-LOCATIONS](https://create.roblox.com/docs/scripting/locations.md), [R-HUD-TEXT](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md), [R-RECORDS-ATTRIBUTES](https://create.roblox.com/docs/reference/engine/classes/Instance.md) |
| 12 | 확인한 기록 화면을 저장본에 담고 다음 교시에 두 클라이언트로 비교 범위를 넓힙니다. | verified | [R-STUDIO-SOLO-SIDES](https://create.roblox.com/docs/studio/testing-modes.md), [R-PLACE-FILE](https://create.roblox.com/docs/projects/place-files.md), [R-CLIENT-SERVER](https://create.roblox.com/docs/projects/client-server.md) |
| 13 | 한 서버에 두 플레이어를 접속시켜 보상과 기록이 각 화면에 어떻게 보이는지 비교합니다. | curriculum | — |
| 14 | 1교시 저장본을 열어 두 플레이어가 같은 시작 조건에서 출발하도록 준비합니다. | verified | [R-LOCAL-OPEN](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md), [R-STUDIO-EXPLORER](https://create.roblox.com/docs/studio/explorer.md), [R-STUDIO-SOLO-SIDES](https://create.roblox.com/docs/studio/testing-modes.md), [R-STUDIO-MULTICLIENT](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation) |
| 15 | 비교할 값은 개인 코인, 총 완주 횟수, 코스별 최단 시간입니다. | verified | [R-MULTICLIENT-PLAYERLIST](https://create.roblox.com/docs/players/leaderboards.md), [R-CLIENT-SERVER](https://create.roblox.com/docs/projects/client-server.md), [R-STUDIO-EXPLORER](https://create.roblox.com/docs/studio/explorer.md), [R-STUDIO-PROPERTIES](https://create.roblox.com/docs/studio/properties.md) |
| 16 | 코스 순위는 0.1초 단위의 최단 기록을 빠른 순서로 표시합니다. | verified | [R-RECORDS-ROUNDING](https://create.roblox.com/docs/reference/engine/libraries/math.md), [R-RECORDS-SORT](https://create.roblox.com/docs/reference/engine/libraries/table.md), [R-RECORDS-DEPARTURE](https://create.roblox.com/docs/reference/engine/classes/Players.md) |
| 17 | 한 사람씩 행동을 바꿔 두 화면에서 달라질 값을 먼저 예측합니다. | verified | [R-STUDIO-MULTICLIENT](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation), [R-CLIENT-SERVER](https://create.roblox.com/docs/projects/client-server.md), [R-REMOTE-FINISH](https://create.roblox.com/docs/scripting/events/remote.md), [R-PROMPT-TRAINING](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md) |
| 18 | Studio에서 서버 하나와 클라이언트 두 개를 실행해 같은 시험을 준비합니다. | verified | [R-STUDIO-MULTICLIENT](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation), [R-STUDIO-DOCKS](https://create.roblox.com/docs/studio/overview.md), [R-MULTICLIENT-PLAYERLIST](https://create.roblox.com/docs/players/leaderboards.md) |
| 19 | 첫 번째 창에서만 훈련해 코인이 해당 플레이어에게 들어오는지 확인합니다. | verified | [R-PROMPT-TRAINING](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md), [R-REMOTE-FINISH](https://create.roblox.com/docs/scripting/events/remote.md), [R-MULTICLIENT-PLAYERLIST](https://create.roblox.com/docs/players/leaderboards.md) |
| 20 | 같은 A 코스를 두 창에서 차례로 완주해 보상과 횟수를 대조합니다. | verified | [R-PLAYER-CONTROLS](https://create.roblox.com/docs/input.md), [R-PART-TOUCHED](https://create.roblox.com/docs/reference/engine/classes/BasePart.md), [R-REMOTE-FINISH](https://create.roblox.com/docs/scripting/events/remote.md), [R-MULTICLIENT-PLAYERLIST](https://create.roblox.com/docs/players/leaderboards.md), [R-RECORDS-ATTRIBUTES](https://create.roblox.com/docs/reference/engine/classes/Instance.md) |
| 21 | 두 창에서 같은 코스 탭을 열어 서버 순위가 일치하는지 비교합니다. | verified | [R-REMOTE-FINISH](https://create.roblox.com/docs/scripting/events/remote.md), [R-REMOTE-FIRE-SERVER](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md), [R-RECORDS-ATTRIBUTES](https://create.roblox.com/docs/reference/engine/classes/Instance.md), [R-RECORDS-SORT](https://create.roblox.com/docs/reference/engine/libraries/table.md) |
| 22 | 예상과 다르면 보상 값과 표시 위치를 대조해 원인을 찾습니다. | verified | [R-STUDIO-MULTICLIENT](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation), [R-STUDIO-OUTPUT](https://create.roblox.com/docs/studio/output.md), [R-STUDIO-DOCKS](https://create.roblox.com/docs/studio/overview.md), [R-REMOTE-FIRE-SERVER](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md), [R-MULTICLIENT-PLAYERLIST](https://create.roblox.com/docs/players/leaderboards.md), [R-PART-TOUCHED](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) |
| 23 | 두 창에서 관찰한 값을 기록하고 검증한 장소 파일을 저장합니다. | verified | [R-STUDIO-MULTICLIENT](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation), [R-PLACE-FILE](https://create.roblox.com/docs/projects/place-files.md), [R-MULTICLIENT-PLAYERLIST](https://create.roblox.com/docs/players/leaderboards.md) |
| 24 | 완성한 게임을 게시하고 다른 플레이어가 접속할 수 있는지 확인합니다. | curriculum | — |
| 25 | 먼저 두 클라이언트로 검증한 장소와 수업에서 사용할 테스트 범위를 확인합니다. | verified | [R-LOCAL-OPEN](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md), [R-STUDIO-MULTICLIENT](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation), [R-PUBLISH-PLAYTEST](https://create.roblox.com/docs/production/publishing/publish-games-and-places#invite-early-testers) |
| 26 | 로컬 파일을 저장한 뒤 클라우드에 게시하고 이용자 접근 범위를 설정합니다. | verified | [R-PLACE-FILE](https://create.roblox.com/docs/projects/place-files.md), [R-PUBLISH-CREATE](https://create.roblox.com/docs/production/publishing/publish-games-and-places#publish-games), [R-PUBLISH-AUDIENCE](https://create.roblox.com/docs/production/publishing/publish-games-and-places#target-audience), [R-PUBLISH-DETAIL-LINK](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link) |
| 27 | 첫 게시에서는 이름과 설명으로 플레이어가 할 일을 알려 줍니다. | verified | [R-PUBLISH-CREATE](https://create.roblox.com/docs/production/publishing/publish-games-and-places#publish-games) |
| 28 | 게시한 게임의 콘텐츠 등급과 계정 요건을 확인해 접속 대상을 정합니다. | verified | [R-PUBLISH-RATINGS](https://create.roblox.com/docs/production/promotion/content-ratings#generate-ratings), [R-PUBLISH-AUDIENCE](https://create.roblox.com/docs/production/publishing/publish-games-and-places#target-audience), [R-PUBLISH-REQUIREMENTS](https://create.roblox.com/docs/production/publishing/publish-games-and-places#release-requirements) |
| 29 | 허용된 별도 계정이 게임 페이지에서 Play를 눌러 마을에 들어오는지 확인합니다. | verified | [R-PUBLISH-DETAIL-LINK](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link), [R-PUBLISH-PLAYTEST](https://create.roblox.com/docs/production/publishing/publish-games-and-places#invite-early-testers), [R-PUBLISH-AUDIENCE](https://create.roblox.com/docs/production/publishing/publish-games-and-places#target-audience), [R-PLAYER-CONTROLS](https://create.roblox.com/docs/input.md) |
| 30 | 이 흐름대로 각자 검증한 장소를 자신의 게임으로 게시합니다. | verified | [R-PUBLISH-CREATE](https://create.roblox.com/docs/production/publishing/publish-games-and-places#publish-games), [R-PUBLISH-DETAIL-LINK](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link), [R-PLACE-FILE](https://create.roblox.com/docs/projects/place-files.md) |
| 31 | 준비된 계정으로 링크를 열어 설정한 접근 범위에서 실제로 플레이되는지 확인합니다. | verified | [R-PUBLISH-AUDIENCE](https://create.roblox.com/docs/production/publishing/publish-games-and-places#target-audience), [R-PUBLISH-PLAYTEST](https://create.roblox.com/docs/production/publishing/publish-games-and-places#invite-early-testers), [R-PUBLISH-DETAIL-LINK](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link), [R-STUDIO-SOLO-SIDES](https://create.roblox.com/docs/studio/testing-modes.md) |
| 32 | 첫 화면에서 발견한 개선점 하나를 수정해 같은 게임의 새 버전으로 반영합니다. | verified | [R-HUD-TEXT](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md), [R-SCRIPT-LOCATIONS](https://create.roblox.com/docs/scripting/locations.md), [R-STUDIO-SOLO-SIDES](https://create.roblox.com/docs/studio/testing-modes.md), [R-PUBLISH-VERSION](https://create.roblox.com/docs/projects/version-history), [R-PUBLISH-UPDATES](https://create.roblox.com/docs/projects/update-games), [R-PLACE-FILE](https://create.roblox.com/docs/projects/place-files.md) |
| 33 | 수정한 기능을 설명하고 예상했던 변화와 실제 결과를 연결합니다. | verified | [R-STUDIO-SOLO-SIDES](https://create.roblox.com/docs/studio/testing-modes.md), [R-HUD-TEXT](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md), [R-PUBLISH-VERSION](https://create.roblox.com/docs/projects/version-history), [R-PUBLISH-UPDATES](https://create.roblox.com/docs/projects/update-games) |
| 34 | 확인 결과와 맡아 보고 싶은 작업을 남겨 다음 팀 프로젝트에 연결합니다. | verified | [R-PLACE-FILE](https://create.roblox.com/docs/projects/place-files.md), [R-PUBLISH-DETAIL-LINK](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link), [R-PUBLISH-AUDIENCE](https://create.roblox.com/docs/production/publishing/publish-games-and-places#target-audience) |

## R-CLIENT-SERVER · Client-server runtime
확인일: 2026-12-02 / 확인 범위: Server / Client / Replication

서버는 게임 상태의 최종 권한을 갖고 접속한 클라이언트와 상태를 동기화한다. 클라이언트는 3D 월드를 그리며 자신의 UI와 스크립트를 실행한다. 수업에서는 완주 판정과 보상을 서버에서 처리하는 이유에 적용한다.

[공식 문서](https://create.roblox.com/docs/projects/client-server.md)

## R-CLIENT-SERVER-VALIDATION · Securing the client-server boundary
확인일: 2026-12-02 / 확인 범위: Validating remote inputs / Context/permission validation

서버는 클라이언트 입력을 사용하기 전에 검증한다. 보상이나 진행 상태에 영향을 주는 요청의 검증이 필요한 이유를 설명하는 데 사용하며, 시간·보상 규칙은 수업 구현을 따른다.

[공식 문서](https://create.roblox.com/docs/scripting/security/client-server-boundary.md)

## R-HUD-TEXT · TextLabel
확인일: 2026-12-02 / 확인 범위: Property: TextLabel.Text

Text 속성은 TextLabel이 렌더링하는 문자열을 정한다. 이 수업에서는 같은 LocalScript가 목표와 완주 제목의 Text를 지정하는 두 곳을 편집한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md)

## R-LOCAL-OPEN · MicroProfiler walkthrough
확인일: 2026-12-01 / 확인 범위: 도입의 Open from File / Identify the issue 첫 단계

Studio의 Open from File로 로컬 장소를 연 뒤 Play 또는 F5로 실행하는 단계를 확인했다. 이 수업에서는 로컬 파일 열기와 실행만 사용한다.

[공식 문서](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md)

## R-MULTICLIENT-PLAYERLIST · Leaderboards
확인일: 2026-12-02 / 확인 범위: Leaderboard views / Manage session leaderboards with leaderstats / Update stats

기본 PlayerList의 Here는 현재 서버의 leaderstats 값을 보여 준다. 값 객체의 Value를 바꾸어 통계를 갱신하며, Friends와 Global의 영구 순위에는 별도의 등록된 저장소가 필요하다. 수업의 코스별 시간 목록은 제공 HUD가 별도로 표시한다.

[공식 문서](https://create.roblox.com/docs/players/leaderboards.md)

## R-PART-TOUCHED · BasePart
확인일: 2026-12-02 / 확인 범위: Event: Touched / Property: CanTouch

물리 이동으로 두 Part가 접촉하면 Touched가 발생하고 닿은 상대 Part가 전달된다. CFrame 변경으로 두 Part를 겹치기만 하면 이벤트가 발생하지 않는다. CanTouch가 접촉 이벤트 여부에 관여한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/BasePart.md)

## R-PLACE-FILE · Place files
확인일: 2026-12-01 / 확인 범위: 로컬 사본 내보내기 / .rbxl 형식

File 메뉴의 Save to File 또는 Download a Copy로 로컬 사본을 만들 수 있다. .rbxl은 바이너리 장소 파일이다.

[공식 문서](https://create.roblox.com/docs/projects/place-files.md)

## R-PLAYER-CONTROLS · Input
확인일: 2026-12-01 / 확인 범위: Default bindings / Character

기본 캐릭터의 키보드 조작에서 W·A·S·D는 이동, Space는 점프다. 강의는 PC에서 새 Baseplate로 진행한다.

[공식 문서](https://create.roblox.com/docs/input.md)

## R-PROMPT-TRAINING · ProximityPrompt
확인일: 2026-12-02 / 확인 범위: ActionText / KeyboardKeyCode / HoldDuration / Triggered

ActionText는 표시되는 행동 문구다. 키 입력과 HoldDuration 조건을 충족하면 Triggered가 발생하고 해당 Player가 전달된다. 2초의 지급 간격은 수업 게임의 별도 규칙이다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md)

## R-PUBLISH-AUDIENCE · Create and publish games and places
확인일: 2026-12-02 / 확인 범위: Release games / Target audience

Creator Dashboard에서 게임을 선택하고 Publish settings → Manage Audience → Manage access로 접근 대상을 설정한다. Playtest와 Public의 대상, 연령·지역 제한이 실제 접근에 함께 적용된다.

[공식 문서](https://create.roblox.com/docs/production/publishing/publish-games-and-places#target-audience)

## R-PUBLISH-CREATE · Create and publish games and places
확인일: 2026-12-02 / 확인 범위: Publish games / Game name / Game description

첫 File → Publish에서 Game details의 이름·장르·설명을 작성하고 Save로 클라우드에 저장한다. 새 게임의 플레이는 처음에는 기본 권한 범위로 제한된다. 절에 실린 Games-Details.png에서 입력 필드를 발췌했다.

[공식 문서](https://create.roblox.com/docs/production/publishing/publish-games-and-places#publish-games)

## R-PUBLISH-DETAIL-LINK · Configure games and places
확인일: 2026-12-02 / 확인 범위: Copy landing page link: Creator Dashboard

게시 후 Creator Dashboard 게임 타일의 ⋯ → Copy URL로 상세 페이지 주소를 얻는다. 상세 페이지에 Play 버튼이 있으며 계정의 실제 플레이 가능 범위는 게임의 접근 설정을 따른다.

[공식 문서](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link)

## R-PUBLISH-PLAYTEST · Create and publish games and places
확인일: 2026-12-02 / 확인 범위: Invite early testers / Target audience의 Playtest

Studio에서 File → Invite early testers로 플랫폼 조건에 맞는 친구를 테스트에 초대할 수 있다. 친구 관계, 연령 확인, 콘텐츠 제한이 적용될 수 있다. 일반 공개 요건과 별도로 준비된 테스트 계정의 접근 범위를 확인한다.

[공식 문서](https://create.roblox.com/docs/production/publishing/publish-games-and-places#invite-early-testers)

## R-PUBLISH-RATINGS · Content ratings
확인일: 2026-12-02 / 확인 범위: Generate ratings

Creator Dashboard의 Publish settings → Content ratings에서 콘텐츠 설문과 등급을 확인한다. 답변은 플레이어가 실제로 볼 수 있는 가장 높은 수준의 콘텐츠를 기준으로 작성한다. 전체 문답 소요 시간은 게임에 따라 15분에서 1시간으로 안내된다.

[공식 문서](https://create.roblox.com/docs/production/promotion/content-ratings#generate-ratings)

## R-PUBLISH-REQUIREMENTS · Create and publish games and places
확인일: 2026-12-02 / 확인 범위: Release requirements

16세 이상 및 Trusted Friends 공개에는 정상 상태의 생성 2일 이상 계정, 연령 확인과 콘텐츠 관련 응답이 필요하다. 전 연령 공개에는 추가 인증·2단계 인증·구독 또는 수수료 선택·평가·전체 설문 요건이 적용된다. 첫 공개, 공개된 게임의 업데이트 및 대상 변경에 적용되는 공개 요건만 설명에 쓴다.

[공식 문서](https://create.roblox.com/docs/production/publishing/publish-games-and-places#release-requirements)

## R-PUBLISH-UPDATES · Update games
확인일: 2026-12-02 / 확인 범위: 소개 / Restart servers

새 버전을 게시해도 이전 버전의 서버와 접속자가 즉시 교체되지 않는다. 수업에서는 버전 내역을 먼저 확인하고 접근 가능한 새 버전의 세션에서 변경점을 점검한다.

[공식 문서](https://create.roblox.com/docs/projects/update-games)

## R-PUBLISH-VERSION · Version History
확인일: 2026-12-02 / 확인 범위: Create a save with version notes / Publish with version notes

클라우드 저장은 Save to Roblox with Notes에서 이름을 붙여 저장할 수 있다. 업데이트 게시에서는 File → Publish 뒤 Publish를 선택해 버전 이름을 입력한다. Version History는 저장 버전과 게시 버전을 표시한다.

[공식 문서](https://create.roblox.com/docs/projects/version-history)

## R-RECORDS-ATTRIBUTES · Instance
확인일: 2026-12-02 / 확인 범위: Methods: Instance:GetAttribute / Instance:SetAttribute

GetAttribute는 이름으로 속성값을 읽고 SetAttribute는 해당 값을 설정한다. State.Sync는 플레이어의 BestA와 BestB를 설정하며 JumpUpClient는 현재 탭의 값을 읽는다. 0은 이 게임의 초기값이다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Instance.md)

## R-RECORDS-DEPARTURE · Players
확인일: 2026-12-02 / 확인 범위: Event: Players.PlayerRemoving

PlayerRemoving은 플레이어가 게임을 떠나기 직전에 발생한다. 수업의 Bootstrap은 이때 State에서 해당 플레이어를 제거하며 이후 계산되는 A·B 순위에도 포함하지 않는다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Players.md)

## R-RECORDS-ROUNDING · math
확인일: 2026-12-02 / 확인 범위: math.floor

math.floor(x)는 x 이하 중 가장 큰 정수를 돌려준다. 수업의 양수 완주 시간을 정수 0.1초 단위로 비교하는 식과 빠른 값만 채택하는 규칙은 Records에 정의되어 있다.

[공식 문서](https://create.roblox.com/docs/reference/engine/libraries/math.md)

## R-RECORDS-SORT · table
확인일: 2026-12-02 / 확인 범위: table.sort

비교 함수가 true를 돌려주는 첫 원소를 두 번째 원소보다 앞에 둔다. 수업의 Records는 시간 단위가 작은 기록을 앞에 두며, 같은 시간에는 UserId로 목록 순서를 정하고 같은 순위 숫자를 부여한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/libraries/table.md)

## R-REMOTE-FINISH · Remote events and callbacks
확인일: 2026-12-02 / 확인 범위: Remote events / Server → client

RemoteEvent는 응답을 기다리지 않는 단방향 전달을 제공한다. FireClient의 첫 인자는 대상 Player이고 나머지 인자는 대상 클라이언트의 OnClientEvent가 받는다. 수업의 Finish 메시지와 전달 데이터는 제공 코드에 정의되어 있다.

[공식 문서](https://create.roblox.com/docs/scripting/events/remote.md)

## R-REMOTE-FIRE-SERVER · RemoteEvent
확인일: 2026-12-02 / 확인 범위: Method: FireServer / Event: OnServerEvent

FireServer는 클라이언트에서 서버의 OnServerEvent를 일으키고 서버에서는 호출한 Player를 함께 받는다. 수업의 취소 요청에서 서버가 해당 플레이어의 도전 상태를 초기화한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md)

## R-SCRIPT-LOCATIONS · Script types and locations
확인일: 2026-12-02 / 확인 범위: Script locations

ServerScriptService에 서버 쪽 로직을 두고 StarterPlayerScripts의 LocalScript는 플레이어가 들어왔을 때 클라이언트에서 실행된다. ReplicatedStorage는 두 실행 환경에 복제된다. JumpUpServer와 JumpUpClient는 이 수업 파일의 오브젝트 이름이다.

[공식 문서](https://create.roblox.com/docs/scripting/locations.md)

## R-SERVER-TIME · Workspace
확인일: 2026-12-02 / 확인 범위: Method: GetServerTimeNow

서버 기준 시각을 얻을 수 있다. 수업의 도전 로직은 출발·중간 확인 때의 시각으로 경과 시간을 비교한다. 최소 시간은 수업 게임 설정이다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/Workspace.md)

## R-STUDIO-ATTRIBUTES · Properties window
확인일: 2026-12-02 / 확인 범위: Property filter / Instance attributes

Studio Properties에 선택한 객체의 Attributes가 별도 영역으로 표시된다. Server 보기에서는 Players 아래 현재 플레이어의 런타임 속성을 관찰한다.

[공식 문서](https://create.roblox.com/docs/studio/properties.md)

## R-STUDIO-DOCKS · Studio interface
확인일: 2026-12-02 / 확인 범위: Layout customization / Pin windows

패널 또는 패널 묶음의 접기 버튼으로 패널을 가장자리에 고정해 3D 뷰포트를 넓힌다. 수업에서는 기록 창이 화면보다 넓을 때 쓴다.

[공식 문서](https://create.roblox.com/docs/studio/overview.md)

## R-STUDIO-EXPLORER · Explorer window
확인일: 2026-12-01 / 확인 범위: 소개 / Parent-child hierarchy / Object insertion

Window 메뉴 또는 Home에서 Explorer를 열 수 있으며, Workspace 아래에 3D 물체가 놓인다. 부모 행 옆의 화살표로 자식 항목을 펼친다.

[공식 문서](https://create.roblox.com/docs/studio/explorer.md)

## R-STUDIO-MULTICLIENT · Studio testing modes
확인일: 2026-12-02 / 확인 범위: Multi-client simulation

Server & Clients에서 클라이언트 수를 고르고 Play를 누르면 서버 한 개와 지정한 클라이언트 세션이 실행된다. End Session은 서버와 모든 클라이언트를 닫는다. 그림은 같은 절의 Mezzanine-Testing-Mode-Server-Clients.png에서 조작부를 발췌했다.

[공식 문서](https://create.roblox.com/docs/studio/testing-modes.md#multi-client-simulation)

## R-STUDIO-OUTPUT · Output window
확인일: 2026-12-02 / 확인 범위: 소개 / Toolbar

Window 메뉴와 Script 탭에서 Output을 열 수 있다. 스크립트 오류와 print 호출의 출력이 보인다.

[공식 문서](https://create.roblox.com/docs/studio/output.md)

## R-STUDIO-PROPERTIES · Properties window
확인일: 2026-12-01 / 확인 범위: 선택 대상과 창 제목 / 좌표 입력 / Property filter

Window 또는 Home에서 여는 Properties는 선택한 대상의 이름·클래스를 표시한다. 속성 필드에서 값을 편집하며 Size의 X·Y·Z 성분을 한꺼번에 또는 따로 입력할 수 있다.

[공식 문서](https://create.roblox.com/docs/studio/properties.md)

## R-STUDIO-SOLO-SIDES · Studio testing modes
확인일: 2026-12-02 / 확인 범위: Playtesting / Toggle client/server / Client Mode / Server Mode

Test와 Test Here에서는 각각 클라이언트와 서버 시뮬레이션이 실행된다. 상단 버튼으로 실행 환경을 전환하며 Server의 Explorer에 서버 측 스크립트가 표시된다. Stop은 테스트를 끝내고 편집 상태로 돌아간다.

[공식 문서](https://create.roblox.com/docs/studio/testing-modes.md)

## R-TEST-MODE · Studio testing modes
확인일: 2026-12-01 / 확인 범위: Playtesting: Test, Play, Stop / Toggle client/server: Client Mode

Test를 고른 뒤 Play를 누르면 아바타가 등장한다. Stop은 시뮬레이션을 끝내고 편집 상태로 복귀한다. 첫 테스트의 도구 화면은 공식 문서의 Mezzanine-Testing-Mode-Test.png를 그대로 사용해 Test와 Play 위치를 보여준다.

[공식 문서](https://create.roblox.com/docs/studio/testing-modes.md)
