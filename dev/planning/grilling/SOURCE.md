# grilling

## 출처

- 원본: <https://github.com/mattpocock/skills/tree/b2fb44151ea2afdfc7a15b5928eff495285e2dc4/skills/productivity/grilling>
- 가져온 커밋: `b2fb44151ea2afdfc7a15b5928eff495285e2dc4`
- 가져온 날짜: 2026-12-08 (최초 가져옴 후 원본 갱신 반영)
- 라이선스: MIT (`Copyright (c) 2026 Matt Pocock`) — 전문: [`_licenses/mattpocock-skills.LICENSE`](../../../_licenses/mattpocock-skills.LICENSE)
- 원본 수정 여부: 없음 (이 `SOURCE.md`만 추가)

## 용도

- 언제 쓰는가: 계획·결정·아이디어를 질문으로 검증받고 싶을 때. "grill" 계열 표현에 자동으로 붙고, [grill-me](../grill-me/)가 이 skill을 호출한다
- 어떤 부분에 도움이 되는가: 결정 사항을 트리로 보고, 지금 답할 수 있는 질문(전제가 이미 정해진 것)을 한 라운드에 모아 번호를 붙여 묻는다. 각 질문에 추천 답을 달고 "예"면 추천을 받아들이게 질문을 쓴다. 사실 확인은 사용자에게 묻지 않고 서브에이전트로 직접 찾고, 결정만 사용자에게 맡긴다

## 메모

- 파일을 쓰지 않는다 (stateless). 결과는 정리된 합의뿐이다.
- 끝나는 조건: 남은 질문이 없고 사용자가 합의를 확인할 때. 확인 전에는 실행하지 않는다.
- 서브에이전트(Agent/Task 도구)가 없는 환경에서는 사실 확인을 직접 하게 된다.
- 2026-12-08 원본 갱신: 서브에이전트가 탐색하는 동안에는 질문을 멈추도록 바뀜 (#1553)
