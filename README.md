# lecture-roblox

경희대 미래기술학교 로블록스 크리에이터 양성 기술교육.

- [4일 웹 강의 목록](index.html)
- [강의 슬라이드 작성 안내](lectures/authoring/README.md)
- [교육과정과 회차별 강의 설계](docs/phase-1/README.md)
- [실습 게임](lecture-project/game/README.md)

기존 PWD 웹 슬라이드 포맷을 사용한다. 회차별 템플릿에는 시간별 챕터와 학습 목표·핵심 개념·실습 작성 자리가 있다.

```sh
python3 -m http.server 4317 --bind 127.0.0.1
# http://127.0.0.1:4317
```

편집 원본은 `lectures/01/lesson.py`부터 `lectures/04/lesson.py`까지다. `npm run build`로 생성하고 `npm test`로 구조를 확인한다. 브라우저 검수는 `npm ci` 후 `npm run test:layout`을 사용한다.
