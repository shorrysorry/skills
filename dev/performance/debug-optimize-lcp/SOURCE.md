# debug-optimize-lcp

## 출처

- 원본: <https://github.com/ChromeDevTools/chrome-devtools-mcp/tree/b4a7e6b4986e5820532a423dbc5dd14f363a1612/skills/debug-optimize-lcp>
- 가져온 커밋: `b4a7e6b4986e5820532a423dbc5dd14f363a1612`
- 가져온 날짜: 2026-12-01
- 라이선스: Apache-2.0 (Google) — 전문: [`_licenses/ChromeDevTools-chrome-devtools-mcp.LICENSE`](../../../_licenses/ChromeDevTools-chrome-devtools-mcp.LICENSE). 원본에 NOTICE 파일 없음
- 원본 수정 여부: 없음 (이 `SOURCE.md`만 추가)

## 용도

- 언제 쓰는가: 페이지 LCP가 느린 원인을 찾고 개선할 때
- 어떤 부분에 도움이 되는가: 성능 기록으로 LCP를 단계별(서버 응답·리소스 로딩·렌더링 대기)로 나눠 병목을 특정하고 개선 후 재측정

## 메모

- chrome-devtools MCP 서버 또는 `chrome-devtools` CLI(`npm i -g chrome-devtools-mcp`)가 있어야 동작한다. skill 파일만으로는 동작하지 않는다.
- 기본으로 Google에 사용 통계를 보낸다. 원치 않으면 `--no-usage-statistics`로 실행.
- 2026-12-01 테스트 (chrome-devtools-mcp 1.14.0 CLI, headless, kartell 뼈대 화면): 성능 기록에서 LCP 34ms를 서버 응답 2ms·렌더링 대기 32ms로 분해, CLS 0, 렌더링 차단 요청 등 추가 분석 항목 제시. 화면이 빈 뼈대라 점수가 높은 것은 당연하며, 실제 문제 탐지 능력은 화면이 생긴 뒤 다시 확인 필요.
