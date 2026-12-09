# 3회차 3교시 강사 노트

17:00~18:00 · 도입 2분 · 핵심 개념 15분 · Studio 실습·QA 35분 · 정리·퇴실 8분 · [강의 슬라이드](../index.html)

## [21장](../index.html#/21) · 사운드·연출과 게임 완성

[맥락] 3교시에서는 사운드·파티클·부드러운 애니메이션·조명 연출로 게임의 손맛(Game Feel)을 높이고, 전체 플레이 QA를 거쳐 완성본 MyTowerDay3.rbxl을 마무리합니다.

17:00~17:02 · 3교시 도입. 1·2교시로 진행·보상·강화 시스템이 모두 완성되었다. 마지막 교시에서는 소리·이펙트·모션·분위기를 입혀 플레이하고 싶은 게임으로 마감하고 6대 QA로 완성도를 점검한다.

참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md

## [22장](../index.html#/22) · Game Feel 3요소

[맥락] 같은 점프와 완주라도 청각(BGM·효과음), 시각(파티클·색 변화), 움직임(TweenService 모션) 피드백이 어우러지면 플레이어의 몰입감과 성취감이 크게 달라집니다.

17:02~17:06 · 개념 강의. 게임 개발에서는 시스템이 동작하는 단계에서 한 발 더 나아가 즉각적 감각 피드백을 입히는 과정을 폴리싱(Polishing) 또는 Game Feel 설계라고 부른다. 체크포인트·상점 구매·정상 완주 세 순간에 소리·이펙트·모션을 짝짓는 것만으로도 게임의 완성도가 눈에 띄게 달라진다.

이미지 출처: Game Feel 3요소와 타워 이벤트별 피드백 매핑을 정리한 교육용 와이드 도식
참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md

## [23장](../index.html#/23) · 사운드 배치와 재생 범위

[맥락] SoundService나 LocalScript에서 재생하는 효과음은 해당 플레이어에게만 깔끔하게 들리고, Workspace 파트 안에 둔 사운드는 거리에 따라 크기가 달라지는 3D 공간음으로 동작합니다.

17:06~17:10 · 개념 설명. 상점 구매음이나 체크포인트 알림음을 Workspace에 두면 다른 플레이어가 구매할 때도 소리가 들릴 수 있다. 배경음악과 개인 알림음은 SoundService·LocalScript에서 재생하고, 부스트 패드처럼 현장에서 울리는 소리만 BasePart 자식으로 구분한다.

이미지 출처: Roblox 공식 Sound 문서 기반 2D 사운드와 3D 위치 기반 오디오 비교 도식

### 참고 자료
- [R-SOUND-AUDIO · Sound](https://create.roblox.com/docs/reference/engine/classes/Sound.md) *(확인일: 2026-12-09 · Properties: SoundId / Volume / Looped / Playing · Methods: Play / Stop · 3D Positional Audio)*

## [24장](../index.html#/24) · 파티클과 Tween 연출

[맥락] ParticleEmitter로 체크포인트와 정상 완주에 축하 폭죽을 터뜨리고, TweenService를 사용하면 코드 몇 줄만으로 부드럽게 움직이는 발판이나 자연스러운 알림 배너를 만들 수 있습니다.

17:10~17:14 · 개념 설명. ParticleEmitter의 Enabled를 켜 두면 계속 뿜어져 나오지만, Enabled=false 상태에서 emitter:Emit(40)을 호출하면 정상 완주 순간에만 딱 40개의 폭죽이 터진다. TweenService는 반복문으로 좌표를 쪼개 옮길 필요 없이 목표 속성만 넘기면 엔진이 부드럽게 보간해 준다.

참고: 코드는 TweenService로 발판을 왕복 이동시키는 핵심 발췌.

### 참고 자료
- [R-PARTICLE-EMITTER · ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter.md) *(확인일: 2026-12-09 · Properties: Rate / Lifetime / Enabled · Method: Emit)*
- [R-TWEEN-SERVICE · TweenService](https://create.roblox.com/docs/reference/engine/classes/TweenService.md) *(확인일: 2026-12-09 · Method: Create / TweenInfo.new / Play)*

## [25장](../index.html#/25) · 조명과 분위기 마감

[맥락] Lighting의 ClockTime·Brightness와 Sky·Atmosphere를 타워 테마에 맞게 조정하면, 같은 블록 맵도 낮·노을·야경 등 뚜렷한 개성을 가진 월드로 완성됩니다.

17:14~17:17 · 개념 설명. 분위기가 멋져도 발판 간격이 어두워 보이지 않으면 플레이가 불편해진다. 맑은 낮·황혼 노을·네온 야경 중 타워 콘셉트에 맞는 테마를 고르되, Play 시점에서 다음 발판이 또렷하게 보이는지 꼭 확인한다.

이미지 출처: Lighting·Sky·Atmosphere 조합별 3종 타워 테마 프리셋 비교 도식

### 참고 자료
- [R-GLOBAL-LIGHT · Global lighting](https://create.roblox.com/docs/environment/lighting.md) *(확인일: 2026-12-02 · Intensity / Brightness, Environment / ClockTime and TimeOfDay)*
- [R-SKY-ATMOSPHERE · Atmospheric effects & Skyboxes](https://create.roblox.com/docs/environment/atmosphere.md) *(확인일: 2026-12-09 · Lighting / Atmosphere (Density, Offset, Color) / Sky)*

## [26장](../index.html#/26) · 실습 ① 사운드와 파티클

[맥락] 이제 타워 BGM과 체크포인트·구매 성공·정상 완주 효과음을 연결하고, 정상 패드에 ParticleEmitter 축하 연출을 추가해 이벤트마다 즉각적인 피드백이 오는지 확인합니다.

17:17~17:29 · 개인 실습 ① (12분). Toolbox의 Audio 탭에서 무료 오디오 Asset ID를 골라 SoundId에 붙여 넣는다. BGM Volume은 효과음을 가리지 않도록 0.3~0.4 수준으로 낮추고, 정상 Finish 완주 시 ClearSFX:Play()와 ClearParticles:Emit(40)이 동시에 터지는지 Test로 확인한다.

이미지 출처: 실습 ① SoundService 오디오 4종 및 Finish ParticleEmitter 배치·트리거 안내 도식

### 참고 자료
- [R-SOUND-AUDIO · Sound](https://create.roblox.com/docs/reference/engine/classes/Sound.md) *(확인일: 2026-12-09 · Properties: SoundId / Volume / Looped / Playing · Methods: Play / Stop · 3D Positional Audio)*
- [R-PARTICLE-EMITTER · ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter.md) *(확인일: 2026-12-09 · Properties: Rate / Lifetime / Enabled · Method: Emit)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [27장](../index.html#/27) · 실습 ② Tween과 조명 마감

[맥락] 다음으로 알림 배너의 부드러운 등장·퇴장(또는 왕복 이동 발판 1종)에 TweenService를 적용하고, Lighting과 Sky로 나만의 타워 분위기를 마감합니다.

17:29~17:39 · 개인 실습 ② (10분). 2교시 알림 배너가 뚝 끊기며 나타나던 부분을 TweenService로 0.25초 만에 위에서 아래로 내려오게 바꾸면 UI 완성도가 확연히 올라간다. 조명 테마를 바꾼 뒤에는 반드시 Play로 들어가 발판 시야를 확인한다.

참고: 코드는 알림 배너의 부드러운 등장·퇴장 Tween LocalScript 발췌.

### 참고 자료
- [R-TWEEN-SERVICE · TweenService](https://create.roblox.com/docs/reference/engine/classes/TweenService.md) *(확인일: 2026-12-09 · Method: Create / TweenInfo.new / Play)*
- [R-UI-UDIM2 · UI positioning and sizing](https://create.roblox.com/docs/ui/position-and-size.md) *(확인일: 2026-12-09 · UDim2 / Scale vs Offset)*
- [R-GLOBAL-LIGHT · Global lighting](https://create.roblox.com/docs/environment/lighting.md) *(확인일: 2026-12-02 · Intensity / Brightness, Environment / ClockTime and TimeOfDay)*
- [R-SKY-ATMOSPHERE · Atmospheric effects & Skyboxes](https://create.roblox.com/docs/environment/atmosphere.md) *(확인일: 2026-12-09 · Lighting / Atmosphere (Density, Offset, Color) / Sky)*

## [28장](../index.html#/28) · 실습 ③ 6대 QA 체크리스트

[맥락] 마지막으로 처음 입장부터 기믹·체크포인트·완주 보상·상점 구매·사망 후 능력 유지·UI 화면 비율(Scale)까지 6대 QA 항목을 실제 플레이로 점검하고 발견한 오류를 수정합니다.

17:39~17:52 · 최종 QA 및 버그 수정 (13분). 개발자 본인이 아니라 처음 접속한 플레이어 시선으로 1~6번을 순서대로 밟아 본다. 특히 UI를 Offset 픽셀로만 배치하면 작은 노트북이나 모바일 화면에서 버튼이 화면 밖으로 잘리므로 Scale 비율과 Device Emulator 확인을 강조한다.

이미지 출처: 완성 게임 품질 점검용 6대 QA 체크리스트 교육용 도식

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*
- [R-UI-UDIM2 · UI positioning and sizing](https://create.roblox.com/docs/ui/position-and-size.md) *(확인일: 2026-12-09 · UDim2 / Scale vs Offset)*

## [29장](../index.html#/29) · 3일차 완성과 4일차 로드맵

[맥락] 모든 점검을 마친 완성본 MyTowerDay3.rbxl을 저장하고, 4일차에는 DataStoreService 영구 저장·2인 멀티플레이 검증·Roblox 출시와 운영으로 이어짐을 확인합니다.

17:52~17:56 · 최종 저장 및 회고. 1일차 빈 80×80 타워에서 시작해 3일 만에 하나의 완성된 게임을 만든 성취를 격려한다. 17:56~18:00 · 저장 위치 확인 및 4일차(영구 저장·멀티플레이·대시보드 공개·판매·운영) 안내 후 퇴실.

이미지 출처: 3일차 완성 항목과 4일차 출시·운영 로드맵을 연결한 교육용 도식
참고 문서(수업 설계): docs/phase-1/session-03-gameplay-logic/README.md

### 참고 자료
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-01 · 로컬 사본 내보내기 / .rbxl 형식)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
