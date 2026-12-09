# 추적 전용 (watch)

사본을 두기엔 크거나(실행 환경·API 키 필요) skill이 아닌 자료는 `watch/<name>/SOURCE.md`만 둔다. 원본 위치, 마지막 확인 커밋, 설치 방법이 들어 있다.

- **추적**: `check-upstream.py`가 일반 skill과 똑같이 검사한다. 원본이 바뀌면 `CHANGED`로 표시되고, `--diff`를 붙이면 무엇이 바뀌었는지 볼 수 있다.
- **확인 표시**: `--apply`를 실행하면 watch 항목은 파일을 복사하지 않고 SOURCE.md의 커밋·확인 날짜만 최신으로 바꾼다. 다음 검사부터는 그 이후 변경만 보인다.
- **꺼내 쓰기**: 각 SOURCE.md의 "쓸 때" 명령으로 원본에서 설치하거나 내려받는다.

| 항목 | 무엇인가 | 원본 |
|---|---|---|
| [archify](archify/) | 레포·계획·PR을 인터랙티브 다이어그램 HTML로 변환 (약 26MB) | tt-a1i/archify |
| [last30days-skill](last30days-skill/) | Reddit·HN·GitHub·X 등 최근 30일 반응 기반 주제 조사 (Python 실행 환경 필요) | mvanhorn/last30days-skill |
| [awesome-design-md](awesome-design-md/) | 브랜드별 `DESIGN.md` 134종 모음 (skill 아님, 필요한 것만 내려받기) | VoltAgent/awesome-design-md |
| [line-art-animation](line-art-animation/) | 펜 선 느낌 SVG 애니메이션 컴포넌트 제작 플러그인 (skill + MCP 서버 + TS 라이브러리) | JDhruv14/line-art-animation |

새 항목은 `watch/<name>/SOURCE.md`만 만든다 (기존 항목을 본떠서). 원본 URL은 반드시 커밋 고정 형식(`/tree/<40자리 SHA>/<경로>`)이어야 갱신 검사가 동작한다.
