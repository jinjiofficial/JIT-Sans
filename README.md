# JIT Sans

[Variable v0.2.0](https://jinjiofficial.github.io/JIT-Sans/variable/) · [가변 글꼴 설치와 빌드](variable/README.md) · [Variable ZIP](https://jinjiofficial.github.io/JIT-Sans/variable/JIT-Sans-Variable-0.2.0.zip)

## 한국어

[한국어 사이트](https://jinjiofficial.github.io/JIT-Sans/ko/) · [한글 가변 글꼴](https://jinjiofficial.github.io/JIT-Sans/ko/variable/) · [한영 전체판 ZIP](https://jinjiofficial.github.io/JIT-Sans/ko/JIT-Sans-0.2.0.zip)

한국어판은 별도의 정적 사이트입니다. 한글 11,172음절을 포함한 정적 여섯 굵기와 가변 글꼴을 제공합니다. [설계 및 지원 범위](docs/ko/KOREAN.md)를 참고하세요.

## Static v0.1.0

**GEOMETRY. CLARITY. SIX.**

JIT STUDIO의 영문 기하학 산세리프입니다. 대문자 J의 짧은 아랫부분, I의 가로획 두 개, 수평으로 끝나는 S가 중심을 잡습니다. 본문용 소문자는 한 층 구조의 a와 g를 쓰고 숫자 0에는 점을 넣었습니다.

![JIT Sans](specimens/JIT-Sans.png)

[공식 홈페이지](https://jinjiofficial.github.io/JIT-Sans/) · [GitHub Release](https://github.com/jinjiofficial/JIT-Sans/releases/tag/v0.1.0)

## 사용하기

- [글꼴 18개와 CSS, 설치 가이드, 라이선스가 들어 있는 ZIP](docs/JIT-Sans-0.1.0.zip)
- [한국어 설치 안내](INSTALL.md) · [개별 파일](docs/fonts) · [SHA-256](docs/SHA256SUMS.txt)
- [전체 문자표](specimens/Glyphs-Regular.png) · [커닝 및 판독성 견본](specimens/Proof.png) · [검사 결과](QA.md)

압축을 푼 뒤 docs/index.html을 브라우저에서 열면 로컬 글꼴을 시험할 수 있습니다. 웹 서버에서는 docs 폴더를 루트로 지정합니다. 외부 폰트나 네트워크 연결 없이 동작합니다.

## 굵기와 범위

Light 300 · Regular 400 · Medium 500 · SemiBold 600 · Bold 700 · Black 900. 각 굵기에 TTF, CFF 기반 OTF, TrueType 기반 WOFF2가 있습니다. 숫자는 기본 비례폭이며 tnum으로 고정폭 전환이 가능합니다.

출력 가능한 ASCII, Latin-1의 U+00A0–00FF, 추가 부호 등 225개 코드 포인트를 매핑했습니다. [사양](FONT_SPEC.md)에서 범위를 확인하세요. 이 릴리스는 정적 정자체입니다. CJK 및 결합 악센트 글리프는 없습니다.

## 개발

Python 3.14 환경에서 아래 순서로 실행합니다. Windows PowerShell 기준이며 다른 플랫폼에서는 가상환경의 Python 경로를 바꾸세요.

```powershell
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python build.py
.venv/Scripts/python scripts/check.py
.venv/Scripts/python scripts/pairs.py
.venv/Scripts/python scripts/export_ufo.py
.venv/Scripts/python scripts/assets.py
.venv/Scripts/python scripts/windows.py
.venv/Scripts/python scripts/web_test.py
```

windows.py는 Windows에서만 사용합니다. web_test.py는 설치된 Chrome과 임시 localhost 서버를 사용합니다. 빌드 원본은 [src/design.py](src/design.py)와 [build.py](build.py)입니다. [sources](sources)는 편집용 UFO3 내보내기 파일입니다. 내보내기 스크립트는 원본에서 다시 생성하므로 편집한 UFO는 따로 저장하세요.

[진행 상황](PROGRESS.md) · [기여 안내](CONTRIBUTING.md) · [변경 기록](CHANGELOG.md) · [개발 도구](TOOLS.md)

Copyright (c) 2026 JIT STUDIO. [SIL Open Font License 1.1](OFL.txt).
