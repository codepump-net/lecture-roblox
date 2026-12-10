# 2회차 로블록스 스크립팅 입문

웹 슬라이드: [2회차 강의 슬라이드](../../../lectures/02/index.html) · [편집 원본](../../../lectures/02/lesson.py) · [실습 스크립트](../../../lectures/02/materials/scripts/README.md) · [내용 검증 기록](../../../lectures/02/materials/verification.md)

2026-12-09(수) 15:00~18:00 · 입문 · [작성 지침](../../../lectures/authoring/README.md) · [공식 자료](official-resources.md) · [전체 설계](../README.md)

## 회차 개요 (3주차 전달 요약)

2주차(2일차) 강의는 1주차 말미에 제작한 80×80 타워 Obby 맵을 기반으로, 정적인 3D 공간에 게임 규칙과 인터페이스를 더해 살아 움직이는 게임으로 발전시키는 과정이다. 먼저 1교시에서는 Roblox Studio가 제공하는 공식 스크립팅 환경(Script Editor의 자동 완성·구문 검사, `Output`, `Command Bar`, 디버깅 도구)을 상세히 익혀 첫 Hello World 프로젝트를 실행하고, 개발에 친숙한 수강생을 위해 Rokit과 Rojo를 활용한 외부 에디터·Git 연동 개발환경 구축 방법을 소개한다. 이어 2교시에서는 구축한 개발환경 위에서 서버와 클라이언트의 기본 역할을 바탕으로 `Script`·`LocalScript`·`ModuleScript`의 개념과 실행 컨테이너를 구분하고, 공식 언어 Luau의 특징과 핵심 문법(계층 경로·속성 제어, `local` 변수·자료형, 연산자·`if` 조건문, `while`/`for` 반복문과 `task.wait()`, 함수·`Touched` 이벤트·`debounce`)을 실제 게임 개발 상황을 가정한 Studio 실습으로 익힌다. 마지막 3교시에서는 배운 내용을 1일차 타워맵에 직접 적용해 서버 `Script` 기반의 파트 기믹(킬파트·사라지는 발판·점프/스피드 부스트 패드)을 구현하고, `ScreenGui`·`SurfaceGui`·`Decal`·`Texture`의 개념을 바탕으로 이미지·텍스처·폰트(`FontFace`)를 타워 표지판과 화면 HUD에 적용한 뒤 `LocalScript`로 실시간 HUD·버튼 상호작용을 연결해 전체 완주 검증을 마친 `MyTowerDay2.rbxl`을 완성함으로써 3주차 게임 시스템 확장 단계로 이어진다.

---

## 슬라이드 제작 지침 (1주차와 동일 기준)

2회차 모든 교시는 [슬라이드 작성 안내](../../../lectures/authoring/README.md)와 [AGENTS.md](../../../AGENTS.md)를 동일하게 준수한다.

1. **5단계 제작 순서:** ① 구 본문·미사용 이미지 초기화(완료) → ② 교시별 1문단·장별 1문장 `[맥락]` 확정(완료) → ③ 최신 공식 1차 자료(Roblox Creator Hub, Rokit·Rojo 공식 문서) 원문 확인 및 `official-sources.json` 등록 → ④ 모든 본문 장에 근거 있는 시각 자료(공식 화면·실제 Studio 캡처·도식·코드) 구성 → ⑤ `lesson.py` 작성 → `npm run build` · `npm test` · `npm run test:layout` · 렌더링 PNG 육안 검토 및 본 문서 슬라이드 번호(`#/N`) 동기화.
2. **텍스트·문체 규칙:**
   - 화면에 표시되는 모든 한국어 텍스트는 **짧은 명사구·명사형 개조식**, **문장 끝 마침표(`.`) 생략** *(질문형 `?`·코드·UI 원문 예외)*. 제목에 `~으로` 조사 종결이나 `~교시 연결` 같은 메타 연결 문구를 쓰지 않는다.
   - 분량 상한: 회차 제목 15자 이내 · 부제 35자 이내(1줄) · 본문 제목 16자 이내(1줄 권장) · 리드 35자 이내(1줄) · 항목 소제목 12자 이내 · 항목 본문 40자 이내(1~2줄) · 항목 수 3~4개 · 표 최대 3열(`split`)/4열(`single`) × 4행.
   - 영문 번역(`EN`)도 동일한 명사구·간결 개조식(마침표 생략)으로 길이 균형을 맞춘다.
   - 확정된 서술형 맥락 문장은 **강사 노트(`note`)의 `[맥락]` 항목에만 기록**하고 화면 제목·리드에 복사하지 않는다.
3. **레이아웃·시각 자료 규칙:**
   - 빈 공간이 남지 않도록 모든 본문 장에 주제와 직접 연결된 시각 자료(`split` 기본, 와이드 도식 `body=None`+캡션 생략, 코드 장 `code` 12줄 이내)를 배치한다.
   - 강사 노트는 표준 4단 형식(`[맥락]` · `HH:MM~HH:MM · 발표 가이드` · `이미지 출처:` · `참고 문서(수업 설계):` 또는 `source_ids` 자동 참고 자료)을 지킨다.
4. **공식 검증 원칙:**
   - 모든 Roblox API·Studio UI·Luau 문법·Rokit/Rojo 절차는 공식 원문을 직접 확인한 뒤 `status='verified'`, `source_ids`, `review_note`를 기록한다.
   - 수업용 수치·시간 배분·과제 구성은 `curriculum` 또는 수업 설계로 명확히 구분한다.

---

## 확정 교시별 흐름 및 장별 `[맥락]` 설계 (총 41장 완료)

> 2회차 1·2·3교시(총 41장) 모두 새 슬라이드 작성 지침에 따라 작성·검증 완료되었다.

### 1교시 · 로블록스 스크립팅 환경 (15:00~16:00 · 2~15장 완료)

[1교시 챕터 슬라이드](../../../lectures/02/index.html#/2) · [강사 노트](../../../lectures/02/materials/first-hour-notes.md) · [공식 출처와 검증 기록](../../../lectures/02/materials/verification.md)

- **1문단 흐름:** 1일차 80×80 타워 Obby에 게임 규칙을 넣기 위해, 먼저 로블록스가 채택·발전시킨 공식 언어 Luau의 배경과 특징을 이해하고 Roblox Studio 공식 스크립팅 환경(Script 탭·Script Editor·자동 완성·구문 검사·`Output`·`Command Bar`·디버깅 도구)을 익혀 첫 Hello World 프로젝트와 오류 읽기를 실습한다. 이어 로블록스의 풍부한 플러그인·오픈소스 개발 도구 생태계를 소개하고, 그 대표 사례인 Rokit·Rojo 및 Studio MCP 연동 환경을 안내한다.

| 슬라이드 | 타이틀 | 확정 `[맥락]` 1문장 |
|---|---|---|
| [2장](../../../lectures/02/index.html#/2) | 로블록스 스크립팅 환경 | 1교시에서는 Roblox Studio의 스크립팅 환경과 Rokit·Rojo 기반 외부 개발환경을 익히고, 첫 Hello World 프로젝트를 실행합니다. |
| [3장](../../../lectures/02/index.html#/3) | 스크립팅이 필요한 이유 | 1일차에 블록 배치만으로 완성한 80×80 타워 Obby는 아직 정적인 공간이지만, 스크립트를 더하면 플레이어에 반응하고 스스로 움직이는 살아있는 게임으로 발전시킬 수 있습니다. |
| [4장](../../../lectures/02/index.html#/4) | 로블록스 공식 언어 · Luau | 로블록스는 엔진에 넣기 쉽고 빠르며 안전하고 배우기 쉬운 Lua의 특성을 채택해, 이를 자체 발전시킨 공식 스크립팅 언어 ‘Luau(루아우)’를 사용합니다. |
| [5장](../../../lectures/02/index.html#/5) | Studio 스크립팅 환경 | 이를 위해 Roblox Studio는 별도 프로그램 없이도 Script 탭, Script Editor, Explorer, Output, Script Analysis, Command Bar가 한곳에 통합된 스크립팅 환경을 기본 제공합니다. |
| [6장](../../../lectures/02/index.html#/6) | 스크립트 편집기 핵심 기능 | 그중 코드를 작성하는 Script Editor는 자동 완성(Autocomplete), 실시간 구문 검사(Linter), 코드 접기, 찾기·바꾸기 기능을 지원해 초심자도 오타와 문법 실수를 줄이며 빠르게 코드를 입력할 수 있습니다. |
| [7장](../../../lectures/02/index.html#/7) | 실행 확인과 디버깅 도구 | 작성한 코드가 의도대로 동작하는지는 Output 창에서 실행 로그와 오류 위치를 확인하고, Command Bar로 한 줄 명령을 즉시 시험하거나 중단점(Breakpoint)으로 실행 흐름을 멈춰 점검합니다. |
| [8장](../../../lectures/02/index.html#/8) | 실습 ① Hello World | 이제 직접 내 1일차 타워 파일(또는 제공 예제 파일)의 ServerScriptService에 첫 Script를 추가하고 `print("Hello, World!")`를 실행해 Output 창에 인사말이 출력되는지 확인해 봅니다. |
| [9장](../../../lectures/02/index.html#/9) | 실습 ② 오류 읽기와 실행 | 이어 코드에 일부러 오타를 넣어 Output의 빨간 오류 메시지와 줄 번호 클릭 이동을 직접 익히고, Command Bar에서 간단한 출력 명령을 실행하며 오류를 두려워하지 않는 습관을 기릅니다. |
| [10장](../../../lectures/02/index.html#/10) | 로블록스 개발 도구 생태계 | 로블록스는 기본 Studio 기능에 그치지 않고, 전 세계 외부 개발자들이 제작해 공유하는 풍부한 Studio 플러그인과 오픈소스 애드온 생태계를 갖추고 있으며 이어 소개할 도구도 그중 하나입니다. |
| [11장](../../../lectures/02/index.html#/11) | 외부 도구 · Rokit과 Rojo | 한편 VS Code나 Git 같은 외부 개발 도구에 이미 익숙한 수강생이라면, Studio 내장 편집기 대신 도구 관리자인 Rokit과 동기화 도구인 Rojo를 조합해 익숙한 에디터와 협업 환경을 그대로 활용할 수 있습니다. |
| [12장](../../../lectures/02/index.html#/12) | Rokit · Rojo 연동 구조 | 이 워크플로우에서는 Rokit이 프로젝트별 도구 버전을 일관되게 관리하고, Rojo가 로컬의 `.luau` 파일과 `default.project.json` 설정을 Studio Rojo 플러그인으로 실시간 동기화합니다. |
| [13장](../../../lectures/02/index.html#/13) | Rojo 환경 구축 4단계 | 실제 구축은 `rokit init`과 `rokit add rojo-rbx/rojo`로 도구를 준비한 뒤 `rojo init`으로 Hello World 프로젝트를 만들고, `rojo serve`와 Studio 플러그인의 Connect를 눌러 로컬 코드를 Studio에 반영하는 4단계로 이루어집니다. |
| [14장](../../../lectures/02/index.html#/14) | Studio MCP 연동 방법 | 더 나아가 Roblox Studio 내장 MCP(Model Context Protocol) 서버를 켜고 Quick connect로 Antigravity·Cursor·Claude Code·VS Code 같은 AI 코딩 도구를 연결하면, AI가 열린 Studio의 스크립트 편집·Luau 실행·플레이 테스트까지 직접 도울 수 있습니다. |
| [15장](../../../lectures/02/index.html#/15) | 개발환경 선택 가이드 | 이처럼 수업의 공통 실습은 누구나 바로 따라올 수 있는 Studio 내장 환경으로 진행하되 개발·AI 친숙자는 Rojo와 Studio MCP를 병행할 수 있으며, 잠시 뒤 2교시에서는 이 환경 위에서 세 가지 스크립트 구조와 Luau 언어의 특징·문법을 본격적으로 배워 봅니다. |

### 2교시 · 스크립트 구조와 Luau (16:00~17:00 · 16~29장 완료)

[2교시 챕터 슬라이드](../../../lectures/02/index.html#/16) · [강사 노트](../../../lectures/02/materials/second-hour-notes.md) · [공식 출처와 검증 기록](../../../lectures/02/materials/verification.md)

- **1문단 흐름:** 1교시 개발환경 위에서 서버와 클라이언트의 기본 역할을 바탕으로 `Script`·`LocalScript`·`ModuleScript`의 개념과 실행 컨테이너를 구분한다. 이어 Luau 언어의 특징을 살펴보고, 실제 타워 게임 개발 상황을 가정해 계층 경로·속성 제어, `local` 변수·자료형, 연산자·`if` 조건문, `while`/`for` 반복문과 `task.wait()`, 함수·`Touched` 이벤트·`debounce`를 Studio 실습으로 익힌다.

| 슬라이드 | 타이틀 | 확정 `[맥락]` 1문장 |
|---|---|---|
| [16장](../../../lectures/02/index.html#/16) | 스크립트 구조와 Luau | 2교시에서는 Script·LocalScript·ModuleScript의 역할과 실행 위치를 구분하고, 실제 게임 상황을 가정해 Luau 언어의 특징과 핵심 문법을 실습합니다. |
| [17장](../../../lectures/02/index.html#/17) | 서버와 클라이언트의 역할 | 로블록스 멀티플레이 게임은 모든 플레이어가 공유하는 규칙을 처리하는 ‘서버’와 각 플레이어의 화면·입력을 다루는 ‘클라이언트’로 나뉘어 동작합니다. |
| [18장](../../../lectures/02/index.html#/18) | Script 3종의 역할 비교 | 서버 규칙은 `Script`, 플레이어 개별 화면·입력은 `LocalScript`, 여러 스크립트가 함께 쓰는 공용 코드는 `ModuleScript`에 나누어 작성합니다. |
| [19장](../../../lectures/02/index.html#/19) | 스크립트 실행 위치 규칙 | `Script`는 `ServerScriptService`나 `Workspace`에서, `LocalScript`는 `StarterPlayerScripts`·`StarterGui` 등 클라이언트 컨테이너에서, `ModuleScript`는 `ReplicatedStorage` 등에서 `require()`로 실행됩니다. |
| [20장](../../../lectures/02/index.html#/20) | Luau 언어의 핵심 특징 | Luau는 Lua 5.1을 기반으로 Roblox가 자체 개발한 언어로, 빠른 실행 성능, 점진적 타입 검사, `task` 라이브러리 등 실제 게임 개발에 최적화된 기능을 제공합니다. |
| [21장](../../../lectures/02/index.html#/21) | 변수와 기본 자료형 | 실제 게임에서 플레이어 체력(`number`), 안내 문구(`string`), 발판 고정 여부(`boolean`)처럼 바뀌는 데이터를 이름 붙여 보관하는 것이 `local` 변수입니다. |
| [22장](../../../lectures/02/index.html#/22) | 계층 경로와 속성 제어 | 1일차에 본 Explorer의 부모–자식 구조는 코드에서 `game.Workspace`나 `script.Parent`처럼 점(`.`)으로 연결해 타워 발판의 `Color`·`Transparency`·`CanCollide`를 제어합니다. |
| [23장](../../../lectures/02/index.html#/23) | 연산자와 if 조건문 | 산술·비교·논리 연산자와 `if` 조건문을 사용하면 “닿은 대상이 플레이어(`Humanoid`)인가?”처럼 게임 상황에 따라 다른 동작을 실행할 수 있습니다. |
| [24장](../../../lectures/02/index.html#/24) | 반복문과 task.wait() | 깜빡이는 장애물이나 카운트다운처럼 반복되는 게임 동작은 `while`·`for` 반복문으로 작성하며, 무한 반복 안에는 반드시 `task.wait()`를 넣어 스튜디오 멈춤을 방지합니다. |
| [25장](../../../lectures/02/index.html#/25) | 함수와 Touched 이벤트 | `local function`으로 동작을 묶고 1일차 28장에서 예고한 `BasePart.Touched:Connect`에 연결하면 접촉 시 실행되며, `debounce` 변수로 중복 실행을 제어합니다. |
| [26장](../../../lectures/02/index.html#/26) | 실습 ① 실행 위치 비교 | `ServerScriptService`의 `Script`와 `StarterPlayerScripts`의 `LocalScript`에 각각 `print()`를 넣어 `Output`에서 실행 주체(Server/Client) 차이를 직접 확인합니다. |
| [27장](../../../lectures/02/index.html#/27) | 실습 ② 깜빡이는 발판 | 타워 옆 연습 발판에 `script.Parent`와 `while true do`·`task.wait(1)`을 작성해 1초마다 색과 투명도가 바뀌는 동작을 Studio에서 확인합니다. |
| [28장](../../../lectures/02/index.html#/28) | 실습 ③ 밟으면 반응하는 발판 | 연습 발판에 `Touched:Connect`, `Humanoid` 판별(`if`), `debounce`를 조합해 플레이어가 밟을 때만 색이 바뀌고 1초 뒤 복구되는 발판을 완성합니다. |
| [29장](../../../lectures/02/index.html#/29) | Luau 핵심 문법 요약 | 2교시에서 익힌 스크립트 구조와 Luau 핵심 문법이 3교시 타워맵 기믹과 UI에 어떻게 그대로 쓰이는지 정리하고 휴식 후 실전 적용으로 넘어갑니다. |

### 3교시 · 타워맵 기믹과 인터페이스 (17:00~18:00 · 30~41장 완료)

[3교시 챕터 슬라이드](../../../lectures/02/index.html#/30) · [강사 노트](../../../lectures/02/materials/third-hour-notes.md) · [공식 출처와 검증 기록](../../../lectures/02/materials/verification.md)

- **1문단 흐름:** 1일차 타워맵에 서버 `Script` 기반 파트 기믹(킬파트·사라지는 발판·부스트 패드)을 적용해 3D 공간이 플레이어에 반응하게 만든다. 이어 `ScreenGui`·`SurfaceGui`·`Decal`·`Texture` 개념을 구분하고, 이미지·텍스처·폰트(`FontFace`)를 붙여 타워 표지판과 `LocalScript` 연동 HUD·버튼 UI를 구현한 뒤 전체 완주 검증과 저장(`MyTowerDay2.rbxl`)으로 마무리한다.

| 슬라이드 | 타이틀 | 확정 `[맥락]` 1문장 |
|---|---|---|
| [30장](../../../lectures/02/index.html#/30) | 타워맵 기믹과 인터페이스 | 3교시에서는 타워 파트에 서버 Script 기믹을 적용하고, ScreenGui·SurfaceGui·Decal과 이미지·텍스처·폰트로 게임 인터페이스를 완성합니다. |
| [31장](../../../lectures/02/index.html#/31) | 타워 적용 지도 | 게임의 물리 규칙은 `Workspace`의 `Script`로, 시각 안내와 조작은 `Decal`·`Texture`·`SurfaceGui`·`ScreenGui`(`LocalScript`)로 나누어 구현합니다. |
| [32장](../../../lectures/02/index.html#/32) | 파트 예제 ① 킬파트 | `Touched` 이벤트로 닿은 대상의 `Humanoid`를 찾아 `Health = 0`으로 설정하면 닿는 즉시 리스폰되는 킬파트를 만들 수 있습니다. |
| [33장](../../../lectures/02/index.html#/33) | 파트 예제 ② 사라지는 발판 | `Touched`와 `debounce`를 결합해 밟은 뒤 잠시 후 `Transparency = 1`·`CanCollide = false`로 사라지고 `task.wait()` 후 복구되는 발판을 구현합니다. |
| [34장](../../../lectures/02/index.html#/34) | 파트 예제 ③ 부스트 패드 | `Humanoid`의 `JumpHeight`(`UseJumpPower = false`)나 `WalkSpeed`를 잠시 높였다가 되돌려 높은 구간을 넘는 부스트 패드를 만듭니다. |
| [35장](../../../lectures/02/index.html#/35) | 실습 ① 타워 파트 기믹 | 내 80×80 타워맵에 킬파트 1구간과 사라지는 발판(또는 부스트 패드)을 직접 배치·연결하고 `Play`로 동작을 검증합니다. |
| [36장](../../../lectures/02/index.html#/36) | 게임 인터페이스 3대 유형 | 플레이어 화면에 고정되는 `ScreenGui`, 3D 파트 면에 UI를 띄우는 `SurfaceGui`, 파트 면에 이미지를 입히는 `Decal`·`Texture`의 역할과 차이를 구분합니다. |
| [37장](../../../lectures/02/index.html#/37) | Decal과 Texture 적용 | 1일차 `SpawnLocation`(`Decal`)과 `Baseplate`(`Texture`)을 확장해 `Face` 방향과 Asset ID(`rbxassetid://`)·`StudsPerTileU/V`로 타워 벽·발판에 이미지와 패턴을 입힙니다. |
| [38장](../../../lectures/02/index.html#/38) | 이미지 · 폰트 UI 디자인 | `TextLabel`·`ImageLabel`·`TextButton`의 `FontFace`·`TextScaled`·`Image`·`UICorner` 속성을 다뤄 타워 표지판(`SurfaceGui`)과 화면 HUD(`ScreenGui`)를 디자인합니다. |
| [39장](../../../lectures/02/index.html#/39) | 화면 UI 스크립트 연동 | `ScreenGui` 아래 `LocalScript`를 붙여 실시간 타워 높이/타이머를 표시(`while` + `task.wait`)하거나 `Activated` 이벤트로 안내 창을 열고 닫습니다. |
| [40장](../../../lectures/02/index.html#/40) | 실습 ② 이미지·폰트·UI | 타워에 `Decal`/`Texture`와 `SurfaceGui` 표지판(폰트 적용)을 붙이고, `StarterGui`에 `ScreenGui`(이미지·폰트·`LocalScript` 연동)를 직접 구성해 확인합니다. |
| [41장](../../../lectures/02/index.html#/41) | 완주 검증과 2일차 정리 | 출발부터 꼭대기까지 파트 기믹·표지판·화면 UI·`Output`을 함께 검증하고 `MyTowerDay2.rbxl`로 저장·재열기하며 2일차를 마무리합니다. |
