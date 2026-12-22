# codex.jisong.dev

Static distribution site for **코니춘: Codex, 니 이름은 이제부터 춘식이여**.

이 저장소는 이제 배포 사이트와 책 제작 소스를 함께 관리합니다.

## Repository layout

- `index.html`, `styles.css`, `site.js`: 방문자 언어 자동 감지와 한국어/영어 전환을 포함한 공개 배포 사이트
- `assets/`: 사이트 표지 이미지
- `downloads/CNCbook.pdf`, `downloads/CNCbook.en.pdf`: 사이트에서 내려받는 한국어/영어 PDF
- `book/`: CNCbook 원천 원고, 변환 파이프라인, 브런치 원고, 출력물

`book/`은 기존 `CNCbook` 저장소의 살아있는 원천만 흡수한 영역입니다. 오래된 타 프로젝트 산출물과 Git 기록 캐시는 포함하지 않습니다.

## Book pipeline

```bash
cd book
python3 00_management/scripts/build_cncbook.py check
python3 00_management/scripts/build_cncbook.py build
bash 00_management/scripts/build_cncbook_outputs.sh
bash 00_management/scripts/build_cncbook_outputs.sh --english
```

영문판은 Codex로 번역한 21개 장을 `book/cnc_book_manuscript_en/`에서 관리하며,
`build_cncbook_en.py`가 영문 통합 원고를 조립합니다. 빌드한 영문 PDF는
`downloads/CNCbook.en.pdf`로 복사합니다.

한국어 공개 PDF는 2026년 12월 22일부터 [bookframe](https://github.com/jsbang01357/bookframe)으로
조판합니다. 설정은 `book/book.json`입니다. 위 스크립트가 만드는 `book/output/CNCbook.pdf`는
이전 조판이므로 `downloads/CNCbook.pdf`에 덮어쓰지 않습니다.

```bash
bookframe build book -o downloads/CNCbook.pdf
```

## Local preview

```bash
python3 -m http.server 4174
```

## Deployment

- 공개 도메인: `codex.jisong.dev`
- 호스팅: Cloudflare Worker 정적 자산 `codex-jisong-dev` (`wrangler.jsonc`)
- 저장소: `jsbang01357/codex.jisong.dev` (`main`)
- 배포 방식: Wrangler로 정적 산출물 수동 업로드
- 공개 PDF: `downloads/CNCbook.pdf`, `downloads/CNCbook.en.pdf`
- 공개 표지: `assets/cncbook-cover.jpg`
- 책 원천과 생성 원고: `book/`

정확한 스테이징, 배포, 검증 명령은 `DEPLOYMENT.md`를 참고합니다.
