# JIT Sans Variable 0.2.0

JIT STUDIO · GEOMETRY. CLARITY. SIX.

한 파일에서 굵기 300–900을 연속으로 지정할 수 있습니다. 기본값은 Regular 400입니다. Light 300, Regular 400, Medium 500, SemiBold 600, Bold 700, Black 900을 이름 있는 인스턴스로 등록했습니다.

## 설치 및 사용

- **데스크톱**에서 JITSans-Variable.ttf를 설치한 후 앱에서 JIT Sans Variable을 찾으세요. 기존 JIT Sans와 함께 설치할 수 있도록 패밀리 이름을 구분했습니다. 임의 굵기를 조절하려면 앱에서 가변 글꼴을 지원해야 합니다.
- **웹**에서는 jit-variable.css와 JITSans-Variable.woff2를 같은 폴더에 두고 스타일시트를 연결합니다.
- **견본**은 압축을 풀고 index.html을 열면 됩니다. 슬라이더는 1씩 움직이고 굵기가 자동으로 순환합니다. Pause 또는 슬라이더로 멈추고 Animate로 다시 시작합니다. 시스템의 동작 줄이기가 켜져 있으면 수동으로 시작합니다. 비교 행을 누르면 그 굵기로 전환합니다.

```html
<link rel="stylesheet" href="./jit-variable.css">
<style>
  .headline { font-family: "JIT Sans Variable", sans-serif; font-weight: 647; }
  .digits { font-family: "JIT Sans Variable", sans-serif; font-variant-numeric: tabular-nums; }
</style>
```

기존 영문·Latin-1 중심의 225개 코드 포인트와 총 236개 글리프, 커닝과 고정폭 숫자를 유지했습니다. 한글, 한자, 일본어, 이탤릭체, 너비 축은 포함하지 않습니다. OFL.txt를 함께 배포하세요.

## 설계와 검증

기존 여섯 굵기의 윤곽을 비교해 순서와 시작점을 맞췄습니다. 직접 대응되지 않는 곡선은 공통 분할을 사용해 2차 베지어로 근사했습니다. Light의 K·Æ 접합부와 ¤ 내부 공간을 다듬고 일부 굵기의 þ 윗획을 복구했습니다. 모든 글리프의 어드밴스 폭은 여섯 기준 굵기에서 정적 버전과 일치하지만 벡터 좌표가 완전히 같지는 않습니다.

- TTF와 WOFF2 모두 OpenType Sanitizer 통과. 압축을 푼 두 파일의 윤곽, 가변 데이터와 레이아웃 테이블을 비교했습니다.
- 정수 굵기 601개에서 HarfBuzz 커닝 13쌍과 tnum을 확인했습니다. 실제 gvar 변위와 avar 매핑을 사용해 2차 곡선당 12구간으로 근사한 윤곽 검사에서 방향 오류나 교차가 검출되지 않았습니다. 소수 굵기 전부를 검사한 것은 아닙니다.
- Windows GDI에 프로세스 전용으로 임시 등록하고 기본 굵기를 확인했습니다. Chrome의 320·390·1440px 화면에서 WOFF2를 시험했고 11개 굵기에서 H6의 렌더링 면적 증가를 확인했습니다. macOS, Linux, Firefox, Safari 및 개별 디자인 앱은 미검증입니다.
- TTF의 FontBakery Universal 검사에서 PASS 97, FAIL 0, WARN 2, INFO 3, SKIP 25입니다. 1200 UPM과 소프트 하이픈에 대한 경고를 유지했습니다.

## 재빌드

저장소 루트에서 requirements.txt 설치 후 아래 명령을 실행합니다. 원본은 src/design.py 및 build.py입니다. 정적 여섯 파일을 만든 후 variable.py에서 보간용 마스터를 메모리에 구성합니다. 기존 정적 파일을 수정하지 않습니다.

```text
python build.py
python variable.py
python scripts/check_variable.py
python scripts/variable_specimen.py
python scripts/windows.py --variable
python scripts/package_variable.py
python scripts/proof_variable.py
```

Windows 검사는 Windows 전용이고 브라우저 검사에는 Chrome이 필요합니다. [공식 Variable 탭](https://jinjiofficial.github.io/JIT-Sans/variable/)에서 사용할 수 있습니다.
