# archify (추적 전용)

## 출처

- 원본: <https://github.com/tt-a1i/archify/tree/a8f69f75e66591625aa3921ebd53667c80d80185/archify>
- 마지막 확인 커밋: `a8f69f75e66591625aa3921ebd53667c80d80185`
- 마지막 확인 날짜: 2026-12-08
- 라이선스: Apache-2.0 (README 기준. 레포에 `LICENSE-MIT`도 함께 있음)
- 사본: 없음 — skill 폴더가 671개 파일·약 26MB(viewer 번들 포함)라 원본에서 설치한다.

## 무엇인가

- 아이디어·계획·레포·PR을 인터랙티브 다이어그램 HTML로 변환. 다이어그램 10종, 아키텍처 진단, PR/MR walkthrough, 1080p 영상 내보내기.
- 동반 skill `archify-pr`: PR 준비 중 의미 있는 diff에만 다이어그램을 제안.

## 쓸 때 (설치)

```bash
# --agent 는 쓰는 에이전트로 바꾼다 (claude-code, codex, cursor, opencode, github-copilot ...)
npx -y skills@latest add https://archify.si --skill archify --skill archify-pr --agent claude-code --global --copy --yes
```

## 왜 추적하는가

- MR 리뷰어에게 변경 흐름을 그림으로 설명하거나, 덜 익숙한 앱 구조를 파악할 때. Agent Skill 형식이라 LLM을 바꿔도 쓸 수 있다.
