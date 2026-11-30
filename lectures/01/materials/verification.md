# 1일차 슬라이드 내용 검증

현재 산출물은 강의 작성용 골격이다. 전체 강의안 검증 완료를 뜻하지 않는다.

| 화면 | 제목 | 상태 | 공식 근거 |
|---|---|---|---|
| 1 | 로블록스 게임 제작 – 1일차 | curriculum | — |
| 2 | 오늘의 제작 목표 | curriculum | — |
| 3 | Studio 화면과 Part 조작 | curriculum | — |
| 4 | Part 속성 | draft | — |
| 5 | 짧은 Obby 제작과 테스트 | curriculum | — |
| 6 | 실습: 짧은 장애물 코스 | draft | — |
| 7 | 마을 에셋·재질·조명 | curriculum | — |
| 8 | 로블록스 스터드 표면 | verified | [R-STUDS](https://create.roblox.com/docs/reference/engine/enums/SurfaceType.md) |
| 9 | MeshPart | verified | [R-MESH](https://create.roblox.com/docs/reference/engine/classes/MeshPart.md) |

## R-MESH · MeshPart
확인일: 2026-11-13 / 확인 범위: Description

MeshPart는 사용자 정의 메시를 포함하는 BasePart다. 메시와 텍스처는 MeshId와 TextureID로 지정된다. MeshId를 일반 Script에서 직접 대입할 수 있다고 설명하지 않는다.

[공식 문서](https://create.roblox.com/docs/reference/engine/classes/MeshPart.md)

## R-STUDS · SurfaceType
확인일: 2026-11-13 / 확인 범위: Items: Smooth / Studs / Inlet

Studs는 표면에 사각 스터드를 표시한다. Smooth는 표면 세부 무늬를 추가하지 않는다. Inlet은 스터드 위치에 대응하는 사각 홈을 표시한다.

[공식 문서](https://create.roblox.com/docs/reference/engine/enums/SurfaceType.md)
