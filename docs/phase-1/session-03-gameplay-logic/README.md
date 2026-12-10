# 3회차 타워 게임 완성하기

웹 슬라이드: [3회차 강의 슬라이드](../../../lectures/03/index.html) · [편집 원본](../../../lectures/03/lesson.py) · [따라하기 실습 가이드](../../../lectures/03/materials/PRACTICE-GUIDE.md) · [실습 스크립트 7종](../../../lectures/03/materials/scripts/) · [내용 검증 기록](../../../lectures/03/materials/verification.md)

2026-12-10(목) 15:00~18:00 · 기초 응용 · [공식 자료](official-resources.md) · [전체 설계](../README.md) · [슬라이드 작성 지침](../../../lectures/authoring/README.md)

> **작성 완료:** 3회차 전체 1·2·3교시(총 33장, 표지 1 + 본문 32 · 코어 루프 설계도 및 입문자 핵심 개념 4장 보강 포함)의 공식 문서 검증·도식 22종 제작·빌드·레이아웃 검사·육안 검토를 모두 완료했다.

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

### 15시 게임 루프와 진행 시스템 (2~13장 · 12장 · 작성 완료)

1교시에서는 2일차 타워 맵에 코어 게임 루프의 뼈대인 진행 기록(`leaderstats`), 체크포인트, 정상 완주 보상을 구현해, 도전·진행·완주·재도전이 자연스럽게 이어지는 게임 구조를 완성한다. 공식 `Core loops`(`Explore · Fight · Upgrade`) 이론에서 바로 우리 타워 구현용 4단계 설계도(① 기록 그릇·규칙 → ② 진행·부활 → ③ 완주 보상·귀환 → ④ 2교시 상점·강화)를 제시한 뒤, ①→②→③ 순서로 개념 이해와 실습을 완료해 2교시 `Upgrade`(진행 엔진)로 연결한다.

| 시간 | 슬라이드 | 내용 |
|---|---|---|
| 15:00~15:02 | [2장](../../../lectures/03/index.html#/2) | 도입 · 게임 루프와 진행 시스템 |
| 15:02~15:05 | [3장](../../../lectures/03/index.html#/3) | 코어 게임 루프 (Roblox 공식 3단계) |
| 15:05~15:07 | [4장](../../../lectures/03/index.html#/4) | 타워 게임 코어 루프 (핵심 4가지 요소 설계도) |
| 15:07~15:10 | [5장](../../../lectures/03/index.html#/5) | ① 개념 · `leaderstats` 구조와 자동 리더보드 |
| 15:10~15:13 | [6장](../../../lectures/03/index.html#/6) | ① 개념 · `GameConfig` `ModuleScript` 단일 관리 |
| 15:13~15:22 | [7장](../../../lectures/03/index.html#/7) | ① 실습 · 설정과 리더보드 (9분) |
| 15:22~15:25 | [8장](../../../lectures/03/index.html#/8) | ② 개념 · 리스폰 위치 조정 (`CFrame` · `Vector3`) |
| 15:25~15:28 | [9장](../../../lectures/03/index.html#/9) | ② 개념 · 체크포인트 갱신과 `PivotTo` 복귀 |
| 15:28~15:31 | [10장](../../../lectures/03/index.html#/10) | ③ 개념 · 정상 완주 판정과 플레이어별 `debounce` |
| 15:31~15:44 | [11장](../../../lectures/03/index.html#/11) | ②·③ 실습 · 체크포인트와 완주 (13분) |
| 15:44~15:52 | [12장](../../../lectures/03/index.html#/12) | ③ 실습 · HUD `.Changed` 실시간 연동과 검증 (8분) |
| 15:52~16:00 | [13장](../../../lectures/03/index.html#/13) | 진행 루프 정리 · `MyTowerDay3.rbxl` 저장 · 휴식 |

[1교시 슬라이드](../../../lectures/03/index.html#/2) · [1교시 강사 노트](../../../lectures/03/materials/first-hour-notes.md) · [내용 검증 기록](../../../lectures/03/materials/verification.md)

### 16시 통신과 능력 업그레이드 (14~23장 · 10장 · 작성 완료)

2교시에서는 `RemoteEvent`로 클라이언트 UI와 서버 로직을 연결해, 코인으로 점프력과 이동속도를 강화하는 상점·업그레이드 시스템을 만든다. `RemoteEvent` 개념 직후 `Remotes`·`GameConfig` 실습을 진행하고, 이어서 서버 권한 검증·능력 적용·플레이어별 상태 테이블 개념을 익힌 직후 서버 검증·상점 UI·5단계 통합 검증 실습으로 연결한다.

| 시간 | 슬라이드 | 내용 |
|---|---|---|
| 16:00~16:02 | [14장](../../../lectures/03/index.html#/14) | 도입 · 통신과 능력 업그레이드 |
| 16:02~16:06 | [15장](../../../lectures/03/index.html#/15) | ① 개념 · `RemoteEvent` 양방향 통신 (`FireServer` · `FireClient`) |
| 16:06~16:13 | [16장](../../../lectures/03/index.html#/16) | ① 실습 · `Remotes` 폴더와 업그레이드 표 추가 (7분) |
| 16:13~16:17 | [17장](../../../lectures/03/index.html#/17) | ② 개념 · 서버 권한 검증 (Server Authority) |
| 16:17~16:21 | [18장](../../../lectures/03/index.html#/18) | ② 개념 · 점프·스피드 단계 적용과 `CharacterAdded` 부활 유지 |
| 16:21~16:25 | [19장](../../../lectures/03/index.html#/19) | ② 개념 · 플레이어별 상태 테이블과 1-based 인덱스 (`lv + 1`) |
| 16:25~16:37 | [20장](../../../lectures/03/index.html#/20) | ② 실습 · 서버 구매 검증·적용·알림 구현 (12분) |
| 16:37~16:48 | [21장](../../../lectures/03/index.html#/21) | ③ 실습 · 상점 UI와 결과 알림 배너 연결 (11분) |
| 16:48~16:56 | [22장](../../../lectures/03/index.html#/22) | ③ 실습 · 5단계 성장 루프 통합 검증 (8분) |
| 16:56~17:00 | [23장](../../../lectures/03/index.html#/23) | 성장 루프 정리 · `MyTowerDay3.rbxl` 저장 · 휴식 |

[2교시 슬라이드](../../../lectures/03/index.html#/14) · [2교시 강사 노트](../../../lectures/03/materials/second-hour-notes.md) · [내용 검증 기록](../../../lectures/03/materials/verification.md)

### 17시 사운드·연출과 게임 완성 (24~33장 · 10장 · 작성 완료)

3교시에서는 사운드·파티클·부드러운 애니메이션·조명 연출로 게임의 손맛(Game Feel)을 높이고, 전체 플레이 QA를 거쳐 완성본 `MyTowerDay3.rbxl`을 마무리한다. 사운드·파티클 개념 직후 오디오·폭죽 실습을 진행하고, 이어서 `UDim2` 반응형 좌표·조명 테마 개념 직후 배너 Tween·조명 마감 실습과 6대 QA 최종 검증으로 마무리한다.

| 시간 | 슬라이드 | 내용 |
|---|---|---|
| 17:00~17:02 | [24장](../../../lectures/03/index.html#/24) | 도입 · 사운드·연출과 게임 완성 |
| 17:02~17:05 | [25장](../../../lectures/03/index.html#/25) | 개념 · Game Feel 3요소와 타워 이벤트 피드백 매핑 |
| 17:05~17:09 | [26장](../../../lectures/03/index.html#/26) | ① 개념 · `SoundService` 2D 사운드와 `BasePart` 3D 공간음 비교 |
| 17:09~17:13 | [27장](../../../lectures/03/index.html#/27) | ① 개념 · `ParticleEmitter` 폭죽과 `TweenService` 모션 |
| 17:13~17:24 | [28장](../../../lectures/03/index.html#/28) | ① 실습 · BGM·이벤트 효과음과 정상 폭죽 파티클 연결 (11분) |
| 17:24~17:28 | [29장](../../../lectures/03/index.html#/29) | ② 개념 · `UDim2` (`Scale`·`Offset`)와 `AnchorPoint` 반응형 UI |
| 17:28~17:32 | [30장](../../../lectures/03/index.html#/30) | ② 개념 · `Lighting` · `Sky` · `Atmosphere` 타워 테마 마감 |
| 17:32~17:41 | [31장](../../../lectures/03/index.html#/31) | ② 실습 · 배너·발판 Tween 연출과 조명 테마 마감 (9분) |
| 17:41~17:53 | [32장](../../../lectures/03/index.html#/32) | ③ 실습 · 완성 게임 6대 QA 체크리스트 최종 검증 (12분) |
| 17:53~18:00 | [33장](../../../lectures/03/index.html#/33) | 3일차 완성 · `MyTowerDay3.rbxl` 최종 저장 · 4일차 로드맵 |

[3교시 슬라이드](../../../lectures/03/index.html#/24) · [3교시 강사 노트](../../../lectures/03/materials/third-hour-notes.md) · [내용 검증 기록](../../../lectures/03/materials/verification.md)
