# 3회차 타워 게임 완성하기

웹 슬라이드: [3회차 강의 슬라이드](../../../lectures/03/index.html) · [편집 원본](../../../lectures/03/lesson.py) · [내용 검증 기록](../../../lectures/03/materials/verification.md)

2026-12-10(목) 15:00~18:00 · 기초 응용 · [공식 자료](official-resources.md) · [전체 설계](../README.md) · [슬라이드 작성 지침](../../../lectures/authoring/README.md)

> **작성 완료:** 3회차 전체 1·2·3교시(총 29장, 표지 1 + 본문 28)의 공식 문서 검증·도식 18종 제작·빌드·레이아웃 검사·육안 검토를 모두 완료했다.

## 2일차 전달 요약과 3일차 목표

2일차에서 완성한 `MyTowerDay2.rbxl`(80×80 타워 Obby · 킬파트/사라지는 발판/부스트 패드 · `ScreenGui`/`SurfaceGui`/HUD)을 기반으로, **코어 게임 루프(진행·체크포인트·완주·보상)** → **서버–클라이언트 통신과 점프·스피드 능력 업그레이드** → **사운드·이펙트·조명 폴리싱과 6대 QA 검증**을 거쳐 하나의 완성된 게임 `MyTowerDay3.rbxl`을 완성한다. 영구 저장(`DataStoreService`)과 2인 멀티플레이·게시는 4일차로 연결한다.

## 3회차 슬라이드 제작 지침 (1주차 기준)

모든 슬라이드는 [lectures/authoring/README.md](../../../lectures/authoring/README.md)의 5단계 워크플로우와 문체·디자인·검증 기준을 그대로 따른다.

1. **스토리와 화면 분리:** 아래 확정된 교시별 1문단·장별 1문장 맥락은 강사 노트(`note`)의 `[맥락]`에만 기록하고, 슬라이드 본문에 그대로 복사하지 않는다.
2. **명사구·개조식 문체 (마침표 생략):** 제목 16자 이내, 리드 35자 이내(1줄), 포인트 소제목 12자 이내, 포인트 본문 40자 이내(1~2줄), 표 최대 3열(`split`)/4열(`single`) × 4행.
3. **시각 자료 필수 배치 (빈 공간 최소화):** 모든 본문 장에 공식 화면·실제 Studio 캡처·공통 톤(`#256747`) 도식 또는 12줄 이내 코드 블록을 배치한다. 핵심 내용이 이미 담긴 와이드 도식은 `body=None` 단일 와이드 이미지(캡션 생략)로 배치한다.
4. **공식 원문 1차 검증:** 모든 Roblox API(`Players.PlayerAdded`, `leaderstats`, `ModuleScript`, `RemoteEvent`, `Humanoid.JumpHeight`/`WalkSpeed`, `Sound`, `ParticleEmitter`, `TweenService`, `Lighting` 등)는 공식 Creator Hub 원문을 직접 확인해 `official-sources.json`에 기록하고 `status='verified'`·`source_ids`·`review_note`를 기재한다.
5. **빌드·자동 검사·육안 검토:** `npm run build` · `npm test` · `npm run test:layout` 통과 후 렌더링 PNG 스크린샷을 직접 육안 검토하고, 본 문서의 슬라이드 번호와 딥링크(`#/N`)를 동기화한다.

## 확정된 교시별 맥락 (1문단)

### 15시 게임 루프와 진행 시스템 (2~11장 · 작성 완료)

1교시에서는 2일차에 만든 타워 맵(`MyTowerDay2.rbxl`)에 리더보드·체크포인트·완주 보상을 더해, 시작부터 완주와 재도전까지 하나로 이어지는 게임 루프를 완성한다. 기믹과 HUD만 있는 맵은 아직 놀이터에 가깝지만, 도전·진행·완주·보상·재도전이 자연스럽게 순환하는 코어 게임 루프가 갖춰져야 비로소 하나의 게임이 된다. 이 진행 기록을 관리하기 위해 Roblox에서는 `Players.PlayerAdded` 시점에 `leaderstats` 폴더와 `IntValue` 값 객체를 만들어, 우측 상단 기본 리더보드에 스테이지·코인·완주 횟수가 자동으로 표시되게 한다. 이때 완주 보상이나 구간 수처럼 여러 스크립트가 함께 쓰는 수치는 `ReplicatedStorage`의 `ModuleScript`(`GameConfig`) 한곳에 모아 두어야 나중에 밸런스를 수정하기 쉽다. 진행 단계가 준비되면 타워 층별 체크포인트에 닿았을 때(`Touched`) 현재 `Stage`보다 높은 번호인 경우에만 기록을 올리고, 캐릭터가 떨어져 부활(`CharacterAdded`)할 때 마지막 체크포인트 위치로 돌아오게 만든다. 이어서 정상 완주 패드(`Finish`)에서는 `debounce`와 완주 상태를 함께 확인해 한 번의 완주에 보상이 중복 지급되지 않도록 막고, 코인과 완주 횟수를 올린 뒤 출발점으로 돌려보내 다음 도전으로 이어지게 한다.

| 시간 | 슬라이드 | 내용 |
|---|---|---|
| 15:00~15:02 | [2장](../../../lectures/03/index.html#/2) | 1교시 도입 · 게임 루프와 진행 시스템 |
| 15:02~15:05 | [3장](../../../lectures/03/index.html#/3) | 코어 게임 루프 (놀이터 vs 완성된 게임) |
| 15:05~15:08 | [4장](../../../lectures/03/index.html#/4) | `leaderstats` 구조와 기본 리더보드 연동 |
| 15:08~15:11 | [5장](../../../lectures/03/index.html#/5) | `GameConfig` `ModuleScript` 단일 관리 구조 |
| 15:11~15:14 | [6장](../../../lectures/03/index.html#/6) | 체크포인트 진행 갱신과 `CharacterAdded` · `PivotTo` 복귀 |
| 15:14~15:17 | [7장](../../../lectures/03/index.html#/7) | 정상 완주 판정과 플레이어별 `debounce` 중복 방지 |
| 15:17~15:29 | [8장](../../../lectures/03/index.html#/8) | 실습 ① 설정과 리더보드 (12분) |
| 15:29~15:44 | [9장](../../../lectures/03/index.html#/9) | 실습 ② 체크포인트와 완주 (15분) |
| 15:44~15:52 | [10장](../../../lectures/03/index.html#/10) | 실습 ③ HUD `.Changed` 실시간 연동과 검증 (8분) |
| 15:52~16:00 | [11장](../../../lectures/03/index.html#/11) | 1교시 정리 · `MyTowerDay3.rbxl` 저장 · 휴식 5분 |

[1교시 슬라이드](../../../lectures/03/index.html#/2) · [1교시 강사 노트](../../../lectures/03/materials/first-hour-notes.md) · [내용 검증 기록](../../../lectures/03/materials/verification.md)

### 16시 통신과 능력 업그레이드 (12~20장 · 작성 완료)

2교시에서는 `RemoteEvent`로 클라이언트 UI와 서버 로직을 연결해, 코인으로 점프력과 이동속도를 강화하는 상점·업그레이드 시스템을 만든다. 2일차에 만든 `LocalScript`의 UI 버튼 클릭만으로는 서버의 코인이나 캐릭터 능력을 안전하게 바꿀 수 없기 때문에, `ReplicatedStorage`에 둔 `RemoteEvent`로 클라이언트는 요청(`FireServer`)을 보내고 서버는 처리 결과(`FireClient`)를 돌려준다. 이때 클라이언트가 보낸 가격이나 잔액을 그대로 믿으면 조작에 취약해지므로, 실제 가격 조회와 잔액 비교(`Coins >= Price`), 차감, 능력 적용은 반드시 서버가 최종 확인하고 실행해야 한다. 점프 높이(`JumpHeight`)와 이동속도(`WalkSpeed`)의 단계별 가격과 목표 수치는 `GameConfig`에 정리해 두고, 구매 직후 즉시 반영하는 동시에 `CharacterAdded`에서도 다시 적용해야 캐릭터가 떨어져 부활한 뒤에도 강화 효과가 그대로 남는다.

| 시간 | 슬라이드 | 내용 |
|---|---|---|
| 16:00~16:02 | [12장](../../../lectures/03/index.html#/12) | 2교시 도입 · 통신과 능력 업그레이드 |
| 16:02~16:06 | [13장](../../../lectures/03/index.html#/13) | `RemoteEvent` 양방향 통신 (`FireServer` · `FireClient`) |
| 16:06~16:10 | [14장](../../../lectures/03/index.html#/14) | 서버 권한 검증 (Server Authority) |
| 16:10~16:15 | [15장](../../../lectures/03/index.html#/15) | 점프·스피드 단계 적용과 `CharacterAdded` 부활 유지 |
| 16:15~16:23 | [16장](../../../lectures/03/index.html#/16) | 실습 ① `Remotes` 폴더와 업그레이드 표 추가 (8분) |
| 16:23~16:35 | [17장](../../../lectures/03/index.html#/17) | 실습 ② 서버 구매 검증·적용·알림 구현 (12분) |
| 16:35~16:47 | [18장](../../../lectures/03/index.html#/18) | 실습 ③ 상점 UI와 결과 알림 배너 연결 (12분) |
| 16:47~16:55 | [19장](../../../lectures/03/index.html#/19) | 실습 ④ 5단계 성장 루프 통합 검증 (8분) |
| 16:55~17:00 | [20장](../../../lectures/03/index.html#/20) | 2교시 정리 · `MyTowerDay3.rbxl` 저장 · 휴식 |

[2교시 슬라이드](../../../lectures/03/index.html#/12) · [2교시 강사 노트](../../../lectures/03/materials/second-hour-notes.md) · [내용 검증 기록](../../../lectures/03/materials/verification.md)

### 17시 사운드·연출과 게임 완성 (21~29장 · 작성 완료)

3교시에서는 사운드·파티클·부드러운 애니메이션·조명 연출로 게임의 손맛(Game Feel)을 높이고, 전체 플레이 QA를 거쳐 완성본 `MyTowerDay3.rbxl`을 마무리한다. 같은 점프와 완주라도 청각(BGM·효과음), 시각(파티클·색 변화), 움직임(`TweenService` 모션) 피드백이 어우러지면 플레이어의 몰입감과 성취감이 크게 달라진다. `SoundService`나 `LocalScript`에서 재생하는 효과음은 해당 플레이어에게만 깔끔하게 들리고, `Workspace` 파트 안에 둔 사운드는 거리에 따라 크기가 달라지는 3D 공간음으로 동작한다. `ParticleEmitter`로 체크포인트와 정상 완주에 축하 폭죽을 터뜨리고, `TweenService`를 사용하면 코드 몇 줄만으로 부드럽게 움직이는 발판이나 자연스러운 알림 배너를 만들 수 있다. `Lighting`의 `ClockTime`·`Brightness`와 `Sky`·`Atmosphere`를 타워 테마에 맞게 조정하면, 같은 블록 맵도 낮·노을·야경 등 뚜렷한 개성을 가진 월드로 완성된다.

| 시간 | 슬라이드 | 내용 |
|---|---|---|
| 17:00~17:02 | [21장](../../../lectures/03/index.html#/21) | 3교시 도입 · 사운드·연출과 게임 완성 |
| 17:02~17:06 | [22장](../../../lectures/03/index.html#/22) | Game Feel 3요소와 타워 이벤트 피드백 매핑 |
| 17:06~17:10 | [23장](../../../lectures/03/index.html#/23) | `SoundService` 2D 사운드와 `BasePart` 3D 공간음 비교 |
| 17:10~17:14 | [24장](../../../lectures/03/index.html#/24) | `ParticleEmitter` 폭죽과 `TweenService` 모션 |
| 17:14~17:17 | [25장](../../../lectures/03/index.html#/25) | `Lighting` · `Sky` · `Atmosphere` 타워 테마 마감 |
| 17:17~17:29 | [26장](../../../lectures/03/index.html#/26) | 실습 ① BGM·이벤트 효과음과 정상 폭죽 파티클 연결 (12분) |
| 17:29~17:39 | [27장](../../../lectures/03/index.html#/27) | 실습 ② 배너·발판 Tween 연출과 조명 테마 마감 (10분) |
| 17:39~17:52 | [28장](../../../lectures/03/index.html#/28) | 실습 ③ 완성 게임 6대 QA 체크리스트 최종 검증 (13분) |
| 17:52~18:00 | [29장](../../../lectures/03/index.html#/29) | 3일차 완성 · `MyTowerDay3.rbxl` 최종 저장 · 4일차 로드맵 |

[3교시 슬라이드](../../../lectures/03/index.html#/21) · [3교시 강사 노트](../../../lectures/03/materials/third-hour-notes.md) · [내용 검증 기록](../../../lectures/03/materials/verification.md)
