# Roblox 강의 공통 웹 슬라이드

원본: `/Users/nnnceo/WorkspaceAjou/pwd-2026-2`

이식일: 2026-11-13. 원본 저장소 HEAD: `3ea2eb4c384f00c88a0e32d22dd3e11f16137970`. 이식 시 작업 트리 파일을 복사했으므로 커밋 버전과 별개로 `migration-manifest.json`에 실제 파일 SHA-256을 기록한다.

그대로 재사용한 파일:

- `web-deck.js`, `web-deck.css`, `authoring.css`
- `fonts/`: Noto Sans KR Variable 및 SIL OFL 라이선스
- `vendor/prism/`: 원본 Prism 및 MIT 라이선스
- `tests/authoring-layout.cjs`: 한영·발표·인쇄·모바일 검사
- 루트 `assets/styles.css`: 강의 목록 화면 형식

`lectures/authoring/deck_builder.py`는 원본 공통 생성기를 가져와 과목명·회차를 교체하고 공식 출처 ID, 내용 검증 상태, 검증 기록 생성을 추가했다. 원본 강의의 내용·이미지·주차별 전용 CSS는 복사하지 않았다.

빌드 없이 정적 HTML로 실행한다. 이전/다음·키보드·스와이프, 한영 전환, 해시 주소, 전체화면, 접근성 속성, 1280×720 인쇄 형식을 원본 런타임이 제공한다. 강의 작성과 검수 방법은 [작성 안내](../../lectures/authoring/README.md)를 따른다.

원본의 과목 전용 검사와 의존성 목록은 가져오지 않았다. 저장소 루트 `package.json`이 이 프로젝트의 빌드·구조·레이아웃 검사 진입점이다. 외부 CDN 없이 로컬 CSS·JS·글꼴을 사용한다.
