# JIT Sans 0.2.0 설치와 사용

한 컴퓨터에는 TTF 또는 OTF 한 형식만 설치하세요. 두 형식은 패밀리와 스타일 이름을 공유합니다. 이미 설치된 버전을 업데이트할 때는 이전 버전을 제거한 뒤 작업 중인 앱을 다시 여세요.

- Windows에서는 ZIP을 압축 해제한 후 fonts 폴더에서 여섯 TTF를 선택하고 마우스 오른쪽 버튼을 눌러 설치합니다. 일부 기존 프로그램에서는 Light, Medium, SemiBold, Black이 별도 패밀리로 표시됩니다.
- macOS에서는 서체 관리자에서 여섯 TTF 또는 여섯 OTF를 추가합니다.
- Linux에서는 여섯 TTF를 ~/.local/share/fonts/JIT-Sans/ 아래에 복사하고 fc-cache -f 명령을 실행합니다.
- 웹에서는 jit-sans.css와 fonts 폴더의 상대 경로를 유지하고 WOFF2 파일을 함께 호스팅하세요. 저장소를 사용하는 경우 두 항목이 모두 docs 안에 있습니다.

```html
<link rel="stylesheet" href="./jit-sans.css">
<style>
  body { font-family: "JIT Sans", sans-serif; font-weight: 400; line-height: 1.5; }
  h1 { font-weight: 700; }
  .metric { font-variant-numeric: tabular-nums; }
</style>
```

기본 숫자는 비례폭입니다. OpenType tnum을 켜면 열별 숫자 정렬이 가능합니다. kern은 지원 앱에서 기본으로 적용됩니다. 본문은 16px 이상 Regular 또는 Medium부터 확인하고, Light와 Black은 큰 제목에서 먼저 시험하세요.

전체판은 현대 한글 11,172자와 조합형·호환 자모, ₩을 지원합니다. 악센트는 완성형 문자를 쓰세요. 옛한글·한자·가나는 포함하지 않습니다.

- 가변판은 variable/JITSans-Variable.ttf를 설치합니다. 웹에서는 variable/jit-variable.css를 연결하고 JIT Sans Variable 패밀리로 300–900을 지정합니다. 기존 영문 가변판도 버전이 0.2.0이므로 교체 후 한글을 확인하세요.
- 웹에서 영문만 쓰는 페이지의 전송량을 줄이려면 전체판의 jit-split.css를 사용하고 latin과 fonts 폴더를 모두 유지하세요.
- 영문 전용 ZIP은 latin 폴더에 정적 18파일과 루트에 jit-latin.css를 제공합니다. 전체판과 같은 이름을 쓰므로 한 종류만 설치하세요. 전체판 사용자는 전체판의 fonts 폴더에서 설치하세요.

 배포 시 OFL.txt를 동봉하세요.

## English

Install one desktop format only. For Latin only, use latin/ and jit-latin.css. For the full family, use fonts/ and jit-sans.css or variable/ for weights 300–900. Select all six static TTFs in Windows Explorer and choose Install, use Font Book on macOS, or copy the TTFs to ~/.local/share/fonts/ and run fc-cache -f on Linux. For the web, keep the CSS next to the fonts directory and include the stylesheet as shown above. Use precomposed Latin accents. Include OFL.txt with redistribution.
