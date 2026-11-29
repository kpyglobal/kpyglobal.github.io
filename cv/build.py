#!/usr/bin/env python3
"""Build the academic CV and resume PDFs, and the Publications block in about.html, from cv.md."""

from __future__ import annotations

import html
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import markdown
from weasyprint import CSS, HTML

CHICAGO = ZoneInfo("America/Chicago")

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CV_MD = HERE / "cv.md"
CV_PDF = ROOT / "files" / "CV_Yang.pdf"
RESUME_PDF = ROOT / "files" / "Resume_Yang.pdf"
ABOUT = ROOT / "about.html"
START = "<!-- cv-publications:start -->"
END = "<!-- cv-publications:end -->"

ABOUT_SECTIONS = [
    ("peer-reviewed journal articles", "Peer-reviewed journal articles"),
    ("dissertation and thesis", "Dissertation and thesis"),
    ("manuscripts in preparation", "Manuscripts in preparation"),
]

ACADEMIC_ORDER = [
    ("Education", "Education"),
    ("Positions", "Appointments"),
    ("Expertise and Interests", "Expertise and Interests"),
    ("Publications", "Publications"),
    ("Presentations", "Conference Presentations"),
    ("Research Projects", "Research Projects"),
    ("Grants", "Grants"),
    ("Awards", "Awards and Honors"),
    ("Teaching", "Teaching"),
    ("Service", "Service"),
    ("Professional Memberships", "Professional Memberships"),
    ("Licensure and Certifications", "Licensure and Certifications"),
    ("Skills", "Skills"),
    ("Media", "Media"),
    ("Languages", "Languages"),
]

NAME_BOLD = re.compile(
    r"(Kristen Pinchun Yang|Pinchun Yang|Yang, K\. ?P\.|Yang, P\.)",
    re.I,
)

# {resume} includes the item as written. {resume: short text} uses the short
# text on the resume and keeps the original wording on the academic CV.
ALT = re.compile(r"[ \t]*\{resume:\s*(.+?)\}")
PLAIN = re.compile(r"[ \t]*\{resume\}")
MARK = re.compile(r"\{resume(?:\}|:)")

RESUME_ORDER = [
    ("Expertise and Interests", "Professional Summary"),
    ("Skills", "Skills"),
    ("Positions", "Experience"),
    ("Education", "Education"),
    ("Grants", "Grants"),
    ("Licensure and Certifications", "Licensure and Certifications"),
    ("Languages", "Languages"),
]


def last_update_date() -> str:
    """Date of the last commit that changed cv.md, else today, in Chicago time."""
    dt = None
    try:
        raw = subprocess.check_output(
            ["git", "log", "-1", "--format=%cI", "--", "cv/cv.md"],
            cwd=ROOT,
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
        if raw:
            dt = datetime.fromisoformat(raw).astimezone(CHICAGO)
    except (subprocess.CalledProcessError, ValueError, OSError):
        pass
    if dt is None:
        dt = datetime.now(CHICAGO)
    return f"{dt.strftime('%B')} {dt.day}, {dt.year}"


def has_resume_mark(text: str) -> bool:
    return bool(MARK.search(text))


def strip_tags(text: str) -> str:
    """Remove resume markers; keep the original academic wording."""
    text = ALT.sub("", text)
    text = PLAIN.sub("", text)
    return text


def resume_line(line: str) -> str:
    """Apply a short resume alternative if present, else drop a plain {resume} tag."""
    m = ALT.search(line)
    if not m:
        return PLAIN.sub("", line)
    short = m.group(1).strip()
    before = line[: m.start()]
    after = line[m.end() :]
    list_m = re.match(r"^(\s*[-*]\s+)", before)
    if list_m:
        return list_m.group(1) + short + after.rstrip()
    head_m = re.match(r"^(#{1,6}\s+)", before)
    if head_m:
        # A short alt on a #### heading becomes a compact skill bullet.
        if head_m.group(1).strip() == "####":
            return "- " + short + after.rstrip()
        return head_m.group(1) + short + after.rstrip()
    if before.lstrip().startswith("**"):
        if short.startswith("**"):
            return short + after.rstrip()
        return "**" + short.strip("*") + "**" + after.rstrip()
    lead = re.match(r"^\s*", before).group(0)
    return lead + short + after.rstrip()


def resume_text(text: str) -> str:
    return "\n".join(resume_line(ln) for ln in text.splitlines())


def read_source() -> str:
    text = CV_MD.read_text(encoding="utf-8")
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"(?im)^Last update:.*\n?", "", text)
    return text.strip()


def split_doc(src: str) -> tuple[str, list[tuple[str, str]]]:
    parts = re.split(r"(?m)^(## .+)$", src)
    header = parts[0].strip()
    sections = []
    for i in range(1, len(parts), 2):
        heading = parts[i][3:].strip()
        body = parts[i + 1] if i + 1 < len(parts) else ""
        sections.append((heading, body.strip("\n")))
    return header, sections


def section_map(sections: list[tuple[str, str]]) -> dict[str, str]:
    out = {}
    for heading, body in sections:
        key = strip_tags(heading).strip()
        out[key] = body
    return out


def split_star_entries(body: str) -> list[str]:
    chunks = re.split(r"(?m)(?=^\*\*)", body.strip())
    return [c.strip() for c in chunks if c.strip()]


def subsections(body: str) -> list[tuple[str, str]]:
    parts = re.split(r"(?m)^### ", body)
    out = []
    for part in parts[1:]:
        lines = part.splitlines()
        title = lines[0].strip()
        out.append((title, "\n".join(lines[1:]).strip()))
    return out


def split_blocks(text: str) -> list[str]:
    return [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip()]


def filter_entry_details(entry: str) -> str:
    lines = entry.splitlines()
    title_has_alt = bool(ALT.search(lines[0]))
    body_marked = any(has_resume_mark(ln) for ln in lines[1:])
    if not body_marked and not title_has_alt:
        return resume_text(entry)

    out: list[str] = [resume_line(lines[0])]
    i = 1
    # Keep institution / date lines only when the title is included as written.
    if not title_has_alt:
        while i < len(lines):
            s = lines[i].strip()
            if s.startswith("- ") or s.startswith("####") or s.startswith("#"):
                break
            out.append(resume_line(lines[i]))
            i += 1
    else:
        while i < len(lines):
            s = lines[i].strip()
            if s.startswith("- ") or s.startswith("####") or s.startswith("#") or has_resume_mark(lines[i]):
                break
            i += 1

    pending_header = None
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if s.startswith("####") or (s.startswith("#") and not s.startswith("##")):
            pending_header = ln
        elif has_resume_mark(ln):
            if pending_header is not None:
                out.append("")
                out.append(resume_line(pending_header))
                pending_header = None
            out.append(resume_line(ln))
        i += 1
    text = "\n".join(out)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def filter_star_section(body: str) -> str:
    kept = []
    for chunk in split_star_entries(body):
        if not chunk.startswith("**"):
            if has_resume_mark(chunk):
                kept.append(resume_text(chunk).strip())
            continue
        first = chunk.splitlines()[0]
        if has_resume_mark(first):
            kept.append(filter_entry_details(chunk))
    included = "\n".join(kept)
    for block in split_blocks(body):
        first = block.strip().splitlines()[0]
        if (
            has_resume_mark(block)
            and not first.startswith("**")
            and not first.startswith("- ")
            and not first.startswith("#")
            and resume_text(block).strip() not in included
        ):
            kept.append(resume_text(block).strip())
            included = "\n".join(kept)
    return "\n\n".join(kept)


def filter_hash_subsections(body: str, marker: str = "####") -> str:
    parts = re.split(rf"(?m)^({re.escape(marker)} .+)$", body)
    out = []
    preamble = parts[0].strip()
    if preamble and has_resume_mark(preamble):
        out.append(resume_text(preamble).strip())
    for i in range(1, len(parts), 2):
        heading, sub = parts[i], parts[i + 1]
        if not has_resume_mark(heading) and not has_resume_mark(sub):
            continue
        # A short alt on the heading alone becomes one compact bullet.
        if ALT.search(heading) and not has_resume_mark(sub):
            out.append(resume_line(heading))
            continue
        piece = resume_line(heading) + "\n" + resume_text(sub).rstrip()
        if has_resume_mark(sub):
            # Compact skill lines or marked bullets; drop the #### heading
            # when the line already carries the group label.
            kept_lines = []
            for ln in sub.splitlines():
                if not has_resume_mark(ln):
                    continue
                text = resume_line(ln).strip()
                if text and not text.startswith(("- ", "* ", "#")):
                    text = "- " + text
                kept_lines.append(text)
            piece = "\n".join(kept_lines)
        out.append(piece.strip())
    return "\n\n".join(out)


def filter_publications(body: str) -> str:
    parts = re.split(r"(?m)^(### .+)$", body)
    out = []
    for i in range(1, len(parts), 2):
        heading, sub = parts[i], parts[i + 1]
        notes, kept = [], []
        for block in split_blocks(sub):
            first = block.strip().splitlines()[0]
            if (
                first.startswith("\\*")
                or first.startswith("* ")
                or first.lower().startswith("unpublished")
                or re.search(r"corresponding author|presenting author", first, re.I)
            ):
                notes.append(resume_text(block).strip())
                continue
            if has_resume_mark(block):
                if ALT.search(first):
                    kept.append(resume_line(first))
                else:
                    kept.append(resume_text(block).strip())
        if kept:
            out.append(resume_line(heading) + "\n\n" + "\n\n".join(notes + kept))
    return "\n\n".join(out)


def filter_section(heading: str, body: str) -> tuple[str, str] | None:
    raw_heading = heading
    heading = strip_tags(heading).strip()
    heading_marked = has_resume_mark(raw_heading)
    if heading.lower() == "publications":
        body = filter_publications(body)
        return (heading, body) if body.strip() else None
    if heading_marked and not has_resume_mark(body):
        return heading, resume_text(body).strip()
    if re.search(r"(?m)^\*\*", body):
        body = filter_star_section(body)
        return (heading, body) if body.strip() else None
    if re.search(r"(?m)^#### ", body):
        body = filter_hash_subsections(body)
        return (heading, body) if body.strip() else None
    if heading_marked or has_resume_mark(body):
        # Apply short alts; if the heading is marked, keep the whole body.
        if heading_marked:
            return heading, resume_text(body).strip()
        kept = []
        for block in split_blocks(body):
            if has_resume_mark(block):
                kept.append(resume_text(block).strip())
        return (heading, "\n\n".join(kept)) if kept else None
    return None


def resume_markdown(src: str) -> str:
    header, sections = split_doc(src)
    filtered = {}
    for heading, body in sections:
        result = filter_section(heading, body)
        if result:
            filtered[result[0]] = result[1]
    parts = [strip_tags(header)]
    used = set()
    for src_name, label in RESUME_ORDER:
        body = filtered.get(src_name)
        if not body or not body.strip():
            continue
        parts.append(f"## {label}\n\n{body.strip()}")
        used.add(src_name)
    for name, body in filtered.items():
        if name not in used and body.strip():
            parts.append(f"## {name}\n\n{body.strip()}")
    return "\n\n".join(parts).strip() + "\n"


def pull_subsection(body: str, name: str) -> tuple[str, str]:
    parts = re.split(r"(?m)^(### .+)$", body)
    kept = [parts[0]]
    extracted = ""
    for i in range(1, len(parts), 2):
        title = parts[i][4:].strip()
        chunk = parts[i + 1] if i + 1 < len(parts) else ""
        if title.lower() == name.lower():
            extracted = chunk.strip()
        else:
            kept.append(parts[i] + chunk)
    return "".join(kept).strip(), extracted


def job_header(entry: str) -> tuple[str, str, list[str], str, str]:
    """Return (title, institution, metadata lines, leftover, proposal note)."""
    lines = entry.splitlines()
    title = inst = proposal = ""
    meta: list[str] = []
    rest_start = len(lines)
    for i, ln in enumerate(lines):
        s = ln.strip()
        if not s or s.startswith("<!--"):
            continue
        if s.startswith("**") and not title:
            m = re.match(r"\*\*(.+?)\*\*", s)
            title = m.group(1) if m else s
            continue
        if title and (s.startswith("- ") or s.startswith("#")):
            rest_start = i
            break
        if s.startswith("[PROPOSAL"):
            proposal = s
            continue
        if title and not inst:
            inst = s
        elif title:
            meta.append(s)
        rest_start = i + 1
    leftover = "\n".join(lines[rest_start:])
    return title, inst, meta, leftover, proposal


def teaching_items(job: str, title: str) -> tuple[list[str], list[str]]:
    courses, activities = [], []
    match = re.search(
        r"(?ms)^#### Teaching and Academic Leadership\s*\n(.*?)(?=^#### |\Z)",
        job,
    )
    if re.search(r"Course Builder", title, re.I):
        courses.append(
            "NTR 306: Fundamentals of Nutrition, OnRamps dual-enrollment program "
            "(Course Builder, 2026.01–Present)"
        )
    for ln in job.splitlines():
        s = ln.strip()
        if s.startswith("- ") and re.search(r"Supported undergraduate instruction", s):
            activities.append(s[2:].strip())
    if match:
        for ln in match.group(1).splitlines():
            s = ln.strip()
            if not s or s.startswith("<!--"):
                continue
            if s.startswith("- "):
                item = s[2:].strip()
                if re.match(
                    r"^(NUTR|HHS|H |NTR|Human Nutrition|Therapeutic|Ethical|Food Processing|Nutrition and LOHAS)",
                    item,
                ):
                    courses.append(item)
                elif "including:" not in item.lower():
                    activities.append(item)
    return courses, activities


def appointment_lines_html(positions: str) -> str:
    chunks = []
    for job in split_star_entries(positions):
        title, inst, _meta, _rest, proposal = job_header(job)
        if not title:
            continue
        line = html.escape(title)
        if inst:
            line += ", " + html.escape(inst)
        chunks.append(f"<p class='oneline'>{line}</p>")
        if proposal:
            chunks.append(f"<p class='proposal'>{html.escape(proposal)}</p>")
    return "\n".join(chunks)


def education_lines_html(body: str) -> str:
    chunks = []
    for job in split_star_entries(body):
        title, inst, _meta, _rest, _p = job_header(job)
        if not title:
            continue
        line = html.escape(title)
        if inst:
            line += ", " + html.escape(inst)
        chunks.append(f"<p class='oneline'>{line}</p>")
    return "\n".join(chunks)


def compact_skills_html(body: str) -> str:
    """Keep group headings and compact paragraphs; omit descriptive bullets."""
    parts = re.split(r"(?m)^(#### .+)$", body)
    out = []
    preamble = parts[0].strip()
    if preamble:
        lines = [ln for ln in preamble.splitlines() if ln.strip() and not ln.strip().startswith("- ")]
        if lines:
            out.append(bold_names_html(md_to_html("\n".join(lines))))
    for i in range(1, len(parts), 2):
        heading = strip_tags(parts[i][5:].strip())
        paras = []
        for ln in parts[i + 1].splitlines():
            s = ln.strip()
            if not s or s.startswith("- ") or s.startswith("<!--"):
                continue
            paras.append(strip_tags(s))
        if heading:
            out.append(f"<h3>{html.escape(heading)}</h3>")
        for para in paras:
            out.append(f"<p class='skill-line'>{html.escape(para)}</p>")
    return "\n".join(out)


def extract_teaching(positions: str) -> str:
    """Course lists and teaching activities, grouped by institution. No job-duty bullets."""
    blocks = []
    for job in split_star_entries(positions):
        title, inst, _meta, _extra, _prop = job_header(job)
        courses, activities = teaching_items(job, title)
        if not courses and not activities:
            continue
        head = inst or title
        period = title.split("—")[0].strip() if "—" in title else ""
        role = title.split("—", 1)[1].strip() if "—" in title else title
        bits = [f"<h3>{html.escape(head)}</h3>"]
        if role or period:
            bits.append(
                f"<p class='meta'>{html.escape(', '.join(x for x in (role, period) if x))}</p>"
            )
        if courses:
            bits.append("<ul class='courses'>")
            for c in courses:
                bits.append(f"<li>{html.escape(c)}</li>")
            bits.append("</ul>")
        if activities:
            bits.append("<ul class='teaching-notes'>")
            for a in activities:
                bits.append(f"<li>{html.escape(a)}</li>")
            bits.append("</ul>")
        blocks.append("\n".join(bits))
    return "\n".join(blocks)


def academic_parts(src: str) -> tuple[str, list[tuple[str, str, str]]]:
    header, sections = split_doc(src)
    header = strip_tags(header)
    raw = {strip_tags(h).strip(): strip_tags(b) for h, b in sections}

    positions = raw.get("Positions", "")
    pubs, talks = pull_subsection(raw.get("Publications", ""), "Conference presentations")
    teaching = extract_teaching(positions)

    bodies = {
        "Education": raw.get("Education", ""),
        "Positions": positions,
        "Expertise and Interests": raw.get("Expertise and Interests", ""),
        "Publications": pubs,
        "Presentations": talks,
        "Research Projects": raw.get("Research Projects", ""),
        "Teaching": teaching,
        "Grants": raw.get("Grants", ""),
        "Awards": raw.get("Awards", ""),
        "Service": raw.get("Service", ""),
        "Professional Memberships": raw.get("Professional Memberships", ""),
        "Licensure and Certifications": raw.get("Licensure and Certifications", ""),
        "Skills": raw.get("Skills", ""),
        "Media": raw.get("Media", ""),
        "Languages": raw.get("Languages", ""),
    }
    out = []
    for src_name, label in ACADEMIC_ORDER:
        body = bodies.get(src_name, "")
        if isinstance(body, str):
            body = body.strip()
        if not body:
            continue
        kind = {
            "Education": "edu",
            "Positions": "appts",
            "Publications": "pubs",
            "Presentations": "talks",
            "Teaching": "html",
            "Skills": "skills",
        }.get(src_name, "md")
        out.append((label, body, kind))
    return header, out


def md_to_html(text: str) -> str:
    return markdown.markdown(text, extensions=["extra", "sane_lists", "nl2br"])


def section_body(src: str, heading: str) -> str:
    pattern = rf"(?im)^## {re.escape(heading)}\s*$"
    match = re.search(pattern, src)
    if not match:
        return ""
    rest = src[match.end() :]
    nxt = re.search(r"(?m)^## ", rest)
    return rest[: nxt.start()] if nxt else rest


def parse_entry(block: str) -> dict | None:
    lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in block.splitlines() if ln.strip()]
    if not lines:
        return None
    first = lines[0]
    if first.startswith("\\*") or first.startswith("*") or first.lower().startswith("unpublished"):
        return {"note": first.lstrip("\\")}
    if len(lines) == 1 and not first.lower().startswith("http"):
        return {"title": first}

    title = lines[0]
    authors = venue = url = extra = ""
    for line in lines[1:]:
        if line.lower().startswith("http"):
            url = line
        elif re.search(r"Yang|Kickner|Huang|Pinchun", line, re.I) and not authors:
            authors = line
        elif not venue:
            venue = line
        else:
            extra = f"{extra} {line}".strip() if extra else line
    return {"title": title, "authors": authors, "venue": venue, "url": url, "extra": extra}


def em_and_bold(text: str) -> str:
    text = text.replace("\\*", "*")
    text = html.escape(text)
    text = re.sub(r"\*(.+?)\*", r"<i>\1</i>", text)
    text = NAME_BOLD.sub(r"<b>\1</b>", text)
    return text


def bold_names_html(text: str) -> str:
    return NAME_BOLD.sub(r"<b>\1</b>", text)


def render_numbered(body: str, list_class: str) -> str:
    groups = subsections(body)
    if not groups:
        groups = [("", body)]
    chunks = []
    for title, sub in groups:
        title = strip_tags(title).strip()
        if title:
            chunks.append(f"<h3>{html.escape(title)}</h3>")
        items = []
        for block in split_blocks(sub):
            item = parse_entry(block)
            if not item:
                continue
            if item.get("note"):
                chunks.append(f"<p class='note'>{em_and_bold(item['note'])}</p>")
                continue
            title_h = em_and_bold(item.get("title") or "")
            if item.get("url"):
                href = html.escape(item["url"], quote=True)
                title_h = f'<a href="{href}">{title_h}</a>'
            parts = []
            if item.get("authors"):
                parts.append(f'<span class="a">{em_and_bold(item["authors"])}</span>')
            if title_h:
                parts.append(f'<span class="t">{title_h}</span>')
            venue_bits = [b for b in (item.get("venue"), item.get("extra")) if b]
            if venue_bits:
                parts.append(f'<span class="v">{em_and_bold(" ".join(venue_bits))}</span>')
            items.append("<li>" + "".join(parts) + "</li>")
        if items:
            chunks.append(f'<ol class="{list_class}">' + "".join(items) + "</ol>")
    return "\n".join(chunks)


def resume_body_html(src: str) -> str:
    md = resume_markdown(src)
    body = bold_names_html(md_to_html(md))
    return body


def academic_body_html(src: str) -> str:
    header, sections = academic_parts(src)
    chunks = [bold_names_html(md_to_html(header))]
    for heading, body, kind in sections:
        chunks.append(f"<h2>{html.escape(heading)}</h2>")
        if kind == "edu":
            chunks.append(education_lines_html(body))
        elif kind == "appts":
            chunks.append(appointment_lines_html(body))
        elif kind == "pubs":
            chunks.append(render_numbered(body, "pubs"))
        elif kind == "talks":
            chunks.append(render_numbered(body, "pubs"))
        elif kind == "skills":
            chunks.append(compact_skills_html(body))
        elif kind == "html":
            chunks.append(body)
        else:
            chunks.append(bold_names_html(md_to_html(body)))
    return "\n".join(chunks)


def pdf_html(body: str, title: str, label: str, kind: str = "academic") -> str:
    update = f"<p class='updated'>Last update: {last_update_date()}</p>"
    match = re.search(r"<h2", body)
    if match:
        header = f"<p class='doc-label'>{html.escape(label)}</p>" + body[: match.start()] + update
        body = f'<div class="header">{header}</div>\n{body[match.start():]}'
    css = (HERE / "cv.css").read_text(encoding="utf-8")
    klass = "resume" if kind == "resume" else "academic"
    return (
        "<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'>"
        f"<title>{html.escape(title)}</title><style>{css}</style></head>"
        f"<body class='{klass}'>{body}</body></html>"
    )


def write_pdf(body: str, dest: Path, title: str, label: str, kind: str = "academic") -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    HTML(string=pdf_html(body, title, label, kind), base_url=str(HERE)).write_pdf(dest)


def render_about(src: str) -> str:
    src = strip_tags(src)
    pubs = section_body(src, "Publications")
    groups = {title.lower(): body for title, body in subsections(pubs)}
    chunks = ['    <section class="block" id="publications">', "      <h2>Publications</h2>"]
    first = True
    for key, label in ABOUT_SECTIONS:
        body = groups.get(key)
        if body is None:
            raise SystemExit(f"Missing Publications heading in cv.md: {label}")
        kicker = "      <p class=\"kicker\">" if first else "      <p class=\"kicker\" style=\"margin-top:28px\">"
        first = False
        chunks.append(f"{kicker}{html.escape(label)}</p>")
        entries = []
        for block in split_blocks(body):
            item = parse_entry(block)
            if not item:
                continue
            if item.get("note"):
                chunks.append(f'      <p class="note">{em_and_bold(item["note"])}</p>')
                continue
            title = em_and_bold(item["title"])
            if item.get("url"):
                href = html.escape(item["url"], quote=True)
                title_html = f'<a class="t" href="{href}">{title}</a>'
            else:
                title_html = f'<span class="t">{title}</span>'
            inner = [f"          {title_html}"]
            if item.get("authors") and key != "manuscripts in preparation":
                inner.append(f'          <div class="a">{em_and_bold(item["authors"])}</div>')
            venue_bits = []
            if item.get("venue"):
                venue_bits.append(item["venue"])
            if item.get("extra"):
                venue_bits.append(item["extra"])
            if venue_bits:
                inner.append(f'          <div class="v">{em_and_bold(" ".join(venue_bits))}</div>')
            entries.append("        <li>\n" + "\n".join(inner) + "\n        </li>")
        chunks.append('      <ul class="pubs">')
        chunks.extend(entries)
        chunks.append("      </ul>")
    chunks.append(
        '      <p class="note" style="margin-top:16px">Conference presentations are listed in the '
        '<a href="files/CV_Yang.pdf" download="CV_Yang.pdf">CV</a>.</p>'
    )
    chunks.append("    </section>")
    return "\n".join(chunks)


def update_about(src: str) -> None:
    text = ABOUT.read_text(encoding="utf-8")
    if START not in text or END not in text:
        raise SystemExit(f"about.html is missing {START} / {END} markers")
    block = START + "\n" + render_about(src) + "\n    " + END
    text = re.sub(re.escape(START) + r".*?" + re.escape(END), block, text, count=1, flags=re.S)
    ABOUT.write_text(text, encoding="utf-8")


def main() -> None:
    if not CV_MD.exists():
        sys.exit(f"Cannot find {CV_MD}")
    src = read_source()
    write_pdf(
        academic_body_html(src),
        CV_PDF,
        "Curriculum Vitae",
        "Curriculum Vitae",
        kind="academic",
    )
    write_pdf(
        resume_body_html(src),
        RESUME_PDF,
        "Resume",
        "Resume",
        kind="resume",
    )
    update_about(src)
    print(f"Wrote {CV_PDF.relative_to(ROOT)} ({CV_PDF.stat().st_size} bytes)")
    print(f"Wrote {RESUME_PDF.relative_to(ROOT)} ({RESUME_PDF.stat().st_size} bytes)")
    print(f"Updated publications in {ABOUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
