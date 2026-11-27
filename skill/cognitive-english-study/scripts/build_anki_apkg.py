#!/usr/bin/env python3
"""
Zero-dependency native Anki .apkg (wrapped in .zip) + UTF-8 BOM .csv builder
for the `cognitive-english-study` skill (Mode B v2.1: 1-to-1 Minimal-Pair Micro-Schema Cards).

Upgrades in v2.1 (verified via Anki Desktop/Mobile Light & NightMode visual inspection):
  - Full Anki .nightMode / .night_mode dark theme styling (WCAG >= 4.5:1 contrast + soft image dimming)
  - Automatic deduplication of leading 【词源】/【派生】/【近义辨析】/【搭配分叉】 prefixes
  - Borderless .schema-box (removes double-frame clutter) + responsive mobile (<480px) full-bleed image layout
  - Optional --strict pre-flight validation flag

CLI:
  python3 scripts/build_anki_apkg.py \
    --input /tmp/cards.json \
    --images-dir /tmp/card_images \
    --deck-name "教材简称::主题名(一词一图)" \
    --out-zip /path/to/output_anki.zip \
    --out-csv /path/to/output_anki.csv
"""

import argparse
import csv
import hashlib
import html
import json
import re
import sqlite3
import tempfile
import time
import zipfile
from pathlib import Path

FIELDS = [
    "Term",
    "Badges",
    "Prompt",
    "SchemaImage",
    "CognitiveLogic",
    "Etymology",
    "Derivations",
    "Synonyms",
    "Collocations",
    "Example",
    "Source",
]

CARD_CSS = """
.card {
  font-family: -apple-system, BlinkMacSystemFont, "Noto Sans CJK SC", "Noto Sans SC", "PingFang SC", "Segoe UI", sans-serif;
  font-size: 14.5px;
  line-height: 1.55;
  color: #111827;
  background-color: #FFFFFF;
  text-align: left;
  padding: 14px 16px;
  max-width: 680px;
  margin: 0 auto;
  box-sizing: border-box;
}
.term {
  font-size: 23px;
  font-weight: 800;
  color: #1E3A5F;
  margin-bottom: 5px;
  letter-spacing: -0.01em;
}
.badges {
  font-size: 12px;
  font-weight: 600;
  color: #0F766E;
  background: #ECFDF5;
  border: 1px solid #A7F3D0;
  border-radius: 6px;
  padding: 2px 8px;
  display: inline-block;
  margin-bottom: 8px;
}
.prompt {
  font-size: 14px;
  color: #374151;
  background: #F8FAFC;
  border-left: 3px solid #1E3A5F;
  border-radius: 0 6px 6px 0;
  padding: 7px 11px;
  margin-top: 6px;
}
hr#answer {
  border: 0;
  height: 1px;
  background: linear-gradient(to right, transparent, #CBD5E1, transparent);
  margin: 12px 0;
}
.schema-box {
  margin: 8px 0 12px;
  text-align: center;
  padding: 0;
  border: none;
  background: transparent;
}
.schema-box img {
  width: 100%;
  max-width: 100%;
  height: auto;
  display: block;
  margin: 0 auto;
  border-radius: 8px;
}
.sec {
  margin: 7px 0;
  padding: 6px 10px;
  border-radius: 6px;
  background: #F8FAFC;
  border-left: 3px solid #CBD5E1;
}
.sec.logic { border-left-color: #1E3A5F; background: #EFF6FF; }
.sec.etym { border-left-color: #0F766E; background: #F0FDF4; }
.sec.syn { border-left-color: #B45309; background: #FFFBEB; }
.sec.colloc { border-left-color: #B91C1C; background: #FEF2F2; }
.sec.ex { border-left-color: #475569; background: #F8FAFC; }
.lbl {
  font-size: 11.5px;
  font-weight: 700;
  color: #1E3A5F;
  margin-bottom: 2px;
  letter-spacing: 0.02em;
}
.source {
  margin-top: 10px;
  font-size: 11.5px;
  color: #4B5563;
  text-align: right;
  border-top: 1px solid #E2E8F0;
  padding-top: 6px;
}

/* Mobile responsive polish */
@media (max-width: 480px) {
  .card {
    padding: 10px 8px;
    font-size: 14px;
  }
  .term {
    font-size: 20px;
  }
  .sec {
    padding: 6px 9px;
  }
}

/* Anki Night Mode (.nightMode on Desktop/iOS, .night_mode on AnkiDroid) */
.card.nightMode,
.card.night_mode,
.nightMode .card,
.night_mode .card {
  color: #E5E7EB;
  background-color: #1A1D24;
}
.nightMode .term,
.night_mode .term {
  color: #93C5FD;
}
.nightMode .badges,
.night_mode .badges {
  color: #6EE7B7;
  background: #064E3B;
  border-color: #047857;
}
.nightMode .prompt,
.night_mode .prompt {
  color: #D1D5DB;
  background: #232834;
  border-left-color: #60A5FA;
}
.nightMode hr#answer,
.night_mode hr#answer {
  background: linear-gradient(to right, transparent, #3F4756, transparent);
}
.nightMode .schema-box img,
.night_mode .schema-box img {
  filter: brightness(0.91) contrast(1.03);
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.35);
}
.nightMode .sec,
.night_mode .sec {
  background: #232834;
  color: #E5E7EB;
}
.nightMode .sec.logic,
.night_mode .sec.logic {
  border-left-color: #60A5FA;
  background: #1E293B;
}
.nightMode .sec.etym,
.night_mode .sec.etym {
  border-left-color: #34D399;
  background: #132A24;
}
.nightMode .sec.syn,
.night_mode .sec.syn {
  border-left-color: #FBBF24;
  background: #2B2415;
}
.nightMode .sec.colloc,
.night_mode .sec.colloc {
  border-left-color: #F87171;
  background: #2E1A1E;
}
.nightMode .sec.ex,
.night_mode .sec.ex {
  border-left-color: #94A3B8;
  background: #222630;
}
.nightMode .lbl,
.night_mode .lbl {
  color: #93C5FD;
}
.nightMode .sec.etym .lbl,
.night_mode .sec.etym .lbl { color: #6EE7B7; }
.nightMode .sec.syn .lbl,
.night_mode .sec.syn .lbl { color: #FCD34D; }
.nightMode .sec.colloc .lbl,
.night_mode .sec.colloc .lbl { color: #FCA5A5; }
.nightMode .sec.ex .lbl,
.night_mode .sec.ex .lbl { color: #CBD5E1; }
.nightMode .source,
.night_mode .source {
  color: #9CA3AF;
  border-top-color: #333A48;
}
"""

FRONT_TMPL = """
<div class="term">{{Term}}</div>
{{#Badges}}<div class="badges">{{Badges}}</div>{{/Badges}}
{{#Prompt}}<div class="prompt">{{Prompt}}</div>{{/Prompt}}
""".strip()

BACK_TMPL = """
{{FrontSide}}
<hr id="answer">
{{#SchemaImage}}<div class="schema-box">{{SchemaImage}}</div>{{/SchemaImage}}
{{#CognitiveLogic}}<div class="sec logic"><div class="lbl">认知理据 / 多维视角</div>{{CognitiveLogic}}</div>{{/CognitiveLogic}}
{{#Etymology}}<div class="sec etym"><div class="lbl">词源锚点</div>{{Etymology}}</div>{{/Etymology}}
{{#Derivations}}<div class="sec etym"><div class="lbl">派生词家族</div>{{Derivations}}</div>{{/Derivations}}
{{#Synonyms}}<div class="sec syn"><div class="lbl">近义辨析</div>{{Synonyms}}</div>{{/Synonyms}}
{{#Collocations}}<div class="sec colloc"><div class="lbl">搭配分叉</div>{{Collocations}}</div>{{/Collocations}}
{{#Example}}<div class="sec ex"><div class="lbl">地道原书例句</div>{{Example}}</div>{{/Example}}
{{#Source}}<div class="source">{{Source}}</div>{{/Source}}
""".strip()

REDUNDANT_PREFIX_RE = re.compile(
    r"^(?:\s*【(?:词源|词源锚点|派生|派生家族|派生词家族|近义辨析|搭配分叉|认知理据|多维视角)】\s*[:：]?\s*)+",
    re.MULTILINE,
)
T09_SOURCE_RE = re.compile(r"〔(?:[^〔〕·]+·[^〔〕·]+·[^〔〕·]+·P\.[^〔〕]+|外补·[^〔〕]+)〕")
COLLOC_FORK_RE = re.compile(r"(✓|×|不适用)")


def first_val(card: dict, *keys: str) -> str:
    for k in keys:
        v = card.get(k)
        if v is not None and str(v).strip() != "":
            if isinstance(v, list):
                return " / ".join(str(x).strip() for x in v if str(x).strip())
            return str(v).strip()
    return ""


def clean_redundant_label(text: str) -> str:
    return REDUNDANT_PREFIX_RE.sub("", text).strip()


def text_to_html(text: str) -> str:
    if not text:
        return ""
    return html.escape(text).replace("\n", "<br>")


def field_checksum(text: str) -> int:
    plain = re.sub(r"<[^>]+>", "", text)
    digest = hashlib.sha1(plain.encode("utf-8")).hexdigest()
    return int(digest[:8], 16)


def stable_id(seed: str, base_ms: int, offset: int = 0) -> int:
    h = int(hashlib.sha256(seed.encode("utf-8")).hexdigest()[:8], 16)
    return base_ms + (h % 10_000_000) + offset


def make_guid(seed: str) -> str:
    alphabet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!#$%&()*+,-./:;<=>?@[]^_`{|}~"
    n = int(hashlib.sha256(seed.encode("utf-8")).hexdigest()[:16], 16)
    chars = []
    while n > 0 and len(chars) < 10:
        n, r = divmod(n, len(alphabet))
        chars.append(alphabet[r])
    return "".join(chars) or "0"


def load_cards(input_path: Path) -> list[dict]:
    data = json.loads(input_path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        for key in ("cards", "items", "entries", "data"):
            if isinstance(data.get(key), list):
                return data[key]
    raise ValueError("Input JSON must be a list of card objects or an object containing 'cards'.")


def build_sqlite_and_apkg(
    cards: list[dict],
    images_dir: Path | None,
    deck_name: str,
    apkg_path: Path,
    strict: bool = False,
) -> list[dict]:
    now_sec = int(time.time())
    now_ms = int(time.time() * 1000)
    deck_id = stable_id(f"deck::{deck_name}", 1_700_000_000_000)
    model_id = stable_id("model::cognitive-english-study-mode-b-v2.1", 1_600_000_000_000)

    media_map: dict[str, str] = {}
    media_files: list[tuple[str, Path]] = []
    media_index_by_name: dict[str, str] = {}
    normalized_rows: list[dict] = []

    with tempfile.TemporaryDirectory() as tmpdir:
        db_path = Path(tmpdir) / "collection.anki2"
        conn = sqlite3.connect(str(db_path))
        cur = conn.cursor()

        cur.executescript(
            """
            CREATE TABLE col (
                id integer primary key,
                crt integer not null,
                mod integer not null,
                scm integer not null,
                ver integer not null,
                dty integer not null,
                usn integer not null,
                ls integer not null,
                conf text not null,
                models text not null,
                decks text not null,
                dconf text not null,
                tags text not null
            );
            CREATE TABLE notes (
                id integer primary key,
                guid text not null,
                mid integer not null,
                mod integer not null,
                usn integer not null,
                tags text not null,
                flds text not null,
                sfld integer not null,
                csum integer not null,
                flags integer not null,
                data text not null
            );
            CREATE TABLE cards (
                id integer primary key,
                nid integer not null,
                did integer not null,
                ord integer not null,
                mod integer not null,
                usn integer not null,
                type integer not null,
                queue integer not null,
                due integer not null,
                ivl integer not null,
                factor integer not null,
                reps integer not null,
                lapses integer not null,
                left integer not null,
                odue integer not null,
                odid integer not null,
                flags integer not null,
                data text not null
            );
            CREATE TABLE revlog (
                id integer primary key,
                cid integer not null,
                usn integer not null,
                ease integer not null,
                ivl integer not null,
                lastIvl integer not null,
                factor integer not null,
                time integer not null,
                type integer not null
            );
            CREATE TABLE graves (
                usn integer not null,
                oid integer not null,
                type integer not null
            );
            CREATE INDEX ix_notes_usn ON notes (usn);
            CREATE INDEX ix_cards_usn ON cards (usn);
            CREATE INDEX ix_revlog_usn ON revlog (usn);
            CREATE INDEX ix_cards_nid ON cards (nid);
            CREATE INDEX ix_cards_sched ON cards (did, queue, due);
            CREATE INDEX ix_revlog_cid ON revlog (cid);
            CREATE INDEX ix_notes_csum ON notes (csum);
            """
        )

        flds_spec = [
            {
                "name": name,
                "ord": idx,
                "sticky": False,
                "rtl": False,
                "font": "Arial",
                "size": 16,
                "media": [],
            }
            for idx, name in enumerate(FIELDS)
        ]

        models = {
            str(model_id): {
                "id": model_id,
                "name": "Cognitive English Study (Mode B v2.1)",
                "type": 0,
                "mod": now_sec,
                "usn": -1,
                "sortf": 0,
                "did": deck_id,
                "tmpls": [
                    {
                        "name": "Card 1",
                        "ord": 0,
                        "qfmt": FRONT_TMPL,
                        "afmt": BACK_TMPL,
                        "bqfmt": "",
                        "bafmt": "",
                        "did": None,
                        "bfont": "",
                        "bsize": 0,
                    }
                ],
                "flds": flds_spec,
                "css": CARD_CSS,
                "latexPre": "",
                "latexPost": "",
                "latexsvg": False,
                "req": [[0, "any", [0]]],
                "tags": [],
                "vers": [],
            }
        }

        decks = {
            "1": {
                "id": 1,
                "mod": now_sec,
                "name": "Default",
                "usn": 0,
                "lrnToday": [0, 0],
                "revToday": [0, 0],
                "newToday": [0, 0],
                "timeToday": [0, 0],
                "collapsed": False,
                "browserCollapsed": False,
                "desc": "",
                "dyn": 0,
                "conf": 1,
                "extendNew": 10,
                "extendRev": 50,
            },
            str(deck_id): {
                "id": deck_id,
                "mod": now_sec,
                "name": deck_name,
                "usn": -1,
                "lrnToday": [0, 0],
                "revToday": [0, 0],
                "newToday": [0, 0],
                "timeToday": [0, 0],
                "collapsed": False,
                "browserCollapsed": False,
                "desc": "Generated by cognitive-english-study v2.1 (1-to-1 minimal-pair schemas + NightMode support).",
                "dyn": 0,
                "conf": 1,
                "extendNew": 10,
                "extendRev": 50,
            },
        }

        conf = {
            "activeDecks": [deck_id],
            "curDeck": deck_id,
            "newSpread": 0,
            "collapseTime": 1200,
            "timeLim": 0,
            "estTimes": True,
            "dueCounts": True,
            "curModel": str(model_id),
            "nextPos": len(cards) + 1,
            "sortType": "noteFld",
            "sortBackwards": False,
            "addToCur": True,
        }

        dconf = {
            "1": {
                "id": 1,
                "mod": 0,
                "name": "Default",
                "usn": 0,
                "maxTaken": 60,
                "autoplay": True,
                "timer": 0,
                "replayq": True,
                "new": {"bury": False, "delays": [1, 10], "initialFactor": 2500, "ints": [1, 4, 0], "order": 1, "perDay": 20},
                "rev": {"bury": False, "ease4": 1.3, "ivlFct": 1, "maxIvl": 36500, "perDay": 200, "hardFactor": 1.2},
                "lapse": {"delays": [10], "leechAction": 1, "leechFails": 8, "minInt": 1, "mult": 0},
            }
        }

        cur.execute(
            "INSERT INTO col VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                1,
                now_sec,
                now_ms,
                now_ms,
                11,
                0,
                0,
                0,
                json.dumps(conf, ensure_ascii=False),
                json.dumps(models, ensure_ascii=False),
                json.dumps(decks, ensure_ascii=False),
                json.dumps(dconf, ensure_ascii=False),
                "{}",
            ),
        )

        for idx, card in enumerate(cards, start=1):
            term = first_val(card, "term", "word", "expression", "Term")
            badges = first_val(card, "badges", "micro_tags", "label", "Badges")
            prompt = first_val(card, "prompt", "hint", "context_hint", "Prompt")
            img_ref = first_val(card, "image", "image_file", "schema_image", "SchemaImage")
            logic = clean_redundant_label(first_val(card, "cognitive_logic", "logic", "rationale", "CognitiveLogic"))
            etym = clean_redundant_label(first_val(card, "etymology", "Etymology"))
            deriv = clean_redundant_label(first_val(card, "derivations", "family", "Derivations"))
            syn = clean_redundant_label(first_val(card, "synonyms", "synonym_diff", "Synonyms"))
            colloc = clean_redundant_label(first_val(card, "collocations", "colloc_fork", "Collocations"))
            example = first_val(card, "example", "examples", "Example")
            source = first_val(card, "source", "provenance", "Source")

            raw_tags = card.get("tags", [])
            if isinstance(raw_tags, str):
                tag_list = [t for t in raw_tags.split() if t]
            elif isinstance(raw_tags, list):
                tag_list = [re.sub(r"\s+", "_", str(t).strip()) for t in raw_tags if str(t).strip()]
            else:
                tag_list = []
            tags_str = f" {' '.join(tag_list)} " if tag_list else ""

            img_html = ""
            resolved_img_name = ""
            if img_ref:
                candidate = Path(img_ref)
                if not candidate.is_file() and images_dir is not None:
                    candidate = images_dir / img_ref
                if candidate.is_file():
                    resolved_img_name = candidate.name
                    if resolved_img_name not in media_index_by_name:
                        m_idx = str(len(media_files))
                        media_index_by_name[resolved_img_name] = m_idx
                        media_map[m_idx] = resolved_img_name
                        media_files.append((m_idx, candidate))
                    img_html = f'<img src="{html.escape(resolved_img_name)}">'

            if strict:
                missing = [k for k, v in [
                    ("Term", term), ("Badges", badges), ("Prompt", prompt),
                    ("SchemaImage", img_html), ("CognitiveLogic", logic),
                    ("Etymology", etym), ("Derivations", deriv),
                    ("Synonyms", syn), ("Collocations", colloc),
                    ("Example", example), ("Source", source)
                ] if not v]
                if missing:
                    raise ValueError(f"Strict validation failed on card #{idx} ({term}): missing {missing}")
                if not T09_SOURCE_RE.search(source):
                    raise ValueError(
                        f"Strict validation failed on card #{idx} ({term}): Source '{source}' must follow T-09 format 〔教材简称·单元/节·板块·P.页码〕 or 〔外补·来源〕"
                    )
                if not COLLOC_FORK_RE.search(colloc):
                    raise ValueError(
                        f"Strict validation failed on card #{idx} ({term}): Collocations must include ✓/× contrast markers (or explicit 不适用)"
                    )

            html_fields = [
                text_to_html(term),
                text_to_html(badges),
                text_to_html(prompt),
                img_html,
                text_to_html(logic),
                text_to_html(etym),
                text_to_html(deriv),
                text_to_html(syn),
                text_to_html(colloc),
                text_to_html(example),
                text_to_html(source),
            ]
            flds_joined = "\x1f".join(html_fields)
            nid = now_ms + idx * 10
            cid = nid + 1
            guid = make_guid(f"{deck_name}::{idx}::{term}")
            csum = field_checksum(html_fields[0])

            cur.execute(
                "INSERT INTO notes VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (nid, guid, model_id, now_sec, -1, tags_str, flds_joined, term, csum, 0, ""),
            )
            cur.execute(
                "INSERT INTO cards VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (cid, nid, deck_id, 0, now_sec, -1, 0, 0, idx, 0, 0, 0, 0, 0, 0, 0, 0, ""),
            )

            normalized_rows.append(
                {
                    "Term": term,
                    "Badges": badges,
                    "Prompt": prompt,
                    "ImageFile": resolved_img_name,
                    "CognitiveLogic": logic,
                    "Etymology": etym,
                    "Derivations": deriv,
                    "Synonyms": syn,
                    "Collocations": colloc,
                    "Example": example,
                    "Source": source,
                    "Tags": " ".join(tag_list),
                }
            )

        conn.commit()
        conn.close()

        apkg_path.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(apkg_path, "w", zipfile.ZIP_DEFLATED) as zf:
            zf.write(db_path, "collection.anki2")
            zf.writestr("media", json.dumps(media_map, ensure_ascii=False))
            for m_idx, img_path in media_files:
                zf.write(img_path, m_idx)

    return normalized_rows


def write_csv(rows: list[dict], out_csv: Path) -> None:
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "Term",
        "Badges",
        "Prompt",
        "ImageFile",
        "CognitiveLogic",
        "Etymology",
        "Derivations",
        "Synonyms",
        "Collocations",
        "Example",
        "Source",
        "Tags",
    ]
    with out_csv.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build native Anki .apkg (wrapped in .zip) + UTF-8 BOM .csv")
    parser.add_argument("--input", required=True, help="Path to structured cards JSON")
    parser.add_argument("--images-dir", default="", help="Directory containing 1-to-1 micro-schema PNGs")
    parser.add_argument("--deck-name", required=True, help="Anki deck name (supports :: hierarchy)")
    parser.add_argument("--out-zip", required=True, help="Output .zip path wrapping the native .apkg")
    parser.add_argument("--out-csv", required=True, help="Output UTF-8 BOM .csv path")
    parser.add_argument("--out-apkg", default="", help="Optional direct .apkg output path")
    parser.add_argument("--strict", action="store_true", help="Fail if any required card field or image is missing")
    args = parser.parse_args()

    cards = load_cards(Path(args.input))
    images_dir = Path(args.images_dir) if args.images_dir else None
    out_zip = Path(args.out_zip)
    out_csv = Path(args.out_csv)

    apkg_name = re.sub(r"[^\w\u4e00-\u9fff.-]+", "_", out_zip.stem).strip("_") or "deck"
    with tempfile.TemporaryDirectory() as tmpdir:
        apkg_path = Path(args.out_apkg) if args.out_apkg else Path(tmpdir) / f"{apkg_name}.apkg"
        rows = build_sqlite_and_apkg(cards, images_dir, args.deck_name, apkg_path, strict=args.strict)
        out_zip.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as zf:
            zf.write(apkg_path, apkg_path.name)

    write_csv(rows, out_csv)
    print(f"BUILT {len(rows)} CARDS (v2.1 strict={args.strict}) -> ZIP: {out_zip} | CSV: {out_csv}")


if __name__ == "__main__":
    main()
