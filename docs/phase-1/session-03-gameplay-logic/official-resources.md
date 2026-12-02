# 3회차 공식 학습자료

확인일: 2026-11-12. 원문 예제의 동작 원리를 참고해 수업용 도전·보상 구조로 확장한다.

| ID | 공식 문서와 읽을 범위 | 핵심 내용 | 수업 적용과 우선순위 |
|---|---|---|---|
| S3-01 | [Deadly lava](https://create.roblox.com/docs/tutorials/use-case-tutorials/scripting/basic-scripting/deadly-lava) — Connect to an event, Get the touching part | Touched에 함수 연결, 접촉한 캐릭터의 Humanoid 확인 | 15시 접촉 판정, 17시 용암, 필수 기초 |
| S3-02 | [Debounce patterns](https://create.roblox.com/docs/scripting/debounce) — Detect collisions | 접촉 이벤트가 짧은 시간에 여러 번 발생할 수 있으며 실행 제한 필요 | 15시 중복 처리 설명, 필수 기초 |
| S3-03 | [Fading trap](https://create.roblox.com/docs/tutorials/use-case-tutorials/scripting/basic-scripting/fading-trap) — Fade, Reappear | 반복문·task.wait, 투명도와 충돌 설정으로 발판을 사라졌다 복원 | 17시 선택 확장, 응용 |
| S3-04 | [Leaderboards](https://create.roblox.com/docs/players/leaderboards) — Update stats | 플레이어의 Value 값을 갱신해 점수 반영 | 16시 완주 보상과 기존 자원 연결, 강사 참고 |
| S3-05 | [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — Context validation, Rate limiting | 진행·보상에 영향을 주는 요청은 서버에서 자격과 빈도 검사 | 완주 템플릿 제작, 강사 심화 |

## 공식 예제를 수업에 적용할 때

debounce 예제는 접촉 중복을 설명하는 자료다. 수업의 완주 보상은 별도로 플레이어별 도전 상태를 확인하고, 완료된 도전에는 다시 지급하지 않는 규칙을 추가한다. 이는 이 강의의 설계이며 공식 예제에 완성된 Obby 보상 시스템이 포함되어 있다는 뜻은 아니다.

사라지는 발판은 시간이 남는 수강생의 선택 과제로 둔다. 필수 실습은 출발·완주·보상·업그레이드 연결과 재도전 검증이다.
