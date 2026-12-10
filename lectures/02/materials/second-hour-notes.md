# 2회차 2교시 강사 노트

16:00~17:00 · 도입 2분 · 서버·클라이언트·Script 3종 12분 · Luau 특징·핵심 문법 24분 · Studio 실습 ①~③ 18분 · 정리·휴식 4분 · [강의 슬라이드](../index.html)

## [16장](../index.html#/16) · 스크립트 구조와 Luau

[맥락] 2교시에서는 Script·LocalScript·ModuleScript의 역할과 실행 위치를 구분하고, 실제 게임 상황을 가정해 Luau 언어의 특징과 핵심 문법을 실습합니다.

16:00~16:02 · 2교시 도입. 1교시에 준비한 개발환경 위에서 이제 로블록스 코드의 세 가지 그릇(Script·LocalScript·ModuleScript)과 공식 언어 Luau의 핵심 문법을 타워 게임 상황에 맞춰 익힌다.

참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md

## [17장](../index.html#/17) · 서버와 클라이언트의 역할

[맥락] 로블록스 멀티플레이 게임은 모든 플레이어가 공유하는 규칙을 처리하는 ‘서버’와 각 플레이어의 화면·입력을 다루는 ‘클라이언트’로 나뉘어 동작합니다.

16:02~16:06 · 서버–클라이언트 개념. Script와 LocalScript를 왜 나누는지 이해하려면 먼저 “모두가 함께 보는 공용 규칙 = 서버”, “내 화면과 입력 = 클라이언트” 구분이 필요하다. 공식 도해의 1대다 연결 구조를 짚어 준다.

이미지 출처: Roblox Creator Hub 공식 Client-server runtime 문서 도해(Client-Server-Model.png)와 역할 요약 결합

### 참고 자료
- [R-CLIENT-SERVER · Client-server runtime](https://create.roblox.com/docs/projects/client-server.md) *(확인일: 2026-12-09 · Server / Client / Replication)*

## [18장](../index.html#/18) · Script 3종의 역할 비교

[맥락] 서버 규칙은 `Script`, 플레이어 개별 화면·입력은 `LocalScript`, 여러 스크립트가 함께 쓰는 공용 코드는 `ModuleScript`에 나누어 작성합니다.

16:06~16:10 · Script 3종 비교. 3교시 타워맵에서 파트 기믹(킬파트·사라지는 발판)은 `Script`로, 화면 HUD와 버튼은 `LocalScript`로 작성하게 됨을 미리 연결해 목적 의식을 분명히 한다.

이미지 출처: Roblox Creator Hub 공식 Script types and locations 문서 기반 3종 스크립트 역할 비교 와이드 도식

### 참고 자료
- [R-SCRIPT-LOCATIONS · Script types and locations](https://create.roblox.com/docs/scripting/locations.md) *(확인일: 2026-12-02 · Script locations)*

## [19장](../index.html#/19) · 스크립트 실행 위치 규칙

[맥락] `Script`는 `ServerScriptService`나 `Workspace`에서, `LocalScript`는 `StarterPlayerScripts`·`StarterGui` 등 클라이언트 컨테이너에서, `ModuleScript`는 `ReplicatedStorage` 등에서 `require()`로 실행됩니다.

16:10~16:14 · 실행 위치 규칙. 초심자가 가장 자주 겪는 "코드는 맞는데 왜 아무 일도 안 일어나죠?"의 1순위 원인이 잘못된 폴더 배치다. `ReplicatedStorage`에 일반 `Script`를 넣으면 실행되지 않음을 표로 강조한다.

이미지 출처: Roblox Creator Hub 공식 Script types and locations 문서 기반 컨테이너별 실행 규칙 와이드 표

### 참고 자료
- [R-SCRIPT-LOCATIONS · Script types and locations](https://create.roblox.com/docs/scripting/locations.md) *(확인일: 2026-12-02 · Script locations)*
- [R-DATA-MODEL · Data model](https://create.roblox.com/docs/projects/data-model) *(확인일: 2026-12-02 · Objects / Object organization: Workspace, Environment, Replication, Server, Client / Folders and models)*

## [20장](../index.html#/20) · Luau 언어의 핵심 특징

[맥락] Luau는 Lua 5.1을 기반으로 Roblox가 자체 개발한 언어로, 빠른 실행 성능, 점진적 타입 검사, `task` 라이브러리 등 실제 게임 개발에 최적화된 기능을 제공합니다.

16:14~16:18 · Luau 문법 특징. 1교시에서 왜 Roblox가 Luau를 쓰는지 큰 그림을 살펴봤다면, 여기서는 실제 코드를 작성할 때 바로 마주치는 4가지 특징을 정리한다. Python·JavaScript를 조금 아는 수강생은 특히 "목록(배열)이 1부터 시작한다", "같지 않음은 `!=`이 아니라 `~=`", "숫자 `0`도 참(`true`)으로 평가된다"는 세 가지를 꼭 짚어 준다.

이미지 출처: Roblox Creator Hub 공식 Luau 및 Scripting 문서 기반 Luau 4대 특징 요약 와이드 도식

### 참고 자료
- [R-LUAU-OVERVIEW · Luau](https://create.roblox.com/docs/luau.md) *(확인일: 2026-12-09 · 개요 / Support in Studio / Types / Features)*
- [R-SCRIPT-LOCATIONS · Script types and locations](https://create.roblox.com/docs/scripting/locations.md) *(확인일: 2026-12-02 · Script locations)*

## [21장](../index.html#/21) · 변수와 기본 자료형

[맥락] 실제 게임에서 플레이어 체력(`number`), 안내 문구(`string`), 발판 고정 여부(`boolean`)처럼 바뀌는 데이터를 이름 붙여 보관하는 것이 `local` 변수입니다.

16:18~16:22 · 변수와 자료형. 1일차 Properties 창에서 보았던 `Name`(string), `Transparency`(number), `Anchored` 체크박스(boolean)가 바로 Luau의 기본 자료형임을 먼저 짚고, 이어지는 장에서 오브젝트 자체도 `local` 변수에 담아 제어한다.

참고 문서: Roblox Creator Hub Luau · Variables

### 참고 자료
- [R-LUAU-OVERVIEW · Luau](https://create.roblox.com/docs/luau.md) *(확인일: 2026-12-09 · 개요 / Support in Studio / Types / Features)*
- [R-VARIABLES · Variables](https://create.roblox.com/docs/luau/variables.md) *(확인일: 2026-12-02 · Assign values / Change values)*

## [22장](../index.html#/22) · 계층 경로와 속성 제어

[맥락] 1일차에 본 Explorer의 부모–자식 구조는 코드에서 `game.Workspace`나 `script.Parent`처럼 점(`.`)으로 연결해 타워 발판의 `Color`·`Transparency`·`CanCollide`를 제어합니다.

16:22~16:26 · 계층과 속성 제어. 방금 배운 `local` 변수에 `script.Parent`를 담아 두면 발판 이름을 바꾸더라도 스크립트가 깨지지 않으며, `Color3.fromRGB(빨강, 초록, 파랑)`과 `Enum.Material`로 색·재질까지 바꿀 수 있음을 설명한다.

참고 문서: Roblox Creator Hub Explorer · BasePart · Parts

### 참고 자료
- [R-STUDIO-EXPLORER · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · 소개 / Parent-child hierarchy / Object insertion)*
- [R-PART-PHYSICS · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-08 · Properties: Anchored / CanCollide / CanTouch / Transparency · Event: Touched)*
- [R-PART-COLOR · Parts](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-01 · Color / Color Popup / Scale)*

## [23장](../index.html#/23) · 연산자와 if 조건문

[맥락] 산술·비교·논리 연산자와 `if` 조건문을 사용하면 “닿은 대상이 플레이어(`Humanoid`)인가?”처럼 게임 상황에 따라 다른 동작을 실행할 수 있습니다.

16:26~16:30 · 연산자와 조건문. 입문자가 가장 자주 헷갈리는 `=`(대입)와 `==`(비교), 그리고 `then`과 `end` 짝 맞추기를 코드 9줄로 명확히 짚는다.

참고 문서: Roblox Creator Hub Operators · Control structures

### 참고 자료
- [R-OPERATORS · Operators](https://create.roblox.com/docs/luau/operators.md) *(확인일: 2026-12-02 · Relational / Arithmetic / Compound assignment)*
- [R-LUAU-IF · Control structures](https://create.roblox.com/docs/luau/control-structures.md) *(확인일: 2026-12-02 · If statements)*

## [24장](../index.html#/24) · 반복문과 task.wait()

[맥락] 깜빡이는 장애물이나 카운트다운처럼 반복되는 게임 동작은 `while`·`for` 반복문으로 작성하며, 무한 반복 안에는 반드시 `task.wait()`를 넣어 스튜디오 멈춤을 방지합니다.

16:30~16:34 · 반복문과 안전 규칙. 공식 문서에서도 경고(Error)로 강조하듯 `while true do` 안에 `task.wait()`를 빠뜨리면 Studio가 멈춘다. 작성 습관으로 `while true do`를 쓰자마자 `task.wait()`부터 먼저 적도록 안내한다.

참고 문서: Roblox Creator Hub Control structures · task library

### 참고 자료
- [R-LUAU-IF · Control structures](https://create.roblox.com/docs/luau/control-structures.md) *(확인일: 2026-12-02 · If statements)*
- [R-TASK-LIB · task](https://create.roblox.com/docs/reference/engine/libraries/task.md) *(확인일: 2026-12-09 · Description / task.wait / task.spawn / task.defer)*

## [25장](../index.html#/25) · 함수와 Touched 이벤트

[맥락] `local function`으로 동작을 묶고 1일차 28장에서 예고한 `BasePart.Touched:Connect`에 연결하면 접촉 시 실행되며, `debounce` 변수로 중복 실행을 제어합니다.

16:34~16:38 · 함수·이벤트·debounce. 캐릭터가 발판에 닿으면 왼발·오른발·몸통이 동시에 닿아 `Touched`가 순식간에 여러 번 실행된다. `busy` boolean 잠금(debounce) 패턴이 3교시 모든 타워 기믹의 뼈대가 됨을 강조한다. 제공 예제 `ObbySample`의 `Rest_1.SfxPart.Script`도 똑같은 `onTouch(hit)` + `Humanoid` + `debounce` 뼈대로 작성되어 있음을 함께 짚어 줄 수 있다.

참고 문서: Roblox Creator Hub Functions · Events · BasePart.Touched

### 참고 자료
- [R-LUAU-FUNCTIONS · Functions](https://create.roblox.com/docs/luau/functions.md) *(확인일: 2026-12-02 · Basic functions / Return)*
- [R-EVENT-CONNECT · Use parameters and events](https://create.roblox.com/docs/tutorials/fundamentals/coding-2/use-parameters-and-events.md) *(확인일: 2026-12-02 · Connect to an event / 이벤트 예제)*
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-TASK-LIB · task](https://create.roblox.com/docs/reference/engine/libraries/task.md) *(확인일: 2026-12-09 · Description / task.wait / task.spawn / task.defer)*

## [26장](../index.html#/26) · 실습 ① 실행 위치 비교

[맥락] `ServerScriptService`의 `Script`와 `StarterPlayerScripts`의 `LocalScript`에 각각 `print()`를 넣어 `Output`에서 실행 주체(Server/Client) 차이를 직접 확인합니다.

16:38~16:44 · 개인 실습 ① (6분). Output 오른쪽 ⋯ 메뉴에서 `Show Context`를 켜면 각 줄 오른쪽에 `Server`와 `Client`가 표시된다. 공식 문서의 “Your second script” 예제처럼 `ReplicatedStorage` 미실행까지 확인하면 위치 규칙이 확실히 각인된다.

이미지 출처: Roblox Creator Hub 공식 Output·Scripting 문서 절차를 정리한 Server/Client 실행 비교 와이드 도식

### 참고 자료
- [R-SCRIPT-LOCATIONS · Script types and locations](https://create.roblox.com/docs/scripting/locations.md) *(확인일: 2026-12-02 · Script locations)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [27장](../index.html#/27) · 실습 ② 깜빡이는 발판

[맥락] 타워 옆 연습 발판에 `script.Parent`와 `while true do`·`task.wait(1)`을 작성해 1초마다 색과 투명도가 바뀌는 동작을 Studio에서 확인합니다.

16:44~16:50 · 개인 실습 ② (6분). `script.Parent`가 방금 만든 `BlinkPad`를 가리킨다는 점과, `task.wait()` 숫자를 줄이면 깜빡임 주기가 빨라진다는 점을 직접 바꿔 보며 체감한다.

참고 문서: Roblox Creator Hub Control structures · task · BasePart

### 참고 자료
- [R-LUAU-IF · Control structures](https://create.roblox.com/docs/luau/control-structures.md) *(확인일: 2026-12-02 · If statements)*
- [R-TASK-LIB · task](https://create.roblox.com/docs/reference/engine/libraries/task.md) *(확인일: 2026-12-09 · Description / task.wait / task.spawn / task.defer)*
- [R-PART-COLOR · Parts](https://create.roblox.com/docs/parts.md) *(확인일: 2026-12-01 · Color / Color Popup / Scale)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [28장](../index.html#/28) · 실습 ③ 밟으면 반응하는 발판

[맥락] 연습 발판에 `Touched:Connect`, `Humanoid` 판별(`if`), `debounce`를 조합해 플레이어가 밟을 때만 색이 바뀌고 1초 뒤 복구되는 발판을 완성합니다.

16:50~16:56 · 개인 실습 ③ (6분). 이 12줄 코드가 3교시 킬파트·사라지는 발판·부스트 패드의 공통 뼈대다. 전원 발판 색이 바뀌는지 순회 확인한다. 여유가 있는 수강생은 `ObbySample`의 `Rest_1.SfxPart.Script`를 열어 색 변경 자리에 `sfx:Play()`만 바뀐 실전 사운드 트리거와 비교해 보게 한다. 배포 스크립트: `lectures/02/materials/scripts/05-ReactScript.server.luau`.

참고 문서: Roblox Creator Hub BasePart.Touched · Events · task

### 참고 자료
- [R-PART-TOUCHED · BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md) *(확인일: 2026-12-02 · Event: Touched / Property: CanTouch)*
- [R-EVENT-CONNECT · Use parameters and events](https://create.roblox.com/docs/tutorials/fundamentals/coding-2/use-parameters-and-events.md) *(확인일: 2026-12-02 · Connect to an event / 이벤트 예제)*
- [R-LUAU-IF · Control structures](https://create.roblox.com/docs/luau/control-structures.md) *(확인일: 2026-12-02 · If statements)*
- [R-TASK-LIB · task](https://create.roblox.com/docs/reference/engine/libraries/task.md) *(확인일: 2026-12-09 · Description / task.wait / task.spawn / task.defer)*

## [29장](../index.html#/29) · Luau 핵심 문법 요약

[맥락] 2교시에서 익힌 스크립트 구조와 Luau 핵심 문법이 3교시 타워맵 기믹과 UI에 어떻게 그대로 쓰이는지 정리하고 휴식 후 실전 적용으로 넘어갑니다.

16:56~16:58 · 2교시 정리. 6가지 핵심 문법이 3교시 파트 기믹(Script)과 화면 UI(LocalScript)에 각각 어떻게 연결되는지 한눈에 짚는다.

16:58~17:00 · 짧은 휴식 후 3교시 타워맵 실전 적용 시작.

이미지 출처: 2교시 Luau 핵심 문법 6종과 3교시 타워 기믹·UI 매핑 교육용 와이드 치트시트
참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md
