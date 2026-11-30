# 3일차 슬라이드 내용 검증

현재 산출물은 강의 작성용 골격이다. 전체 강의안 검증 완료를 뜻하지 않는다.

| 화면 | 제목 | 상태 | 공식 근거 |
|---|---|---|---|
| 1 | 로블록스 게임 제작 – 3일차 | curriculum | — |
| 2 | 오늘의 제작 목표 | curriculum | — |
| 3 | 출발·완주와 도전 상태 | curriculum | — |
| 4 | 접촉 이벤트의 중복 실행 | verified | [R-DEBOUNCE](https://create.roblox.com/docs/scripting/debounce) |
| 5 | 완주 보상과 성장 연결 | curriculum | — |
| 6 | 완주 보상 | draft | — |
| 7 | 난이도 조정과 재도전 | curriculum | — |
| 8 | 실습: 재도전 검증 | draft | — |

## R-DEBOUNCE · Debounce patterns
확인일: 2026-11-13 / 확인 범위: Detect collisions

물리 충돌에서 Touched 이벤트가 짧은 시간에 여러 번 발생할 수 있다. debounce는 함수나 입력의 과도한 반복 실행을 제한하는 기법이다. 대기 시간 후 다시 허용하는 공식 예시를 확인했다. 도전당 보상 1회 규칙은 별도 게임 상태 설계다.

[공식 문서](https://create.roblox.com/docs/scripting/debounce)
