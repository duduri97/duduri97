"""Weekly portfolio inflow report (read-only).

Reads GitHub traffic for the portfolio repositories and, when a token is
available, Cloudflare Analytics Engine events of the live demos. Writes a
Markdown report and a JSON snapshot under the portfolio docs folder.
Nothing is committed or pushed, and token values are never printed.

Usage:
    python -I weekly_inflow_report.py [--out-dir DIR] [--days 7]

Credentials:
    GitHub     GITHUB_TOKEN, else the Git Credential Manager entry for github.com
    Cloudflare CLOUDFLARE_API_TOKEN (Account Analytics: Read) and
               CLOUDFLARE_ACCOUNT_ID, read from the process environment or
               HKCU\\Environment; the account id falls back to the wrangler cache.
"""

import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

OWNER = "duduri97"
REPOS = [
    "realtime-3d-twin",
    "spatial-openapi-sdk",
    "sql-tuning-lab",
    "spatial-data-qa",
    "duduri97",
    "duduri97.github.io",
]
PORTFOLIO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUT = PORTFOLIO_ROOT / "docs" / "metrics-weekly"
WRANGLER_ACCOUNT = (
    PORTFOLIO_ROOT / "spatial-data-qa" / "portfolio-analytics" / ".wrangler" / "cache" / "wrangler-account.json"
)
CF_DATASET = "portfolio_demo_events"
KST = dt.timezone(dt.timedelta(hours=9))

# Pages only the repository owner opens; counted apart as "본인 추정".
OWNER_PATH = re.compile(
    r"/(graphs|pulse|network|settings|compare|actions|commit|commits|edit|upload|new|releases/new|branches|security)(/|$)"
)
EXTERNAL_HOSTS = {"github.com", "github.io", "duduri97.github.io"}
JOB_SOURCES = {"remember", "wanted", "linkedin", "jumpit", "jobkorea", "saramin", "jobplanet", "rallit"}
WORLD_NAMES = {
    "twin": "관제센터(3D 트윈)", "qa": "검수소(공간데이터 QA)", "api": "타일 공장(OpenAPI)", "sql": "도서관(SQL 튜닝)", "map": "전망대(지도 뷰어)",
    "creation": "처음 이레", "noah": "노아의 방주", "sea": "홍해를 건너다", "cana": "가나의 혼인잔치", "bread": "오병이어",
    "samaritan": "선한 사마리아인", "sheep": "잃은 양 한 마리", "home": "돌아온 아들",
    "zacchaeus": "삭개오", "water": "물 위를 걷다", "jonah": "요나와 큰 물고기",
    "sower": "씨 뿌리는 사람", "babel": "바벨탑", "joseph": "요셉의 창고", "star": "별을 따라서",
    "elijah": "엘리야와 작은 소리", "nehemiah": "느헤미야의 성벽", "david": "다윗의 수금",
    "emmaus": "엠마오 가는 길", "shore": "물가의 아침", "ruth": "룻의 이삭", "atlas": "빈 지도를 채워라(프로젝트)", "outage": "불 꺼진 밤(프로젝트)",
}
# The five steps of "불 꺼진 밤", in the order they are played.
OUTAGE_STEPS = {"rewind": "1 되감기(관제센터)", "stale": "2 화덕 없이(타일 공장)", "resume": "3 이어받기(전망대)", "halt": "4 명령 멈추기(검수소)", "split": "5 기록 나누기(도서관)"}
INTERNAL_SOURCES = {"portfolio", "world"}
TARGETS = {"external_share": 0.30, "active_sec_per_open": 90, "first_action_rate": 0.40}


def user_env(name):
    value = os.environ.get(name)
    if value:
        return value
    if sys.platform == "win32":
        import winreg

        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as key:
                return winreg.QueryValueEx(key, name)[0] or None
        except OSError:
            return None
    return None


def github_token():
    token = user_env("GITHUB_TOKEN")
    if token:
        return token
    try:
        out = subprocess.run(
            ["git", "credential", "fill"],
            input=b"protocol=https\nhost=github.com\n\n",
            capture_output=True,
            timeout=30,
        ).stdout.decode("utf-8", "replace")
    except (OSError, subprocess.SubprocessError):
        return None
    for line in out.splitlines():
        if line.startswith("password="):
            return line[len("password="):]
    return None


def http_json(url, headers, data=None):
    req = urllib.request.Request(url, data=data, headers=headers, method="POST" if data else "GET")
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.loads(res.read().decode("utf-8"))


def collect_github(token, start, end, prev_start):
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "portfolio-weekly-inflow",
    }
    repos = {}
    for repo in REPOS:
        base = f"https://api.github.com/repos/{OWNER}/{repo}/traffic"
        views = http_json(f"{base}/views", headers)
        refs = http_json(f"{base}/popular/referrers", headers)
        paths = http_json(f"{base}/popular/paths", headers)
        week = {"views": 0, "daily_uniques": 0}
        prev = {"views": 0, "daily_uniques": 0}
        daily = []
        for day in views.get("views", []):
            d = dt.date.fromisoformat(day["timestamp"][:10])
            if start <= d <= end:
                week["views"] += day["count"]
                week["daily_uniques"] += day["uniques"]
                daily.append({"date": d.isoformat(), "views": day["count"], "uniques": day["uniques"]})
            elif prev_start <= d < start:
                prev["views"] += day["count"]
                prev["daily_uniques"] += day["uniques"]
        repos[repo] = {
            "week": week,
            "prev": prev,
            "daily": daily,
            "views_14d": views.get("count", 0),
            "uniques_14d": views.get("uniques", 0),
            "referrers_14d": [
                {"referrer": r["referrer"], "views": r["count"], "uniques": r["uniques"]} for r in refs
            ],
            "paths_14d": [
                {
                    "path": p["path"],
                    "views": p["count"],
                    "uniques": p["uniques"],
                    "owner_only": bool(OWNER_PATH.search(p["path"])),
                }
                for p in paths
            ],
        }
    return repos


def cf_account_id():
    account = user_env("CLOUDFLARE_ACCOUNT_ID")
    if account:
        return account
    try:
        return json.loads(WRANGLER_ACCOUNT.read_text(encoding="utf-8"))["account"]["id"]
    except (OSError, KeyError, ValueError):
        return None


def cf_query(account, token, since, until):
    sql = f"""
SELECT blob1 AS site, blob2 AS event, blob3 AS source, blob5 AS entry, blob6 AS scenario,
       SUM(_sample_interval * double1) AS records,
       SUM(_sample_interval * double2) AS active_seconds
FROM {CF_DATASET}
WHERE blob4 = 'production'
  AND timestamp >= toDateTime('{since:%Y-%m-%d %H:%M:%S}')
  AND timestamp < toDateTime('{until:%Y-%m-%d %H:%M:%S}')
GROUP BY site, event, source, entry, scenario
FORMAT JSON
"""
    url = f"https://api.cloudflare.com/client/v4/accounts/{account}/analytics_engine/sql"
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "text/plain"}
    return http_json(url, headers, sql.encode("utf-8")).get("data", [])


def summarize_cf(rows):
    opens = Counter()
    first = Counter()
    active = Counter()
    over30 = Counter()
    by_source = Counter()
    by_page = Counter()
    world = defaultdict(Counter)
    for r in rows:
        site, event, source, entry = r["site"], r["event"], r["source"], r["entry"]
        n = float(r["records"])
        key = site if entry in ("default", "none", "") else f"{site}:{entry}"
        if event == "page_open":
            opens[site] += n
            by_source[source] += n
            by_page[key] += n
        elif event == "first_action":
            first[site] += n
        elif event == "active_15s":
            active[site] += float(r["active_seconds"])
        elif event == "active_30s":
            over30[site] += n
        elif site == "world" and event.startswith("world_"):
            world[event][r.get("scenario", "")] += n
    total_open = sum(opens.values())
    return {
        "opens": total_open,
        "first_action": sum(first.values()),
        "active_seconds": sum(active.values()),
        "active_30s": sum(over30.values()),
        "by_site": {
            s: {"opens": opens[s], "first_action": first[s], "active_seconds": active[s], "active_30s": over30[s]}
            for s in sorted(set(opens) | set(first) | set(active))
        },
        "by_source": dict(by_source.most_common()),
        "by_page": dict(by_page.most_common()),
        "world": {event: dict(items.most_common()) for event, items in world.items()},
    }


def render_world(cf):
    """How far people got in the world. Empty until its first events arrive."""
    w, site = cf["world"], cf["by_site"].get("world", {})
    if not w and not site:
        return []
    opens = site.get("opens", 0)
    total = lambda event: sum(w.get(event, {}).values())
    lines = [
        "", "### 월드: 어디까지 했나", "",
        "| 단계 | 횟수 | 열림 대비 |", "| --- | ---: | ---: |",
        f"| 열림 | {opens:.0f} | |",
        f"| 들어가기를 누름 | {site.get('first_action', 0):.0f} | {pct(site.get('first_action', 0), opens)} |",
        f"| 첫 1분 안내 완료 | {total('world_guide_completed'):.0f} | {pct(total('world_guide_completed'), opens)} |",
        f"| 기념사진 저장·공유 | {total('world_photo_saved'):.0f} | {pct(total('world_photo_saved'), opens)} |",
        f"| 영어로 들어감 | {w.get('world_language_used', {}).get('en', 0):.0f} | {pct(w.get('world_language_used', {}).get('en', 0), opens)} |",
        "",
        "| 건물 | 카드 열림 | 체험 시작 | 체험 완료 | 데모·저장소로 이동 |", "| --- | ---: | ---: | ---: | ---: |",
    ]
    cards, links = w.get("world_card_opened", {}), w.get("world_project_opened", {})
    tried, solved = w.get("world_try_started", {}), w.get("world_try_completed", {})
    lines += [f"| {WORLD_NAMES.get(k, k)} | {n:.0f} | {tried.get(k, 0):.0f} | {solved.get(k, 0):.0f} | {links.get(k, 0):.0f} |" for k, n in cards.items()] or ["| 기록 없음 | 0 | 0 | 0 | 0 |"]
    started, finished = w.get("world_story_started", {}), w.get("world_story_completed", {})
    lines += ["", "| 이야기 | 시작 | 완료 |", "| --- | ---: | ---: |"]
    lines += [f"| {WORLD_NAMES.get(k, k)} | {n:.0f} | {finished.get(k, 0):.0f} |" for k, n in started.items()] or ["| 기록 없음 | 0 | 0 |"]
    if any(k in tried for k in OUTAGE_STEPS):
        lines += ["", "| 불 꺼진 밤: 어디서 멈추나 | 시작 | 완료 |", "| --- | ---: | ---: |"]
        lines += [f"| {name} | {tried.get(k, 0):.0f} | {solved.get(k, 0):.0f} |" for k, name in OUTAGE_STEPS.items()]
    return lines + ["", "- 페이지를 한 번 연 동안 같은 건물·이야기는 한 번만 센다."]


def pct(n, d):
    return f"{n / d * 100:.1f}%" if d else "-"


def delta(now, before):
    if not before:
        return "신규" if now else "0"
    return f"{(now - before) / before * 100:+.0f}%"


def render(report):
    gh = report.get("github")
    cf = report.get("cloudflare")
    lines = [
        f"# 포트폴리오 주간 유입 보고 ({report['period']['start']} ~ {report['period']['end']})",
        "",
        f"- 생성: {report['generated_at']} (KST), 읽기 전용 조회",
        "- GitHub 수치는 저장소별 일별 고유 방문자의 합이라 같은 사람이 여러 날·여러 저장소에 겹칠 수 있다.",
        "- 데모 사이트는 쿠키를 쓰지 않아 사람 수가 아니라 페이지 열림 수다.",
        "",
        "## 1. GitHub 저장소",
        "",
    ]
    if gh.get("error"):
        lines += [f"조회 실패: {gh['error']}", ""]
    else:
        lines += [
            "| 저장소 | 이번 주 조회 | 이번 주 일별 고유 합 | 지난주 조회 | 증감 | 14일 고유 |",
            "| --- | ---: | ---: | ---: | ---: | ---: |",
        ]
        tv = tu = pv = 0
        for repo, r in gh["repos"].items():
            w, p = r["week"], r["prev"]
            tv += w["views"]
            tu += w["daily_uniques"]
            pv += p["views"]
            lines.append(
                f"| {repo} | {w['views']} | {w['daily_uniques']} | {p['views']} | {delta(w['views'], p['views'])} | {r['uniques_14d']} |"
            )
        lines += [f"| **합계** | **{tv}** | **{tu}** | **{pv}** | **{delta(tv, pv)}** | |", ""]

        refs = Counter()
        for r in gh["repos"].values():
            for ref in r["referrers_14d"]:
                refs[ref["referrer"]] += ref["uniques"]
        external = sum(v for k, v in refs.items() if k not in EXTERNAL_HOSTS)
        lines += [
            "### 유입 경로 (14일, 고유)",
            "",
            ", ".join(f"`{k}` {v}명" for k, v in refs.most_common()) or "기록 없음",
            "",
            f"- 외부(GitHub 밖) 유입: {external}명 / 전체 {sum(refs.values())}명 ({pct(external, sum(refs.values()))}), 목표 30%",
            "",
            "### 실제 본 페이지 (14일, 본인 전용 화면 제외)",
            "",
            "| 페이지 | 조회 | 고유 |",
            "| --- | ---: | ---: |",
        ]
        visible = []
        owner_views = 0
        for r in gh["repos"].values():
            for p in r["paths_14d"]:
                if p["owner_only"]:
                    owner_views += p["views"]
                else:
                    visible.append(p)
        for p in sorted(visible, key=lambda x: (-x["uniques"], -x["views"]))[:10]:
            lines.append(f"| `{p['path']}` | {p['views']} | {p['uniques']} |")
        lines += ["", f"- 본인 전용 화면(트래픽·편집·Actions·커밋 등) 조회 {owner_views}회는 본인 방문으로 보고 뺐다.", ""]

    lines += ["## 2. 라이브 데모 (Cloudflare)", ""]
    if not cf or cf.get("error"):
        lines += [f"조회 못 함: {cf.get('error') if cf else '토큰 없음'}", ""]
    else:
        w, p = cf["week"], cf["prev"]
        lines += [
            "| 지표 | 이번 주 | 지난주 | 목표 |",
            "| --- | ---: | ---: | ---: |",
            f"| 페이지 열림 | {w['opens']:.0f} | {p['opens']:.0f} | |",
            f"| 첫 조작 비율 | {pct(w['first_action'], w['opens'])} | {pct(p['first_action'], p['opens'])} | 40% |",
            f"| 열림당 활동 시간 | {w['active_seconds'] / w['opens'] if w['opens'] else 0:.0f}초 | {p['active_seconds'] / p['opens'] if p['opens'] else 0:.0f}초 | 90초 |",
            f"| 30초 이상 활동 비율 | {pct(w['active_30s'], w['opens'])} | {pct(p['active_30s'], p['opens'])} | |",
            "",
            "### 사이트별",
            "",
            "| 사이트 | 열림 | 첫 조작 | 활동 초 | 30초 이상 |",
            "| --- | ---: | ---: | ---: | ---: |",
        ]
        for site, s in w["by_site"].items():
            lines.append(
                f"| {site} | {s['opens']:.0f} | {pct(s['first_action'], s['opens'])} | {s['active_seconds']:.0f} | {s['active_30s']:.0f} |"
            )
        if "world" in w["by_site"] and "world" not in p["by_site"]:
            lines += ["", "- 월드(world)는 지난주까지 홈(portal)에 섞여 잡혔다. portal 증감을 그대로 비교하면 안 된다."]
        lines += ["", "### 유입 경로", "", "| 출처 | 열림 |", "| --- | ---: |"]
        for src, n in w["by_source"].items():
            if src in JOB_SOURCES:
                mark = " (채용 사이트)"
            elif src == "pdf":
                mark = " (이력서 PDF)"
            elif src in INTERNAL_SOURCES:
                mark = " (내 사이트 안에서 이동)"
            else:
                mark = ""
            lines.append(f"| {src}{mark} | {n:.0f} |")
        lines += ["", "### 실제 본 페이지", "", "| 페이지 | 열림 |", "| --- | ---: |"]
        for page, n in list(w["by_page"].items())[:10]:
            lines.append(f"| {page} | {n:.0f} |")
        lines += render_world(w)
        lines.append("")

    lines += ["## 3. 해석과 이번 주 개선안", "", "(예약 작업이 위 수치를 보고 채운다)", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", default=str(DEFAULT_OUT))
    parser.add_argument("--days", type=int, default=7)
    args = parser.parse_args()

    now = dt.datetime.now(KST)
    end = now.date() - dt.timedelta(days=1)
    start = end - dt.timedelta(days=args.days - 1)
    prev_start = start - dt.timedelta(days=args.days)
    report = {
        "generated_at": now.strftime("%Y-%m-%d %H:%M"),
        "period": {"start": start.isoformat(), "end": end.isoformat(), "prev_start": prev_start.isoformat()},
    }

    token = github_token()
    if not token:
        report["github"] = {"error": "GitHub 토큰 없음 (GITHUB_TOKEN 또는 Git Credential Manager)"}
    else:
        try:
            report["github"] = {"repos": collect_github(token, start, end, prev_start)}
        except (urllib.error.URLError, OSError, ValueError) as exc:
            report["github"] = {"error": f"{type(exc).__name__}: {getattr(exc, 'code', '')}"}
    token = None

    cf_token = user_env("CLOUDFLARE_API_TOKEN")
    account = cf_account_id()
    if not cf_token or not account:
        report["cloudflare"] = {"error": "CLOUDFLARE_API_TOKEN 없음" if not cf_token else "계정 ID 없음"}
    else:
        to_utc = lambda d: dt.datetime.combine(d, dt.time(), KST).astimezone(dt.timezone.utc)
        try:
            report["cloudflare"] = {
                "week": summarize_cf(cf_query(account, cf_token, to_utc(start), to_utc(end + dt.timedelta(days=1)))),
                "prev": summarize_cf(cf_query(account, cf_token, to_utc(prev_start), to_utc(start))),
            }
        except (urllib.error.URLError, OSError, ValueError) as exc:
            report["cloudflare"] = {"error": f"{type(exc).__name__}: {getattr(exc, 'code', '')}"}
    cf_token = None

    out = Path(args.out_dir)
    (out / "data").mkdir(parents=True, exist_ok=True)
    stamp = now.date().isoformat()
    (out / "data" / f"{stamp}.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    md = out / f"{stamp}.md"
    md.write_text(render(report), encoding="utf-8")
    print(md)


if __name__ == "__main__":
    main()
