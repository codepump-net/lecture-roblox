# 2회차 3교시 강사 노트

17:00~18:00 · 도입 2분 · 파트 기믹 3종·실습 ① 22분 · ScreenGui·SurfaceGui·Decal·이미지·폰트·실습 ② 28분 · 통합 검증·저장 8분 · [강의 슬라이드](../index.html)

## [30장](../index.html#/30) · 타워맵 기믹과 인터페이스

[맥락] 3교시에서는 타워 파트에 서버 Script 기믹을 적용하고, ScreenGui·SurfaceGui·Decal과 이미지·텍스처·폰트로 게임 인터페이스를 완성합니다.

17:00~17:02 · 3교시 도입. 이제 1·2교시에서 익힌 개발환경과 Script/LocalScript·Luau 문법을 어제 만든 80×80 타워맵에 직접 적용해 파트 기믹과 게임 인터페이스를 모두 완성한다.

참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md

## [31장](../index.html#/31) · 타워 적용 지도

[맥락] 게임의 물리 규칙은 `Workspace`의 `Script`로, 시각 안내와 조작은 `Decal`·`Texture`·`SurfaceGui`·`ScreenGui`(`LocalScript`)로 나누어 구현합니다.

17:02~17:05 · 적용 지도. 3교시가 두 부분(파트 스크립트 20분 + 인터페이스·이미지·폰트 30분 + 전체 완주 저장 10분)으로 나뉨을 한눈에 안내한다.

이미지 출처: 1일차 80×80 타워 예제(ObbySample)와 3교시 Part A·Part B 적용 구성을 정리한 교육용 와이드 도식
참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md

## [32장](../index.html#/32) · 파트 예제 ① 킬파트

[맥락] `Touched` 이벤트로 닿은 대상의 `Humanoid`를 찾아 `Health = 0`으로 설정하면 닿는 즉시 리스폰되는 킬파트를 만들 수 있습니다.

17:05~17:08 · 파트 예제 ① 킬파트. 2교시에서 배운 `Touched:Connect`와 `if` 조건문을 딱 8줄로 응용한 첫 실전 기믹이다. 빨간 `Neon` 재질을 주면 플레이어가 위험 구역임을 즉시 알아본다. 제공 예제 `ObbySample`의 `Preview.Damage.DamageBrick`을 열어 비교하면 즉시 사망(`Health = 0`) 대신 `TakeDamage(20)` + 1초 debounce로 체력만 깎는 변형을 보여 줄 수 있으며, 구버전 `wait(1)`→`task.wait(1)`·`hit.parent`→`hit.Parent` 개선 포인트도 함께 짚는다.

참고 문서: Roblox Creator Hub BasePart.Touched · Humanoid

### 참고 자료
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-EVENT-CONNECT · Use parameters and events](https://create.roblox.com/docs/tutorials/fundamentals/coding-2/use-parameters-and-events.md) *(확인일: 2026-12-02 · Connect to an event / 이벤트 예제)*
- [R-LUAU-IF · Control structures](https://create.roblox.com/docs/luau/control-structures.md) *(확인일: 2026-12-02 · If statements)*
- [R-JUMP-HEIGHT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Properties: JumpHeight / UseJumpPower)*

## [33장](../index.html#/33) · 파트 예제 ② 사라지는 발판

[맥락] `Touched`와 `debounce`를 결합해 밟은 뒤 잠시 후 `Transparency = 1`·`CanCollide = false`로 사라지고 `task.wait()` 후 복구되는 발판을 구현합니다.

17:08~17:11 · 파트 예제 ② 사라지는 발판. 1일차 28장의 `Transparency`·`CanCollide`와 2교시 `debounce`·`task.wait()`가 그대로 결합된다. 0.5초·2초 숫자를 바꾸면 난이도를 자유롭게 조절할 수 있다. 제공 예제 `ObbySample`의 `Test_3.Sphere.DisappearPart`를 열어 보면 같은 구조에 `TweenService`만 더해 1초 동안 서서히 투명해지고 복구되는 연출로 확장할 수 있음을 보여 준다.

참고 문서: Roblox Creator Hub BasePart · task

### 참고 자료
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-TASK-LIB · task](https://create.roblox.com/docs/reference/engine/libraries/task.md) *(확인일: 2026-12-09 · Description / task.wait / task.spawn / task.defer)*
- [R-LUAU-IF · Control structures](https://create.roblox.com/docs/luau/control-structures.md) *(확인일: 2026-12-02 · If statements)*

## [34장](../index.html#/34) · 파트 예제 ③ 부스트 패드

[맥락] `Humanoid`의 `JumpHeight`(`UseJumpPower = false`)나 `WalkSpeed`를 잠시 높였다가 되돌려 높은 구간을 넘는 부스트 패드를 만듭니다.

17:11~17:14 · 파트 예제 ③ 부스트 패드. `Humanoid` 속성 이름만 바꾸면 점프 패드와 스피드 패드를 똑같은 코드 구조로 만들 수 있음을 강조한다.

참고 문서: Roblox Creator Hub Humanoid · BasePart.Touched · task

### 참고 자료
- [R-JUMP-HEIGHT · Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md) *(확인일: 2026-12-02 · Properties: JumpHeight / UseJumpPower)*
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-TASK-LIB · task](https://create.roblox.com/docs/reference/engine/libraries/task.md) *(확인일: 2026-12-09 · Description / task.wait / task.spawn / task.defer)*

## [35장](../index.html#/35) · 실습 ① 타워 파트 기믹

[맥락] 내 80×80 타워맵에 킬파트 1구간과 사라지는 발판(또는 부스트 패드)을 직접 배치·연결하고 `Play`로 동작을 검증합니다.

17:14~17:24 · 개인 실습 ① (10분). 하나를 제대로 만들고 테스트한 뒤 `Duplicate`하면 스크립트까지 함께 복사되는 효율적인 제작 습관을 익힌다. 여유 있는 수강생은 `ObbySample` 안의 `DamageBrick`·`DisappearPart`·`SfxPart`·`RotatePart`·`CelebrationTrigger` 스크립트를 직접 열어 보거나 파트를 복제해 응용해 볼 수 있다. 전체 실습 스크립트와 `ObbySample` 경로표는 `lectures/02/materials/scripts/README.md`에 정리되어 있다.

이미지 출처: 3교시 파트 기믹 3종 적용 체크리스트 교육용 와이드 도식
참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md

### 참고 자료
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-OBBY-DUPLICATE · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · Duplicate and paste / Contextual options)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [36장](../index.html#/36) · 게임 인터페이스 3대 유형

[맥락] 플레이어 화면에 고정되는 `ScreenGui`, 3D 파트 면에 UI를 띄우는 `SurfaceGui`, 파트 면에 이미지를 입히는 `Decal`·`Texture`의 역할과 차이를 구분합니다.

17:24~17:29 · UI 컨테이너 3종 비교. 공식 문서 실제 화면 3종을 나란히 보며 "화면 고정 = ScreenGui", "벽·기둥 표지판 = SurfaceGui", "항상 나를 보는 3D 표시 = BillboardGui"로 직관적으로 구분한다.

이미지 출처: Roblox Creator Hub 공식 문서(On-screen / In-game UI containers)의 ScreenGui·SurfaceGui·BillboardGui 실제 예시 결합

### 참고 자료
- [R-UI-SCREENGUI · On-screen UI containers](https://create.roblox.com/docs/ui/on-screen-containers.md) *(확인일: 2026-12-09 · 개요 / StarterGui to PlayerGui / Enabled / Access player UI)*
- [R-UI-SURFACEGUI · In-game UI containers](https://create.roblox.com/docs/ui/in-experience-containers.md) *(확인일: 2026-12-11 · Surface UI (Face, Size, Warning) / Billboard UI)*

## [37장](../index.html#/37) · Decal과 Texture 적용

[맥락] 1일차 `SpawnLocation`(`Decal`)과 `Baseplate`(`Texture`)을 확장해 `Face` 방향과 Asset ID(`rbxassetid://`)·`StudsPerTileU/V`로 타워 벽·발판에 이미지와 패턴을 입힙니다.

17:29~17:33 · Decal과 Texture. 1일차에 본 SpawnLocation 태양 마크가 Decal이고, Baseplate 4×4 격자가 Texture였음을 상기시킨다. 면 방향이 헷갈릴 때는 파트 우클릭 → `Show Orientation Indicator`로 Front(파란 F)·Top(초록 화살표)을 확인하는 팁을 알려 준다.

이미지 출처: Roblox Creator Hub 공식 Textures and decals 문서의 Decal·Texture 비교 화면 결합

### 참고 자료
- [R-TEXTURES-DECALS · Textures and decals](https://create.roblox.com/docs/parts/textures-decals.md) *(확인일: 2026-12-09 · 개요 / Create textures or decals (Face, ColorMapContent, Color3, Transparency) / Scale textures (StudsPerTileU/V))*
- [R-DECAL · Decal](https://create.roblox.com/docs/reference/engine/classes/Decal.md) *(확인일: 2026-12-08 · Description)*
- [R-TEXTURE · Texture](https://create.roblox.com/docs/reference/engine/classes/Texture.md) *(확인일: 2026-12-08 · Description)*

## [38장](../index.html#/38) · 이미지 · 폰트 UI 디자인

[맥락] `TextLabel`·`ImageLabel`·`TextButton`의 `FontFace`·`TextScaled`·`Image`·`UICorner` 속성을 다뤄 타워 표지판(`SurfaceGui`)과 화면 HUD(`ScreenGui`)를 디자인합니다.

17:33~17:37 · 이미지·폰트 스타일링. `SurfaceGui`와 `ScreenGui` 안에 들어가는 `TextLabel`·`ImageLabel`·`TextButton`의 속성은 완전히 동일하므로 한 번 익히면 3D 표지판과 2D HUD를 모두 꾸밀 수 있다.

이미지 출처: Roblox Creator Hub 공식 StarterGui→PlayerGui 복제 도해와 UI 요소 스타일링 정리

### 참고 자료
- [R-UI-SCREENGUI · On-screen UI containers](https://create.roblox.com/docs/ui/on-screen-containers.md) *(확인일: 2026-12-09 · 개요 / StarterGui to PlayerGui / Enabled / Access player UI)*
- [R-UI-LABELS · Text & image labels](https://create.roblox.com/docs/ui/labels.md) *(확인일: 2026-12-09 · Create labels on the screen / Create labels on part faces / Adjust ImageLabel properties)*
- [R-UI-BUTTONS · Text & image buttons](https://create.roblox.com/docs/ui/buttons.md) *(확인일: 2026-12-09 · Buttons on the screen / Button appearance (FontFace, Text, TextSize, TextColor3, Image) / Script buttons (Activated))*

## [39장](../index.html#/39) · 화면 UI 스크립트 연동

[맥락] `ScreenGui` 아래 `LocalScript`를 붙여 실시간 타워 높이/타이머를 표시(`while` + `task.wait`)하거나 `Activated` 이벤트로 안내 창을 열고 닫습니다.

17:37~17:41 · UI와 LocalScript 연동. 2교시에서 배운 `not` 논리 연산자가 `panel.Visible = not panel.Visible` 토글 한 줄로 쓰이는 순간을 짚어 준다. `Activated`가 PC 클릭과 모바일 터치를 모두 지원하는 공식 권장 이벤트임을 안내한다.

참고 문서: Roblox Creator Hub Text & image buttons · On-screen UI containers

### 참고 자료
- [R-UI-BUTTONS · Text & image buttons](https://create.roblox.com/docs/ui/buttons.md) *(확인일: 2026-12-09 · Buttons on the screen / Button appearance (FontFace, Text, TextSize, TextColor3, Image) / Script buttons (Activated))*
- [R-UI-SCREENGUI · On-screen UI containers](https://create.roblox.com/docs/ui/on-screen-containers.md) *(확인일: 2026-12-09 · 개요 / StarterGui to PlayerGui / Enabled / Access player UI)*
- [R-OPERATORS · Operators](https://create.roblox.com/docs/luau/operators.md) *(확인일: 2026-12-02 · Relational / Arithmetic / Compound assignment)*

## [40장](../index.html#/40) · 실습 ② 이미지·폰트·UI

[맥락] 타워에 `Decal`/`Texture`와 `SurfaceGui` 표지판(폰트 적용)을 붙이고, `StarterGui`에 `ScreenGui`(이미지·폰트·`LocalScript` 연동)를 직접 구성해 확인합니다.

17:41~17:52 · 개인 실습 ② (11분). Toolbox(Creator Store) → Images에서 원하는 이미지를 찾아 우클릭 `Copy Asset ID`로 바로 붙여 보는 실습을 진행한다. 표지판 글자가 안 보이면 `SurfaceGui.Face` 방향을 먼저 확인하도록 안내한다.

이미지 출처: 3교시 이미지·텍스처·폰트 및 SurfaceGui·ScreenGui 실습 미션 안내 와이드 도식

### 참고 자료
- [R-TEXTURES-DECALS · Textures and decals](https://create.roblox.com/docs/parts/textures-decals.md) *(확인일: 2026-12-09 · 개요 / Create textures or decals (Face, ColorMapContent, Color3, Transparency) / Scale textures (StudsPerTileU/V))*
- [R-UI-SURFACEGUI · In-game UI containers](https://create.roblox.com/docs/ui/in-experience-containers.md) *(확인일: 2026-12-11 · Surface UI (Face, Size, Warning) / Billboard UI)*
- [R-UI-SCREENGUI · On-screen UI containers](https://create.roblox.com/docs/ui/on-screen-containers.md) *(확인일: 2026-12-09 · 개요 / StarterGui to PlayerGui / Enabled / Access player UI)*
- [R-UI-LABELS · Text & image labels](https://create.roblox.com/docs/ui/labels.md) *(확인일: 2026-12-09 · Create labels on the screen / Create labels on part faces / Adjust ImageLabel properties)*
- [R-UI-BUTTONS · Text & image buttons](https://create.roblox.com/docs/ui/buttons.md) *(확인일: 2026-12-09 · Buttons on the screen / Button appearance (FontFace, Text, TextSize, TextColor3, Image) / Script buttons (Activated))*

## [41장](../index.html#/41) · 완주 검증과 2일차 정리

[맥락] 출발부터 꼭대기까지 파트 기믹·표지판·화면 UI·`Output`을 함께 검증하고 `MyTowerDay2.rbxl`로 저장·재열기하며 2일차를 마무리합니다.

17:52~18:00 · 통합 검증 및 마무리 (8분). 1일차 정적 블록 타워가 오늘 3시간 만에 살아 움직이는 게임으로 변모한 성취를 함께 확인하고, 저장한 `MyTowerDay2.rbxl`을 바탕으로 3일차 게임 시스템 확장으로 이어감을 안내하며 마친다.

이미지 출처: 1일차→2일차→3일차 타워 프로젝트 누적 성장 로드맵 및 최종 저장 체크 와이드 도식
참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-11 · 도입부: 클라우드 저장·게시 / 로컬 사본 내보내기 / .rbxl 형식)*
- [R-LOCAL-OPEN · MicroProfiler walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md) *(확인일: 2026-12-01 · 도입의 Open from File / Identify the issue 첫 단계)*
