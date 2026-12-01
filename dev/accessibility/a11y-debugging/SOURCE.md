# a11y-debugging

## 출처

- 원본: <https://github.com/ChromeDevTools/chrome-devtools-mcp/tree/b4a7e6b4986e5820532a423dbc5dd14f363a1612/skills/a11y-debugging>
- 가져온 커밋: `b4a7e6b4986e5820532a423dbc5dd14f363a1612`
- 가져온 날짜: 2026-12-01
- 라이선스: Apache-2.0 (Google) — 전문: [`_licenses/ChromeDevTools-chrome-devtools-mcp.LICENSE`](../../../_licenses/ChromeDevTools-chrome-devtools-mcp.LICENSE). 원본에 NOTICE 파일 없음
- 원본 수정 여부: 없음 (이 `SOURCE.md`만 추가)

## 용도

- 언제 쓰는가: Lighthouse 접근성 감사, 접근성 트리·포커스·키보드·색 대비 점검을 실제 브라우저에서 할 때
- 어떤 부분에 도움이 되는가: 감사 결과 보고서에서 실패 항목만 추려 원인 요소를 찾는 순서를 안내

## 메모

- chrome-devtools MCP 서버 또는 `chrome-devtools` CLI(`npm i -g chrome-devtools-mcp`)가 있어야 동작한다. skill 파일만으로는 동작하지 않는다.
- 기본으로 Google에 사용 통계를 보낸다. 원치 않으면 `--no-usage-statistics`로 실행.
- 2026-12-01 테스트 (chrome-devtools-mcp 1.14.0 CLI, headless, kartell 뼈대 화면): 모바일 Lighthouse 감사 약 4초, 접근성·권장사항·SEO 100점, 48개 통과·0 실패, 보고서 JSON·HTML 저장. 화면이 빈 뼈대라 점수가 높은 것은 당연하며, 실제 문제 탐지 능력은 화면이 생긴 뒤 다시 확인 필요.
