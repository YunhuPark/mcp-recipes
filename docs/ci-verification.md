# 외부 게시 없이 회귀 검사

기존 PR #3은 병합됐지만 PR 커밋에 원격 체크가 없고 CI 실행 기록도 없었다.
`.github/workflows/test.yml`에서 기존 운영 도구 테스트와 채점 회귀를 별도로 실행한다.

```sh
python -m pip install Pillow==12.3.0
python -m unittest discover -s scripts -p 'test_*.py' -v
python -m unittest discover -s validation-data/meetings2 -p test_score.py -v
```

운영 도구 테스트는 임시 파일과 가짜 통신을 사용한다. 실제 게시·토큰 발급 명령을
직접 실행하지 않으며 CI에도 외부 계정 비밀값을 전달하지 않는다.
`validation-data/meetings2`는 일반 scripts 검색에 포함되지 않으므로 별도 실행한다.

이미지 테스트에는 Pillow와 한글 글꼴이 필요하다. Linux CI는 Ubuntu의 fonts-nanum을
설치하고 기존 `CARD_FONT_DIR` 설정을 통해 임시 폴더에서 사용한다.
Windows 글꼴 파일을 저장소에 복사하지 않는다. 글꼴이 달라 픽셀 단위 동일성을
보장하지는 않으며 기존 크기·줄바꿈·파일/본문 처리 검사를 실행한다.

이번 변경은 검증 설정에 한정한다. 실제 게시·운영 기록·본문·채점 기준은 변경하지 않는다.
통과 증거는 후속 PR 커밋에 연결되며 과거 PR #3 자체의 체크로 소급하지 않는다.
