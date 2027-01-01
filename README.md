# Bocode Games 홈페이지

https://bocode-games.github.io 의 원본이에요. `main`에 올리면 GitHub가 페이지를 만들어 1~2분 뒤 공개해요.
만드는 중에 빠진 번역이나 그림이 있으면 멈추고, 그때까지의 페이지가 그대로 남아요.

**이 저장소는 누구나 볼 수 있어요.** 비밀번호, 키, 개인 이메일, 주소, 공개 전 정보는 넣지 마세요.

## 폴더

| 위치 | 내용 |
|---|---|
| `games/<게임>/game.json` | 그 게임의 글, 색, 그림 이름 (한국어, 영어, 일본어) |
| `games/<게임>/img/` | 그 게임의 그림 |
| `games/<게임>/static/` | 선택. 직접 만든 파일. 그대로 `/<게임>/`에 올라가요 |
| `site.json` | 회사 이름, 문의 메일, 공개할 게임 순서. **맨 앞 게임이 첫 화면**을 채워요 |
| `build.py` | 모든 게임이 같이 쓰는 디자인과 페이지 틀 |
| `root/` | 주소 맨 위에 그대로 올릴 파일 (예: `app-ads.txt`) |
| `dist/` | 만들어진 결과. 저장소에는 넣지 않아요 |

게임마다 세 페이지가 나와요: `/<게임>/`, `/<게임>/support.html`, `/<게임>/privacy.html`.
앱 스토어와 게임 안에서 이 주소를 쓰니 **공개한 뒤에는 폴더 이름을 바꾸지 마세요.**

## 다른 게임 프로젝트에서 게임 더하기

1. 저장소를 받아요. 이미 있으면 먼저 `git pull`을 해요.
   ```bash
   git clone https://github.com/bocode-games/bocode-games.github.io
   ```
2. `games/_template`을 `games/<게임>`으로 복사해요. 이름은 영어 소문자, 숫자, `-`만 써요.
3. `img/`에 그림을 넣어요. `icon.png`(512px 이상 정사각형)는 꼭 있어야 해요. 캐릭터는 투명 배경 260px 이상, 스크린샷은 너비 420px JPG가 알맞아요.
4. `game.json`을 채워요.
   - `hero`: 첫 화면의 둥근 큰 그림. `zoom`은 확대 비율(100 = 꽉 차게)
   - `cast`: 첫 화면에 서는 캐릭터 5개, `pals`: 안쪽 페이지 제목 옆 캐릭터 2개씩
   - `colors`: `sky` 4색(위에서 아래로), `header` 3색. 흰 글자가 보이게 위쪽은 어두운 색으로
   - `stores`: `{"name": "App Store", "url": "https://..."}`. 출시한 곳만 넣어요
   - `privacy`: 그 게임이 **실제로** 모으는 정보를 써요. 다른 게임 것을 그대로 베끼지 마세요
   - `sections`: 소개 페이지의 콘텐츠 구역. 위에서부터 차례로 나오고, 없으면 `features`가 카드로 나와요. 아래 표를 보세요
5. `site.json`의 `games`에 폴더 이름을 더해요. 더하기 전에는 공개되지 않아요.
6. 내 컴퓨터에서 보고(http://localhost:8000), 컴퓨터와 휴대폰 너비에서 세 언어를 확인해요.
   ```bash
   uv run --no-project --python 3.13 --with-requirements requirements.txt build.py --serve
   ```
7. 올려요. 자기 게임의 `games/<게임>/`과 `site.json`만 바꾸면 다른 게임과 부딪치지 않아요.

디자인이 전혀 다른 페이지가 필요하면 `static/index.html`을 만들어요. 틀이 만든 페이지 대신 그 파일이 올라가요.

### 소개 페이지 구역 (`sections`)

모든 구역에 `type`, `band`(바탕색: `cream`, `plum`, `peach`, `pink`), `title`이 있어야 하고 `text`는 선택이에요. 예시는 `games/prism-party/game.json`에 있어요.

| type | 모습 | 더 쓰는 칸 |
|---|---|---|
| `worlds` | 옆으로 넘기는 풍경 카드 | `items`: `image`(세로 그림 440x782), `character`, `name` |
| `gems` | 모양 → 결과 그림 | `items`: `shape`(`#`이 칸), `gem`, `result`, `name`, `text` |
| `lineup` | 캐릭터 네 줄 | `items`: `image`, `name`, 선택 `text` |
| `phone` | 큰 화면 그림과 글 | `image`(언어별), 선택 `flip`(그림을 오른쪽에), `items`: `image`, `name` |
| `outfits` | 그림 다섯 줄과 아래 넓은 그림 | `images`, `boards` |
| `trio` | 그림, 이름, 설명 세 칸 | `items`: `image`, `name`, `text` |
| `note` | 가운데 마무리 글 | `images` |

콘텐츠는 계속 늘어나니 레벨 개수처럼 바뀌는 숫자는 쓰지 않아요.

## 글 쓰는 법

- 한국어 말투: 홈과 게임 소개는 "~해요", 지원과 개인정보 페이지는 "입니다, 습니다"로 써요. 지원의 질문 제목은 "구매 복원 방법"처럼 명사로 끝내요.
- Bocode Games를 아이폰 게임 회사로 소개하지 않아요. 안드로이드와 스팀 게임도 만들어요.
- 게임 페이지도 아이폰만 말하지 않아요. "휴대폰", "게임을 내려받은 스토어"처럼 쓰고, 한쪽에만 있는 기능은 "아이폰은 Game Center"처럼 덧붙여요. 안드로이드판을 낼 때 환불 링크, 광고 ID, 순위 서비스 설명에 안드로이드 내용을 더해요.
- `{mail}`은 문의 메일 링크로 바뀌어요.

## 커밋

개인 이메일이 남지 않게 GitHub의 noreply 주소로 커밋해요.

```bash
git config user.email 6459521+RomiTT@users.noreply.github.com
```

제목 글꼴은 Jua와 Mochiy Pop One이에요 (SIL OFL 1.1, `fonts/LICENSE.txt`). 지원과 개인정보 페이지 본문은 나눔스퀘어라운드예요 (SIL OFL 1.1). 나눔 글꼴은 줄인 파일에 원래 이름을 쓸 수 없어서 `build.py` 가 안쪽 이름을 바꿔요.
