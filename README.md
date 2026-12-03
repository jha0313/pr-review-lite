# PR Review Lite

Review open and recent pull requests in one Markdown file. GitHub Actions assigns a risk label and posts a review with intent, affected architecture, and comments anchored to changed lines when Codex review is configured.

## 시작하기 · 한국어

Python 3.11+, Git이 필요합니다. GitHub 조회에는 로그인된 GitHub CLI(`gh`)가 필요합니다.

```sh
# 열린 PR 전부와 최근 30일 안에 업데이트된 닫힌 PR을 한 파일로 정리
python3 kit/review.py review-md --repo owner/repo --days 30 --out REVIEW.md

# 대상 저장소에 설치될 경로와 시크릿 이름 미리보기
python3 setup.py /path/to/checkout

# 설치할 저장소에서 명시적으로 적용
python3 setup.py /path/to/checkout --apply
```

설치 파일을 대상 저장소의 기본 브랜치에 반영하면 Actions가 열린 준비 상태의 PR을 검토합니다. 위험 점수는 경로, 변경 규모, diff 확인 가능 여부로 계산합니다. **잎 / LOW** 0–24점, **중간 / MEDIUM** 25–69점, **줄기 / HIGH** 70–100점입니다. 결제·권한·마이그레이션 같은 민감 경로의 동작 변경은 72점에서 시작합니다. 점수는 사람이 먼저 볼 PR을 정하는 데 씁니다.

Codex 리뷰를 켜려면 대상 저장소의 **Settings → Secrets and variables → Actions**에 `PR_REVIEW_OPENAI_API_KEY`를 시크릿으로 등록하세요. 선택 변수 `PR_REVIEW_MODEL`의 기본값은 `gpt-5.3-codex`, `PR_REVIEW_LANGUAGE`의 기본값은 `Korean`입니다. 키가 설정된 경우 PR 제목·본문·변경 diff(최대 100 KB)를 OpenAI Responses API로 보냅니다. 불완전하거나 큰 diff는 위험 점수만 게시합니다.

## Usage · English

Use Python 3.11+ and Git. For GitHub reads, authenticate the GitHub CLI (`gh`). Run the commands above from this kit's checkout. The report includes all open PRs and closed PRs updated within the selected window, ranked by risk. Its intent field uses the PR description or title, and each row has a review question tailored to its risk grade.

Setup defaults to a dry run. Apply writes two files to the target checkout. Commit them to the target's default branch to activate the workflow. The workflow checks out its trusted source commit, reads the PR through the API, and labels it `risk:low`, `risk:medium`, or `risk:high`. It posts a GitHub COMMENT review. The score assigns a review priority and uses changed paths, size, and diff availability. Ranges are 0–24, 25–69, and 70–100, respectively.

Set the optional `PR_REVIEW_OPENAI_API_KEY` Actions secret to enable Codex. The optional variables are `PR_REVIEW_MODEL` (default `gpt-5.3-codex`) and `PR_REVIEW_LANGUAGE` (default `Korean`). With the secret configured, the PR title, description and patch are sent to the OpenAI Responses API within a 100 KB limit. The workflow emits a risk-only result if the model review is unavailable. [GitHub workflow security](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target) · [Codex API model](https://developers.openai.com/api/docs/models/gpt-5.3-codex)

## 오프라인 데모 · Offline demo

```sh
python3 -I examples/demo.py --out out/demo
python3 -m unittest discover -s tests -v
```

Open `out/demo/pr-ui.html` (8/100, LOW) and switch to `pr-payment.html` (72/100, HIGH) using the top navigation. Per-PR Markdown and the aggregate `REVIEW.md` are in the same directory. The score comes from each Git diff. The intent, architecture and inline reviews are labeled example output and loaded from fixtures. The demo also checks the payment boundary against both committed revisions. The generated `tiny-store` Git repository has two independent branches off `main` and zero remotes.

더 많은 기능은 유료판 · More features are available in the paid edition.
