# i-have-adhd

## 출처

- 원본: <https://github.com/ayghri/i-have-adhd/tree/cac5dd3efd9edbc241056c5059e0d7cf6da89311/skills/i-have-adhd>
- 가져온 커밋: `cac5dd3efd9edbc241056c5059e0d7cf6da89311`
- 가져온 날짜: 2026-12-08 (최초 가져옴 후 원본 갱신 반영)
- 라이선스: MIT (`Copyright (c) 2026 Ayoub Ghriss`) — 전문: [`_licenses/ayghri-i-have-adhd.LICENSE`](../../../_licenses/ayghri-i-have-adhd.LICENSE)
- 원본 수정 여부: 없음 (이 `SOURCE.md`만 추가). `agents/`의 Codex(`openai.yaml`)·Gemini(`gemini.toml`) 설정도 원본 그대로 포함

## 용도

- 언제 쓰는가: 에이전트 답변을 "다음 행동 먼저, 단계는 번호, 서두·맺음말 없음" 형태로 바꾸고 싶을 때. `/i-have-adhd`로 켜고 "stop adhd mode"로 끈다
- 어떤 부분에 도움이 되는가: 긴 작업에서 진행 상태 재확인, 구체적인 소요 시간, 곁가지 억제, 완료 결과를 눈에 보이게 정리

## 메모

- `disable-model-invocation: true`라 자동으로 켜지지 않고 직접 호출해야 한다.
- 원본 레포의 나머지(플러그인 설정, 훅, 평가 스크립트, 번역 README)는 이 skill 동작에 필요 없어 가져오지 않았다.
