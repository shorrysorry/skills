# last30days-skill (추적 전용)

## 출처

- 원본: <https://github.com/mvanhorn/last30days-skill/tree/7b4eb89f74979945734c6c8601ef25f78e5ce476/skills/last30days>
- 마지막 확인 커밋: `7b4eb89f74979945734c6c8601ef25f78e5ce476`
- 마지막 확인 날짜: 2026-12-08
- 라이선스: MIT (`Copyright (c) 2026 Matt Van Horn`)
- 사본: 없음 — skill 폴더가 209개 파일·약 20MB이고 Python 실행 환경·설정 마법사(일부 소스는 API 키)가 필요해, 사본만으로는 바로 쓸 수 없다.

## 무엇인가

- Reddit·HN·GitHub·Polymarket·X·YouTube 등에서 최근 30일 반응을 추천수·조회수 등으로 점수화해 주제를 조사하는 skill.

## 쓸 때 (설치)

```bash
# Codex·Cursor·Gemini CLI 등 Agent Skills 호스트 공통 (-g: 사용자 전역)
npx skills add mvanhorn/last30days-skill -g
# Claude Code (marketplace 자동 업데이트)
/plugin marketplace add mvanhorn/last30days-skill
/plugin install last30days
```

## 왜 추적하는가

- "요즘 뭐가 뜨나" 같은 트렌드·평판 조사를 skill 한 번으로 처리. 50개 이상 에이전트 호스트 지원.
