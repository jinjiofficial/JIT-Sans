# JIT Sans v0.1.0 · 인계 기록

## 완료

- [x] 2026-12-27 프로젝트 환경과 로컬 Git 저장소를 만들었습니다.
- [x] Regular의 영문과 숫자를 먼저 그려 실제 폰트로 검토한 뒤 문장부호와 악센트를 추가했습니다.
- [x] 굵기별 곡선·접합부·자폭과 여백을 보정하고 TTF, CFF OTF, WOFF2 18개를 만들었습니다.
- [x] 글꼴 헤더의 UPM을 1200으로 명시하고 자동 회귀 검사를 추가했습니다.
- [x] OTS와 HarfBuzz, 윤곽선·간격 검사, Windows GDI, Chrome, FontBakery를 실행했습니다. 세부 결과는 QA.md에 있습니다.
- [x] UFO3 내보내기, 실제 글꼴로 만든 견본, 웹사이트와 설치 ZIP을 재생성하고 별도 가상환경에서 동일 결과를 확인했습니다.
- [x] GitHub Actions 빌드, 태그 릴리스 및 Pages 워크플로를 작성했습니다. 로컬에서 YAML 구문과 빌드 스크립트를 확인했습니다.

## 공개 배포

- [x] [GitHub 저장소](https://github.com/jinjiofficial/JIT-Sans)에 개발 커밋 9개와 v0.1.0 태그를 푸시했습니다. 태그 대상은 c5ec98f입니다.
- [x] [Windows 빌드와 Pages 배포](https://github.com/jinjiofficial/JIT-Sans/actions/runs/52087652887)가 성공했습니다. [홈페이지](https://jinjiofficial.github.io/JIT-Sans/)에서 여섯 WOFF2의 체크섬을 확인했습니다.
- [x] 태그 전용 워크플로는 별도 실행되지 않아 [릴리스](https://github.com/jinjiofficial/JIT-Sans/releases/tag/v0.1.0)를 GitHub API로 게시했습니다. 첨부 파일 22개를 로컬과 대조했습니다.
- [x] 최초 Pages 빌드의 설치 설명서 줄바꿈 차이를 발견해 원본 ZIP의 INSTALL.md를 복원하고 Git의 자동 줄바꿈 변환을 비활성화했습니다.

## 가변판 0.2.0 · Variable 탭

- [x] 정적 여섯 굵기의 127개 비호환 글리프를 포함한 전체 윤곽의 순서와 분할을 맞추고 TTF·WOFF2를 생성했습니다.
- [x] [검사 기록 및 재현 절차](variable/README.md)와 [실시간 견본](variable/index.html)을 추가했습니다. 두 번째 가상환경에서 배포 ZIP을 재현했습니다.
- [x] 공식 사이트의 Variable 탭과 자동 재생, 직접 조절, 동작 줄이기 설정을 구현했습니다. 기존 정적 배포와 v0.1.0 태그는 유지합니다.
- [ ] macOS·Linux 설치와 Safari·Firefox 렌더링을 확인하고, 작은 화면의 힌팅과 확장 문자 커닝을 추가 검토하세요.
