# 2회차 1교시 강사 노트

15:00~16:00 · 도입 2분 · Studio 스크립팅 환경 19분 · Hello World·오류·Command Bar 실습 16분 · Rokit·Rojo 소개 15분 · 정리·휴식 8분 · [강의 슬라이드](../index.html)

## [2장](../index.html#/2) · 로블록스 스크립팅 환경

[맥락] 1교시에서는 Roblox Studio의 스크립팅 환경과 Rokit·Rojo 기반 외부 개발환경을 익히고, 첫 Hello World 프로젝트를 실행합니다.

15:00~15:02 · 1교시 도입. 1일차에 블록 배치만으로 타워 Obby를 완성했다면, 오늘 2일차 1교시는 코드를 작성·실행·점검하는 개발환경을 먼저 손에 익히는 시간임을 안내한다.

참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md

## [3장](../index.html#/3) · 스크립팅이 필요한 이유

[맥락] 1일차에 블록 배치만으로 완성한 80×80 타워 Obby는 아직 정적인 공간이지만, 스크립트를 더하면 플레이어에 반응하고 스스로 움직이는 살아있는 게임으로 발전시킬 수 있습니다.

15:02~15:06 · 동기 부여. 어제 만든 타워는 점프해서 오를 수는 있지만 용암에 닿아도 죽지 않고 발판이 사라지거나 도착 시 축포가 터지지도 않는다. 오늘 3시간 동안 바로 그 정적 타워에 규칙과 UI를 입혀 진짜 게임으로 완성함을 예고한다.

이미지 출처: 1일차 80×80 타워 예제(ObbySample) 화면과 2일차 확장 기믹 비교 교육용 와이드 도식
참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md

## [4장](../index.html#/4) · 로블록스 공식 언어 · Luau

[맥락] 로블록스는 엔진에 넣기 쉽고 빠르며 안전하고 배우기 쉬운 Lua의 특성을 채택해, 이를 자체 발전시킨 공식 스크립팅 언어 ‘Luau(루아우)’를 사용합니다.

15:05~15:09 · Luau 소개. 수강생이 가장 먼저 궁금해하는 “로블록스에서는 왜 Lua(Luau)를 쓰나요?”에 4가지 핵심 특성(가벼운 임베디드 크기·빠른 실행 속도·안전한 격리 실행·단순한 문법)으로 간결하게 답한다. Roblox가 이 Lua 5.1의 장점을 유지하면서 실행 속도와 오류 점검 기능을 강화해 발전시킨 언어가 바로 Luau(발음: 루아우)임을 짚고, 문법 세부 규칙은 2교시에서 실습과 함께 익힘을 예고한다.

이미지 출처: Roblox Creator Hub 공식 Luau 문서 기반 Lua 채택 이유 4가지 및 Luau 발전 요약 와이드 도식

### 참고 자료
- [R-LUAU-OVERVIEW · Luau](https://create.roblox.com/docs/luau.md) *(확인일: 2026-12-09 · 개요 / Support in Studio / Types / Features)*
- [R-SCRIPT-EDITOR · Script Editor](https://create.roblox.com/docs/studio/script-editor.md) *(확인일: 2026-12-09 · Autocomplete features / Code navigation / Find and replace / Real-time feedback (Script Analysis, Output) / Code Assist / Multi-cursor)*

## [5장](../index.html#/5) · Studio 스크립팅 환경

[맥락] 이를 위해 Roblox Studio는 별도 프로그램 없이도 Script 탭, Script Editor, Explorer, Output, Script Analysis, Command Bar가 한곳에 통합된 스크립팅 환경을 기본 제공합니다.

15:06~15:11 · Studio 스크립팅 지도. 1일차에 익힌 4대 영역(상단 툴바·뷰포트·Explorer·Properties)에 오늘 Script Editor·Output·Script Analysis·Command Bar가 추가된다. 별도 IDE 설치 없이 Studio 안에서 바로 코딩하고 Play로 검증할 수 있음을 짚는다.

이미지 출처: 실제 Roblox Studio Script 탭 캡처와 Roblox Creator Hub 공식 문서(Script Editor · Output) 화면 결합

### 참고 자료
- [R-SCRIPT-EDITOR · Script Editor](https://create.roblox.com/docs/studio/script-editor.md) *(확인일: 2026-12-09 · Autocomplete features / Code navigation / Find and replace / Real-time feedback (Script Analysis, Output) / Code Assist / Multi-cursor)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*
- [R-STUDIO-DEBUGGING · Debugging](https://create.roblox.com/docs/studio/debugging.md) *(확인일: 2026-12-09 · Breakpoint debugging / Workflow / Monitoring (Breakpoints, Call Stack, Watch) / Additional debugging tools (Command Bar, Developer Console))*
- [R-STUDIO-COMMAND · Studio interface](https://create.roblox.com/docs/studio/overview.md) *(확인일: 2026-12-02 · Command Bar)*
- [R-STUDIO-OVERVIEW · Studio interface](https://create.roblox.com/docs/studio/overview) *(확인일: 2026-12-02 · Toolbar and mezzanine / 3D viewport & Camera controls / Frequently-used tools)*

## [6장](../index.html#/6) · 스크립트 편집기 핵심 기능

[맥락] 그중 코드를 작성하는 Script Editor는 자동 완성(Autocomplete), 실시간 구문 검사(Linter), 코드 접기, 찾기·바꾸기 기능을 지원해 초심자도 오타와 문법 실수를 줄이며 빠르게 코드를 입력할 수 있습니다.

15:11~15:16 · 편집기 기능 안내. 비전공자가 가장 많이 겪는 문제는 철자 오타다. 끝까지 손으로 다 치려 하지 말고 자동 완성 목록에서 ↑/↓로 고른 뒤 Tab이나 Enter를 누르는 습관을 강조한다. Code Assist는 보조 도구이며 생성 코드를 반드시 직접 확인·테스트해야 함을 함께 안내한다.

이미지 출처: Roblox Creator Hub 공식 Script Editor 문서의 Autocomplete·Script Analysis·Find/Replace 실제 화면 결합

### 참고 자료
- [R-SCRIPT-EDITOR · Script Editor](https://create.roblox.com/docs/studio/script-editor.md) *(확인일: 2026-12-09 · Autocomplete features / Code navigation / Find and replace / Real-time feedback (Script Analysis, Output) / Code Assist / Multi-cursor)*

## [7장](../index.html#/7) · 실행 확인과 디버깅 도구

[맥락] 작성한 코드가 의도대로 동작하는지는 Output 창에서 실행 로그와 오류 위치를 확인하고, Command Bar로 한 줄 명령을 즉시 시험하거나 중단점(Breakpoint)으로 실행 흐름을 멈춰 점검합니다.

15:16~15:21 · 디버깅 도구 안내. 오늘 입문 단계에서는 Output 창과 Command Bar를 주로 쓰고, 중단점(Breakpoint)과 Step Over(F10)·Watch는 코드가 길어질 때 쓰는 강력한 도구로 존재와 위치만 확실히 눈에 익혀 둔다.

이미지 출처: Roblox Creator Hub 공식 Output·Debugging 문서의 실제 창 도해 및 중단점·스텝 도구 화면 결합

### 참고 자료
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*
- [R-STUDIO-DEBUGGING · Debugging](https://create.roblox.com/docs/studio/debugging.md) *(확인일: 2026-12-09 · Breakpoint debugging / Workflow / Monitoring (Breakpoints, Call Stack, Watch) / Additional debugging tools (Command Bar, Developer Console))*
- [R-STUDIO-COMMAND · Studio interface](https://create.roblox.com/docs/studio/overview.md) *(확인일: 2026-12-02 · Command Bar)*

## [8장](../index.html#/8) · 실습 ① Hello World

[맥락] 이제 직접 내 1일차 타워 파일(또는 제공 예제 파일)의 ServerScriptService에 첫 Script를 추가하고 `print("Hello, World!")`를 실행해 Output 창에 인사말이 출력되는지 확인해 봅니다.

15:21~15:29 · 개인 실습 ① (8분). 1일차 타워 과제가 없는 수강생은 제공 예제 파일(ObbySample)로 바로 합류시킨다. Script를 추가하면 기본으로 print("Hello world!")가 들어 있음을 확인시키고, 직접 따옴표 안 문구를 수정하거나 두 번째 print() 줄을 추가해 Play → Output 확인 → Stop까지 전원 완주를 점검한다.

참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md

### 참고 자료
- [R-SCRIPT-INTRO · Create a script](https://create.roblox.com/docs/tutorials/fundamentals/coding-1/create-a-script.md) *(확인일: 2026-12-02 · Create a script / Test output / Create variables)*
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*
- [R-STUDIO-EXPLORER · Explorer window](https://create.roblox.com/docs/studio/explorer.md) *(확인일: 2026-12-01 · 소개 / Parent-child hierarchy / Object insertion)*

## [9장](../index.html#/9) · 실습 ② 오류 읽기와 실행

[맥락] 이어 코드에 일부러 오타를 넣어 Output의 빨간 오류 메시지와 줄 번호 클릭 이동을 직접 익히고, Command Bar에서 간단한 출력 명령을 실행하며 오류를 두려워하지 않는 습관을 기릅니다.

15:29~15:37 · 개인 실습 ② (8분). 초심자는 빨간 오류가 뜨면 당황해 코드를 지워 버리곤 한다. 오류가 "어느 스크립트 몇 번째 줄이 문제인지 알려 주는 친절한 힌트"임을 직접 클릭 이동으로 체감시킨다. 마지막에 Command Bar를 열어 Play 없이도 한 줄 Luau를 즉시 시험할 수 있음을 확인한다.

이미지 출처: Roblox Studio 공식 Output 오류 추적 및 Command Bar 실행 흐름을 정리한 교육용 도식

### 참고 자료
- [R-STUDIO-OUTPUT · Output window](https://create.roblox.com/docs/studio/output.md) *(확인일: 2026-12-02 · 소개 / Toolbar)*
- [R-SCRIPT-EDITOR · Script Editor](https://create.roblox.com/docs/studio/script-editor.md) *(확인일: 2026-12-09 · Autocomplete features / Code navigation / Find and replace / Real-time feedback (Script Analysis, Output) / Code Assist / Multi-cursor)*
- [R-STUDIO-COMMAND · Studio interface](https://create.roblox.com/docs/studio/overview.md) *(확인일: 2026-12-02 · Command Bar)*
- [R-TEST-MODE · Studio testing modes](https://create.roblox.com/docs/studio/testing-modes.md) *(확인일: 2026-12-01 · Playtesting: Test, Play, Stop / Toggle client/server: Client Mode)*

## [10장](../index.html#/10) · 로블록스 개발 도구 생태계

[맥락] 로블록스는 기본 Studio 기능에 그치지 않고, 전 세계 외부 개발자들이 제작해 공유하는 풍부한 코딩·협업 도구와 Studio 플러그인 생태계를 갖추고 있으며 이어 소개할 도구도 그중 하나입니다.

15:36~15:39 · 개발 도구 생태계 소개. 1일차에 제작 보조 플러그인을 살펴봤다면, 스크립팅 영역에서도 외부 개발자들이 만든 코드 동기화·도구 관리·코드 품질 자동화 애드온과 Studio 플러그인이 매우 풍부하게 발전해 있다. 바로 다음 장에서 소개할 Rokit·Rojo 역시 이 개발 도구 생태계에서 가장 널리 쓰이는 대표적인 오픈소스 도구·플러그인 중 하나임을 자연스럽게 연결한다.

이미지 출처: Roblox Creator Hub 공식 Plugins 문서와 Rokit·Rojo 오픈소스 개발 도구 생태계를 정리한 교육용 와이드 도식

### 참고 자료
- [R-STUDIO-PLUGINS · Plugins](https://create.roblox.com/docs/studio/plugins.md) *(확인일: 2026-12-09 · Overview / Community plugins / Creator Store / Building plugins)*
- [R-ROKIT-DOCS · Rokit — Next-generation toolchain manager for Roblox projects](https://github.com/rojo-rbx/rokit) *(확인일: 2026-12-09 · Features / Installation / Usage)*
- [R-ROJO-INSTALL · Rojo v7 — Installation](https://rojo.space/docs/v7/getting-started/installation/) *(확인일: 2026-12-09 · Installing the Server (With Rokit) / Installing the Plugin (Using the CLI))*

## [11장](../index.html#/11) · 외부 도구 · Rokit과 Rojo

[맥락] 한편 VS Code나 Git 같은 외부 개발 도구에 이미 익숙한 수강생이라면, Studio 내장 편집기 대신 도구 관리자인 Rokit과 동기화 도구인 Rojo를 조합해 익숙한 에디터와 협업 환경을 그대로 활용할 수 있습니다.

15:37~15:42 · 심화 소개(개발 친숙자 대상). 비전공자는 "현업이나 전공 팀에서는 이런 도구도 쓰는구나" 수준으로 가볍게 듣고, 이미 VS Code와 Git을 쓰는 수강생은 2단계 팀 프로젝트·해커톤에서 훨씬 쾌적하게 협업할 수 있음을 강조한다.

이미지 출처: Studio 내장 편집기와 Rokit·Rojo 기반 외부 도구 워크플로우 비교 교육용 와이드 도식

### 참고 자료
- [R-ROKIT-DOCS · Rokit — Next-generation toolchain manager for Roblox projects](https://github.com/rojo-rbx/rokit) *(확인일: 2026-12-09 · Features / Installation / Usage)*
- [R-ROJO-INSTALL · Rojo v7 — Installation](https://rojo.space/docs/v7/getting-started/installation/) *(확인일: 2026-12-09 · Installing the Server (With Rokit) / Installing the Plugin (Using the CLI))*

## [12장](../index.html#/12) · Rokit · Rojo 연동 구조

[맥락] 이 워크플로우에서는 Rokit이 프로젝트별 도구 버전을 일관되게 관리하고, Rojo가 로컬의 `.luau` 파일과 `default.project.json` 설정을 Studio Rojo 플러그인으로 실시간 동기화합니다.

15:42~15:46 · 아키텍처 도식 설명. 4단계 화살표를 따라 ① Rokit(`rokit.toml`)이 팀원 간 도구 버전을 맞추고 ② 로컬 폴더(`src/`, `default.project.json`)에서 코드를 편집하면 ③ `rojo serve`(기본 `localhost:34872`)가 변경을 감지해 ④ Studio Rojo 플러그인(Connect)으로 Explorer에 실시간 반영하는 구조를 한눈에 짚는다.

이미지 출처: Rokit 공식 README와 Rojo v7 공식 문서(Installation · Creating a New Game)를 바탕으로 제작한 와이드 연동 아키텍처 도식

### 참고 자료
- [R-ROKIT-DOCS · Rokit — Next-generation toolchain manager for Roblox projects](https://github.com/rojo-rbx/rokit) *(확인일: 2026-12-09 · Features / Installation / Usage)*
- [R-ROJO-INSTALL · Rojo v7 — Installation](https://rojo.space/docs/v7/getting-started/installation/) *(확인일: 2026-12-09 · Installing the Server (With Rokit) / Installing the Plugin (Using the CLI))*
- [R-ROJO-NEWGAME · Rojo v7 — Creating a New Game](https://rojo.space/docs/v7/getting-started/new-game/) *(확인일: 2026-12-09 · Creating the Rojo Project / Building Your Place / Live-Syncing into Studio)*

## [13장](../index.html#/13) · Rojo 환경 구축 4단계

[맥락] 실제 구축은 `rokit init`과 `rokit add rojo-rbx/rojo`로 도구를 준비한 뒤 `rojo init`으로 Hello World 프로젝트를 만들고, `rojo serve`와 Studio 플러그인의 Connect를 눌러 로컬 코드를 Studio에 반영하는 4단계로 이루어집니다.

15:46~15:52 · 구축 절차 안내(강사 시연 또는 명령 흐름 설명). Rokit 자체 설치는 공식 README의 macOS/Linux(`install.sh`)·Windows(`install.ps1` 또는 `rokit.exe`) 안내를 따른다. VS Code 사용자는 Rojo VS Code 확장(`Rojo: Open Menu`)으로도 동일 흐름을 실행할 수 있음을 덧붙인다.

참고 문서: Rokit 공식 README, Rojo v7 공식 Installation · Creating a New Game

### 참고 자료
- [R-ROKIT-DOCS · Rokit — Next-generation toolchain manager for Roblox projects](https://github.com/rojo-rbx/rokit) *(확인일: 2026-12-09 · Features / Installation / Usage)*
- [R-ROJO-INSTALL · Rojo v7 — Installation](https://rojo.space/docs/v7/getting-started/installation/) *(확인일: 2026-12-09 · Installing the Server (With Rokit) / Installing the Plugin (Using the CLI))*
- [R-ROJO-NEWGAME · Rojo v7 — Creating a New Game](https://rojo.space/docs/v7/getting-started/new-game/) *(확인일: 2026-12-09 · Creating the Rojo Project / Building Your Place / Live-Syncing into Studio)*

## [14장](../index.html#/14) · Studio MCP 연동 방법

[맥락] 더 나아가 Roblox Studio 내장 MCP(Model Context Protocol) 서버를 켜고 Quick connect로 Antigravity·Cursor·Claude Code·VS Code 같은 AI 코딩 도구를 연결하면, AI가 열린 Studio의 스크립트 편집·Luau 실행·플레이 테스트까지 직접 도울 수 있습니다.

15:48~15:52 · 심화 소개 · Studio MCP 연동(개발·AI 친숙자 선택). 별도 외부 서버를 컴파일하지 않고 Studio에 기본 내장된 MCP 서버를 켜는 3단계와 Quick connect 지원 도구(Antigravity·Cursor·Claude Code·VS Code·Codex CLI·Gemini CLI)를 안내한다. 연결 후에는 AI가 열린 Place를 직접 수정할 수 있으므로 반드시 신뢰하는 클라이언트만 연결하고 중요한 작업 전 저장하는 습관을 강조한다.

이미지 출처: Roblox Creator Hub 공식 문서(Connect to the Roblox Studio MCP server, 2026.12) 기반 와이드 연동 흐름 도식

### 참고 자료
- [R-STUDIO-MCP · Connect to the Roblox Studio MCP server](https://create.roblox.com/docs/studio/mcp.md) *(확인일: 2026-12-09 · How the Studio MCP server works / Enable the MCP server in Studio / Connect your client (Quick connect, JSON, CLI) / Verify your connection)*

## [15장](../index.html#/15) · 개발환경 선택 가이드

[맥락] 이처럼 수업의 공통 실습은 누구나 바로 따라올 수 있는 Studio 내장 환경으로 진행하되 개발·AI 친숙자는 Rojo와 Studio MCP를 병행할 수 있으며, 잠시 뒤 2교시에서는 이 환경 위에서 세 가지 스크립트 구조와 Luau 언어의 특징·문법을 본격적으로 배워 봅니다.

15:52~15:55 · 1교시 정리. Rojo와 MCP는 심화 선택 도구이므로 설치 때문에 막힐 필요가 전혀 없으며, 수업 중에는 Studio 내장 환경으로 함께 나아감을 안심시키며 마무리한다.

15:55~16:00 · 휴식.

이미지 출처: 수업 공통 Studio 트랙과 개발 친숙자 Rojo·MCP 트랙 선택 가이드 교육용 와이드 도식
참고 문서(수업 설계): docs/phase-1/session-02-luau-growth/README.md
