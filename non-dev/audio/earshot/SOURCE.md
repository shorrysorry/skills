# earshot

## 출처

- 원본: <https://github.com/Leonxlnx/earshot/tree/7a7f7c5c70d4a763a1eca4b3666af7c77e313f97/skills/earshot>
- 가져온 커밋: `7a7f7c5c70d4a763a1eca4b3666af7c77e313f97`
- 가져온 날짜: 2026-12-02
- 라이선스: MIT (`Copyright (c) 2026 Leon Lin`) — 전문: [`_licenses/Leonxlnx-earshot.LICENSE`](../../../_licenses/Leonxlnx-earshot.LICENSE)
- 원본 수정 여부: 없음 (이 `SOURCE.md`만 추가)

## 용도

- 언제 쓰는가: 앱·게임·웹·애니메이션·영상에 효과음(UI 탭/토글/성공/에러, 발소리·문 등 foley, 환경음, 8-bit 등)이 필요한데 녹음 파일이 없을 때. 또는 들을 수 없는 에이전트가 오디오를 고르고·비교하고·검증해야 할 때
- 어떤 부분에 도움이 되는가: 문장으로 요청하면 922개 디자인 카탈로그에서 골라 새 테이크를 렌더(`earshot make`), 없는 소리는 녹음 부품을 레시피로 조립(`earshot build`), 리스닝 모델로 설명·매칭·실녹음 여부 판정

## 메모

- **이 skill은 사용 설명서이고 실제 기능은 `earshot` Python CLI에 있다.** 먼저 설치해야 동작한다 (Python 3.10+, CPU 전용):
  - `pip install "earshot @ git+https://github.com/Leonxlnx/earshot"` — 소리 만들기 (모델 다운로드 없음, 약 350MB)
  - `pip install "earshot[listen,mcp] @ git+https://github.com/Leonxlnx/earshot"` — 듣기(CLAP·AST 모델 약 1.1GB 다운로드) + MCP 서버
  - PyPI의 `earshot`은 다른 프로젝트이므로 반드시 GitHub에서 설치. ogg/mp3 출력·영상 읽기에는 ffmpeg 필요
- 원본 레포의 `skills/earshot/`만 가져왔다. 원본 루트의 Claude Code 플러그인(`.claude-plugin/`, `commands/make.md`·`make-set.md`)과 MCP 서버(`earshot/mcp_server.py`)는 패키지 본체라 포함하지 않았다.
- 같은 레포의 [real-sound](../real-sound/)와 짝: earshot은 소리를 코드로 생성·청취, real-sound는 실제 라이선스 녹음으로 영상 사운드트랙 제작.
