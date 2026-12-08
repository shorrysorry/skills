# knowledge-work-productivity

## 출처

- 원본: <https://github.com/anthropics/knowledge-work-plugins/tree/93a4bd1e3f6d2fcdb8a826e036fe4a2c2fa006c6/productivity>
- 가져온 커밋: `93a4bd1e3f6d2fcdb8a826e036fe4a2c2fa006c6`
- 가져온 날짜: 2026-12-08
- 라이선스: Apache-2.0 — 전문: 이 폴더의 [`LICENSE`](LICENSE)
- 원본 수정 여부: 없음 (이 `SOURCE.md`만 추가)

## 용도

- 언제 쓰는가: `TASKS.md` 할 일 목록 + 메모리 + 대시보드로 개인 업무를 관리 (`start`로 초기화, `update`로 갱신)
- 어떤 부분에 도움이 되는가:

## 메모

- `start`·`update`·`task-management`·`memory-management` 4개 skill과 공용 `skills/dashboard.html`, `CONNECTORS.md`가 서로 참조하는 플러그인 구조라 `productivity/` 폴더 전체를 한 묶음으로 가져왔다.
- Anthropic의 Claude Cowork용 플러그인이라 `${CLAUDE_PLUGIN_ROOT}`, Cowork VM 같은 Claude 전용 표현이 있다. 다른 에이전트에서는 `dashboard.html` 경로를 이 폴더 기준으로 바꿔 읽으면 된다.
