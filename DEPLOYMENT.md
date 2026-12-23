# codex.jisong.dev deployment

## 현재 배포 구조

- 저장소: `https://github.com/jsbang01357/codex.jisong.dev`
- 기준 브랜치: `main`
- Cloudflare Worker(정적 자산): `codex-jisong-dev` · 설정 `wrangler.jsonc`
- workers.dev URL: `https://codex-jisong-dev.jsbang01357.workers.dev`
- 커스텀 도메인: `codex.jisong.dev`

이 Worker는 Git과 연결되어 있지 않습니다. `main` 푸시는 원천 저장소만 갱신하며 사이트를 자동 배포하지 않습니다.

## 정적 배포 산출물

공개 사이트 파일만 배포합니다. `book/` 전체를 업로드하지 않습니다.

```bash
mkdir -p tmp/site-dist/assets tmp/site-dist/downloads
cp index.html styles.css site.js booksite.js .nojekyll tmp/site-dist/
cp assets/cncbook-cover.jpg assets/favicon.png assets/cover.webp assets/jisong.webp assets/booksite-sans.woff2 assets/booksite-sans-LICENSE.txt tmp/site-dist/assets/
cp downloads/CNCbook.pdf downloads/CNCbook.en.pdf tmp/site-dist/downloads/
```

Cloudflare 정적 자산은 개별 파일을 최대 25MiB까지 받습니다. 배포 전에 한국어·영어 PDF를 모두 이 제한 아래로 유지합니다.

## 배포

```bash
wrangler deploy
```

`codex.jisong.dev` 커스텀 도메인은 `wrangler.jsonc`의 routes로 연결됩니다.

## 검증

```bash
curl -I https://codex.jisong.dev/
curl -I https://codex.jisong.dev/downloads/CNCbook.pdf
curl -I https://codex.jisong.dev/downloads/CNCbook.en.pdf
```

정확한 바이너리 검증은 배포된 PDF와 로컬 공개 파일의 해시를 비교합니다.

```bash
curl -fsSL https://codex.jisong.dev/downloads/CNCbook.pdf \
  -o /tmp/cncbook-live.pdf
shasum -a 256 downloads/CNCbook.pdf /tmp/cncbook-live.pdf
```

영문판도 같은 방식으로 `downloads/CNCbook.en.pdf`의 로컬/배포 해시를 비교합니다.
