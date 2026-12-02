# 2회차 1교시 강사 노트

15:00~16:00 · 도입 5분 · 시연 15분 · 마을 제작 20분 · 보행 테스트·수정 10분 · 저장·정리 5분 · 휴식 5분 · [강의 슬라이드](../index.html)

## [2장](../index.html#/2) · 타워 입구를 쉽게 찾을 수 있는 마을을 만듭니다.

15:00~15:02 · 도입. 지난 시간에는 점프가 닿는지 물었다. 오늘은 캐릭터가 점프를 시작하기 전에 어디로 걸어야 하는지 알아볼 수 있는지가 질문이다. 학생은 [공통 마을 시작 파일](Village-Start.rbxlx)을 연다. 이 파일은 day-1 기반의 점프업 타워 마을이다. 전날 만든 Obby는 따로 보관한다. 강사는 10장의 도착 사진을 먼저 보여 주어도 좋다.

## [3장](../index.html#/3) · 광장에서 길을 찾으려면 타워와 첫 갈림길이 함께 보여야 합니다.

15:02~15:05 · 시작 화면 확인. 시작 파일을 Studio의 Open from File로 연다. Explorer의 Workspace → JumpUpWorld를 펼친 후 위에서 광장, 가로 길, A 입구를 짚는다. 강사는 Test로 출발한 다음 타워를 향해 바라보고 집 벽이 시야에 들어오는 것을 보인다. Stop으로 돌아온다. 학생은 이때 파일이 열리고 두 집과 타워가 보이는지만 확인한다.

### 참고 자료
- [R-LOCAL-OPEN · MicroProfiler walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md) *(확인일: 2026-12-01 · 도입의 Open from File / Identify the issue 첫 단계)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-STUDIO-WINDOWS · Explore Studio UI](https://create.roblox.com/docs/tutorials/curriculums/studio/explore-ui.md) *(확인일: 2026-12-01 · Toolbar / 3D viewport / Explorer / Properties)*

## [4장](../index.html#/4) · 두 집을 길 양옆으로 옮기면 광장에서 갈림길이 드러납니다.

15:05~15:08 · 건물 배치 시연. 뷰포트에서 지붕 한 조각만 선택한 경우와 Explorer에서 WestHouse를 선택한 경우의 외곽선을 비교한다. 건물을 하나씩 옮기되 바닥 높이는 유지한다. 강사 예시는 건물 중심을 각각 X=-32와 32, Z=53에 두었다. 학생에게는 좌표 일치보다 현관이 중앙 통로와 가로 길을 침범하는지 보게 한다. 이 두 Model은 배포용 시작 파일에서 기존 집의 부품과 벽돌·지붕 장식을 함께 묶어 둔 것이다.

### 참고 자료
- [R-MODEL-TOOLS · Models](https://create.roblox.com/docs/parts/models.md) *(확인일: 2026-12-02 · Create models / Select models / Transform models)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-STUDIO-EXPLORER · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · 소개 / Parent-child hierarchy / Object insertion)*

## [5장](../index.html#/5) · 길과 출발 발판의 색과 재질을 달리하면 어디서 점프할지 보입니다.

15:08~15:11 · 바닥 시연. 강사 화면에서 길을 이루는 세 Part를 차례로 가리킨다. ApproachA의 Size에서 X와 Y를 유지한 채 Z를 16에서 24로 바꾸면 가로 길의 끝과 이어진다. Properties의 Color로 색을 고르고 Material에서 재질을 바꾼다. 파란 발판 이름은 Start이다. 발판을 그대로 둔 채 옆 경계의 무늬가 어떻게 달라지는지 보여 준다. 색을 구분하기 어려운 플레이어도 돌과 나뭇결로 경계를 짚을 수 있는지 확인한다.

### 참고 자료
- [R-VILLAGE-MATERIALS · Materials](https://create.roblox.com/docs/parts/materials.md) *(확인일: 2026-12-02 · 소개 / Apply materials / Material widget / Base materials)*
- [R-PART-COLOR · Parts](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-01 · Color / Color Popup / Scale)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*

## [6장](../index.html#/6) · 같은 길도 해가 기울면 눈에 띄는 단서가 달라집니다.

15:11~15:15 · 시간대 비교. Explorer에서 Lighting 서비스를 고른다. 시작값 ClockTime 13.5와 Brightness 2.5를 읽는다. 카메라를 고정하고 ClockTime만 18.25로 바꾼다. 두 값은 13시 30분과 18시 15분이다. 타워 불빛은 눈에 띄어도 발밑 경계는 읽기 어려울 수 있음을 비교한다. 이어 저녁을 유지한 채 Brightness를 2.5에서 3으로 바꿔 조명의 강도가 달라지는지 본다. Brightness의 효과는 시간대와 주변광의 영향도 받는다. 이 예시에서는 다시 낮을 골랐지만 학생은 자기 화면에서 길이 보이는 이유를 말할 수 있는 값을 남긴다.

### 참고 자료
- [R-GLOBAL-LIGHT · Global lighting](https://create.roblox.com/docs/environment/lighting.md) *(확인일: 2026-12-02 · Intensity / Brightness, Environment / ClockTime and TimeOfDay)*

## [7장](../index.html#/7) · 갈림길에 놓을 소품은 모양과 표면을 따로 살펴 고릅니다.

15:15~15:20 · 비교 코너 시연 5분. 첫 2분은 StudCrate를 펼쳐 CrateBody와 StudLid를 고르고 학생이 어느 조각을 보고 있는지 확인한다. 이 상자의 뚜껑은 Plastic 재질이고 윗면의 SurfaceType은 Studs다. 다음 2분은 TexturedCrate의 MeshWithTexture를 골라 MeshId와 TextureID를 나란히 읽는다. 강사는 상자 복사본의 TextureID 값을 잠시 보관했다 비우고, 윤곽은 같고 이미지가 사라지는 모습을 보인 뒤 복원한다. 마지막 1분은 버섯의 갓과 점무늬를 짚고 복사본을 길 가장자리에 놓을 위치를 예상하게 한다. [소품 제작자와 원본](../../../lecture-project/game/assets.md)은 강사 자료에 남겨 둔다.

### 참고 자료
- [R-STUDS · SurfaceType](https://create.roblox.com/docs/reference/engine/enums/SurfaceType.md) *(확인일: 2026-12-02 · Items: Smooth / Studs / Inlet)*
- [R-MESH · MeshPart](https://create.roblox.com/docs/reference/engine/classes/MeshPart.md) *(확인일: 2026-12-02 · Description / MeshId / TextureID)*
- [R-MODEL-TOOLS · Models](https://create.roblox.com/docs/parts/models.md) *(확인일: 2026-12-02 · Create models / Select models / Transform models)*
- [R-OBBY-DUPLICATE · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · Duplicate and paste / Contextual options)*

## [8장](../index.html#/8) · 먼저 두 건물과 바닥을 배치해 광장에서 입구까지 길을 잇습니다.

15:20~15:30 · 개인 제작. 이 장을 10분간 띄운다. 학생마다 건물 위치와 색 선택에 여지를 둔다. 지붕만 움직였다면 방금 한 이동을 되돌리고 Explorer에서 집 Model을 다시 선택한다. 길을 찾지 못하면 Explorer에서 정확한 이름을 선택하고 F로 초점을 맞춘다. 입구 쪽에 풀밭이 끼어 있으면 위에서 CrossPath와 ApproachA가 만나는지 먼저 본다. 세 길과 입구의 재질을 선택한 후에는 색과 표면이 모두 달라졌는지 학생 화면에서 확인한다.

### 참고 자료
- [R-MODEL-TOOLS · Models](https://create.roblox.com/docs/parts/models.md) *(확인일: 2026-12-02 · Create models / Select models / Transform models)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*
- [R-PART-COLOR · Parts](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-01 · Color / Color Popup / Scale)*
- [R-VILLAGE-MATERIALS · Materials](https://create.roblox.com/docs/parts/materials.md) *(확인일: 2026-12-02 · 소개 / Apply materials / Material widget / Base materials)*

## [9장](../index.html#/9) · 그 길에 어울리는 시간대를 고르면 입구가 어떻게 보이는지 확인할 수 있습니다.

15:30~15:40 · 개인 제작. 같은 카메라에서 낮과 저녁을 비교하며 Brightness는 고정한다. 선택한 시간대에서 밝기도 확인하고 ClockTime 값을 적는다. 15:36까지 입구가 잘 보이는 시간대를 고른 학생은 선택으로 길 표식 하나를 배치한다. 시간이 밀리면 소품 작업을 줄이고 15:40에 보행 테스트를 시작한다.

### 참고 자료
- [R-GLOBAL-LIGHT · Global lighting](https://create.roblox.com/docs/environment/lighting.md) *(확인일: 2026-12-02 · Intensity / Brightness, Environment / ClockTime and TimeOfDay)*
- [R-OBBY-DUPLICATE · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · Duplicate and paste / Contextual options)*
- [R-MODEL-TOOLS · Models](https://create.roblox.com/docs/parts/models.md) *(확인일: 2026-12-02 · Create models / Select models / Transform models)*
- [R-INSTANCE-NAME · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-01 · Property: Instance.Name)*

## [10장](../index.html#/10) · 직접 걸어 보면 위에서 놓친 가림과 끊긴 길을 찾을 수 있습니다.

15:40~15:50 · 결과 확인. 첫 3분은 광장에서 A 입구까지 걷고 막혔거나 망설인 곳을 한 곳만 고른다. 4분은 Stop 뒤 수정한다. 벽이 앞을 가리면 집 전체를, 돌길이 끊기면 진입로 길이를, 발판을 찾기 어려우면 소품 위치나 바닥 대비를 고른다. 마지막 3분은 출발점에서 같은 길을 다시 걷는다. 처음부터 통과했다면 한 눈에 보였던 단서를 말하게 한다. 먼저 끝낸 학생은 길 밖에 숨은 쉼터 장식을 하나 더하고 기본 동선이 그대로 보이는지 확인한다. 완료 증거는 A의 Start 위에 선 캐릭터와 자신이 고른 시각적 단서 한 가지다.

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PLAYER-CONTROLS · Input](https://create.roblox.com/docs/input.md) *(확인일: 2026-12-01 · Default bindings / Character)*
- [R-MODEL-TOOLS · Models](https://create.roblox.com/docs/parts/models.md) *(확인일: 2026-12-02 · Create models / Select models / Transform models)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*

## [11장](../index.html#/11) · 마을을 저장하고 고른 시간대를 다음 교시의 훈련 마을로 가져갑니다.

15:50~15:55 · 저장과 인계. 편집 상태에서 최종 ClockTime을 적고 Village-Art.rbxl을 저장한다. 다음 교시는 훈련 시설과 코드가 있는 공통 사본에서 시작하며 학생은 기록한 ClockTime 한 가지를 옮긴다. 건물·길·소품을 편집한 원본은 Village-Art.rbxl에 보관한다.

15:55~16:00 · 휴식.

### 참고 자료
- [R-GLOBAL-LIGHT · Global lighting](https://create.roblox.com/docs/environment/lighting.md) *(확인일: 2026-12-02 · Intensity / Brightness, Environment / ClockTime and TimeOfDay)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-01 · 로컬 사본 내보내기 / .rbxl 형식)*
