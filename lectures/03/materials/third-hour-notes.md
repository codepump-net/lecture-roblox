# 3회차 3교시 강사 노트

17:00~18:00 · 도입 2분 · 핵심 개념 15분 · Studio 실습·QA 35분 · 정리·퇴실 8분 · [강의 슬라이드](../index.html)

## [25장](../index.html#/25) · 사운드·연출

[맥락] 3교시에서는 사운드·파티클·부드러운 애니메이션·조명 연출로 게임의 손맛(Game Feel)을 높이고, 전체 플레이 QA를 거쳐 완성본 MyTowerDay3.rbxl을 마무리합니다.

17:00~17:02 · 3교시 도입. 1·2교시로 진행·보상·강화 시스템이 모두 완성되었다. 마지막 교시에서는 소리·이펙트·모션·분위기를 입혀 플레이하고 싶은 게임으로 마감하고 6대 QA로 완성도를 점검한다.

참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md

## [26장](../index.html#/26) · Game Feel 3요소

[맥락] 같은 점프와 완주라도 청각(BGM·효과음), 시각(파티클·색 변화), 움직임(TweenService 모션) 피드백이 어우러지면 플레이어의 몰입감과 성취감이 크게 달라집니다.

17:02~17:06 · 개념 강의. 게임 개발에서는 시스템이 동작하는 단계에서 한 발 더 나아가 즉각적 감각 피드백을 입히는 과정을 폴리싱(Polishing) 또는 Game Feel 설계라고 부른다. 체크포인트·상점 구매·정상 완주 세 순간에 소리·이펙트·모션을 짝짓는 것만으로도 게임의 완성도가 눈에 띄게 달라진다.

이미지 출처: Game Feel 3요소와 타워 이벤트별 피드백 매핑을 정리한 교육용 와이드 도식
참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md

## [27장](../index.html#/27) · 배경음(BGM)과 효과음(SFX)

[맥락] 게임 사운드는 전체 분위기를 반복해 깔아 주는 배경음(BGM)과 체크포인트·구매·완주 순간에 즉각 반응하는 효과음(SFX)으로 나뉩니다. BGM과 개인 알림음은 SoundService에 두어 거리와 무관하게 일정하게 재생하고, 부스트 패드 같은 현장음만 BasePart 자식으로 3D 공간음을 적용합니다.

17:06~17:10 · 개념 설명. BGM은 Looped=true, Volume=0.35 수준으로 낮춰 효과음을 가리지 않게 하고, SFX는 Looped=false로 이벤트 발생 시 :Play()를 1회 호출한다.

이미지 출처: Roblox 공식 Sound 문서 기반 BGM·SFX 역할 및 2D/3D 배치 비교 도식

### 참고 자료
- [R-SOUND-AUDIO · Sound](https://create.roblox.com/docs/reference/engine/classes/Sound.md) *(확인일: 2026-12-09 · Properties: SoundId / Volume / Looped / Playing · Methods: Play / Stop · 3D Positional Audio)*

## [28장](../index.html#/28) · 파티클 이펙트 이해

[맥락] 파티클 이펙트(ParticleEmitter)는 BasePart나 Attachment에서 작은 2D 이미지(Texture)를 수십 개 방출해 폭죽·불꽃·연기·반짝임을 만드는 시각 연출 객체입니다.

17:10~17:13 · 개념 설명. 모닥불처럼 계속 뿜어내는 상시 방출(Enabled=true)과 달리, 정상 완주 폭죽은 평소 Enabled=false로 꺼 두고 도착 순간 스크립트에서 ClearParticles:Emit(40)으로 한 번에 터뜨린다.

이미지 출처: Roblox 공식 ParticleEmitter 문서 기반 4대 핵심 속성 및 상시·순간 폭발 비교 도식

### 참고 자료
- [R-PARTICLE-EMITTER · ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter.md) *(확인일: 2026-12-09 · Properties: Rate / Lifetime / Enabled · Method: Emit)*

## [29장](../index.html#/29) · TweenService 움직임 연출

[맥락] TweenService를 사용하면 반복문으로 좌표를 일일이 쪼개 옮길 필요 없이, 목표 속성과 이징 커브(EasingStyle)만 지정해 부드럽게 움직이는 발판이나 자연스러운 알림 배너를 코드 몇 줄로 만들 수 있습니다.

17:13~17:16 · 개념 설명. Roblox 공식 EasingStyle 차트를 보며 Linear(일정 속도), Sine/Quad(부드러운 가감속), Back/Bounce/Elastic(탄성·튕김 강조)의 차이를 직관적으로 설명한다.

이미지 출처: Roblox Creator Hub 공식 Enum.EasingStyle 문서 차트(Easing-Styles-In.png, 2026-12-10 확인)
참고: 코드는 TweenService로 발판을 왕복 이동시키는 핵심 발췌 (materials/scripts/10_MovingPad.luau).

### 참고 자료
- [R-TWEEN-SERVICE · TweenService](https://create.roblox.com/docs/reference/engine/classes/TweenService.md) *(확인일: 2026-12-09 · Method: Create / TweenInfo.new / Play)*
- [R-EASING-STYLE · Enum.EasingStyle](https://create.roblox.com/docs/reference/engine/enums/EasingStyle) *(확인일: 2026-12-10 · EasingStyle curves (Easing-Styles-In.png))*

## [30장](../index.html#/30) · AI Assistant 활용

[맥락] 오디오를 직접 찾거나 수십 개 파티클 속성을 일일이 맞추기 어렵다면, Roblox Studio 내장 AI Assistant에 자연어로 요청해 에셋 검색과 ParticleEmitter 초기 구성을 빠르게 만들 수 있습니다.

17:16~17:19 · 실전 팁. Explorer에서 대상 파트(예: Finish)를 먼저 선택한 상태에서 요청하면 정확한 위치에 생성되며, 결과가 마음에 들지 않으면 "입자 수명을 더 짧게, 크기를 크게 바꿔 줘"처럼 대화로 바로 다듬을 수 있다.

이미지 출처: Roblox 공식 Studio Assistant 문서 기반 사운드 검색·파티클 제작 프롬프트 활용 도식

### 참고 자료
- [R-STUDIO-ASSISTANT · Roblox Studio Assistant](https://create.roblox.com/docs/assistant) *(확인일: 2026-12-10 · Overview / Prompts / Creator Store search and instance editing)*
- [R-SOUND-AUDIO · Sound](https://create.roblox.com/docs/reference/engine/classes/Sound.md) *(확인일: 2026-12-09 · Properties: SoundId / Volume / Looped / Playing · Methods: Play / Stop · 3D Positional Audio)*
- [R-PARTICLE-EMITTER · ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter.md) *(확인일: 2026-12-09 · Properties: Rate / Lifetime / Enabled · Method: Emit)*

## [31장](../index.html#/31) · 실습 ① 사운드와 파티클

[맥락] 이제 타워 BGM과 체크포인트·구매 성공·정상 완주 효과음을 연결하고, 정상 패드에 ParticleEmitter 축하 연출을 추가해 이벤트마다 즉각적인 피드백이 오는지 확인합니다.

17:17~17:29 · 개인 실습 ① (12분). Toolbox의 Audio 탭에서 무료 오디오 Asset ID를 골라 SoundId에 붙여 넣는다. BGM Volume은 효과음을 가리지 않도록 0.3~0.4 수준으로 낮추고, StarterPlayerScripts에 09_BgmClient.luau를 연결한 뒤 정상 Finish 완주 시 ClearSFX:Play()와 ClearParticles:Emit(40)이 동시에 터지는지 Test로 확인한다.

이미지 출처: 실습 ① SoundService 오디오 4종 및 TowerCheckpoints → Finish ClearParticles 배치·트리거 안내 도식

### 참고 자료
- [R-SOUND-AUDIO · Sound](https://create.roblox.com/docs/reference/engine/classes/Sound.md) *(확인일: 2026-12-09 · Properties: SoundId / Volume / Looped / Playing · Methods: Play / Stop · 3D Positional Audio)*
- [R-PARTICLE-EMITTER · ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter.md) *(확인일: 2026-12-09 · Properties: Rate / Lifetime / Enabled · Method: Emit)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [32장](../index.html#/32) · UDim2와 반응형 UI

[맥락] 배너 Tween 애니메이션과 마지막 UI 해상도 점검을 제대로 수행하려면, 화면 비율을 뜻하는 Scale과 고정 픽셀 Offset, 그리고 중앙 정렬 기준점인 AnchorPoint의 역할을 이해해야 합니다.

17:17~17:20 · 핵심 개념 보강. 배너 Tween에서 UDim2.new(0.5, 0, -0.1, 0)이 왜 화면 위 바깥 숨김 위치인지, 최종 QA에서 왜 Scale을 확인해야 하는지를 그림으로 한 번에 정리한다. AnchorPoint(0.5, 0)를 맞추면 배너의 윗변 정중앙이 X=0.5(화면 중앙)에 딱 맞춰진다.

이미지 출처: Roblox 공식 UI positioning and sizing 문서 기반 UDim2(Scale·Offset) 및 배너 좌표 교육용 도식

### 참고 자료
- [R-UI-UDIM2 · UI positioning and sizing](https://create.roblox.com/docs/ui/position-and-size.md) *(확인일: 2026-12-09 · UDim2 / Scale vs Offset)*
- [R-UI-SCREENGUI · On-screen UI containers](https://create.roblox.com/docs/ui/on-screen-containers.md) *(확인일: 2026-12-09 · 개요 / StarterGui to PlayerGui / Enabled / Access player UI)*

## [33장](../index.html#/33) · 조명과 분위기 마감

[맥락] Lighting의 ClockTime·Brightness와 Sky·Atmosphere를 타워 테마에 맞게 조정하면, 같은 블록 맵도 낮·노을·야경 등 뚜렷한 개성을 가진 월드로 완성됩니다.

17:14~17:17 · 개념 설명. 분위기가 멋져도 발판 간격이 어두워 보이지 않으면 플레이가 불편해진다. 맑은 낮·황혼 노을·네온 야경 중 타워 콘셉트에 맞는 테마를 고르되, Play 시점에서 다음 발판이 또렷하게 보이는지 꼭 확인한다.

이미지 출처: Lighting·Sky·Atmosphere 조합별 3종 타워 테마 프리셋 비교 도식

### 참고 자료
- [R-GLOBAL-LIGHT · Global lighting](https://create.roblox.com/docs/environment/lighting.md) *(확인일: 2026-12-02 · Intensity / Brightness, Environment / ClockTime and TimeOfDay)*
- [R-SKY-ATMOSPHERE · Atmospheric effects & Skyboxes](https://create.roblox.com/docs/environment/atmosphere.md) *(확인일: 2026-12-09 · Lighting / Atmosphere (Density, Offset, Color) / Sky)*

## [34장](../index.html#/34) · 실습 ② Tween과 조명 마감

[맥락] 다음으로 알림 배너의 부드러운 등장·퇴장(또는 왕복 이동 발판 1종)에 TweenService를 적용하고, Lighting과 Sky로 나만의 타워 분위기를 마감합니다.

17:29~17:39 · 개인 실습 ② (10분). 2교시 알림 배너가 뚝 끊기며 나타나던 부분을 TweenService로 0.25초 만에 위에서 아래로 내려오게 바꾸면 UI 완성도가 확연히 올라간다. 조명 테마를 바꾼 뒤에는 반드시 Play로 들어가 발판 시야를 확인한다.

참고: 코드는 알림 배너의 부드러운 등장·퇴장 Tween LocalScript 발췌.

### 참고 자료
- [R-TWEEN-SERVICE · TweenService](https://create.roblox.com/docs/reference/engine/classes/TweenService.md) *(확인일: 2026-12-09 · Method: Create / TweenInfo.new / Play)*
- [R-UI-UDIM2 · UI positioning and sizing](https://create.roblox.com/docs/ui/position-and-size.md) *(확인일: 2026-12-09 · UDim2 / Scale vs Offset)*
- [R-GLOBAL-LIGHT · Global lighting](https://create.roblox.com/docs/environment/lighting.md) *(확인일: 2026-12-02 · Intensity / Brightness, Environment / ClockTime and TimeOfDay)*
- [R-SKY-ATMOSPHERE · Atmospheric effects & Skyboxes](https://create.roblox.com/docs/environment/atmosphere.md) *(확인일: 2026-12-09 · Lighting / Atmosphere (Density, Offset, Color) / Sky)*

## [35장](../index.html#/35) · 최종 6대 QA 확인

[맥락] 마지막으로 처음 입장부터 기믹·체크포인트·완주 보상·상점 구매·사망 후 능력 유지·UI 화면 비율(Scale)까지 6대 QA 항목을 실제 플레이로 점검하고 발견한 오류를 수정합니다.

17:39~17:52 · 최종 QA 및 버그 수정 (13분). 개발자 본인이 아니라 처음 접속한 플레이어 시선으로 1~6번을 순서대로 밟아 본다. 특히 UI를 Offset 픽셀로만 배치하면 작은 노트북이나 모바일 화면에서 버튼이 화면 밖으로 잘리므로 Scale 비율과 Device Emulator 확인을 강조한다.

이미지 출처: 완성 게임 품질 점검용 6대 QA 체크리스트 교육용 도식

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*
- [R-UI-UDIM2 · UI positioning and sizing](https://create.roblox.com/docs/ui/position-and-size.md) *(확인일: 2026-12-09 · UDim2 / Scale vs Offset)*

## [36장](../index.html#/36) · 4일차

[맥락] 6대 QA를 통과한 MyTowerDay3.rbxl을 저장하고, 4일차에는 DataStoreService 영구 저장과 2인 멀티플레이 검증을 거쳐 Creator Dashboard 공개·판매·분석·운영·홍보와 2단계 팀 프로젝트로 이어집니다.

17:52~18:00 · 최종 저장 및 4일차 안내. Stop 상태에서 MyTowerDay3.rbxl을 저장하고 재열기로 파일 손상 여부를 확인한 뒤, 4일차에 다룰 클라우드 게시·영구 저장·수익화·라이브 운영 흐름을 미리 짚어 준다.

이미지 출처: 4일차 1·2·3교시 핵심 요약 및 MyTowerDay3.rbxl 최종 저장 체크 와이드 도식
참고 문서(수업 설계): docs/phase-1/session-04-multiplayer-publishing/README.md

### 참고 자료
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-11 · 도입부: 클라우드 저장·게시 / 로컬 사본 내보내기 / .rbxl 형식)*
- [R-LOCAL-OPEN · MicroProfiler walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md) *(확인일: 2026-12-01 · 도입의 Open from File / Identify the issue 첫 단계)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
