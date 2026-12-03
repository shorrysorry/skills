# grill-me

## 출처

- 원본: <https://github.com/mattpocock/skills/tree/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/grill-me>
- 가져온 커밋: `fe3b143d813e0d9f0b22531e4e4c5f239745d643`
- 가져온 날짜: 2026-12-03
- 라이선스: MIT (`Copyright (c) 2026 Matt Pocock`) — 전문: [`_licenses/mattpocock-skills.LICENSE`](../../../_licenses/mattpocock-skills.LICENSE)
- 원본 수정 여부: 없음 (이 `SOURCE.md`만 추가)
- 소개 페이지: <https://www.aihero.dev/skills-grill-me>

## 용도

- 언제 쓰는가: 아직 막연한 아이디어(기능, 제품 방향, 업무 결정, 글)를 실행에 옮기기 전에, 질문 인터뷰로 결정 사항을 확정하고 싶을 때. 코드·레포가 없어도 된다
- 어떤 부분에 도움이 되는가:

## 메모

- **본문은 `grilling` skill을 호출하는 한 줄뿐이다.** 반드시 [grilling](../grilling/)과 함께 설치한다.
- `disable-model-invocation: true` — 에이전트가 스스로 고르지 않고 사용자가 `/grill-me`로만 시작한다. `agents/openai.yaml`은 Codex용 표시·정책 설정.
- 원본 소개 페이지의 사용 팁: 새 대화에서 시작하고, plan mode는 끈다(계획을 서둘러 만들려 함). "동의, 동의"만 하면 에이전트가 쓴 계획에 고개만 끄덕인 결과가 되므로, 범위를 직접 조정하고 모르면 모른다고 답한다. 화면 느낌처럼 말로 답할 수 없는 질문이 나오면 멈추고 프로토타입부터 만든다.
- 비슷한 skill: [brainstorming](../brainstorming/)(obra, 한 번에 질문 하나 + 설계 문서 작성)과 달리 파일을 남기지 않고, 답할 수 있는 질문을 한 라운드에 모두 묻고 각 질문에 추천 답을 붙인다. 코드베이스를 읽고 GLOSSARY·ADR로 기록까지 하는 변형은 원본의 `grill-with-docs`(미수집).
