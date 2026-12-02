# 점프업 타워 마을 · 강의용 게임

대상 Place: **100982281402489**, Universe: **10776263011**. 기본 규칙은 [기획서](../game-design.md)와 [게임 스펙](../../docs/phase-1/game-spec.md)을 따른다.

## 실행 및 설치

현재 Studio의 대상 체험에는 4일차 완성본을 설치한다. `WASD` 이동, `Space` 점프, 가까운 시설에서 `E`를 사용한다. 훈련 또는 A 완주로 20코인을 모아 공방에서 1단계를 구매한 뒤 B에 도전한다. 정상의 귀환 시설, 결과창의 귀환 버튼, 도전 중 취소 버튼을 이용할 수 있다.

각 일차를 별도로 재현하려면 새 Baseplate를 열고 플레이를 중지한 뒤, `installers/day-N.luau` 전체를 Studio **Command Bar**에 붙여 넣는다. 설치 후 Play로 확인한다. 외부 플러그인, Rojo, HTTPService, 데이터 저장 권한이 필요 없다. 교육용 메시 2종은 첫 설치 시 Roblox에서 로드하므로 네트워크 연결이 필요하다. 이후 `ServerStorage.JumpUpLessonLibrary`의 원형을 재사용한다.

**설치본은 일차별 시작/완료 예제를 복원하는 용도다.** 재설치하면 `JumpUpWorld`, `JumpUpServer`, `JumpUp`, `JumpUpClient`를 다시 만들므로 수강생의 기존 변경을 먼저 별도 Place에 저장한다. 수업 중에는 재설치하지 않고 Explorer에서 기존 오브젝트와 스크립트를 수정하며 누적 개발한다. 최초 기본 바닥과 SpawnLocation은 `ServerStorage.JumpUpOriginalBackup`에 보관한다. 다른 이름의 사용자 오브젝트는 건드리지 않는다.

| 설치 파일 | 누적 결과물 (수업 적용 시점) | 확인할 행동 |
|---|---|---|
| [day-1.luau](installers/day-1.luau) | 공통 마을, A, 비교 코너, 이동 안내 *(2일차 1교시 아트 진입용)* | 마을·조명·비교 소품 확인, 기본 점프로 5개 발판 이동 |
| [day-2.luau](installers/day-2.luau) | 훈련, 코인, 3단계 강화, 성장 체험대 *(2일차 2~3교시)* | 훈련 4회 → 20코인 → 점프 1단계 |
| [day-3.luau](installers/day-3.luau) | B, 출발/중간/완주, 보상, 취소, 결과창 *(3일차)* | A/B 완주, 중복 보상 방지, 실패·재도전 |
| [day-4.luau](installers/day-4.luau) | 코스별 서버 순위, 개인 최고 기록 *(4일차)* | A/B 기록, 동점, 2명 동시 도전 |

설치본은 강사 제공 기반 코드를 포함하며 `Config.Day`로 기능을 단계별 활성화한다. 월드는 설치 시 일차별로 실제 오브젝트를 생성한다. 이후 기능을 연결하는 실습은 [4일 개발 안내](four-day-guide.md)를 따른다.

## 수정 위치

| 목적 | Studio 위치 | 원본 파일 |
|---|---|---|
| 보상·가격·점프·입장 조건 | `ReplicatedStorage.JumpUp.Config` | [Config.luau](src/Config.luau) |
| 훈련·구매 조건과 처리 | `ServerScriptService.JumpUpServer.Economy` | [Economy.luau](src/Economy.luau) |
| 출발·순서 확인·완주 | `ServerScriptService.JumpUpServer.Challenge` | [Challenge.luau](src/Challenge.luau) |
| 동점·최고 기록 | `ServerScriptService.JumpUpServer.Records` | [Records.luau](src/Records.luau) |
| 안내·버튼·기록창 | `StarterPlayer.StarterPlayerScripts.JumpUpClient` | [HUD.client.luau](src/HUD.client.luau) |
| Roblox 사각 스터드 표면·블록 장식 | `Workspace.JumpUpWorld.StudDetails` | [StudStyle.luau](src/StudStyle.luau) |
| 교육용 메시·텍스처 | `Workspace.JumpUpWorld.AssetExamples` | [LessonAssets.luau](src/LessonAssets.luau) |
| 시설·발판 배치 | `Workspace.JumpUpWorld` | [World.luau](src/World.luau) |
| 제공 기반·이벤트 연결 | `JumpUpServer.State` / `Bootstrap` | [State.luau](src/State.luau), [Bootstrap.server.luau](src/Bootstrap.server.luau) |

월드 표지는 설치할 때 설정값으로 생성된다. 수업 중 Config 값을 바꾼 경우 표지/ProximityPrompt 문구도 새 값에 맞추어 수정한다. HUD 가격과 보상 처리는 설정을 직접 참조한다.

로컬 원본 수정 후 `python3 lecture-project/game/build_installers.py`를 실행하면 네 설치본을 다시 만든다. 테스트 소스는 `tests/`에 있으며 배포 설치본에는 포함되지 않는다.

## 구현 범위

- 한 접속 세션에 한정한 코인, 점프 단계, 코스별 최고 기록과 총 완주 횟수.
- 서버에서 훈련 간격·시설 거리·생존·잔액·진행 상태를 검사한다. RemoteEvent는 취소와 기록 조회만 허용하며 호출 간격을 제한한다.
- 출발과 ③번 발판 순서, 서버 시간, 도착 위치를 검사한다. 모든 발판을 밟도록 강제하지 않는다. 고단계의 지름길도 ③번 지점은 지나야 한다.
- 입문용 검증은 완전한 이동 안티치트가 아니다. 클라이언트 이동 소유권을 포함한 상용 보안 강화는 별도 범위다.
- 플레이어끼리 충돌하지 않아 길막 없이 같은 코스에 도전할 수 있다.
- 순위 시간은 정수 0.1초로 저장한다. 동점은 공동 순위이며 같은 시간으로는 당시 단계를 덮어쓰지 않는다.
- 저장·결제는 추가하지 않았다. 월드와 게임 판정은 기본 Part를 사용하고, 비교 코너의 메시·텍스처 소품 2종만 외부 에셋을 참조한다. [에셋 출처와 수정 안내](assets.md).

[검증 결과와 배포 상태](verification.md)를 확인한다. 비공개 게시, 공개 설정, 다른 계정의 실제 접속은 서로 별도 항목으로 기록한다.
