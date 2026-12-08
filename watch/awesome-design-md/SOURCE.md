# awesome-design-md (추적 전용)

## 출처

- 원본: <https://github.com/VoltAgent/awesome-design-md/tree/7bbe41f49bf73c902d5825b4374976c3be3f3f62/design-md>
- 마지막 확인 커밋: `7bbe41f49bf73c902d5825b4374976c3be3f3f62`
- 마지막 확인 날짜: 2026-12-08
- 라이선스: MIT (`Copyright (c) 2026 VoltAgent`)
- 사본: 없음 — skill이 아니라 브랜드별 `DESIGN.md` 자료 모음(134개 브랜드)이다. 필요한 브랜드만 그때 가져온다.

## 무엇인가

- 실제 웹사이트(Linear, Notion, Vercel, GitHub 등)의 디자인 언어를 분석한 `DESIGN.md` 모음. 프로젝트 루트에 두면 에이전트가 그 디자인 규칙을 따라 UI를 만든다. (`AGENTS.md`가 "어떻게 만들지"라면 `DESIGN.md`는 "어떻게 보일지")

## 쓸 때

```bash
# 예: linear.app 의 DESIGN.md 하나만 받기
curl -fsSL https://raw.githubusercontent.com/VoltAgent/awesome-design-md/main/design-md/linear.app/DESIGN.md -o DESIGN.md
```

## 왜 추적하는가

- 디자인 시스템을 `DESIGN.md`로 정리할 때 참고 형식으로 쓰고, 개인 프로젝트 UI의 출발점으로 쓴다. 어느 에이전트든 읽는 평문 마크다운이다.
