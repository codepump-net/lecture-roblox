# 4일차 슬라이드 내용 검증

현재 산출물은 강의 작성용 골격이다. 전체 강의안 검증 완료를 뜻하지 않는다.

| 화면 | 제목 | 상태 | 공식 근거 |
|---|---|---|---|
| 1 | 로블록스 게임 제작 – 4일차 | curriculum | — |
| 2 | 오늘의 제작 목표 | curriculum | — |
| 3 | 서버와 클라이언트 | curriculum | — |
| 4 | 서버와 클라이언트의 역할 | verified | [R-RUNTIME](https://create.roblox.com/docs/projects/client-server.md) |
| 5 | 개인 기록과 2인 테스트 | curriculum | — |
| 6 | 실습: 두 플레이어 테스트 | draft | — |
| 7 | 게시·접속 확인·결과 공유 | curriculum | — |
| 8 | 게임 게시와 접근 설정 | draft | — |

## R-RUNTIME · Client-server runtime
확인일: 2026-11-13 / 확인 범위: Server / Client / Replication

서버는 게임 상태 유지의 최종 권한을 가지며 클라이언트를 동기화한다. 클라이언트는 런타임 데이터 모델의 사본을 받고 3D 화면과 해당 스크립트를 실행한다. 스트리밍 시 Workspace 일부만 먼저 수신할 수 있으므로 모든 내용을 항상 동일하게 복제한다고 단정하지 않는다.

[공식 문서](https://create.roblox.com/docs/projects/client-server.md)
