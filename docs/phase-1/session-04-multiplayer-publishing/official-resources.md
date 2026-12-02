# 4회차 공식 학습자료

첫 확인일은 2026-11-12이며 3교시 게시·접속 근거는 2026-12-02에 재확인했다. Studio 화면과 게시 요건은 수업 직전 다시 확인한다.

| ID | 공식 문서와 읽을 범위 | 핵심 내용 | 수업 적용과 우선순위 |
|---|---|---|---|
| S4-01 | [Client-server runtime](https://create.roblox.com/docs/projects/client-server) — Server, Client, Replication | 서버가 상태를 관리하며 연결된 클라이언트와 동기화 | 15시 역할 구분, 필수 개념 |
| S4-02 | [Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote) — Remote events, Quick reference | RemoteEvent의 단방향 전달, FireServer·FireClient·FireAllClients | 15시 서버에서 개인 완주 알림 전달, 기초 응용 |
| S4-03 | [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — Validating remote inputs | 클라이언트 요청을 서버에서 검증 | 보상·기록의 결정 주체 설명, 강사 참고 |
| S4-04 | [Leaderboards](https://create.roblox.com/docs/players/leaderboards) — Session leaderboards | leaderstats는 현재 서버의 수치 표시에 사용 | 16시 완주 횟수 비교, 기초 응용 |
| S4-05 | [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes) — Toggle client/server, Multi-client simulation | Client/Server 전환과 Server & Clients에서 여러 접속 실행 | 15시 관찰, 16시 2인 테스트, 필수 실습 |
| S4-06 | [Create and publish games and places](https://create.roblox.com/docs/production/publishing/publish-games-and-places) — Publish games, Release games, Target audience, Release requirements | 게시·공개·대상 설정과 계정 조건 | 17시 배포, 수업 전 강사 필수 확인 |
| S4-07 | [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings#generate-ratings), [Configure games and places](https://create.roblox.com/docs/projects/configure-games#copy-landing-page-link) | 실제 게임 콘텐츠에 맞춘 등급 설문, 상세 페이지 URL | 17시 등급 상태와 별도 계정 접속 확인 |
| S4-08 | [Version History](https://create.roblox.com/docs/projects/version-history), [Update games](https://create.roblox.com/docs/projects/update-games) | 게시 버전과 버전 이름, 이전 서버가 유지될 수 있는 범위 | 17시 수정 사항 재게시 및 최신 세션 확인 |

## 최신 문서에서 반영할 사항

기존 `publish-experiences-and-places` 주소는 조사 시 `publish-games-and-places`로 이동했다. 자료에는 최종 주소를 사용한다.

현재 게시 문서는 초기 게시 후 접근이 제한되며, 공개 대상에 따라 별도 요건이 적용된다고 안내한다. 16세 이상 및 Trusted Friends 대상 공개에는 정상 상태의 생성 2일 이상 계정, 연령 확인, 콘텐츠 관련 응답 등이 명시되어 있다. 전 연령 공개에는 추가 인증·2단계 인증·구독 또는 수수료 조건·평가 등이 있다. 전체 세부 조건은 S4-06의 Release requirements에서 재확인한다. 유료 절차는 이 강의의 필수 과제로 두지 않는다.

현재 리더보드 문서에는 세션용 Here와 영구 기록용 Friends·Global이 구분되어 있으며, 영구 순위 기능에는 베타 안내가 있다. 강의는 세션 기록으로 한정한다. `IsPrimary`·`Priority`는 통계 항목의 표시 순서를 다루므로, 이를 최단 시간 플레이어 정렬 기능으로 설명하지 않는다. 시간 순위 UI는 수업 템플릿에서 별도로 제공할 설계다.

## 멀티플레이 및 게시 확인 항목

교시 실습은 두 창에서 잔액과 기록을 비교한다. 아래 항목은 강사가 참고할 제품 검증 범위다.

1. A의 훈련·구매가 B의 자원을 바꾸지 않는다.
2. A와 B가 각각 완주했을 때 기록과 보상이 개별 반영된다.
3. 도착 지점을 반복 접촉해도 같은 도전의 보상은 한 번만 지급된다.
4. 사망·재도전 후 진행 상태가 정상이다.
5. 완주 알림은 의도한 수신자에게 표시된다.
6. 게시 후 별도 계정의 실제 접근 범위를 확인한다.
