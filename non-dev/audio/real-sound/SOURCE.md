# real-sound

## 출처

- 원본: <https://github.com/Leonxlnx/earshot/tree/7a7f7c5c70d4a763a1eca4b3666af7c77e313f97/skills/real-sound>
- 가져온 커밋: `7a7f7c5c70d4a763a1eca4b3666af7c77e313f97`
- 가져온 날짜: 2026-12-02
- 라이선스: MIT (`Copyright (c) 2026 Leon Lin`) — 전문: [`_licenses/Leonxlnx-earshot.LICENSE`](../../../_licenses/Leonxlnx-earshot.LICENSE)
- 원본 수정 여부: 없음 (이 `SOURCE.md`만 추가)

## 용도

- 언제 쓰는가: Remotion·three.js·GSAP 등 코드로 만든 런칭 영상·제품 소개·UI 워크스루·로고 스팅에 실제 녹음 기반 사운드트랙(SFX·foley·환경음·음악)을 입힐 때
- 어떤 부분에 도움이 되는가: 화면 cue 프레임 추출 → 브리프 → 소싱(Freesound/Mixkit 등, 라이선스 검사) → 음악 편집 → JSON 사운드 디자인 → 결정적 믹서 렌더 → 측정 QA → 5관점 비평 → 마스터링·크레딧·mux까지 멀티에이전트 절차. 서브에이전트 프롬프트 템플릿 포함

## 메모

- `scripts/*.py`는 numpy·scipy·soundfile과 `earshot` 패키지가 설치된 Python 하나(`{{PY}}`)로 실행한다. ffmpeg/ffprobe 필요. `audit.py`는 라이선스 확인을 위해 출처 페이지를 HTTP로 가져온다.
- SKILL.md가 earshot 원본 레포의 `docs/launch-video-sound.md`(런칭 영상 레퍼런스 프로필)를 참조하는데, 이 문서는 skill 폴더 밖이라 포함하지 않았다. 필요하면 원본 레포에서 본다.
- 무겁다 (SKILL.md 199줄 + references 5개 + scripts 10개 + 프롬프트 템플릿 9개). 간단한 효과음 하나면 [earshot](../earshot/)이 맞다.
