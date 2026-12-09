# line-art-animation (추적 전용)

## 출처

- 원본: <https://github.com/JDhruv14/line-art-animation/tree/f9be468823ce9efa763be038dca1a90077d2404e>
- 마지막 확인 커밋: `f9be468823ce9efa763be038dca1a90077d2404e`
- 마지막 확인 날짜: 2026-12-09
- 라이선스: MIT (`Copyright (c) 2026 JDhruv14`)
- 사본: 없음 — skill이 아니라 플러그인(skill + 로컬 MCP 서버 + TypeScript 라이브러리·예제·스크립트)이다. `SKILL.md`가 레포 루트의 `lib/`·`references/`·`scripts/`·`examples/`를 읽으므로 skill 폴더만 복사하면 동작하지 않는다. 미리보기 이미지 포함 약 7.4MB.

## 무엇인가

- 펜 선 느낌의 SVG·TypeScript 애니메이션 컴포넌트를 만드는 플러그인. 걷고 뛰고 반응하는 인물·동물, 바람, 불 켜진 창, 낮밤 전환이 있는 장면을 만들고, 필요하면 영상(1080p)으로 내보낸다.
- 구성: `line-art-animation` skill, 가이드(`references/`: 스타일·모션·장면·검증·레퍼런스 영상 맞추기·영상 출력), 의존성 없는 라이브러리 4개(`lib/`: 선 그리기, 보행 계산, 스프링·진자·바람, 시간대 팔레트), 예제 2개, 캡처·영상 분석 스크립트.
- MCP 서버(stdio, 인증·네트워크 없음)는 `list_kit_files`, `read_kit_file`로 위 파일을 읽어 주기만 한다.

## 쓸 때 (설치)

Node 22.18 이상이 필요하다. 레포를 받은 뒤 그 폴더에서 실행한다.

```bash
git clone https://github.com/JDhruv14/line-art-animation && cd line-art-animation
# Claude Code
claude plugin marketplace add "$PWD"
claude plugin install line-art-animation@line-art-animation-kit
# 한 세션만 써 보기: claude --plugin-dir "$PWD"
# Codex
codex plugin marketplace add "$PWD"
codex plugin add line-art-animation@line-art-animation-kit
```

- 예제 미리보기는 `npm install` 후 `npm run dev`(http://localhost:5173). 영상 캡처는 Chrome/Chromium, 인코딩·클립 분석은 FFmpeg가 필요하다.
- 플러그인을 지원하지 않는 클라이언트는 레포 전체를 `~/.claude/skills/line-art-animation`에 두면 루트 `SKILL.md`가 같은 흐름을 불러온다.

## 왜 추적하는가

- 랜딩·소개 페이지나 개인 프로젝트에 손그림 느낌의 움직이는 일러스트를 넣을 때. 프레임 단위 검증과 "한 장면 먼저 만들고 확인받기" 같은 작업 방식이 skill에 정리되어 있다.
