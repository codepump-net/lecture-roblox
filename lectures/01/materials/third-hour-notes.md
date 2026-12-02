# 1회차 3교시 강사 노트

17:00~18:00 · 도입 5분 · 시연 15분 · 제작 12분 · 첫 테스트 8분 · 수정·구간 재시험 5분 · 저장·재열기 5분 · 최종 주행 5분 · 퇴실 준비 5분 · [강의 슬라이드](../index.html)

## [27장](../index.html#/27) · 로블록스 나의 첫 번째 게임

17:00~17:02 · 도입. 학생들은 2교시에 저장한 PracticeObby.rbxl을 준비한다. 강사는 [완성 예제](FirstObby-Example.rbxlx)를 수업 전에 Studio에서 열어 둔다. 도착판에 선 캐릭터에서 출발점 쪽을 돌아보며 “우리가 방금 만든 발판 하나와 이 코스는 무엇이 다를까요?”라고 묻는다. 학생이 고칠 대상은 발판 자체뿐 아니라 한 발판과 다음 발판 사이의 점프라는 데 초점을 맞춘다.

## [28장](../index.html#/28) · 출발점에서 첫 착지면을 찾으면 코스의 방향이 보입니다.

17:02~17:05 · 출발 상태 확인. 화면의 흰 패드, 초록 발판 다섯 개, 노란 도착판을 손으로 짚어 보인다. 학생 파일에는 출발점과 첫 발판이 있으면 된다. 지난 시간에 만든 선택 경사로는 발판 수에서 빼고 진행할 방향을 정한다. 시작 파일을 찾지 못한 학생은 Baseplate를 열고 24~25장의 방법으로 출발 패드 옆에 블록 하나를 띄운 뒤 Anchored와 CanCollide를 켜도록 돕는다.

### 참고 자료
- [R-BASEPLATE · Templates](https://create.roblox.com/docs/resources/templates.md) *(확인일: 2026-12-01 · Templates 소개 / Baseplate)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-01 · Properties: Anchored / CanCollide)*

## [29장](../index.html#/29) · 첫 발판을 복제하면 같은 모양의 착지면을 이어 놓을 수 있습니다.

17:05~17:11 · 복제 시연. 2교시와 같은 첫 발판으로 시작한다. Explorer에서 원본을 고른 뒤 Duplicate를 실행하고, 복사본을 Move로 옮겨 Pad01과 Pad02를 번갈아 가리킨다. Windows는 Ctrl+D, Mac은 ⌘D로 같은 작업을 할 수 있다. 복제 뒤 어느 발판을 잡았는지 헷갈리면 두 이름을 눌러 선택 표시가 어디에 나타나는지 확인한다. 두 윗면을 같은 높이에 두고 먼저 짧은 점프를 보여 준다. 학생은 이 장에서 강사의 선택과 복제 순서를 본다.

### 참고 자료
- [R-OBBY-DUPLICATE · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · Duplicate and paste / Contextual options)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-01 · Properties: Anchored / CanCollide)*
- [R-INSTANCE-NAME · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-01 · Property: Instance.Name)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*

## [30장](../index.html#/30) · 발판 사이의 빈틈과 높이 차가 다음 점프의 난이도를 바꿉니다.

17:11~17:20 · 비교 시연. 강사용 완성 예제에서 4번만 Move로 올려 보인다. 같은 예를 재현하려면 Pad04의 Position.Y를 3.5에서 14.5로 바꾼다. 발판 두께가 모두 1이므로 3번 윗면 높이는 3, 올린 4번 윗면 높이는 15다. 위에서 가장자리와 중심을 번갈아 가리키고, 옆에서 새로 드러나는 높이 차를 읽는다. Test로 시작해 3번에서 4번으로 뛴 뒤 발이 어디에 닿았는지 보여 준다. Stop 후 편집 상태에서 높이를 되돌린다. 수치와 점프 결과는 이 예제에서의 관찰이다. 학생 코스에는 저마다 2교시에 성공한 거리와 높이가 기준이 된다.

### 참고 자료
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-01 · Properties: Anchored / CanCollide)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-STUDIO-PROPERTIES · Properties window](https://create.roblox.com/docs/studio/properties.md) *(확인일: 2026-12-01 · 선택 대상과 창 제목 / 좌표 입력 / Property filter)*

## [31장](../index.html#/31) · 이제 다섯 발판을 잇고 그 끝에 넓은 도착판을 놓습니다.

17:20~17:32 · 개인 제작 12분. 이 장을 계속 띄운다. 처음 3분은 두 번째 발판까지, 다음 6분은 다섯 번째까지, 마지막 3분은 도착판과 물리 속성 확인에 쓴다. 수를 세기 어려워하는 학생에게는 “처음 만든 1개에 복제 4개를 더하면 초록 발판 5개, 그 뒤에 도착판 1개”라고 짚어 준다. 도착판을 넓히다가 마지막 빈틈이 사라졌다면 Move로 다시 벌린다. 숫자 입력이 필요한 학생에게는 강사용 예제에 사용한 길이 8, 두께 1, 폭 4의 발판과 가장자리 사이 2스터드를 예시로 제시한다. 진행 방향을 다르게 잡은 학생은 자기 첫 점프 길이를 유지하면 된다.

### 참고 자료
- [R-OBBY-DUPLICATE · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · Duplicate and paste / Contextual options)*
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-PART-COLOR · Parts](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-01 · Color / Color Popup / Scale)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-01 · Properties: Anchored / CanCollide)*
- [R-INSTANCE-NAME · Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md) *(확인일: 2026-12-01 · Property: Instance.Name)*

## [32장](../index.html#/32) · 처음부터 뛰어 보면 어느 점프에서 발이 빗나가는지 알 수 있습니다.

17:32~17:40 · 개인 플레이 테스트 8분. 이 장을 고정한다. 먼저 3분 동안 출발점에서 각자 첫 주행을 한다. 다음 3분은 막힌 점프를 한 번 더 뛰고, 마지막 2분은 구간과 관찰 결과를 적고 Stop으로 편집 상태에 돌아온다. Baseplate 위에 떨어져도 캐릭터가 그대로 서 있을 수 있다. 바닥으로 걸어 도착한 경우에는 Stop 뒤 다시 Test로 출발점에서 시작한다. 두 번 모두 실패했다면 반드시 끝까지 가게 하지 말고 무엇을 고칠지 잡은 상태로 다음 장에 합류시킨다.

### 참고 자료
- [R-BASEPLATE · Templates](https://create.roblox.com/docs/resources/templates.md) *(확인일: 2026-12-01 · Templates 소개 / Baseplate)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PLAYER-CONTROLS · Input](https://create.roblox.com/docs/input.md) *(확인일: 2026-12-01 · Default bindings / Character)*

## [33장](../index.html#/33) · 그 구간의 간격이나 높이 하나만 바꾸고 같은 자리에서 다시 뜁니다.

17:40~17:45 · 개인 수정·재시험 5분. 2분은 선택한 한 가지 치수를 바꾸는 데, 3분은 같은 점프를 되짚는 데 준다. 스스로 쉽게 완주한 학생도 가장 아슬아슬했던 구간에서 착지 여유가 생기는지 비교한다. 거리와 높이를 함께 바꾸려는 학생에게는 먼저 관찰한 실패 장면을 한 문장으로 말해 보게 한다. 반면 발판 자체가 떨어지거나 몸이 통과하면 2교시처럼 Anchored와 CanCollide를 먼저 복구하고 점프 거리를 비교한다. 단차를 낮춘 예제 사진은 앞서 본 3번과 4번을 같은 카메라 위치에서 촬영한 것이다.

### 참고 자료
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-01 · Properties: Anchored / CanCollide)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [34장](../index.html#/34) · 고친 점프를 확인했으면 코스를 저장하고 다시 열어 발판 위치를 확인합니다.

17:45~17:50 · 저장과 재열기. 저장 폴더와 파일명을 학생이 다시 찾을 수 있는지 확인한다. FirstObby.rbxl을 열고 수정한 발판 하나를 찾는다. 전체 주행은 다음 장에서 한 번 실시한다.

### 참고 자료
- [R-PART-TOOLS · Work with parts](https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts.md) *(확인일: 2026-12-01 · Insert parts / Customize course / Anchor platforms)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PLACE-FILE · Place files](https://create.roblox.com/docs/projects/place-files.md) *(확인일: 2026-12-01 · 로컬 사본 내보내기 / .rbxl 형식)*
- [R-LOCAL-OPEN · MicroProfiler walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md) *(확인일: 2026-12-01 · 도입의 Open from File / Identify the issue 첫 단계)*

## [35장](../index.html#/35) · 다시 연 파일에서 출발점부터 도착판까지 이어 뛰면 첫 Obby가 완성됩니다.

17:50~17:55 · 최종 주행. 다시 연 파일에서 각자 출발 패드부터 한 차례 전체 주행을 한다. 미완주라면 실패 지점과 다음에 고칠 값 하나를 적는다. 먼저 마친 학생은 원래 경로를 설명하고 우회 발판을 설계할 위치를 찾아본다.

17:55~18:00 · 저장 위치와 수정한 점프 한 곳을 확인한다. 다음 회차에는 새 공통 마을을 열고 오늘의 배치와 테스트 방법을 가져간다.

### 참고 자료
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-PLAYER-CONTROLS · Input](https://create.roblox.com/docs/input.md) *(확인일: 2026-12-01 · Default bindings / Character)*
- [R-LOCAL-OPEN · MicroProfiler walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler.md) *(확인일: 2026-12-01 · 도입의 Open from File / Identify the issue 첫 단계)*
