# 1회차 2교시 강사 노트

16:00~17:00 · 도입 2분 · 개념 이해 10분 · 화면 구조 16분 · Baseplate 열기 및 기본 오브젝트(Baseplate·SpawnLocation) 분석 12분 · 변형·물리·테스트·저장 실습 20분 · [강의 슬라이드](../index.html)

## [15장](../index.html#/15) · 로블록스 스튜디오 다루기

[맥락] 2교시에서는 Roblox Studio가 어떤 게임 엔진인지와 화면 구성을 먼저 이해한 뒤, 직접 Baseplate를 열어 첫 발판을 만들고 저장까지 실습합니다.

16:00~16:02 · 2교시 도입. 전반 약 28분은 개념과 화면 구조를 그림으로 익히고, 후반 약 32분은 Studio를 직접 열어가며 카메라·변형·물리 속성·플레이 테스트와 파일 저장을 단계별로 실습한다. 2교시 마지막에 저장한 PracticeObby.rbxl이 바로 3교시 첫 Obby 코스의 출발점이 됨을 예고한다.

## [16장](../index.html#/16) · 로블록스 스튜디오

[맥락] Roblox Studio는 3D 공간을 꾸미고, 게임 규칙을 넣고, 내 캐릭터로 바로 테스트까지 해 볼 수 있는 로블록스 전용 게임 제작 작업실입니다.

16:02~16:05 · 발표 가이드. 1교시에서 로블록스 생태계를 봤다면 이제 직접 만드는 도구인 Studio로 들어온다. 3D 공간 꾸미기(빌드), 규칙 넣기(스크립트), 캐릭터로 바로 실행하기(테스트) 세 가지가 별도 프로그램이 아니라 한 작업실 안에 들어 있다는 점을 강조한다.

이미지 출처: Roblox Creator Hub 공식 Studio 인터페이스 예시 화면(Editor-Window.jpg)

### 참고 자료
- [R-STUDIO-SETUP · Roblox Studio setup](https://create.roblox.com/docs/studio/setup) *(확인일: 2026-12-02 · 개요 / Updates)*
- [R-STUDIO-OVERVIEW · Studio interface](https://create.roblox.com/docs/studio/overview) *(확인일: 2026-12-02 · Toolbar and mezzanine / 3D viewport & Camera controls / Frequently-used tools)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [17장](../index.html#/17) · 게임엔진

[맥락] 이처럼 3D 그래픽·물리·소리 등 게임에 필요한 핵심 기능을 미리 담아 둔 도구를 ‘게임 엔진’이라 하며, Unity나 Unreal Engine처럼 Roblox Studio 역시 하나의 게임 엔진입니다.

16:05~16:08 · 발표 가이드. 초심자에게 ‘게임 엔진’을 자동차 엔진에 비유해 설명한다. 중력이나 그림자 계산을 매번 처음부터 코딩하지 않고 엔진이 미리 제공하는 기능 위에 우리 게임만의 무대와 규칙을 얹는 구조다. Unity·Unreal은 비교 이해를 위한 대표 엔진 예시이며, Roblox Studio 역시 같은 범주의 3D 게임 엔진임을 짚는다.

이미지 출처: 게임 엔진 4대 핵심 구성과 대표 엔진(Unity·Unreal Engine·Roblox Studio 아이콘 포함) 비교를 정리한 교육용 도식 (Roblox 엔진 기능은 Data Model·Studio 공식 문서 근거)

### 참고 자료
- [R-DATA-MODEL · Data model](https://create.roblox.com/docs/projects/data-model) *(확인일: 2026-12-02 · Objects / Object organization: Workspace, Environment, Replication, Server, Client / Folders and models)*
- [R-STUDIO-OVERVIEW · Studio interface](https://create.roblox.com/docs/studio/overview) *(확인일: 2026-12-02 · Toolbar and mezzanine / 3D viewport & Camera controls / Frequently-used tools)*

## [18장](../index.html#/18) · Roblox Studio의 특징

[맥락] 다만 일반 게임 엔진과 달리 Roblox Studio는 아바타, 멀티플레이 서버, 배포 환경까지 처음부터 내장되어 있어 초심자도 훨씬 빠르게 게임을 완성할 수 있습니다.

16:08~16:12 · 발표 가이드. 일반 엔진에서는 캐릭터 조작, 멀티플레이 서버 임대·동기화, 앱스토어별 빌드를 모두 따로 준비해야 한다. 반면 Roblox는 아바타·서버 호스팅·크로스플랫폼 배포가 엔진과 플랫폼에 기본 통합돼 있어, 오늘 바로 첫 3D 게임을 만들고 4일 만에 멀티플레이 출시까지 경험할 수 있음을 강조한다.

이미지 출처: 일반 게임 엔진과 Roblox Studio의 내장 기능 차이를 비교한 교육용 도식 (Roblox 내장 기능은 공식 플랫폼·인프라·크로스플랫폼 문서 근거)

### 참고 자료
- [R-HOW-DIFFERENT · How is Roblox different from other platforms?](https://create.roblox.com/docs/get-started/how-is-roblox-different) *(확인일: 2026-12-02 · Frictionless play / Collaborate with your players)*
- [R-INFRA-2025 · The Infrastructure Supporting Record-Breaking Experiences](https://about.roblox.com/newsroom/2025/06/roblox-infrastructure-supporting-record-breaking-games) *(확인일: 2026-12-02 · Record-Breaking Scale / Edge & Core Data Centers)*
- [R-CROSS-PLATFORM · Cross-platform development](https://create.roblox.com/docs/projects/cross-platform) *(확인일: 2026-12-02 · 개요 / Input)*

## [19장](../index.html#/19) · Studio 화면 영역

[맥락] 처음 Studio를 열면 버튼과 창이 많아 보이지만, 실제로는 상단 툴바, 중앙 3D 뷰포트, 탐색기(Explorer), 속성(Properties)이라는 네 영역만 이해하면 충분합니다.

16:12~16:15 · 발표 가이드. Studio를 처음 열었을 때 느끼는 막막함을 덜어 주는 지도 슬라이드다. 화면 전체를 외울 필요 없이 ① 위(툴바) ② 가운데(3D 뷰포트) ③ 오른쪽 위(탐색기) ④ 오른쪽 아래(속성) 네 구역만 기억하면 된다고 안내한다. 만약 탐색기나 속성 창이 닫혀 있으면 상단 Window 메뉴에서 다시 열 수 있다.

이미지 출처: Roblox Creator Hub 공식 Explore Studio UI 문서의 초기화된 Baseplate 실행 화면(Explorer.jpg·Toolbar.jpg)에 4대 핵심 영역 번호 표시 추가

### 참고 자료
- [R-STUDIO-OVERVIEW · Studio interface](https://create.roblox.com/docs/studio/overview) *(확인일: 2026-12-02 · Toolbar and mezzanine / 3D viewport & Camera controls / Frequently-used tools)*
- [R-STUDIO-WINDOWS · Explore Studio UI](https://create.roblox.com/docs/tutorials/curriculums/studio/explore-ui.md) *(확인일: 2026-12-01 · Toolbar / 3D viewport / Explorer / Properties)*

## [20장](../index.html#/20) · 3D 뷰포트와 카메라 조작

[맥락] 먼저 화면 한가운데의 3D 뷰포트는 우리가 만들 게임 세계를 직접 보고 배치하는 공간으로, 마우스와 키보드로 카메라 시점을 자유롭게 움직이며 작업합니다.

16:15~16:18 · 발표 가이드. 3D 작업에서 가장 먼저 손에 익어야 하는 것은 ‘물체 조작’보다 ‘카메라 이동’이다. 특히 물체를 잃어버렸을 때 Explorer에서 항목을 클릭하고 F 키를 누르면 카메라가 바로 날아간다는 점, 3D 화면에서는 한 방향에서만 보면 거리가 착시로 보일 수 있어 우클릭 드래그로 꼭 옆·위에서 확인해야 한다는 점을 강조한다.

이미지 출처: Roblox Creator Hub 공식 3D 뷰포트 선택 화면(Editor-Window-Object-Selection.jpg) + 공식 카메라 단축키 정리 카드

### 참고 자료
- [R-STUDIO-OVERVIEW · Studio interface](https://create.roblox.com/docs/studio/overview) *(확인일: 2026-12-02 · Toolbar and mezzanine / 3D viewport & Camera controls / Frequently-used tools)*
- [R-STUDIO-WINDOWS · Explore Studio UI](https://create.roblox.com/docs/tutorials/curriculums/studio/explore-ui.md) *(확인일: 2026-12-01 · Toolbar / 3D viewport / Explorer / Properties)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*

## [21장](../index.html#/21) · 탐색기와 속성 창

[맥락] 오른쪽의 탐색기(Explorer)는 게임 속 모든 요소를 폴더처럼 정리해 보여 주는 목록이고, 속성(Properties) 창은 거기서 선택한 대상의 이름·색·크기·물리 값을 바꾸는 세부 설정창입니다.

16:18~16:21 · 발표 가이드. 초심자들이 가장 자주 하는 실수는 아무것도 선택하지 않은 채 속성 창이 비어 있다고 당황하는 것이다. 항상 ‘① Explorer에서 선택 → ② Properties에서 값 수정’ 순서로 짝지어 움직인다는 점을 왼쪽 그림의 화살표로 짚어 준다. 탐색기 상단 검색창과 Properties의 Filter Properties로 원하는 항목을 빠르게 찾을 수 있다는 팁도 함께 안내한다.

이미지 출처: Roblox Creator Hub 공식 Explorer 실제 화면(Parent-Child-Hierarchy.png) + 공식 Properties 실제 화면(Sections-Example.png)

### 참고 자료
- [R-STUDIO-EXPLORER · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · 소개 / Parent-child hierarchy / Object insertion)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*
- [R-INSTANCE-NAME · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-01 · Property: Instance.Name)*

## [22장](../index.html#/22) · 탐색기 핵심 폴더 구조

[맥락] 탐색기 안에는 3D 물체가 놓이는 Workspace, 빛과 시간대를 다루는 Lighting, 화면 UI와 스크립트를 담는 영역처럼 역할별 핵심 폴더가 나뉘어 있습니다.

16:21~16:25 · 발표 가이드. Roblox에서는 모든 파일이 한 폴더에 섞여 있지 않고, 엔진이 역할별로 정해 둔 ‘컨테이너 서비스’에 들어가야 제 기능을 한다. 오늘 1일차에는 Workspace 하나에만 집중하고, 2일차에 Lighting과 ServerScriptService, 3~4일차에 StarterGui와 ReplicatedStorage를 차례로 열어 볼 예정임을 예고해 전체 그림을 잡아 준다.

이미지 출처: Roblox Creator Hub 공식 Explore Studio UI 실제 Explorer 트리(Toolbar.jpg) + 공식 Data Model 문서(Object organization) 기반 5대 핵심 폴더 역할 정리

### 참고 자료
- [R-DATA-MODEL · Data model](https://create.roblox.com/docs/projects/data-model) *(확인일: 2026-12-02 · Objects / Object organization: Workspace, Environment, Replication, Server, Client / Folders and models)*
- [R-STUDIO-EXPLORER · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · 소개 / Parent-child hierarchy / Object insertion)*

## [23장](../index.html#/23) · 상단 툴바와 핵심 탭

[맥락] 화면 위쪽의 상단 툴바는 3D 제작·UI·스크립트·테스트 기능별로 탭이 정리되어 있으며, 오늘 실습에서는 주로 Home 탭과 왼쪽 테스트 버튼을 사용합니다.

16:25~16:28 · 발표 가이드. 상단 바는 맨 위 한 줄(상단 메뉴 바: 왼쪽 테스트 버튼 + 기능별 6개 탭 + 오른쪽 협업)과 그 아래 선택한 탭의 도구 모음(Toolbar)으로 구성된다. 탭이 6개나 있어 보이지만 오늘 2·3교시에는 ‘Home 탭’과 ‘왼쪽 테스트 버튼’ 두 군데만 쓰므로 버튼이 많아도 전혀 부담 가질 필요가 없다고 안심시킨다. 여기서 개념 설명을 마치고 바로 실습으로 넘어간다.

이미지 출처: Roblox Creator Hub 공식 Explore Studio UI 상단 메뉴 바 및 Home 탭 실제 캡처(Explorer.jpg)에 핵심 영역 강조 표시 추가

### 참고 자료
- [R-STUDIO-OVERVIEW · Studio interface](https://create.roblox.com/docs/studio/overview) *(확인일: 2026-12-02 · Toolbar and mezzanine / 3D viewport & Camera controls / Frequently-used tools)*
- [R-STUDIO-WINDOWS · Explore Studio UI](https://create.roblox.com/docs/tutorials/curriculums/studio/explore-ui.md) *(확인일: 2026-12-01 · Toolbar / 3D viewport / Explorer / Properties)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [24장](../index.html#/24) · 실습 ① Baseplate 열기

[맥락] 이제 직접 Roblox Studio에 로그인해 기본 템플릿인 Baseplate를 열고, 방금 살펴본 네 영역을 확인하며 카메라로 공간을 자유롭게 둘러봅니다.

16:28~16:34 · 실습 진행 가이드 (6분). 수강생 전원 로그인 및 Baseplate 진입을 확인한다(초반 3분). 강사가 화면에서 Workspace 아래 SpawnLocation을 클릭하고 F 키로 초점을 맞추는 시연을 먼저 보여 준 뒤, 수강생들이 3분간 WASD·Q/E·우클릭 드래그·휠·F 키를 자유롭게 연습하도록 한다. 트랙패드 사용자에게는 외장 마우스 사용을 권장하며, 마우스가 없는 경우 줌·카메라 보조 조작을 안내한다.

이미지 출처: Roblox Creator Hub 공식 Studio UI 튜토리얼 이미지(Explorer.jpg · Baseplate 격자 바닥, SpawnLocation, Explorer)

### 참고 자료
- [R-STUDIO-START · Learn about Studio](https://create.roblox.com/docs/tutorials/curriculums/studio.md) *(확인일: 2026-12-01 · Course contents: Create Roblox account / Install Roblox Studio)*
- [R-BASEPLATE · Templates](https://create.roblox.com/docs/resources/templates.md) *(확인일: 2026-12-08 · Baseplate)*
- [R-STUDIO-WINDOWS · Explore Studio UI](https://create.roblox.com/docs/tutorials/curriculums/studio/explore-ui.md) *(확인일: 2026-12-01 · Toolbar / 3D viewport / Explorer / Properties)*
- [R-STUDIO-OVERVIEW · Studio interface](https://create.roblox.com/docs/studio/overview) *(확인일: 2026-12-02 · Toolbar and mezzanine / 3D viewport & Camera controls / Frequently-used tools)*

## [25장](../index.html#/25) · Baseplate의 구조와 기능

[맥락] 새 Baseplate 템플릿을 열면 가장 먼저 보이는 격자 바닥(Baseplate)은 단순 배경이 아니라, 4×4 스터드 격자 Texture와 고정·충돌·잠금(Locked) 속성이 미리 붙어 있는 거대한 Part입니다.

16:34~16:37 · 화면 관찰 가이드 (3분). 첫 Part를 추가하기 전에 지금 화면에 놓인 기본 오브젝트 두 개를 정확히 짚고 넘어간다. 초심자가 가장 자주 묻는 “왜 바닥은 마우스로 클릭이 안 되나요?” 질문의 답이 바로 Baseplate의 Locked(잠금) 속성임을 알려 주고, Explorer에서 Workspace → Baseplate를 클릭한 뒤 앞 화살표를 펼쳐 자식 Texture를 직접 눈으로 확인시킨다. 크기를 늘려도 4×4 스터드 격자가 자동 반복되어 거리 감각의 기준이 되며, 일반 Part이므로 원하면 색·재질을 바꾸거나 삭제할 수도 있음을 설명한다.

이미지 출처: Roblox Creator Hub 공식 Baseplate 시작 화면(Explorer.jpg) 발췌 + 공식 Templates·BasePart·Texture 문서 기반 Explorer·Properties 기능 정리

### 참고 자료
- [R-BASEPLATE · Templates](https://create.roblox.com/docs/resources/templates.md) *(확인일: 2026-12-08 · Baseplate)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*
- [R-PART-LOCKED · BasePart (Locked)](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Property: BasePart.Locked)*
- [R-TEXTURE · Texture](https://create.roblox.com/docs/reference/engine/classes/Texture.md) *(확인일: 2026-12-08 · Description)*
- [R-STUDIO-EXPLORER · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · 소개 / Parent-child hierarchy / Object insertion)*

## [26장](../index.html#/26) · SpawnLocation의 구조와 기능

[맥락] 바닥 한가운데 놓인 흰 판(SpawnLocation)은 Part를 상속한 특수 오브젝트로, 캐릭터가 등장·리스폰하는 위치뿐 아니라 보호막(ForceField), 활성화(Enabled), 팀별 스폰·체크포인트 기능까지 내장하고 있습니다.

16:37~16:40 · 화면 관찰 가이드 (3분). 수강생이 Explorer에서 SpawnLocation을 클릭하고 Properties를 함께 확인한다. ① Enabled를 끄면 이 위치에서는 스폰되지 않음 ② Play 시 캐릭터 주변에 잠시 생기는 반짝이는 보호막(ForceField)이 Duration 기본값 10초 때문임을 안내 ③ Neutral과 TeamColor, AllowTeamChangeOnTouch를 조합하면 코딩 없이도 Obby 체크포인트를 만들 수 있음을 짚는다. ④ 화살표를 펼치면 윗면 태양 그림인 자식 Decal이 붙어 있어 숨기거나 바꿀 수 있으며, 바로 이 SpawnLocation이 3교시 Obby 코스의 출발점이 됨을 연결한 뒤 첫 Part 추가 실습으로 넘어간다.

이미지 출처: Roblox Creator Hub 공식 Baseplate 화면의 SpawnLocation 확대(Explorer.jpg) + 공식 SpawnLocation·Decal 문서 기반 Explorer·Properties 기능 정리

### 참고 자료
- [R-BASEPLATE · Templates](https://create.roblox.com/docs/resources/templates.md) *(확인일: 2026-12-08 · Baseplate)*
- [R-SPAWNLOCATION · SpawnLocation](https://create.roblox.com/docs/reference/engine/classes/SpawnLocation.md) *(확인일: 2026-12-08 · Description / Spawning Rules / Enabled / Duration / Neutral / TeamColor / AllowTeamChangeOnTouch)*
- [R-DECAL · Decal](https://create.roblox.com/docs/reference/engine/classes/Decal.md) *(확인일: 2026-12-08 · Description)*
- [R-STUDIO-EXPLORER · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · 소개 / Parent-child hierarchy / Object insertion)*

## [27장](../index.html#/27) · 실습 ② Part 추가와 변형

[맥락] 그다음 Home 탭에서 Workspace에 첫 블록(Part)을 추가하고, Move·Scale·Rotate 도구로 위치·크기·방향을 바꾸며 3D 물체 조작을 익힙니다.

16:40~16:47 · 실습 진행 가이드 (7분). 강사가 2분간 Home → Part → Move·Scale·Rotate 시연을 보이고, 5분간 개인 실습을 진행한다. 수치 입력을 선호하는 수강생에게는 Size 예시(8, 1, 4)를 참고값으로 제시한다. Rotate는 경사로나 각도 회전이 가능하다는 감각만 익힌 뒤 Ctrl+Z(Mac은 ⌘Z)로 수평 상태로 되돌려 3교시 첫 발판으로 쓸 수 있게 정리한다.

이미지 출처: Roblox Creator Hub 공식 Move 축 화면(Editor-Window.jpg)과 공식 Rotate 축 도해(Transform-Rotate-SM.png) 결합 이미지

### 참고 자료
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*
- [R-INSTANCE-NAME · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-01 · Property: Instance.Name)*
- [R-PART-COLOR · Parts](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-01 · Color / Color Popup / Scale)*

## [28장](../index.html#/28) · 실습 ③ Anchored · CanCollide

[맥락] 게임 엔진에서는 중력과 충돌이 자동으로 작동하므로, Properties의 Anchored(고정)와 CanCollide(충돌) 조합에 따라 같은 Part도 벽·공중 발판, 움직이는 파트, 통과형 트리거로 역할을 바꿀 수 있습니다.

16:47~16:54 · 실습 진행 가이드 (7분). 단순 체크박스 암기가 아니라 게임 속 3가지 역할로 체감시키는 핵심 구간이다. 강사가 화면에서 ① Anchored ON + CanCollide ON(벽·공중 발판: 막히고 안전하게 착지) ② Anchored OFF + CanCollide ON(움직이는 파트: 공중에 두면 떨어지고 캐릭터로 밀면 움직이는 상자·공) ③ Anchored ON + CanCollide OFF + Transparency 0.5(트리거: 제자리에 떠 있고 몸이 통과하지만 CanTouch로 접촉을 감지하는 결승선·자동문·가짜 발판 영역)를 순서대로 시연한다. 주의할 점으로 (1) 정해진 궤도를 왕복하는 엘리베이터·발판은 추후 Anchored ON 상태에서 스크립트로 이동시키며 오늘은 물리에 맡기는 움직임(Anchored OFF)을 다룬다는 구분, (2) 둘 다 OFF로 두면 바닥을 뚫고 떨어져 맵 아래로 사라진다는 점을 짚는다. 수강생도 3가지 조합을 직접 시험해 본 뒤, 3교시 첫 발판으로 쓸 PracticePlatform은 반드시 Anchored ☑ + CanCollide ☑ 둘 다 ON으로 맞춰 둔다.

이미지 출처: Roblox 공식 BasePart 문서의 Anchored·CanCollide·CanTouch·Transparency 동작 정의를 바탕으로 제작한 Part 3가지 역할 비교 도식

### 참고 자료
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*

## [29장](../index.html#/29) · 실습 ④ 테스트와 파일 저장

[맥락] 이제 상단 Play와 Stop 버튼으로 편집 모드와 플레이 테스트를 오가며 발판의 고정·충돌 동작을 검증하고, 연습 파일을 로컬에 저장해 3교시 코스 제작으로 이어 갑니다.

16:54~17:00 · 실습 마무리 가이드 (6분). 모든 수강생이 실제로 자기 캐릭터를 띄워 둔 발판 위에 세워 보고, 반드시 ■ Stop을 눌러 편집 모드로 복귀한 뒤 바탕화면이나 수업 폴더에 PracticeObby.rbxl로 저장했는지 순회 확인한다. 저장 위치와 파일 이름을 기억하게 하고, 3교시에는 방금 만든 PracticePlatform을 복제해 5개 발판 코스로 확장한다고 연결하며 2교시를 마무리한다.

이미지 출처: 좌측 상단 Roblox Creator Hub 공식 테스트 컨트롤(Mezzanine-Testing-Controls.png) + 좌측 하단 실제 Studio Play 테스트 캡처(practice-landing.jpg) + 우측 4단계 검증·저장·3교시 연결 루틴

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PLAYER-CONTROLS · Input](https://create.roblox.com/docs/input.md) *(확인일: 2026-12-01 · Default bindings / Character)*
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-11 · 도입부: 클라우드 저장·게시 / 로컬 사본 내보내기 / .rbxl 형식)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*
