# modern-web-guidance

## 출처

- 원본: <https://github.com/GoogleChrome/modern-web-guidance/tree/583b65a74d801452949eee62242c1e432b804b1e/skills/modern-web-guidance> (배포 레포. 소스 레포는 GoogleChrome/modern-web-guidance-src)
- 가져온 커밋: `583b65a74d801452949eee62242c1e432b804b1e`
- 가져온 날짜: 2026-12-08 (최초 가져옴 후 원본 갱신 반영)
- 라이선스: Apache-2.0 (Google, Chrome·Edge·Firefox·MDN 팀 공동 관리) — 전문: [`_licenses/GoogleChrome-modern-web-guidance.LICENSE`](../../../_licenses/GoogleChrome-modern-web-guidance.LICENSE). 원본에 NOTICE 파일 없음
- 원본 수정 여부: 없음 (이 `SOURCE.md`만 추가). `guides/` 가이드 원문 214개도 원본 그대로 포함

## 용도

- 언제 쓰는가: HTML·CSS·클라이언트 JS 작업(모달, 폼, 다크 모드, 애니메이션, 접근성, CWV 등)을 시작하기 전에 최신 브라우저 기능 기준 가이드를 찾아볼 때
- 어떤 부분에 도움이 되는가: 학습 데이터에 남은 오래된 패턴 대신 최신 웹 플랫폼 기능과 브라우저 지원·대체 구현을 따르게 함. `legacy-scan`으로 기존 코드의 오래된 패턴 점검

## 메모

- 실제 가이드 검색·조회는 `npx -y modern-web-guidance@latest` CLI가 한다. 실행할 때마다 네트워크 필요.
- 2026-12-01 테스트 (CLI 1.0.3, kartell): `search` 약 2초에 관련 가이드 10개, `retrieve` 결과에 구현·금지 규칙·브라우저 지원·Safari 대체 코드 포함. `legacy-scan`은 21개 파일에서 1건 지적. 단, 함께 나온 판단 기준상 버릴 수도 있는 지적이라 그대로 적용하면 안 되고 기준과 대조해야 함.
- `legacy-scan`은 전체 가이드의 약 20%만 검사한다 (CLI가 직접 밝힘).
