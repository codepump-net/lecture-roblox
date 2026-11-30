# Roblox 웹 슬라이드 작성 안내

`pwd-2026-2`의 공통 웹 슬라이드 포맷을 4일 기술교육에 이식했다. 현재 자료는 **강의안 작성용 골격**이다. 1일차 9장, 2~4일차 각 8장으로 총 33장이며, 완성된 12시간 강의안을 뜻하지 않는다.

## 열기와 실행

저장소의 [강의 목록](../../index.html)에서 회차를 선택한다. 정적 HTML이므로 설치나 빌드 없이 파일을 열 수 있다. 일관된 브라우저 동작과 검수에는 로컬 서버를 권장한다.

```sh
# 저장소 루트에서 실행
python3 -m http.server 4317 --bind 127.0.0.1
# http://127.0.0.1:4317
```

발표 조작은 원본과 같다. 방향키·PageUp/PageDown·Space로 이동, Home/End로 처음과 끝, F로 전체화면을 전환한다. KO/EN은 언어 전환, PDF는 브라우저 인쇄 창이다. 모바일에서는 수평 스와이프로 이동한다. `#/4` 형태의 주소로 특정 장을 열 수 있다.

## 편집 파일

| 회차 | 편집 원본 | 생성된 슬라이드 | 교육과정 |
|---|---|---|---|
| 1일차 | [01/lesson.py](../01/lesson.py) | [01/index.html](../01/index.html) | [Studio·월드 빌딩](../../docs/phase-1/session-01-studio-building/README.md) |
| 2일차 | [02/lesson.py](../02/lesson.py) | [02/index.html](../02/index.html) | [Luau·성장](../../docs/phase-1/session-02-luau-growth/README.md) |
| 3일차 | [03/lesson.py](../03/lesson.py) | [03/index.html](../03/index.html) | [게임플레이 로직](../../docs/phase-1/session-03-gameplay-logic/README.md) |
| 4일차 | [04/lesson.py](../04/lesson.py) | [04/index.html](../04/index.html) | [멀티플레이·게시](../../docs/phase-1/session-04-multiplayer-publishing/README.md) |

`SLIDES`의 순서가 화면 순서다. 각 항목의 `id`는 고유하게 유지한다. 한국어·영어 문구는 `(한국어, 영어)` 쌍으로 작성한다. HTML 기본 본문, `lecture-content.js`, `materials/slide-map.json`, `materials/verification.md`는 함께 생성되므로 직접 편집하지 않는다.

```sh
npm run build
npm test
```

Python 3와 Node.js가 필요하다. 빌드와 구조 검사는 외부 패키지 설치 없이 실행할 수 있다.

## 포맷과 내용

원본의 `web-deck.css`, `authoring.css`, `web-deck.js`, Noto Sans KR와 라이선스를 그대로 가져왔다. 표지·단원·제목·리드·정의와 세부 설명의 위계, 비교 표·순서·코드 블록, 발표·인쇄·모바일 레이아웃을 재사용한다. 원본의 과목명·주차·날짜는 이 교육의 회차와 일정으로 교체했다. 이식 내역은 [공통 엔진 안내](../../packages/web-deck/README.md)에 있다.

- 한 장에서 설명할 중심 개념과 범위를 먼저 정한다.
- 개념은 `개념 - 짧은 정의`, 아래에는 구성 요소의 역할·관계·조건을 둔다. 코드 없이도 설명이 성립해야 한다.
- 이미 합의한 교육과정의 순서와 난이도를 유지한다. 뒤에서 배울 개념을 앞 예제의 필수 전제로 넣지 않는다.
- 비교는 표, 순서는 단계, 실제 사례는 코드·이미지로 선택한다. 항목 수와 코드 사용을 강제하지 않는다.
- 원본의 검정 배경·녹색·Consolas 코드 스타일을 유지한다. 코드를 짧게 정리하고 글자를 줄여 맞추지 않는다.
- `language='luau'`는 올바른 언어 표기와 복사할 원문을 유지한다. 현재 가져온 Prism에는 Luau 토크나이저가 없으므로 공통 녹색 단색으로 표시한다.
- 강의 본문에는 제작 과정의 보고를 넣지 않는다. 현재의 대괄호·“본문 작성 예정”은 작성 자리이며, 내용을 완성할 때 제거한다.

`layout`은 `single`, `split`, `code`, `visual`을 지원한다. 본문 `columns`에 아래 블록을 필요한 만큼 넣는다. 표지와 단원 표지에는 본문 블록을 넣지 않는다.

| 블록 | 주요 입력 | 역할 |
|---|---|---|
| `concepts` | `items`: `term`, `details` | 정의와 세부 설명 |
| `table` | `head`, `rows` | 비교 표 |
| `steps` | `items`: `title`, `body` | 실행·관찰 순서 |
| `code` | `label`, `language`, `text`, `width` | 코드와 실행 조건 |
| `figure` | `src`, `alt`, `caption` | 실제 이미지·공식 화면 |
| `placeholder` | `label` | 미작성 영역 |

블록 사용 예시는 [01](../01/lesson.py)의 비교 표, [02](../02/lesson.py)의 설명+코드, [03](../03/lesson.py)의 설명+단계, [blocks.py](blocks.py)의 작성 틀을 참고한다. 이미지를 추가할 때는 해당 회차의 `materials/images/`에 두고 원출처와 사용 범위를 기록한다.

## 공식 내용 검증

**모든 Roblox 기술 설명·API·실습 절차는 공식 원문을 실제로 확인한 뒤 반영한다.** 기존 회차의 `official-resources.md`는 조사 출발점이며 새 슬라이드의 검증 완료를 자동으로 보장하지 않는다.

1. 슬라이드에 설명할 주장과 실행 조건을 정한다.
2. Roblox Creator Hub의 문서 또는 공식 API에서 해당 절과 속성·이벤트를 직접 읽는다. 한국어·영어 설명을 같은 근거와 대조한다.
3. [official-sources.json](official-sources.json)에 URL, 문서명, 확인일, 확인한 절, 근거 요약을 기록한다. 확인일은 문서의 게시일이 아니다.
4. 기술 본문에 `status='verified'`, `source_ids`, `review_note`를 입력한다. `review_note`에는 근거와 설명이 어떻게 일치하는지, 적용 범위와 예외를 적는다.
5. 실행 예제는 설명한 결과와 실제 실행을 대조한다. API 확인과 실행 검증은 별도 근거다. UI 이름·게시 및 접근 조건은 강의 직전에 다시 확인한다.

| 상태 | 의미 |
|---|---|
| `verified` | 해당 장에 실제로 작성한 기술 내용을 공식 원문과 대조함 |
| `curriculum` | 교육 목표·시간표·단원 범위 등 이 프로젝트의 교수 설계 |
| `draft` | 아직 작성·검증하지 않은 자리 |

공식 사실과 수업 설계를 구분한다. 예를 들어 보상 5, 발판 5개, 페어 역할 교대, 시간 배분은 수업 설계다. Roblox가 정한 규칙이라고 쓰지 않는다. `Studs`의 사각 스터드 정의는 공식 API 사실이며, 스터드 에셋을 주로 사용하고 메시·텍스처 소품을 일부 비교하는 구성은 이 수업의 결정이다.

출처와 검토 근거는 슬라이드의 숨김 노트, 회차별 `materials/verification.md` 및 슬라이드 맵에 함께 보관한다. 현재 검증한 기술 예시 5장은 스터드 표면, MeshPart, 변수의 값 변경, 접촉 중복, 클라이언트–서버 역할이다. 나머지 8개 본문 작성 자리는 검증 완료로 표시하지 않는다.

## 검수

```sh
npm ci
npm test
npm run test:layout
# 본문 완성 후 사용. 현재는 미작성 자리가 있어 의도적으로 실패한다.
python3 lectures/authoring/build.py --check --ready
```

레이아웃 검사는 설치된 Google Chrome과 Playwright를 사용한다. 임시 HTTP 서버를 직접 열고 검사 후 닫는다. 포트 4318이 사용 중이면 `SLIDE_REVIEW_PORT`로 다른 포트를 지정한다. 결과 이미지·인쇄 PDF·JSON은 운영체제 임시 폴더의 `lecture-roblox-slides-review/`에 저장한다. `REVIEW_OUTPUT`으로 위치를 지정할 수 있다. 배포 파일이 아니라 검수용 산출물이다.

생성 파일 최신 여부, 출처 구조, 한영 번역, 지역 파일 경로, 화면 잘림·겹침, 발표·인쇄·모바일을 확인한다. 실제 브라우저에서 대표 표지·본문·코드·모바일 화면과 이동·언어·전체화면·인쇄 조작도 점검한다. 자동 검사가 기술 설명의 의미나 모든 실습의 실행을 증명하지는 않는다.
