# JIT Sans 0.1.0 설치와 사용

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

라틴 문자 전용입니다. 악센트는 완성형 문자를 쓰세요. 한글·한자·일본어는 다른 글꼴로 표시됩니다. 배포 시 OFL.txt를 동봉하세요.

## English

Install one desktop format only. Select all six TTFs in Windows Explorer and choose Install, use Font Book on macOS, or copy the TTFs to ~/.local/share/fonts/ and run fc-cache -f on Linux. For the web, keep the CSS next to the fonts directory and include the stylesheet as shown above. Use precomposed Latin accents. Include OFL.txt with redistribution.
