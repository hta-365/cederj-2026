import json
import os
import re
import html as html_lib

ROOT = r"c:\Users\DP-JU\Documents\AGATA\CEDERJ-2026"
PROVAO_DIR = os.path.join(ROOT, "provao")
OUT_DIR = os.path.join(ROOT, "webapp")
os.makedirs(OUT_DIR, exist_ok=True)

SUBJECTS = [
    {"id": "mat", "file": "02-matematica-provao.md", "name": "Matemática", "icon": "📐", "peso": 2.5, "badge": "PESO 2,5 • 15 pts", "eliminatoria": True},
    {"id": "fis", "file": "03-fisica-provao.md", "name": "Física", "icon": "⚡", "peso": 2.5, "badge": "PESO 2,5 • 15 pts", "eliminatoria": True},
    {"id": "por", "file": "04-portugues-provao.md", "name": "Português", "icon": "📘", "peso": 1.0, "badge": "ELIMINATÓRIA • 6 pts", "eliminatoria": True},
    {"id": "ing", "file": "05-ingles-provao.md", "name": "Inglês", "icon": "🇬🇧", "peso": 1.0, "badge": "3 pts rápidos", "eliminatoria": False},
    {"id": "bio", "file": "06-biologia-provao.md", "name": "Biologia", "icon": "🧬", "peso": 1.0, "badge": "6 pts", "eliminatoria": False},
    {"id": "qui", "file": "07-quimica-provao.md", "name": "Química", "icon": "🧪", "peso": 1.0, "badge": "6 pts", "eliminatoria": False},
    {"id": "geo", "file": "08-geografia-provao.md", "name": "Geografia", "icon": "🌍", "peso": 1.0, "badge": "6 pts", "eliminatoria": False},
    {"id": "his", "file": "09-historia-provao.md", "name": "História", "icon": "🏛️", "peso": 1.0, "badge": "6 pts", "eliminatoria": False},
]


def parse_braced(s, start):
    """Parse {...} starting at s[start] == '{', returns (content, next_index)."""
    if start >= len(s) or s[start] != '{':
        return "", start
    depth = 0
    i = start
    while i < len(s):
        if s[i] == '{':
            depth += 1
        elif s[i] == '}':
            depth -= 1
            if depth == 0:
                return s[start + 1:i], i + 1
        i += 1
    return s[start + 1:], len(s)


def latex_to_html(expr):
    """Convert LaTeX math expression into crisp offline HTML."""
    s = expr.strip()

    # Replace \left and \right and spacing commands
    s = re.sub(r'\\left\s*([\(\[\{\|])', r'\1', s)
    s = re.sub(r'\\right\s*([\)\]\}\|])', r'\1', s)
    s = s.replace(r'\!', '').replace(r'\,', '&thinsp;').replace(r'\;', ' ')
    s = s.replace(r'\qquad', '&emsp;&emsp;').replace(r'\quad', '&emsp;')
    s = s.replace(r'\ ', ' ')

    # Simple commands
    replacements = [
        (r'\Longleftrightarrow', ' ⟺ '),
        (r'\longrightarrow', ' ⟶ '),
        (r'\Longrightarrow', ' ⟹ '),
        (r'\rightleftharpoons', ' ⇄ '),
        (r'\implies', ' ⇒ '),
        (r'\Rightarrow', ' ⇒ '),
        (r'\iff', ' ⇔ '),
        (r'\to', ' → '),
        (r'\infty', '∞'),
        (r'\pm', '±'),
        (r'\times', '×'),
        (r'\cdot', '·'),
        (r'\div', '÷'),
        (r'\le', '≤'),
        (r'\ge', '≥'),
        (r'\neq', '≠'),
        (r'\approx', '≈'),
        (r'\cup', '∪'),
        (r'\cap', '∩'),
        (r'\pi', 'π'),
        (r'\Delta', 'Δ'),
        (r'\Omega', 'Ω'),
        (r'\rho', 'ρ'),
        (r'\lambda', 'λ'),
        (r'\theta', 'θ'),
        (r'\circ', '°'),
        (r'\ell', 'ℓ'),
        (r'\parallel', '∥'),
        (r'\dots', '…'),
        (r'\mathbb{R}', 'ℝ'),
        (r'\log', 'log'),
        (r'\cos', 'cos'),
        (r'\sen', 'sen'),
        (r'\sin', 'sen'),
        (r'\tg', 'tg'),
        (r'\tan', 'tg'),
    ]
    for k, v in replacements:
        s = s.replace(k, v)

    # \operatorname{...}, \text{...}, \mathbf{...}
    def replace_cmd(text, cmd, wrap_fmt):
        out = []
        i = 0
        while i < len(text):
            idx = text.find(cmd + '{', i)
            if idx == -1:
                out.append(text[i:])
                break
            out.append(text[i:idx])
            content, nxt = parse_braced(text, idx + len(cmd))
            out.append(wrap_fmt.format(latex_to_html(content)))
            i = nxt
        return ''.join(out)

    s = replace_cmd(s, r'\operatorname', '{}')
    s = replace_cmd(s, r'\text', '<span class="m-text">{}</span>')
    s = replace_cmd(s, r'\mathbf', '<strong>{}</strong>')
    s = replace_cmd(s, r'\vec', '<span class="m-vec">{}</span>')
    s = replace_cmd(s, r'\sqrt', '√<span class="m-sqrt">{}</span>')

    # \frac and \dfrac
    for fcmd in (r'\dfrac', r'\frac'):
        while fcmd + '{' in s:
            idx = s.find(fcmd + '{')
            num, nxt = parse_braced(s, idx + len(fcmd))
            den, nxt2 = parse_braced(s, nxt)
            frac_html = f'<span class="m-frac"><span class="m-num">{latex_to_html(num)}</span><span class="m-den">{latex_to_html(den)}</span></span>'
            s = s[:idx] + frac_html + s[nxt2:]

    # Superscripts and subscripts with braces: ^{...} and _{...}
    def replace_script(text, sym, tag):
        out = []
        i = 0
        while i < len(text):
            if text[i] == sym:
                if i + 1 < len(text) and text[i + 1] == '{':
                    content, nxt = parse_braced(text, i + 1)
                    out.append(f'<{tag}>{latex_to_html(content)}</{tag}>')
                    i = nxt
                    continue
                elif i + 1 < len(text) and (text[i + 1].isalnum() or text[i + 1] in '+-°'):
                    out.append(f'<{tag}>{text[i + 1]}</{tag}>')
                    i += 2
                    continue
            out.append(text[i])
            i += 1
        return ''.join(out)

    s = replace_script(s, '^', 'sup')
    s = replace_script(s, '_', 'sub')
    s = s.replace('{', '').replace('}', '')
    return s


def inline_md_to_html(text):
    """Convert inline markdown (with LaTeX, bold, italic, code, <u>) to HTML."""
    # Protect <u> and </u>
    text = text.replace('<u>', '@@U_OPEN@@').replace('</u>', '@@U_CLOSE@@')

    # Extract display math $$...$$ and inline math $...$
    math_tokens = []

    def store_display(m):
        idx = len(math_tokens)
        math_tokens.append(f'<div class="math-block">{latex_to_html(m.group(1))}</div>')
        return f'@@MATH_{idx}@@'

    def store_inline(m):
        idx = len(math_tokens)
        math_tokens.append(f'<span class="math-inline">{latex_to_html(m.group(1))}</span>')
        return f'@@MATH_{idx}@@'

    # Handle escaped \$ first
    text = text.replace(r'\$', '@@DOLLAR@@')
    text = re.sub(r'\$\$(.+?)\$\$', store_display, text, flags=re.S)
    text = re.sub(r'\$([^$\n]+?)\$', store_inline, text)

    # Escape HTML safely
    text = html_lib.escape(text)

    # Restore protected tags
    text = text.replace('@@U_OPEN@@', '<u class="q-underline">').replace('@@U_CLOSE@@', '</u>')
    text = text.replace('@@DOLLAR@@', '$')

    # Inline code
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    # Bold + italic
    text = re.sub(r'\*\*\*(.+?)\*\*\*', r'<strong><em>\1</em></strong>', text)
    # Bold
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    # Italic
    text = re.sub(r'(?<!\*)\*([^*\n]+?)\*(?!\*)', r'<em>\1</em>', text)

    # Restore math
    for idx, tok in enumerate(math_tokens):
        text = text.replace(f'@@MATH_{idx}@@', tok)

    return text


def md_block_to_html(md_text):
    """Convert a markdown block (headings, tables, lists, blockquotes, paragraphs) to HTML."""
    lines = md_text.strip().splitlines()
    out = []
    i = 0
    in_code = False
    code_buf = []

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Code fence
        if stripped.startswith('```'):
            if not in_code:
                in_code = True
                code_buf = []
            else:
                in_code = False
                out.append('<pre class="code-box">' + html_lib.escape('\n'.join(code_buf)) + '</pre>')
            i += 1
            continue
        if in_code:
            code_buf.append(line)
            i += 1
            continue

        if not stripped:
            i += 1
            continue

        # Display math block spanning line(s)
        if stripped.startswith('$$') and stripped.endswith('$$') and len(stripped) > 4:
            out.append(f'<div class="math-block">{latex_to_html(stripped[2:-2])}</div>')
            i += 1
            continue

        # Headings
        if stripped.startswith('#### '):
            out.append(f'<h4>{inline_md_to_html(stripped[5:])}</h4>')
            i += 1
            continue
        if stripped.startswith('### '):
            out.append(f'<h3>{inline_md_to_html(stripped[4:])}</h3>')
            i += 1
            continue
        if stripped.startswith('## '):
            out.append(f'<h2>{inline_md_to_html(stripped[3:])}</h2>')
            i += 1
            continue

        # Table
        if '|' in stripped and i + 1 < len(lines) and re.match(r'^\|?\s*:?-{2,}', lines[i + 1].strip()):
            header_cells = [c.strip() for c in stripped.strip('|').split('|')]
            i += 2
            rows = []
            while i < len(lines) and '|' in lines[i].strip() and lines[i].strip():
                rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')])
                i += 1
            t = '<div class="table-wrap"><table><thead><tr>'
            for h in header_cells:
                t += f'<th>{inline_md_to_html(h)}</th>'
            t += '</tr></thead><tbody>'
            for r in rows:
                t += '<tr>' + ''.join(f'<td>{inline_md_to_html(c)}</td>' for c in r) + '</tr>'
            t += '</tbody></table></div>'
            out.append(t)
            continue

        # Blockquote
        if stripped.startswith('>'):
            bq = []
            while i < len(lines) and lines[i].strip().startswith('>'):
                bq.append(lines[i].strip().lstrip('>').strip())
                i += 1
            out.append('<blockquote>' + '<br>'.join(inline_md_to_html(x) for x in bq) + '</blockquote>')
            continue

        # Unordered list
        if re.match(r'^[-*]\s+', stripped):
            items = []
            while i < len(lines) and re.match(r'^\s*[-*]\s+', lines[i]):
                item_txt = re.sub(r'^\s*[-*]\s+', '', lines[i])
                items.append(f'<li>{inline_md_to_html(item_txt)}</li>')
                i += 1
            out.append('<ul>' + ''.join(items) + '</ul>')
            continue

        # Ordered list
        if re.match(r'^\d+\.\s+', stripped):
            items = []
            while i < len(lines) and re.match(r'^\s*\d+\.\s+', lines[i]):
                item_txt = re.sub(r'^\s*\d+\.\s+', '', lines[i])
                items.append(f'<li>{inline_md_to_html(item_txt)}</li>')
                i += 1
            out.append('<ol>' + ''.join(items) + '</ol>')
            continue

        # Paragraph
        para = [stripped]
        i += 1
        while i < len(lines):
            nxt = lines[i].strip()
            if not nxt or nxt.startswith(('#', '>', '```', '$$')) or re.match(r'^([-*]|\d+\.)\s+', nxt):
                break
            if '|' in nxt and i + 1 < len(lines) and re.match(r'^\|?\s*:?-{2,}', lines[i + 1].strip()):
                break
            para.append(nxt)
            i += 1
        out.append('<p>' + '<br>'.join(inline_md_to_html(x) for x in para) + '</p>')

    return '\n'.join(out)


def parse_subject_md(filepath, subj_meta):
    with open(filepath, 'r', encoding='utf-8') as f:
        raw = f.read()

    # Split into topics by "# 🧩 TEMA"
    parts = re.split(r'(?m)^# 🧩\s+', raw)
    intro_note = ""
    if parts:
        # extract blockquote intro
        m = re.search(r'(?m)^>.*', parts[0])
        if m:
            intro_note = inline_md_to_html(m.group(0).lstrip('>').strip())

    topics = []
    q_counter = 0

    for part in parts[1:]:
        lines = part.splitlines()
        topic_title = lines[0].strip()
        body = '\n'.join(lines[1:])

        # Split lesson vs questions by "## 📝 Questões Reais"
        split_q = re.split(r'(?m)^## 📝\s+Questões Reais.*$', body, maxsplit=1)
        lesson_md = split_q[0]
        # Remove the leading "## 🎓 Aula Dinâmica..." heading since UI adds a clean header
        lesson_md = re.sub(r'(?m)^## 🎓.*$', '', lesson_md).strip()
        lesson_md = re.sub(r'(?m)^---\s*$', '', lesson_md).strip()
        lesson_html = md_block_to_html(lesson_md)

        questions_md = split_q[1] if len(split_q) > 1 else ""
        q_chunks = re.split(r'(?m)^### (Q\d+.*)$', questions_md)

        questions = []
        for idx in range(1, len(q_chunks), 2):
            q_counter += 1
            q_header = q_chunks[idx].strip()
            q_body = q_chunks[idx + 1].strip()
            q_body = re.sub(r'(?m)^---\s*$', '', q_body).strip()

            # Extract <details>...</details>
            det_match = re.search(r'<details>.*?<summary>.*?</summary>(.*?)</details>', q_body, flags=re.S)
            explanation_md = det_match.group(1).strip() if det_match else ""
            stem_and_opts = q_body[:det_match.start()].strip() if det_match else q_body

            # Extract options (A) to (D)
            opt_matches = list(re.finditer(r'(?m)^-\s*\*\*\(([A-D])\)\*\*\s*(.+)$', stem_and_opts))
            options = []
            if opt_matches:
                stem_md = stem_and_opts[:opt_matches[0].start()].strip()
                for om in opt_matches:
                    options.append({
                        "letter": om.group(1),
                        "html": inline_md_to_html(om.group(2).strip())
                    })
            else:
                stem_md = stem_and_opts

            # Determine correct answer from explanation_md (look for 🔵 **(X))
            ans_match = re.search(r'🔵\s*\*\*\(([A-D])\)', explanation_md)
            annulled = 'ANULADA' in q_header.upper() or 'QUESTÃO ANULADA' in explanation_md.upper()
            correct = None if annulled else (ans_match.group(1) if ans_match else None)

            # Extract exam tag (e.g. CEDERJ 2026.2 — Q36)
            tag_m = re.search(r'\((CEDERJ[^)]+)\)', q_header)
            exam_tag = tag_m.group(1) if tag_m else ""
            short_title = re.sub(r'^Q\d+\s*\([^)]*\)\s*[—–-]*\s*', '', q_header).strip()

            questions.append({
                "uid": f"{subj_meta['id']}-{q_counter:02d}",
                "num": q_counter,
                "examTag": exam_tag,
                "title": inline_md_to_html(short_title),
                "stemHtml": md_block_to_html(stem_md),
                "options": options,
                "correct": correct,
                "annulled": annulled,
                "explanationHtml": md_block_to_html(explanation_md)
            })

        topics.append({
            "title": inline_md_to_html(topic_title),
            "lessonHtml": lesson_html,
            "questions": questions
        })

    return {
        **subj_meta,
        "introNote": intro_note,
        "totalQuestions": q_counter,
        "topics": topics
    }


def main():
    data = []
    total_q = 0
    for s in SUBJECTS:
        fp = os.path.join(PROVAO_DIR, s["file"])
        parsed = parse_subject_md(fp, s)
        data.append(parsed)
        total_q += parsed["totalQuestions"]
        missing = [q["uid"] for t in parsed["topics"] for q in t["questions"] if not q["correct"] and not q["annulled"]]
        bad_opts = [q["uid"] for t in parsed["topics"] for q in t["questions"] if len(q["options"]) != 4]
        print(f"{s['name']:12s}: {parsed['totalQuestions']:2d} questões | temas: {len(parsed['topics'])} | sem gabarito: {missing} | opts!=4: {bad_opts}")

    print(f"TOTAL QUESTÕES PARSEADAS: {total_q}")

    # Load Redação reference HTML snippet
    with open(os.path.join(PROVAO_DIR, "01-redacao-provao.md"), "r", encoding="utf-8") as rf:
        redacao_md = rf.read()
    # Keep Parte 1, 2, 3 (before Parte 4 details) cleanly converted
    redacao_html = md_block_to_html(re.sub(r'<details>.*?</details>', '', redacao_md, flags=re.S))

    json_payload = json.dumps({"subjects": data, "redacaoHtml": redacao_html}, ensure_ascii=False)
    # Prevent </script> injection
    json_payload = json_payload.replace('</script>', '<\\/script>')

    template_path = os.path.join(OUT_DIR, "template.html")
    with open(template_path, "r", encoding="utf-8") as tf:
        tpl = tf.read()

    out_html = tpl.replace("__PROVAO_DATA_JSON__", json_payload)
    out_path = os.path.join(OUT_DIR, "provao-cederj.html")
    with open(out_path, "w", encoding="utf-8") as of:
        of.write(out_html)
    print(f"WEB APP GERADO: {out_path} ({os.path.getsize(out_path)/1024:.1f} KB)")


if __name__ == "__main__":
    main()
