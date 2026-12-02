# 2회차 공식 학습자료

확인일: 2026-11-12. 공식 문법·API 설명과 수업에서 채택한 훈련·구매 구조를 구분한다.

| ID | 공식 문서와 읽을 범위 | 핵심 내용 | 수업 적용과 우선순위 |
|---|---|---|---|
| S2-01 | [Coding fundamentals](https://create.roblox.com/docs/tutorials/fundamentals/coding-1/coding-fundamentals) — Series contents | 변수, 함수·이벤트, 조건문 등 입문 학습 경로 | 강사 전체 순서 참고 |
| S2-02 | [Variables and objects](https://create.roblox.com/docs/tutorials/fundamentals/coding-1/landing) — Create a script, Object properties | Script·Output, 변수와 오브젝트 속성 | 16시 숫자 변경 실습(10~15분), 필수 입문 |
| S2-03 | [Conditionals](https://create.roblox.com/docs/tutorials/fundamentals/coding-3/landing) — If Statements, Multiple Conditions | 조건이 참일 때 실행, else·elseif로 상황 분기 | 17시 구매 조건·분기, 필수 입문 |
| S2-04 | [Functions and events](https://create.roblox.com/docs/tutorials/fundamentals/coding-2/functions-and-events) — 함수·매개변수·이벤트 | 행동을 함수로 묶고 사건에 연결 | 16시 이벤트 흐름 읽기, 필수 입문 |
| S2-05 | [ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt) — ActionText, ObjectText, Triggered | 상호작용 안내와 실행한 Player 전달 | 16시 훈련 입력·문구 수정, 필요한 항목만 읽는 API 참고 |
| S2-06 | [Leaderboards](https://create.roblox.com/docs/players/leaderboards) — Manage session leaderboards with leaderstats | Player 아래 소문자 leaderstats 폴더와 Value 객체로 현재 세션 수치 표시 | 자원 표시 템플릿, 강사 준비 자료 |
| S2-07 | [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid) — UseJumpPower, JumpHeight, JumpPower | 캐릭터 점프 관련 속성 | 17시 점프 성장 템플릿, 강사 API 참고 |
| S2-08 | [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — Context validation, Rate limiting, ProximityPrompt | 플레이어 상태와 실행 가능 조건을 서버에서 검사 | 구매·훈련 템플릿 검토용 심화 자료 |

> 2회차 15시(마을·조명과 블록·메시 아트)의 공식 참고 자료는 [1회차 공식 자료](../session-01-studio-building/official-resources.md)의 S1-05~06, S1-08~10을 따른다.

## 강의 적용 메모

공식 입문 경로 전체를 3시간에 진행하지 않는다. 배열·딕셔너리·모듈은 필요한 제공 코드를 읽는 수준으로 두고, 직접 수정하는 부분은 변수·연산·조건·이벤트로 좁힌다.

훈련 입력은 별도 버튼 UI 작성 부담을 줄이기 위해 ProximityPrompt로 설계한다. 공식 보안 문서는 이 입력도 서버 검증이 필요하다고 설명한다. 구매 가격과 보상은 서버가 정하고 잔액·플레이어 상태·입력 빈도를 검사하도록 템플릿을 준비한다. API 레퍼런스의 긴 예제를 수강생 필수 읽기 과제로 지정하지 않는다.
