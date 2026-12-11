# 1회차 3교시 강사 노트

17:00~18:00 · 도입 2분 · Obby 원리·사례·도형·장애물 및 난이도 조정 21분 · 기본 코스·장애물 제작 22분 · 테스트·밸런싱 7분 · 저장·재열기·실습 과제 안내 8분 · [강의 슬라이드](../index.html)

## [30장](../index.html#/30) · 로블록스 첫 번째 게임

[맥락] 3교시에는 로블록스의 대표 인기 장르인 Obby의 재미 원리와 7종 장애물의 배치·난이도 조정 방법을 익힌 뒤, 직접 첫 Obby 코스를 제작·테스트·저장해 완성합니다.

17:00~17:02 · 3교시 도입. 간단한 장애물 배치와 물리 속성만으로도 누구나 재미있는 첫 Obby 게임을 완성할 수 있음을 안내하며 3교시를 시작한다.

참고 문서(수업 설계): docs/phase-1/session-01-studio-building/README.md

## [31장](../index.html#/31) · 로블록스 Obby

[맥락] 로블록스에는 장애물 코스를 점프하며 목표에 도달하는 ‘Obby(Obstacle Course)’라는 대표 인기 장르가 있으며, 글로벌 원조작부터 국내 히트 타워 게임까지 수많은 작품이 꾸준히 사랑받고 있습니다.

17:02~17:06 · 장르·사례 소개 (4분). 6종의 대표 타워 Obby 사례를 한눈에 소개하며 3교시를 연다. ① Tower of Hell(YXceptional Studios, 누적 295.7억 방문 · 약 2.7만 CCU): 체크포인트 없는 타워 등반 원조 ② Troll is a pinning tower 2(크롱 스튜디오, 누적 5.23억 방문): 크롱게임즈·크롱 스튜디오 최고 지표 타워 히트작 ③ TROLL Hug Tower(Trash Container, 누적 3.05억 방문 · 약 7,000 CCU): 트롤·방해 장치 결합 대표작 ④ Wax ASMR Tower(solarstone314, 누적 1.57억 방문 · 약 5,200 CCU): 감각적 연출의 ASMR 타워 ⑤ 잼민이는 못 깨는 타워(잼못타, 수린 커뮤니티, 누적 1.55억 방문): 국내 대표 고난도 타워 점프맵 원작 ⑥ Tower Flood Race(NNN PLAY, 누적 1,152만 방문): 홍수를 피해 타워를 오르는 경쟁형 타워 레이스. (모든 수치는 2026-12-08 Roblox Games API 실시간 조회 기준)

이미지 출처: Roblox 공식 게임 썸네일 6종(Tower of Hell, Troll is a pinning tower 2, TROLL Hug Tower, Wax ASMR Tower, 잼민이는 못 깨는 타워, Tower Flood Race) 3×2 와이드 그리드 (2026-12-08 조회)

### 참고 자료
- [R-GAME-TOH · Tower of Hell (Roblox 공식 게임 페이지)](https://www.roblox.com/games/1962086868/Tower-of-Hell) *(확인일: 2026-12-08 · 공식 게임 페이지·썸네일 및 Games API 실시간 조회)*
- [R-GAME-CRONG-TROLL2 · Troll is a pinning tower 2 (Roblox 공식 게임 페이지)](https://www.roblox.com/games/83312952548612/Troll-is-a-pinning-tower-2) *(확인일: 2026-12-08 · 공식 게임 페이지·썸네일 및 Games API 실시간 조회)*
- [R-GAME-TROLL-HUG · TROLL Hug Tower (Roblox 공식 게임 페이지)](https://www.roblox.com/games/103037106396302/TROLL-Hug-Tower) *(확인일: 2026-12-08 · 공식 게임 페이지·썸네일 및 Games API 실시간 조회)*
- [R-GAME-WAX-ASMR · Wax ASMR Tower (Roblox 공식 게임 페이지)](https://www.roblox.com/games/107894105055312/UPDATE-Wax-ASMR-Tower) *(확인일: 2026-12-08 · 공식 게임 페이지·썸네일 및 Games API 실시간 조회)*
- [R-GAME-JAMMIN · 잼민이는 못 깨는 타워 (Tower that can't be broken · Roblox 공식 게임 페이지)](https://www.roblox.com/games/12476971095/Tower-that-cant-be-broken) *(확인일: 2026-12-08 · 공식 게임 페이지·썸네일 및 Games API 실시간 조회)*
- [R-GAME-TFR · Tower Flood Race (Roblox 공식 게임 페이지)](https://www.roblox.com/games/77732766603333/Tower-Flood-Race) *(확인일: 2026-12-08 · 공식 게임 페이지·썸네일 및 Games API 실시간 조회)*

## [32장](../index.html#/32) · Obby가 재미있는 이유

[맥락] Obby는 간단한 장애물의 간격·높이·배치만으로 점프의 긴장감과 완주의 성취감을 만들어 내는 게임입니다.

17:06~17:10 · 개념 강의 (4분). 방금 본 6종의 인기 Obby처럼, Obby는 발판 사이의 거리·높이 차·착지면 폭을 어떻게 배치하느냐 자체가 핵심 게임성이다. 출발 패드에서 다음 착지면과 최종 목표가 시선에 들어오도록 배치하는 것만으로도 플레이어가 자연스럽게 뛰고 싶어진다는 점을 강조한다.

이미지 출처: 출발점·간격·높이·시선 유도·도착판과 3요소(배치 리듬·즉각 피드백·시선 유도)로 구성된 한글 와이드 도식
참고 문서(수업 설계): docs/phase-1/session-01-studio-building/README.md

## [33장](../index.html#/33) · Obby의 기본 장애물 도형

[맥락] Obby 코스의 수많은 장애물은 결국 Studio의 기본 Part 형태인 블록(Block)·벽(Wall)·구체(Sphere)·원기둥(Cylinder)·경사로(Wedge)의 크기·비율·각도 조합에서 출발합니다.

17:10~17:14 · 도구·도형 설명 (4분). Home 탭의 Part 버튼 옆 작은 화살표를 누르면 Block·Sphere·Wedge·CornerWedge·Cylinder 5가지 기본 도형을 바로 꺼낼 수 있고, Explorer의 + 버튼에서 TrussPart를 넣으면 별도 설정 없이도 사다리처럼 오르는 구조물이 된다. 복잡한 3D 모델 없이 이 기본 도형의 비율만 바꿔도 Obby의 모든 장애물을 만들 수 있음을 짚는다.

이미지 출처: Roblox Studio 실제 Obby 프로젝트(Obby10_Easy)의 스터드(Studs) 표면 장애물 파트 6종(Block·Wall·Sphere·Cylinder·Wedge·TrussPart)을 직접 복제·채색해 촬영한 3×2 그리드

### 참고 자료
- [R-PART-TYPES · Parts & PartType Enum](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-08 · Basic part types / Insert parts / Transform snapping)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-STUDIO-EXPLORER · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · 소개 / Parent-child hierarchy / Object insertion)*

## [34장](../index.html#/34) · 장애물 ① 랩어라운드

[맥락] 첫 번째 공간 장애물인 랩어라운드(Wraparound)는 두 발판 사이에 벽을 세워 바깥으로 돌아 점프하게 만드는 대표 Obby 기술이며, 벽 두께를 정수 스터드 단위로 늘려 난이도를 조절합니다.

17:14~17:16 · 장애물 ① 원리 설명. 발판 A와 B 사이에 얇고 높은 벽을 세워 두면 플레이어가 벽 바깥쪽 허공으로 몸을 뺐다가 다시 돌아와 착지해야 한다. 벽 두께 2 스터드는 초급, 4~5 스터드는 중·상급 난이도로 자연스럽게 단계를 나눌 수 있다.

이미지 출처: 랩어라운드 평면 배치 및 벽 두께별 난이도 기준 한글 도식

### 참고 자료
- [R-PART-TYPES · Parts & PartType Enum](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-08 · Basic part types / Insert parts / Transform snapping)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*

## [35장](../index.html#/35) · 랩어라운드 · Studio 구현 예제

[맥락] 실제 Roblox Studio에서 정수 크기·6면 스터드 블럭으로 구현한 랩어라운드 3단계 코스 예제입니다.

17:16~17:17 · Studio 예제 확인. 파란 벽(2 스터드) → 보라 벽(4 스터드) → 빨간 벽(5 스터드)으로 벽 두께만 바뀌어도 체감 난이도가 확연히 달라지는 모습을 확인하고 필요 시 Studio에서 직접 Play 시연한다.

이미지 출처: Roblox Studio Place(133773272261025)에서 01_Wraparound 코스만 독립 촬영한 실제 화면

### 참고 자료
- [R-PART-TYPES · Parts & PartType Enum](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-08 · Basic part types / Insert parts / Transform snapping)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*

## [36장](../index.html#/36) · 장애물 ② 헤드히터

[맥락] 두 번째 공간 장애물인 헤드히터(Head Hitter)는 출발 발판 위에 천장 블록을 띄워 발판 끝자락에서 정확한 타이밍으로 뛰게 만들며, 머리 위 틈을 줄여 난이도를 조절합니다.

17:17~17:19 · 장애물 ② 원리 설명. 천장 블록과 발판 사이의 수직 틈이 8 스터드면 여유롭지만 6 스터드로 좁히고 앞쪽으로 살짝 돌출시키면 발판 끝을 밟고 뛰어야 통과할 수 있다.

이미지 출처: 헤드히터 측면 배치 및 머리 위 틈별 난이도 기준 한글 도식

### 참고 자료
- [R-PART-TYPES · Parts & PartType Enum](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-08 · Basic part types / Insert parts / Transform snapping)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*

## [37장](../index.html#/37) · 헤드히터 · Studio 구현 예제

[맥락] 실제 Roblox Studio에서 천장 틈 8 → 7 → 6 스터드 3단계로 구현한 헤드히터 단독 코스 예제입니다.

17:19~17:20 · Studio 예제 확인. 파란 천장(8 스터드) → 보라 천장(7 스터드) → 빨간 천장(6 스터드 + 돌출)으로 이어지는 높이 차와 천장 배치를 관찰한다.

이미지 출처: Roblox Studio Place(133773272261025)에서 02_HeadHitter 코스만 독립 촬영한 실제 화면

### 참고 자료
- [R-PART-TYPES · Parts & PartType Enum](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-08 · Basic part types / Insert parts / Transform snapping)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*

## [38장](../index.html#/38) · 장애물 ③ 평균대

[맥락] 세 번째 공간 장애물인 평균대(Balance Beam)는 얇은 블록이나 원기둥을 길게 이어 균형 감각을 시험하며, 폭을 줄이고 각도를 꺾어 난이도를 높입니다.

17:20~17:21 · 장애물 ③ 원리 설명. 폭 2 스터드 직선 구간은 쉽게 건널 수 있지만, 폭을 1 스터드로 줄이고 Rotate 도구로 30° 꺾인 지그재그 구간을 만들면 미세한 방향키 조작이 필요해진다.

이미지 출처: 평균대 평면 배치 및 폭·각도별 난이도 기준 한글 도식

### 참고 자료
- [R-PART-TYPES · Parts & PartType Enum](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-08 · Basic part types / Insert parts / Transform snapping)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*

## [39장](../index.html#/39) · 평균대 · Studio 구현 예제

[맥락] 실제 Roblox Studio에서 직선 구간과 꺾임 구간을 연결해 구현한 평균대 단독 코스 예제입니다.

17:21~17:22 · Studio 예제 확인. 노란 직선 평균대(2 스터드) → 파란 좁은 평균대(1 스터드) → 빨간 지그재그 평균대로 이어지는 폭과 각도 변화를 확인한다.

이미지 출처: Roblox Studio Place(133773272261025)에서 03_BalanceBeam 코스만 독립 촬영한 실제 화면

### 참고 자료
- [R-PART-TYPES · Parts & PartType Enum](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-08 · Basic part types / Insert parts / Transform snapping)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*

## [40장](../index.html#/40) · 장애물 ④ 월홉

[맥락] 네 번째 공간 장애물인 월홉(Wall Hop)은 로블록스 특유의 상급 Obby 기술로, 턱을 만드는 것이 아니라 별도의 수직 파트 2장 이상을 틈 없이(0 스터드) 완벽히 밀착해 쌓은 경계면에서 플릭 점프로 벽을 차고 오릅니다.

17:22~17:24 · 장애물 ④ 원리 설명. 하나의 큰 벽이 아니라 별도 파트를 위아래로 정확히 밀착해 쌓아야 경계면이 생긴다. 초심자도 이음새 위치를 알아볼 수 있도록 교차 색상 띠를 넣으면 연습 구간이 되고, 옆벽 횡단이나 5단 수직 연속 등반으로 난이도를 높인다.

이미지 출처: 0 스터드 수직 밀착 파트 경계면과 월홉 궤적 한글 도식

### 참고 자료
- [R-PART-TYPES · Parts & PartType Enum](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-08 · Basic part types / Insert parts / Transform snapping)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*

## [41장](../index.html#/41) · 월홉 · Studio 구현 예제

[맥락] 실제 Roblox Studio에서 0 스터드 완전 밀착 수직 벽 3개 구간으로 구현한 월홉 단독 코스 예제입니다.

17:24~17:25 · Studio 예제 확인. 파란 정면 3단 밀착 벽 → 보라 측면 횡단 벽 → 빨간 5단 연속 등반 벽까지 틈 없이 맞닿은 파트 경계면을 확인한다.

이미지 출처: Roblox Studio Place(133773272261025)에서 04_WallHop 코스만 독립 촬영한 실제 화면

### 참고 자료
- [R-PART-TYPES · Parts & PartType Enum](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-08 · Basic part types / Insert parts / Transform snapping)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*

## [42장](../index.html#/42) · 장애물 ⑤ 가짜 발판 갈림길

[맥락] 다섯 번째 장애물인 가짜 발판 갈림길(Fake Path)은 2교시에서 배운 Anchored와 CanCollide 조합만으로 진짜와 가짜 길을 나누며, 갈래 수와 투명도 힌트 여부로 난이도를 조절합니다.

17:25~17:27 · 장애물 ⑤ 원리 설명. 2교시에 배운 트리거(Anchored ON, CanCollide OFF)를 그대로 함정 발판으로 응용한다. 첫 줄은 Transparency를 0.25로 살짝 비치게 해 규칙을 알려 주고, 뒤로 갈수록 3갈래 동일 색상으로 난이도를 높인다.

이미지 출처: 2갈래 힌트·3갈래 동일 색상 가짜 발판 갈림길 한글 도식

### 참고 자료
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*

## [43장](../index.html#/43) · 가짜 발판 · Studio 구현 예제

[맥락] 실제 Roblox Studio에서 2갈래 힌트 구간과 3갈래 동일 색상 구간을 5단으로 구현한 가짜 발판 단독 코스 예제입니다.

17:27~17:28 · Studio 예제 확인. 첫 줄 왼쪽 초록 발판의 미세한 투명도 힌트와, 3~5번째 줄 파란 3갈래 발판의 완전 동일한 외형을 비교한다.

이미지 출처: Roblox Studio Place(133773272261025)에서 01_FakePath 코스만 독립 촬영한 실제 화면

### 참고 자료
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*

## [44장](../index.html#/44) · 장애물 ⑥ 밀기 장애물

[맥락] 여섯 번째 장애물인 밀기 장애물(Push Obstacle)은 2교시에서 배운 움직이는 파트(Anchored OFF, CanCollide ON)를 고정된 다리 위에 올려 밀거나 피해 지나가게 만드는 물리 장애물입니다.

17:28~17:30 · 장애물 ⑥ 원리 설명. 다리는 반드시 Anchored ☑로 고정하고, 위에 올리는 상자와 공만 Anchored ☐로 풀어 둔다. 다리 폭을 좁히고 구체를 섞으면 굴러오는 물리 반응 때문에 긴장감이 커진다.

이미지 출처: 고정 다리 위 밀기 상자·구체 물리 배치 한글 도식

### 참고 자료
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*
- [R-PART-TYPES · Parts & PartType Enum](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-08 · Basic part types / Insert parts / Transform snapping)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*

## [45장](../index.html#/45) · 밀기 장애물 · Studio 구현 예제

[맥락] 실제 Roblox Studio에서 폭이 점점 좁아지는 3구간 다리 위에 밀기 상자 3개와 구체 2개를 배치한 단독 코스 예제입니다.

17:30~17:31 · Studio 예제 확인. 넓은 다리의 노란 상자부터 좁은 다리의 보라 상자·노란 공까지 물리 장애물 배치를 관찰한다.

이미지 출처: Roblox Studio Place(133773272261025)에서 02_PushObstacle 코스만 독립 촬영한 실제 화면

### 참고 자료
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*
- [R-PART-TYPES · Parts & PartType Enum](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-08 · Basic part types / Insert parts / Transform snapping)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*

## [46장](../index.html#/46) · 장애물 ⑦ 구체 · 경사로 점프

[맥락] 일곱 번째 장애물인 구체·경사로 점프(Sphere & Slope)는 평평한 블록 대신 Sphere와 WedgePart의 곡면·경사 특성을 활용해 착지 정밀도와 리듬을 높이는 장애물입니다.

17:31~17:33 · 장애물 ⑦ 원리 설명. 구체는 지름이 6 스터드에서 3 스터드로 줄어들수록 윗면 착지 면적이 급격히 좁아진다. 이어지는 경사로 3단은 높이와 경사를 점점 가파르게 배치해 마지막 도착판까지 상승감을 만든다.

이미지 출처: 크기 축소 구체 징검다리와 경사로 점프 한글 도식

### 참고 자료
- [R-PART-TYPES · Parts & PartType Enum](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-08 · Basic part types / Insert parts / Transform snapping)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*

## [47장](../index.html#/47) · 구체·경사로 · Studio 구현 예제

[맥락] 실제 Roblox Studio에서 지름 6 → 5 → 4 → 3 스터드 구체 4개와 3단 경사로를 연결해 구현한 단독 코스 예제입니다.

17:33~17:34 · Studio 예제 확인. 노란 구체가 단계별로 작아지는 모습과 분홍→빨강→진빨강으로 가팔라지는 3단 경사로를 관찰한다.

이미지 출처: Roblox Studio Place(133773272261025)에서 03_SphereAndSlope 코스만 독립 촬영한 실제 화면

### 참고 자료
- [R-PART-TYPES · Parts & PartType Enum](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-08 · Basic part types / Insert parts / Transform snapping)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*

## [48장](../index.html#/48) · 실습 ① 기본 점프 코스 만들기

[맥락] 이제 2교시 연습 파일(PracticeObby.rbxl)을 열어 첫 발판을 Duplicate로 복제하고, 다양한 Part 도형과 간격·높이를 조절해 나만의 기본 점프 구간을 이어 갑니다.

17:23~17:35 · 개인 제작 실습 12분. 강사가 먼저 2분간 Pad01 선택 → Duplicate(Ctrl+D / Mac ⌘D) → Move로 간격을 잡는 시연을 보인 뒤 10분간 개인 제작을 진행한다. 시작 파일을 찾지 못한 수강생은 Baseplate에 블록 1개를 띄워 Anchored·CanCollide를 켜고 바로 합류시킨다. 수평 간격(위에서 보기)과 높이 차(옆에서 보기)를 두 시점으로 확인하는 습관을 강조하고, 최소 1구간은 Sphere·Cylinder·Wedge를 섞어 보도록 안내한다.

이미지 출처: 실제 Roblox Studio 실습 ① 예제 코스(01_Practice1_BasicJumps) 촬영 화면

### 참고 자료
- [R-BASEPLATE · Templates](https://create.roblox.com/docs/resources/templates.md) *(확인일: 2026-12-08 · Baseplate)*
- [R-OBBY-DUPLICATE · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · Duplicate and paste / Contextual options)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-PART-TYPES · Parts & PartType Enum](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-08 · Basic part types / Insert parts / Transform snapping)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*
- [R-INSTANCE-NAME · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-01 · Property: Instance.Name)*

## [49장](../index.html#/49) · 실습 ② 장애물과 도착판 배치

[맥락] 방금 배운 랩어라운드·헤드히터·평균대·가짜 발판·밀기 장애물 중 1~2가지 플레이 요소를 코스에 직접 배치하고, 색과 크기로 구분되는 도착판(Finish)을 만들어 첫 게임을 완성합니다.

17:35~17:45 · 개인 장애물 제작 실습 10분. 수강생이 앞 장에서 본 장애물 중 자기 코스 분위기에 맞는 공간 장애물 1종과 물리 장애물 1종을 자유롭게 골라 넣는다. 빠르게 끝낸 수강생은 월홉(Wall Hop) 도전 구간이나 3갈래 가짜 발판을 추가하도록 확장 과제를 준다. 마지막에 Finish 도착판을 넓고 밝은 색으로 구분하고, 가짜 발판(CanCollide OFF)·밀기 장애물(Anchored OFF)을 제외한 모든 발판의 고정·충돌이 켜져 있는지 점검한다.

이미지 출처: 실제 Roblox Studio 실습 ② 예제 코스(02_Practice2_GimmicksAndFinish) 촬영 화면

### 참고 자료
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*
- [R-PART-COLOR · Parts](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-01 · Color / Color Popup / Scale)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-OBBY-DUPLICATE · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · Duplicate and paste / Contextual options)*
- [R-INSTANCE-NAME · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-01 · Property: Instance.Name)*

## [50장](../index.html#/50) · 실습 ③ 플레이 테스트와 밸런싱

[맥락] 이제 Play로 출발점부터 직접 뛰어 보며 막히거나 아슬아슬한 구간을 찾아내고, Stop 후 간격·높이·장애물을 한 요소씩 다듬는 ‘테스트–수정’ 루프를 반복해 완주 가능한 밸런스를 맞춥니다.

17:45~17:52 · 플레이 테스트 및 난이도 조정 7분. 수강생이 직접 출발점부터 완주에 도전하며 실패한 지점과 원인을 한 줄로 파악한다. 반드시 ■ Stop으로 편집 상태에 돌아온 뒤 수정해야 저장된다는 점을 다시 강조하고, 왼쪽(수정 전: 높이 차 10·벽 두께 6)과 오른쪽(수정 후: 높이 차 2·벽 두께 2) 비교 예제처럼 한 번에 한 값만 조정하고 같은 자리에서 다시 뛰어 변화를 비교한다.

이미지 출처: 실제 Roblox Studio 실습 ③ 수정 전·후 비교 예제(03_Practice3_PlaytestAndTune) 촬영 화면

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PLAYER-CONTROLS · Input](https://create.roblox.com/docs/input.md) *(확인일: 2026-12-01 · Default bindings / Character)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*

## [51장](../index.html#/51) · 실습 ④ 저장과 최종 완주

[맥락] 완성한 첫 게임을 FirstObby.rbxl로 저장해 다시 열어 최종 완주를 확인하며 1일차 3교시 실습을 마무리합니다.

17:52~18:00 · 저장·최종 완주 및 마무리 8분. 모든 수강생이 Stop 후 FirstObby.rbxl을 로컬에 저장하고 Open from File로 다시 열어 출발점부터 도착판까지 한 번 완주해 저장본이 정상인지 확인한다.

이미지 출처: 실제 Roblox Studio 실습 ④ 최종 완성 Obby 예제(04_Practice4_FinalFirstObby) 단독 촬영 화면

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PLAYER-CONTROLS · Input](https://create.roblox.com/docs/input.md) *(확인일: 2026-12-01 · Default bindings / Character)*
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-11 · 도입부: 클라우드 저장·게시 / 로컬 사본 내보내기 / .rbxl 형식)*
- [R-LOCAL-OPEN · MicroProfiler walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md) *(확인일: 2026-12-01 · 도입의 Open from File / Identify the issue 첫 단계)*

## [52장](../index.html#/52) · 실습 과제 · 타워 Obby

[맥락] 1일차 마무리 실습 과제로, 예시인 ObbySample처럼 가로 80 × 세로 80 스터드 공간 안에 오늘 배운 도형과 장애물을 층층이 쌓아 나만의 타워 Obby 코스를 제작해 봅니다.

17:55~18:00 · 실습 과제 안내. 왼쪽 예시 화면(ObbySample)처럼 80×80 스터드 정사각형 공간 안에 벽을 세우고 발판·경사로·사다리(TrussPart)·랩어라운드·가짜 발판 등을 조합하면 완성도 높은 타워 Obby를 만들 수 있다. 스터드 블럭은 정수 크기로 맞추고, 출발 패드부터 꼭대기 도착판까지 직접 플레이해 완주 가능한지 검증한 뒤 .rbxl 파일로 저장하도록 안내한다.

이미지 출처: Roblox Studio Place(133773272261025)의 ObbySample(80×80 타워 장애물 코스)을 독립 공간에서 단독 촬영한 실제 화면
참고 문서(수업 설계): docs/phase-1/session-01-studio-building/README.md
