#!/usr/bin/env python3
"""
build.py — camada gerada da Bibliotheca.

Lê os arquivos canônicos, deriva tudo o que é derivável, e escreve:
  _generated/index.json        o índice completo
  _generated/bibliotheca.html  a interface (arquivo único, abre localmente)
  _generated/artifact.html     a mesma interface no formato de artifact

Nada aqui é escrito à mão. Uma coleção nova aparece na interface por existir
em collections/ — não há nenhuma lista de coleções no código.

  python3 tools/build.py
"""
import os, re, json, glob, io, datetime
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GEN = os.path.join(ROOT, "_generated")


# --------------------------------------------------------------------------
# leitura
# --------------------------------------------------------------------------
def read(p):
    with io.open(p, encoding="utf-8") as f:
        return f.read()


# Cabeçalhos que falharam ao ser lidos. A build NÃO pode tratar isso como
# "arquivo sem dados": um arquivo canônico cujo cabeçalho não abre e fecha, ou
# cujo YAML não parseia, entra no índice como casca vazia e passa por todas as
# checagens — foi o que aconteceu em 2026-09-22, quando metade de um registro
# de obra foi destruída por uma expressão regular e a build fechou com
# `problemas 0`. A integridade referencial estava intacta porque não havia
# referência nenhuma a verificar.
FRONTMATTER_FAILURES = []


WORK_BODIES = {}


def frontmatter(path):
    """Devolve (dict, corpo markdown). Registra falha de leitura em vez de
    devolver um dicionário vazio em silêncio."""
    t = read(path)
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", t, re.S)
    if not m:
        FRONTMATTER_FAILURES.append((path, "cabeçalho não abre e fecha com ---"))
        return {}, t
    try:
        data = yaml.safe_load(m.group(1)) or {}
    except Exception as e:                       # YAML inválido não é dado vazio
        FRONTMATTER_FAILURES.append((path, "YAML inválido: %s" % type(e).__name__))
        return {}, m.group(2)
    if not isinstance(data, dict):
        FRONTMATTER_FAILURES.append((path, "cabeçalho não é um mapa YAML"))
        return {}, m.group(2)
    return data, m.group(2)


def load_yaml(path):
    return yaml.safe_load(read(path)) or {}


# --------------------------------------------------------------------------
# markdown mínimo (só o que os arquivos de review usam)
# --------------------------------------------------------------------------
def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def inline(s):
    s = esc(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\*\w])\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
    return s


def md(text):
    out, i = [], 0
    lines = text.split("\n")
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("---") and set(ln.strip()) == {"-"}:
            out.append("<hr>")
            i += 1
            continue
        h = re.match(r"^(#{1,6})\s+(.*)$", ln)
        if h:
            lv = min(len(h.group(1)) + 1, 6)
            out.append("<h%d>%s</h%d>" % (lv, inline(h.group(2)), lv))
            i += 1
            continue
        if ln.lstrip().startswith("|") and i + 1 < len(lines) and re.match(
                r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            hdr = [c.strip() for c in ln.strip().strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            out.append('<div class="tw"><table><thead><tr>' +
                       "".join("<th>%s</th>" % inline(c) for c in hdr) +
                       "</tr></thead><tbody>" +
                       "".join("<tr>" + "".join("<td>%s</td>" % inline(c) for c in r) +
                               "</tr>" for r in rows) + "</tbody></table></div>")
            continue
        if ln.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(lines[i].lstrip(">").strip())
                i += 1
            out.append("<blockquote>%s</blockquote>" % inline(" ".join(buf)))
            continue
        if re.match(r"^\s*[-*]\s+", ln):
            buf = []
            while i < len(lines) and re.match(r"^\s*[-*]\s+", lines[i]):
                buf.append(re.sub(r"^\s*[-*]\s+", "", lines[i]))
                i += 1
            out.append("<ul>" + "".join("<li>%s</li>" % inline(b) for b in buf) + "</ul>")
            continue
        if re.match(r"^\s*\d+\.\s+", ln):
            buf = []
            while i < len(lines) and re.match(r"^\s*\d+\.\s+", lines[i]):
                buf.append(re.sub(r"^\s*\d+\.\s+", "", lines[i]))
                i += 1
            out.append("<ol>" + "".join("<li>%s</li>" % inline(b) for b in buf) + "</ol>")
            continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(
                r"^(#{1,6}\s|\s*[-*]\s|\s*\d+\.\s|>|\|)", lines[i]):
            buf.append(lines[i].strip())
            i += 1
        if buf:
            out.append("<p>%s</p>" % inline(" ".join(buf)))
    return "\n".join(out)


# --------------------------------------------------------------------------
# REVALIDAÇÃO — predicados verificáveis sobre a evidência das lacunas.
#
# Uma conclusão curatorial guardada só em prosa envelhece em silêncio: a frase
# "zero fontes primárias" continua a ser exibida como achado atual muito depois
# de deixar de ser verdade. Cada `check` é reexecutado a cada build; quando
# deixa de valer, a lacuna é marcada `stale` no ÍNDICE — nunca nos arquivos
# canônicos, que a build não escreve. A prosa é sempre preservada.
# --------------------------------------------------------------------------
def _cmp(actual, expect):
    if isinstance(expect, dict):
        for op, v in expect.items():
            if op == "eq" and not actual == v: return False
            if op == "ne" and not actual != v: return False
            if op == "gt" and not actual > v: return False
            if op == "gte" and not actual >= v: return False
            if op == "lt" and not actual < v: return False
            if op == "lte" and not actual <= v: return False
        return True
    return actual == expect


def _members(idx, cid, after=None, before=None):
    """Membros de uma coleção, opcionalmente só os que ficam ENTRE duas obras."""
    col = idx["collections"].get(cid) or {}
    ms = [s for s in (col.get("sequence") or []) if s.get("kind") == "work"]
    if after:
        i = next((k for k, s in enumerate(ms) if s["work"] == after), None)
        ms = ms[i + 1:] if i is not None else []
    if before:
        j = next((k for k, s in enumerate(ms) if s["work"] == before), None)
        ms = ms[:j] if j is not None else ms
    return ms


def _match(idx, entry, where):
    """`where` casa campos da PARTICIPAÇÃO (role, demand, core) ou da OBRA."""
    w = idx["works"].get(entry.get("work")) or {}
    for k, v in (where or {}).items():
        val = entry[k] if k in entry else w.get(k)
        if isinstance(val, list):
            if v not in val: return False
        elif val != v:
            return False
    return True


def _regions(idx, cid):
    col = idx["collections"].get(cid) or {}
    return ((col.get("scope_map") or {}).get("regions") or [])


def _region_field(r, f):
    # tolera o esquema antigo, em que `coverage` se chamava `status`
    if f == "coverage" and "coverage" not in r and "status" in r:
        return r["status"]
    return r.get(f)


def _tensions(idx, cid):
    col = idx["collections"].get(cid) or {}
    t = col.get("tensions")
    if isinstance(t, dict): return t.get("pairs") or []
    return t or []


def run_check(chk, idx):
    """-> {ok: bool|None, actual, expect, error?}"""
    try:
        t = chk.get("type")
        if t == "count_members":
            ms = _members(idx, chk["collection"], chk.get("after"), chk.get("before"))
            n = len([m for m in ms if _match(idx, m, chk.get("where"))])
            return {"ok": _cmp(n, chk.get("expect")), "actual": n, "expect": chk.get("expect")}
        if t == "region":
            r = next((x for x in _regions(idx, chk["collection"])
                      if x.get("id") == chk["region"]), None)
            if r is None:
                return {"ok": False, "actual": "região inexistente", "expect": chk.get("expect")}
            got = {k: _region_field(r, k) for k in (chk.get("expect") or {})}
            ok = all(got[k] == v for k, v in (chk.get("expect") or {}).items())
            return {"ok": ok, "actual": got, "expect": chk.get("expect")}
        if t == "region_count":
            rs = _regions(idx, chk["collection"])
            n = len([r for r in rs if all(_region_field(r, k) == v
                                          for k, v in (chk.get("where") or {}).items())])
            return {"ok": _cmp(n, chk.get("expect")), "actual": n, "expect": chk.get("expect")}
        if t == "member_present":
            ids = [m["work"] for m in _members(idx, chk["collection"])]
            got = chk["work"] in ids
            exp = chk.get("expect", True)
            return {"ok": got == exp, "actual": got, "expect": exp}
        if t == "count_tensions":
            n = len(_tensions(idx, chk["collection"]))
            return {"ok": _cmp(n, chk.get("expect")), "actual": n, "expect": chk.get("expect")}
        if t == "tension_present":
            pairs = _tensions(idx, chk["collection"])
            a, b = chk["a"], chk["b"]
            got = any((p.get("a"), p.get("b")) in ((a, b), (b, a)) for p in pairs)
            exp = chk.get("expect", True)
            return {"ok": got == exp, "actual": got, "expect": exp}
        if t == "relation_count":
            w = idx["works"].get(chk["from"]) or {}
            types = chk.get("types")
            n = len([r for r in (w.get("relations") or [])
                     if isinstance(r, dict) and r.get("target") == chk["to"]
                     and (not types or r.get("type") in types)])
            return {"ok": _cmp(n, chk.get("expect")), "actual": n, "expect": chk.get("expect")}
        return {"ok": None, "error": "tipo de check desconhecido: %s" % t}
    except Exception as e:                                   # nunca derruba a build
        return {"ok": None, "error": "%s: %s" % (type(e).__name__, e)}


def revalidate(gap, idx, today):
    """Anota a lacuna com o resultado. Não escreve em nenhum arquivo canônico."""
    out, any_checked, any_failed = [], False, False
    for ev in (gap.get("evidence") or []):
        if isinstance(ev, str):                              # esquema antigo: só prosa
            out.append({"claim": ev, "checkable": False,
                        "reason": "evidência em prosa, sem predicado"})
            continue
        chk = ev.get("check")
        if chk is None:
            out.append({"claim": ev.get("claim"), "checkable": False,
                        "reason": ev.get("reason") or "sem predicado declarado"})
            continue
        checks = chk if isinstance(chk, list) else [chk]
        res = [dict(c, **run_check(c, idx)) for c in checks]
        holds = all(r.get("ok") is True for r in res)
        any_checked = True
        any_failed = any_failed or not holds
        out.append({"claim": ev.get("claim"), "checkable": True,
                    "holds": holds, "checks": res})
    gap["revalidation"] = {
        "checked": today,
        "status": ("stale" if any_failed else "current") if any_checked else "unverifiable",
        "evidence": out,
    }
    return gap


# --------------------------------------------------------------------------
# CAPA E AQUISIÇÃO — propriedades da PUBLICAÇÃO, nunca da obra.
#
# Aquisição não é evidência bibliográfica: vendedores são tier 6–7 e
# estabelecem apenas que o livro existe e pode ser comprado. Nada aqui toca
# `verdict`, prioridade ou qualquer juízo curatorial.
#
# O campo que impede a fabricação é `match_basis`: um anúncio só significa
# algo se soubermos COMO se sabe que é desta edição. `unconfirmed` guarda a
# pista e marca a entrada como não acionável.
# --------------------------------------------------------------------------
import base64, mimetypes


def _freshness(checked, cfg, today):
    if not checked:
        return "unchecked", None
    try:
        d = checked if isinstance(checked, datetime.date) else \
            datetime.date.fromisoformat(str(checked)[:10])
    except Exception:
        return "unchecked", None
    days = (datetime.date.fromisoformat(today) - d).days
    th = (cfg or {}).get("freshness_days") or {}
    if days <= (th.get("fresh") or 90):
        return "fresh", days
    if days <= (th.get("aging") or 365):
        return "aging", days
    return "stale", days


def process_acquisition(pub, pid, idx, issues):
    cfg = idx.get("config_acquisition") or {}
    today = idx["built"]
    retailers = cfg.get("retailers") or {}
    bases = cfg.get("match_basis") or {}
    ccfg = cfg.get("cover") or {}

    # ---- aquisição ----
    out = []
    for a in (pub.get("acquisition") or []):
        if not isinstance(a, dict):
            continue
        r = a.get("retailer")
        if r not in retailers:
            issues.append({"kind": "aquisicao-vendedor-desconhecido", "where": pid, "ref": r})
        mb = a.get("match_basis")
        if a.get("url") and not mb:
            issues.append({"kind": "aquisicao-sem-base-de-correspondencia",
                           "where": pid, "ref": a.get("url")})
        if mb and mb not in bases:
            issues.append({"kind": "aquisicao-base-invalida", "where": pid, "ref": mb})
        if a.get("url") and not a.get("checked"):
            issues.append({"kind": "aquisicao-sem-data-de-verificacao",
                           "where": pid, "ref": a.get("url")})
        a["actionable"] = bool((bases.get(mb) or {}).get("actionable"))
        a["retailer_name"] = (retailers.get(r) or {}).get("name") or r
        a["source_tier"] = (retailers.get(r) or {}).get("source_tier")
        a["freshness"], a["days_since_check"] = _freshness(a.get("checked"), cfg, today)
        out.append(a)
    pub["acquisition"] = out

    # ---- capa ----
    cov = pub.get("cover")
    if not cov:
        return                      # ausência de capa NÃO é problema
    for k in (ccfg.get("required_fields") or ["file", "source", "source_type", "checked"]):
        if not cov.get(k):
            issues.append({"kind": "capa-campo-obrigatorio-ausente", "where": pid, "ref": k})
    if cov.get("represents") not in (None, ccfg.get("represents") or "publication"):
        issues.append({"kind": "capa-representa-valor-invalido",
                       "where": pid, "ref": cov.get("represents")})
    cov.setdefault("represents", "publication")
    path = os.path.join(ROOT, str(cov.get("file") or ""))
    if not cov.get("file") or not os.path.exists(path):
        issues.append({"kind": "capa-arquivo-inexistente", "where": pid, "ref": cov.get("file")})
        return
    size = os.path.getsize(path)
    cov["bytes"] = size
    cov["freshness"], cov["days_since_check"] = _freshness(cov.get("checked"), cfg, today)
    cap = ccfg.get("embed_max_bytes") or 400000
    disp = _display_copy(path, ccfg.get("display_max_height"))
    if disp:                        # cópia leve só para a tela; o arquivo em covers/ não muda
        cov["data_uri"] = "data:image/webp;base64,%s" % base64.b64encode(disp).decode()
        cov["embedded"] = True
        cov["display_copy"] = True
    elif size <= cap:
        mime = mimetypes.guess_type(path)[0] or "image/jpeg"
        with open(path, "rb") as fh:
            cov["data_uri"] = "data:%s;base64,%s" % (mime, base64.b64encode(fh.read()).decode())
        cov["embedded"] = True
    else:
        cov["embedded"] = False
        cov["relative_path"] = "../" + str(cov.get("file"))
        issues.append({"kind": "capa-grande-demais-para-embutir", "where": pid,
                       "ref": "%d bytes > %d" % (size, cap)})


def _display_copy(path, max_h):
    """Cópia leve da capa para embutir na interface (config/acquisition.yaml,
    cover.display_max_height — decisão do Mathews, 2026-09-25). O original em
    covers/ fica intacto. Sem Pillow instalado, devolve None e a build embute o
    original, como antes."""
    if not max_h:
        return None
    try:
        from PIL import Image
        import io
    except ImportError:
        return None
    im = Image.open(path)
    im = im.convert("RGB")
    if im.height > max_h:
        im = im.resize((max(1, round(im.width * max_h / im.height)), max_h), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=80, method=4)
    return buf.getvalue()


def _pillow_available():
    try:
        import PIL  # noqa: F401
        return True
    except ImportError:
        return False


def _collection_image(d, cid, issues):
    """Foto de fundo do cartão da coleção (config/interface-rules.md §5).
    Fornecida pelo Mathews; sem foto, a interface usa o mosaico das capas."""
    img = d.get("image")
    if not img:
        return
    if not isinstance(img, dict) or not img.get("file"):
        issues.append({"kind": "imagem-colecao-campo-obrigatorio-ausente", "where": cid, "ref": "file"})
        d.pop("image", None)
        return
    path = os.path.join(ROOT, str(img["file"]))
    if not os.path.exists(path):
        issues.append({"kind": "imagem-colecao-arquivo-inexistente", "where": cid, "ref": img["file"]})
        d.pop("image", None)
        return
    mime = mimetypes.guess_type(path)[0] or "image/webp"
    with open(path, "rb") as fh:
        img["data_uri"] = "data:%s;base64,%s" % (mime, base64.b64encode(fh.read()).decode())
    # Máscara da escultura para o alto da página da coleção: o nome fica atrás
    # do busto (decisão do Mathews, 2026-12-25). Sai do brilho da própria
    # foto, com borda suave: o fundo escuro some, o busto fica. Sem Pillow, a
    # página mostra o nome por cima, e nada quebra.
    if _pillow_available():
        m = _bust_mask(path)
        if m:
            img["mask_uri"] = m


def _bust_mask(path):
    from PIL import Image, ImageFilter
    im = Image.open(path).convert("L")
    w = 360
    im = im.resize((w, max(1, round(im.height * w / im.width))), Image.LANCZOS)
    px = sorted(im.getdata())
    bg = px[len(px) // 20]
    t0, t1 = bg + 6, bg + 26
    a = im.point(lambda v: 0 if v <= t0 else 255 if v >= t1 else round(255 * (v - t0) / (t1 - t0)))
    # fecha as sombras de dentro do busto (olhos, barba, dobras), depois
    # devolve a borda ao lugar e a suaviza
    a = a.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.MinFilter(11))
    a = a.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.8))
    # Foto com fundo claro ou halo em volta do busto: o brilho não separa o
    # busto do fundo, e a máscara viraria um disco. Mede-se a borda da elipse;
    # se ela sai quase toda opaca, não há máscara (o nome fica na frente).
    W, H = a.size
    ring = [a.getpixel((x, y)) for y in range(0, H, 3) for x in range(0, W, 3)
            if 0.78 <= ((x - W / 2) / (W / 2)) ** 2 + ((y - H * .46) / (H / 2)) ** 2 <= 0.98]
    if ring and sum(ring) / len(ring) > 255 * 0.34:
        return None
    out = Image.new("RGBA", im.size, (255, 255, 255, 0))
    out.putalpha(a)
    buf = io.BytesIO()
    out.save(buf, "WEBP", quality=70)
    return "data:image/webp;base64,%s" % base64.b64encode(buf.getvalue()).decode()


# --------------------------------------------------------------------------
# índice
# --------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# SANIDADE DOS CARTÕES DE DECISÃO — acrescentado em 2026-09-27.
#
# Nasceu de um defeito real: o botão "Responder" copiava para a conversa a
# frase "opção X" mesmo quando o que havia sido escolhido era uma EDIÇÃO, e
# nos cartões de edição não existe opção nenhuma com aquela letra. A resposta
# colada apontava para algo que não existia no arquivo. O template foi
# corrigido; estas checagens existem para que a classe não volte por outro
# caminho — um cartão sem nada para clicar, sem recomendação, ou decidido sem
# registro do que foi decidido.
# ---------------------------------------------------------------------------
def _check_decision_card(x, issues):
    cid = x.get("id"); st = x.get("state")
    ops = x.get("options") or []; eds = x.get("editions") or []
    chaves = [o.get("key") for o in ops if o.get("key")]
    if st == "decidir":
        if not ops and not eds:
            issues.append({"kind": "cartao-sem-escolha", "where": cid,
                           "ref": "nada para clicar: nem opções nem edições"})
        if ops and not any(o.get("recommended") for o in ops) and not x.get("recommendation"):
            issues.append({"kind": "cartao-sem-recomendacao", "where": cid,
                           "ref": "nem opção recomendada, nem declaração de que a decisão é dele"})
        esperado = [chr(ord("A") + i) for i in range(len(chaves))]
        if chaves and chaves != esperado:
            issues.append({"kind": "cartao-letras-fora-de-ordem", "where": cid,
                           "ref": "opções %s; esperado %s" % (chaves, esperado)})
    if st == "decidida" and not x.get("decided"):
        issues.append({"kind": "cartao-decidido-sem-registro", "where": cid,
                       "ref": "state decidida sem bloco decided"})
    if st == "aguardando" and not x.get("waiting_for"):
        issues.append({"kind": "cartao-aguardando-sem-motivo", "where": cid,
                       "ref": "state aguardando sem waiting_for"})


def build():
    issues = []
    idx = {
        "built": datetime.date.today().isoformat(),
        "authors": {}, "works": {}, "collections": {}, "publications": {},
        "gaps": [], "proposals": [], "reviews": [],
        "state": {"works": {}, "publications": {}},
        "config": {}, "issues": issues,
    }

    p = os.path.join(ROOT, "config/writable-fields.yaml")
    if os.path.exists(p):
        idx["config"] = load_yaml(p)

    p = os.path.join(ROOT, "config/structural-proposals.yaml")
    if os.path.exists(p):
        idx["config_structural"] = load_yaml(p)

    p = os.path.join(ROOT, "config/acquisition.yaml")
    if os.path.exists(p):
        idx["config_acquisition"] = load_yaml(p)

    p = os.path.join(ROOT, "state/personal.yaml")
    if os.path.exists(p):
        st = load_yaml(p) or {}
        idx["state"] = {"works": st.get("works") or {},
                        "publications": st.get("publications") or {}}

    p = os.path.join(ROOT, "people/authors.yaml")
    if os.path.exists(p):
        for aid, a in (load_yaml(p) or {}).items():
            a = a or {}
            a.update({"id": aid, "works": []})
            idx["authors"][aid] = a

    # ---- obras -----------------------------------------------------------
    for f in sorted(glob.glob(os.path.join(ROOT, "works/*.md"))):
        d, body = frontmatter(f)
        wid = d.get("id") or os.path.basename(f)[:-3]
        d["id"] = wid
        WORK_BODIES[wid] = body
        d["body_html"] = md(body)
        d["memberships"] = []
        d["publications"] = []
        d["relations_in"] = []
        d.setdefault("authors", [])
        if not d["authors"] and d.get("author"):
            d["authors"] = [d["author"]]
        d.setdefault("relations", [])
        # CASCA VAZIA: registro que não tem autor, nem título original, nem
        # proveniência, nem procedência. Sete obras do acervo são legitimamente
        # anônimas (Bíblia, Gilgámesh, Corpus Hermeticum…) e TODAS trazem título
        # original e procedência — por isso a checagem exige a ausência de tudo,
        # e não só a de autor. Sinalizar as anônimas seria ruído, e uma lista de
        # problemas com ruído deixa de ser lida.
        if (not d["authors"] and not d.get("title_original")
                and not (d.get("provenance") or []) and not d.get("derived_from")):
            issues.append({"kind": "registro-vazio", "where": wid,
                           "ref": "sem autor, título original, proveniência ou procedência"})
        idx["works"][wid] = d
        for aid in d["authors"]:
            if aid in idx["authors"]:
                idx["authors"][aid]["works"].append(wid)
            else:
                issues.append({"kind": "autor-desconhecido", "where": wid, "ref": aid})

    # ---- coleções --------------------------------------------------------
    for f in sorted(glob.glob(os.path.join(ROOT, "collections/*.md"))):
        d, body = frontmatter(f)
        cid = d.get("id") or os.path.basename(f)[:-3]
        d["id"] = cid
        d["body_html"] = md(body)
        seq, movement, n = [], None, 0
        for e in (d.get("sequence") or []):
            if not isinstance(e, dict):
                continue
            if "movement" in e:
                movement = e["movement"]
                seq.append({"kind": "movement", **e})
            elif "work" in e:
                n += 1
                wid = e["work"]
                entry = {"kind": "work", "n": n, "movement": movement, **e}
                seq.append(entry)
                w = idx["works"].get(wid)
                if not w:
                    issues.append({"kind": "obra-inexistente", "where": cid, "ref": wid})
                    continue
                w["memberships"].append({
                    "collection": cid, "collection_title": d.get("title_pt", cid),
                    "n": n, "movement": movement,
                    "role": e.get("role"), "demand": e.get("demand"),
                    "core": bool(e.get("core")), "scope": e.get("scope"),
                    "optional": bool(e.get("optional")),
                    "why_here": e.get("why_here"), "why_here_by": e.get("why_here_by"),
                    "requires": e.get("requires") or [],
                    "publication_pref": e.get("publication_pref"),
                    "edition_pref": e.get("edition_pref"),
                    "perspective": e.get("perspective"),
                })
        d["sequence"] = seq
        d["member_count"] = n
        for pth in (d.get("paths") or []):
            for wid in (pth.get("works") or []):
                if wid not in idx["works"]:
                    issues.append({"kind": "obra-inexistente-em-caminho",
                                   "where": "%s/%s" % (cid, pth.get("id")), "ref": wid})
        _collection_image(d, cid, issues)
        idx["collections"][cid] = d

    # ---- publicações -----------------------------------------------------
    # Nome de exibição da editora (config/publishers.yaml): o arquivo guarda o
    # identificador curto; o índice leva o nome, para a interface não mostrar
    # "edicoes-70" onde deve aparecer "Edições 70".
    pub_names = load_yaml(os.path.join(ROOT, "config/publishers.yaml"))
    for f in sorted(glob.glob(os.path.join(ROOT, "publications/*.md"))):
        if os.path.basename(f).startswith("_"):
            continue
        d, body = frontmatter(f)
        pid = d.get("id") or os.path.basename(f)[:-3]
        process_acquisition(d, pid, idx, issues)
        d["id"] = pid
        d["body_html"] = md(body)
        if isinstance(d.get("publisher"), str) and d["publisher"] in pub_names:
            d["publisher"] = pub_names[d["publisher"]]
        # Caixas: cada livro traz as próprias páginas (contains[].pages); o
        # total da publicação é a soma. Se o total estiver escrito, tem de bater.
        vols = [c.get("pages") for c in (d.get("contains") or []) if isinstance(c, dict)]
        if any(v is not None for v in vols):
            if len(vols) < 2 or not all(isinstance(v, int) and v > 0 for v in vols):
                issues.append({"kind": "paginas-por-livro-incompletas", "where": pid})
            elif d.get("pages") is None:
                d["pages"] = sum(vols)
            elif d["pages"] != sum(vols):
                issues.append({"kind": "paginas-da-caixa-nao-batem", "where": pid,
                               "ref": f"{d['pages']} ≠ {sum(vols)}"})
        for c in (d.get("contains") or []):
            wid = c.get("work")
            w = idx["works"].get(wid)
            if not w:
                issues.append({"kind": "obra-inexistente-em-publicacao",
                               "where": pid, "ref": wid})
                continue
            w["publications"].append({"publication": pid,
                                      "title_as_published": d.get("title_as_published"),
                                      "publisher": d.get("publisher"),
                                      "year": d.get("year"), **c})
        idx["publications"][pid] = d

    # ---- edição de exibição (DERIVADA — nunca um campo digitado) ---------
    # Regra aprovada pelo Mathews em 2026-09-18 ("versão marcada"):
    #   1. `publication_pref` da participação → escolha DAQUELA coleção;
    #   2. publicação cujo veredito para esta obra é `recommended`;
    #   3. publicação única registrada → mostrada ATENUADA, `unassessed`;
    #   4. nada, ou ambiguidade entre várias sem veredito → sem capa.
    # A obra continua sem capa e sem edição: isto é exibição, não dado.
    # PRECEDÊNCIA (decisão do Mathews, 2026-09-22): posse → preferência da
    # coleção → veredito → publicação única.
    # AJUSTE (pedido do Mathews, 2026-10-10): no nível da OBRA (catálogo,
    # autor, busca) vale a mesma precedência — posse → edição escolhida para
    # uma coleção (`publication_pref`, a da primeira participação que tiver) →
    # veredito → publicação única → a de acesso mais fácil (português primeiro;
    # as demais línguas NÃO têm ordem entre si — config/bibliographic-rules.md
    # §F.2; depois em catálogo; com anúncio). Antes, uma escolha feita por cartão de
    # decisão só aparecia dentro da coleção e a obra ficava sem capa no resto
    # da interface. As duas últimas saem ATENUADAS: não são escolha dele.
    # A razão: uma edição que ele TEM é por onde ele lê a obra, independentemente
    # de qual é a melhor. Posse é fato sobre a estante; veredito é juízo sobre a
    # edição. O juízo não desloca o fato.
    # `tenho` é o único valor que conta como posse — `encomendado` ainda não
    # chegou, `quero-comprar` é intenção (config/writable-fields.yaml).
    pstate = (idx.get("state") or {}).get("publications") or {}

    def _owned(pubs):
        """Publicações desta obra que ele possui, em ordem estável. Um volume
        em que a obra está marcada como `alternative` não conta: ele foi
        comprado por outra obra, e a obra continua lida pela edição escolhida
        (decisão do Mathews, 2026-10-14; interface-rules §12)."""
        return sorted([p["publication"] for p in pubs
                       if (pstate.get(p["publication"]) or {}).get("ownership") == "tenho"
                       and p.get("verdict") != "alternative"])

    def _pref_state(wid, w, pref, verd):
        """Edição preferida na coleção. Quando ele escolhe uma edição marcada
        como alternativa e existe outra recomendada, a escolha dele vale e é
        mostrada, mas a recomendada fica indicada ao lado (decisão do Mathews,
        2026-11-02; interface-rules §17)."""
        if verd == "recommended":
            return {"publication": pref, "state": "chosen", "by_collection": True}
        rec = [p["publication"] for p in w["publications"]
               if p.get("verdict") == "recommended" and p["publication"] != pref]
        if verd == "alternative" and rec:
            return {"publication": pref, "state": "chosen", "by_collection": True,
                    "below_recommended": rec[0]}
        return {"publication": pref, "state": "unassessed", "by_collection": True}

    def _pref_de(wid, w):
        """Edição escolhida para a obra numa coleção, se houver uma válida."""
        for m in w["memberships"]:
            pref = m.get("publication_pref")
            pub = idx["publications"].get(pref) if pref else None
            if not pub:
                continue
            c = next((c for c in (pub.get("contains") or []) if c.get("work") == wid), None)
            if c is not None:
                return _pref_state(wid, w, pref, c.get("verdict"))
        return None

    def _acesso(pid):
        """Chave de ordenação: mais acessível primeiro. Só o português é
        preferido; as outras línguas não têm ordem entre si (§F.2)."""
        pub = idx["publications"].get(pid) or {}
        lang = (pub.get("language") or "").split("-")[0]
        return (lang != "pt",
                pub.get("availability_br") != "em-catalogo",
                not pub.get("acquisition"), pid)

    for wid, w in idx["works"].items():
        own = _owned(w["publications"])
        rec = [p for p in w["publications"] if p.get("verdict") == "recommended"]
        if own:
            # Mais de uma possuída: a recomendada entre elas desempata; senão a
            # primeira em ordem estável, para que a build seja reproduzível.
            recset = {p["publication"] for p in rec}
            pick = next((o for o in own if o in recset), own[0])
            w["display_edition"] = {"publication": pick, "state": "chosen",
                                    "by_ownership": True}
        elif _pref_de(wid, w):
            w["display_edition"] = _pref_de(wid, w)
        elif rec:
            w["display_edition"] = {"publication": rec[0]["publication"], "state": "chosen"}
        elif len(w["publications"]) == 1:
            w["display_edition"] = {"publication": w["publications"][0]["publication"],
                                    "state": "unassessed"}
        elif w["publications"]:
            pick = min((p["publication"] for p in w["publications"]), key=_acesso)
            w["display_edition"] = {"publication": pick, "state": "unassessed",
                                    "by_access": True}
        else:
            w["display_edition"] = None
        for m in w["memberships"]:
            # Posse vence também a preferência da coleção: a preferência diz por
            # onde esta coleção lê a obra, a posse diz por onde ele a lê de fato.
            if own:
                m["display_edition"] = w["display_edition"]
                continue
            pref = m.get("publication_pref")
            if not pref:
                m["display_edition"] = w["display_edition"]
                continue
            pub = idx["publications"].get(pref)
            if not pub or not any(c.get("work") == wid for c in (pub.get("contains") or [])):
                issues.append({"kind": "publication-pref-nao-contem-a-obra",
                               "where": "%s/%s" % (m["collection"], wid), "ref": pref})
                m["display_edition"] = w["display_edition"]
                continue
            verd = next((c.get("verdict") for c in pub["contains"] if c.get("work") == wid), None)
            m["display_edition"] = _pref_state(wid, w, pref, verd)

    # ---- relações inversas ----------------------------------------------
    INV = {"prerequisite_for": "requires", "prepares_for": "prepared_by",
           "responds_to": "answered_by",
           "criticizes": "criticized_by", "continues": "continued_by",
           "influenced_by": "influenced", "same_tradition_as": "same_tradition_as",
           "opposing_tradition_to": "opposing_tradition_to",
           "complements": "complements", "literary_treatment_of": "treated_literarily_by",
           "primary_source_for": "interprets", "commentary_on": "has_commentary",
           "part_of": "has_part"}
    for wid, w in idx["works"].items():
        for r in w["relations"]:
            if not isinstance(r, dict):
                continue
            t = idx["works"].get(r.get("target"))
            if not t:
                issues.append({"kind": "relacao-pendente", "where": wid,
                               "ref": r.get("target")})
                continue
            t["relations_in"].append({"type": INV.get(r.get("type"), r.get("type")),
                                      "original_type": r.get("type"),
                                      "target": wid, "note": r.get("note")})

    # ---- ordem de leitura (review/dependencias-de-leitura.md) ----------------
    # A ordem vive só na obra: `prerequisite_for` (dependência: não se lê B sem
    # A) e `prepares_for` (preparação: A ajuda, B se sustenta sozinho). A
    # coleção não declara `requires`: herda as dependências entre os seus
    # membros. Avisos (não reprovam): coleção que põe uma obra antes daquela
    # de que depende; "Como ler" que manda ler antes/depois de uma obra sem a
    # ligação registrada.
    deps_in = {}
    order_pairs = set()
    for wid, w in idx["works"].items():
        for r in w["relations"]:
            if not isinstance(r, dict): continue
            if r.get("type") in ("prerequisite_for", "prepares_for"):
                order_pairs.add(frozenset((wid, r.get("target"))))
            if r.get("type") == "prerequisite_for":
                deps_in.setdefault(r.get("target"), []).append(wid)
    order_warns = []
    for cid, c in idx["collections"].items():
        pos = {e["work"]: e["n"] for e in c.get("sequence") or [] if e.get("kind") == "work"}
        for e in c.get("sequence") or []:
            if e.get("kind") != "work": continue
            if "requires" in e:
                issues.append({"kind": "requires-na-colecao", "where": cid, "ref": e["work"]})
            req = [a for a in deps_in.get(e["work"], []) if a in pos]
            e["requires"] = req
            for a in req:
                if pos[a] > e["n"]:
                    order_warns.append({"where": "coleção %s" % cid,
                                        "ref": "%s vem antes de %s, de que depende" % (e["work"], a)})
        for wid in pos:
            for m in idx["works"][wid]["memberships"]:
                if m["collection"] == cid:
                    m["requires"] = [a for a in deps_in.get(wid, []) if a in pos]
    RX_ORD = re.compile(r"\b[Ll]eia\b[^.]*?\b(antes|depois)\b|\b(antes|depois) de ler\b")
    RX_OBRA = re.compile(r"\[\[obra:([^|\]]+)")
    for wid, w in idx["works"].items():
        body = WORK_BODIES.get(wid, "")
        mm = re.search(r"^## Como ler\s*\n(.*?)(?=^## |\Z)", body, re.M | re.S)
        if not mm: continue
        for sent in re.split(r"(?<=[.!?:])\s+", mm.group(1)):
            if not RX_ORD.search(sent) or re.search(r"\b[Ll]eia junto", sent): continue
            for tg in RX_OBRA.findall(sent):
                if tg != wid and frozenset((wid, tg)) not in order_pairs:
                    order_warns.append({"where": "obra %s" % wid,
                                        "ref": "Como ler pede ordem com %s sem ligação registrada" % tg})
    idx["order_warnings"] = order_warns

    # ---- conversas (conversations/*.yaml) — interface-rules §21 -------------
    # Uma pergunta, obras de coleções diferentes, sem sequência. A ordem não
    # se escreve aqui: vem das dependências das obras.
    idx["conversations"] = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "conversations/*.yaml"))):
        if os.path.basename(f).startswith("_"): continue
        where = os.path.relpath(f, ROOT)
        cv = load_yaml(f) or {}
        cvid = cv.get("id") or os.path.basename(f)[:-5]
        if cvid != os.path.basename(f)[:-5]:
            issues.append({"kind": "conversa-id-difere-do-arquivo", "where": where, "ref": cvid})
        if not cv.get("approved"):
            continue                                    # sem aprovação, não entra
        if not cv.get("question"):
            issues.append({"kind": "conversa-sem-pergunta", "where": where, "ref": None})
        ids, seen = [], set()
        for g in cv.get("groups") or []:
            for it in g.get("works") or []:
                wid = (it or {}).get("work")
                if wid not in idx["works"]:
                    issues.append({"kind": "conversa-obra-inexistente", "where": where, "ref": wid})
                elif wid in seen:
                    issues.append({"kind": "conversa-obra-repetida", "where": where, "ref": wid})
                else:
                    seen.add(wid); ids.append(wid)
        cols = set()
        for wid in ids:
            cols |= {m["collection"] for m in idx["works"][wid]["memberships"]}
        dep = {wid: [a for a in deps_in.get(wid, []) if a in seen] for wid in ids}
        n_dep = sum(1 for v in dep.values() if v)
        if len(ids) < 3:
            order_warns.append({"where": "conversa %s" % cvid, "ref": "tem menos de 3 obras"})
        if len(cols) < 2:
            order_warns.append({"where": "conversa %s" % cvid,
                                "ref": "todas as obras estão numa só coleção: isso é a coleção"})
        if ids and n_dep * 2 >= len(ids):
            order_warns.append({"where": "conversa %s" % cvid,
                                "ref": "%d de %d obras dependem de outra: parece uma coleção" % (n_dep, len(ids))})
        bases = [a for a in ids if any(a in v for v in dep.values())]
        cv.update({"id": cvid, "path": where, "works": ids, "requires": dep,
                   "start": [{"work": a, "needed_by": [w for w in ids if a in dep[w]]} for a in bases],
                   "collections": sorted(cols)})
        idx["conversations"][cvid] = cv
        for wid in ids:
            idx["works"][wid].setdefault("conversations", []).append(cvid)

    # ---- lacunas ---------------------------------------------------------
    for f in sorted(glob.glob(os.path.join(ROOT, "review/gaps/*.yaml"))):
        d = load_yaml(f)
        for g in (d.get("gaps") or []):
            g["collection"] = d.get("collection")
            idx["gaps"].append(g)
        if d.get("coverage"):
            c = idx["collections"].get(d.get("collection"))
            if c:
                c["coverage_note"] = d["coverage"]
        if d.get("memberships_not_gaps"):
            c = idx["collections"].get(d.get("collection"))
            if c:
                c["memberships_not_gaps"] = d["memberships_not_gaps"]
        if d.get("settled"):
            c = idx["collections"].get(d.get("collection"))
            if c:
                c["settled"] = d["settled"]

    # ---- propostas estruturais -------------------------------------------
    # Nível da COLEÇÃO: pergunta, escopo, nome, ou a suposição de que aquele
    # conjunto é uma coleção só. Ver config/structural-proposals.yaml.
    # A build não aplica nada; garante que nada foi aplicado sem decisão.
    spc = idx.get("config_structural") or {}
    TYPES = list((spc.get("types") or {}).keys()) or ["refine", "rename", "split", "merge"]
    STATUSES = list((spc.get("statuses") or {}).keys()) or ["open", "approved", "rejected"]
    REQ = spc.get("required_fields") or ["id", "type", "affects", "statement", "status"]
    APPROVER = ((spc.get("approval") or {}).get("approver")) or "voce"
    seen_ids = set()

    # ---- decisões (tela "Decisões", interface-rules §7) --------------------
    dpath = os.path.join(ROOT, "review/decisions.yaml")
    if os.path.exists(dpath):
        dd = yaml.safe_load(read(dpath)) or {}
        idx["decisions"] = [x for x in (dd.get("items") or []) if isinstance(x, dict)]
        for x in idx["decisions"]:
            for k in ("work",):
                if x.get(k) and x[k] not in idx["works"]:
                    issues.append({"kind": "decisao-obra-inexistente", "where": x.get("id"), "ref": x[k]})
            for e in (x.get("editions") or []):
                if e.get("pub") and e["pub"] not in idx["publications"]:
                    issues.append({"kind": "decisao-publicacao-inexistente", "where": x.get("id"), "ref": e["pub"]})
            if isinstance((x.get("decided") or {}).get("date"), (datetime.date,)):
                x["decided"]["date"] = x["decided"]["date"].isoformat()
            _check_decision_card(x, issues)
    else:
        idx["decisions"] = []

    for f in sorted(glob.glob(os.path.join(ROOT, "review/structural/*.yaml"))):
        if os.path.basename(f).startswith(spc.get("ignored_prefix") or "_"):
            continue
        d = load_yaml(f) or {}
        for pr in (d.get(spc.get("record_key") or "proposals") or []):
            pr["source_file"] = os.path.relpath(f, ROOT)
            pid = pr.get("id") or "(sem id)"
            for k in REQ:
                if pr.get(k) in (None, "", []):
                    issues.append({"kind": "proposta-campo-obrigatorio-ausente",
                                   "where": pid, "ref": k})
            if pid in seen_ids:
                issues.append({"kind": "proposta-id-duplicado", "where": pid, "ref": None})
            seen_ids.add(pid)
            if pr.get("type") not in TYPES:
                issues.append({"kind": "proposta-tipo-invalido", "where": pid,
                               "ref": pr.get("type")})
            st = pr.get("status") or (spc.get("default_status") or "open")
            pr["status"] = st
            if st not in STATUSES:
                issues.append({"kind": "proposta-status-invalido", "where": pid, "ref": st})
            for cid in (pr.get("affects") or []):
                if cid not in idx["collections"]:
                    issues.append({"kind": "proposta-colecao-inexistente",
                                   "where": pid, "ref": cid})
            # o portão: nada decidido sem decisão registrada, e só ele decide
            if st in ("approved", "rejected"):
                dec = pr.get("decision") or {}
                if not dec:
                    issues.append({"kind": "proposta-sem-decisao", "where": pid, "ref": st})
                else:
                    for k in (spc.get("decision_fields") or ["by", "date", "rationale"]):
                        if not dec.get(k):
                            issues.append({"kind": "proposta-decisao-incompleta",
                                           "where": pid, "ref": k})
                    if dec.get("by") and dec.get("by") != APPROVER:
                        issues.append({"kind": "proposta-aprovada-por-nao-usuario",
                                       "where": pid, "ref": dec.get("by")})
            idx["proposals"].append(pr)

    approved_ids = {p["id"] for p in idx["proposals"]
                    if p.get("status") == "approved" and p.get("id")}

    # ---- linhagem e aliases de coleção -----------------------------------
    # Campos OPCIONAIS. Ausentes = vazios; nenhuma coleção os tem hoje e
    # nenhum dado histórico foi inventado.
    alias_owner = {}
    for cid, col in idx["collections"].items():
        col.setdefault("id_aliases", [])
        col.setdefault("lineage", [])
        for al in col["id_aliases"]:
            if al in idx["collections"] or al in alias_owner:
                issues.append({"kind": "alias-de-colecao-em-conflito",
                               "where": cid, "ref": al})
            alias_owner[al] = cid
        for ln in col["lineage"]:
            ref = (ln or {}).get("proposal")
            if not ref:
                issues.append({"kind": "linhagem-sem-proposta", "where": cid, "ref": None})
            elif ref not in approved_ids:
                # mudança estrutural aplicada sem proposta aprovada que a autorize
                issues.append({"kind": "linhagem-sem-proposta-aprovada",
                               "where": cid, "ref": ref})

    # ---- revalidação das conclusões --------------------------------------
    # Depois de tudo indexado: reexecuta a evidência de cada lacuna contra o
    # estado ATUAL da biblioteca. Detectar é automático; propor obras não é.
    for g in idx["gaps"]:
        revalidate(g, idx, idx["built"])
    for pr in idx["proposals"]:
        revalidate(pr, idx, idx["built"])

    # ---- prosa de revisão ------------------------------------------------
    for f in sorted(glob.glob(os.path.join(ROOT, "review/*.md"))):
        d, body = frontmatter(f)
        idx["reviews"].append({"collection": d.get("collection"),
                               "kind": d.get("kind"), "date": str(d.get("date")),
                               "status": d.get("status"),
                               "path": os.path.relpath(f, ROOT),
                               "body_html": md(body)})

    # ---- lugar e tema das obras (config/lugar-tema.yaml) -----------------
    # Listas fechadas aprovadas em 2026-11-03 (cartão d-reg-lugar-tema).
    lt = load_yaml(os.path.join(ROOT, "config/lugar-tema.yaml")) or {}
    idx["lugar_tema"] = lt
    _pl, _th = lt.get("places") or {}, lt.get("themes") or {}
    for wid, w in idx["works"].items():
        for k, voc, lim in (("places", _pl, 3), ("themes", _th, 4)):
            vals = w.get(k) or []
            if not isinstance(vals, list):
                issues.append({"kind": "lugar-tema-formato", "where": wid, "ref": k}); continue
            for v in vals:
                if v not in voc:
                    issues.append({"kind": "lugar-tema-valor-desconhecido", "where": wid, "ref": "%s: %s" % (k, v)})
            if len(vals) > lim:
                issues.append({"kind": "lugar-tema-demais", "where": wid, "ref": "%s: %d" % (k, len(vals))})

    # ---- referências no texto: card de consulta (interface-rules §19) ------
    # Marcação: [[tipo:id|rótulo]] ou [[tipo:id|rótulo|por que aparece aqui]].
    # tipo = obra | edicao | pessoa | termo. Pessoa é autor da biblioteca
    # (people/authors.yaml) ou pessoa citada de fora (people/cited.yaml).
    idx["cited"] = {}
    for cid, c in (load_yaml(os.path.join(ROOT, "glossary/pessoas.yaml")) or {}).items():
        c = dict(c or {}); c["id"] = cid; idx["cited"][cid] = c
        if cid in idx["authors"]:
            issues.append({"kind": "pessoa-citada-duplicada", "where": "glossary/pessoas.yaml", "ref": cid})
    idx["terms"] = {}
    for tid, t in (load_yaml(os.path.join(ROOT, "glossary/termos.yaml")) or {}).items():
        t = dict(t or {}); t["id"] = tid; idx["terms"][tid] = t
    REF = re.compile(r"\[\[(obra|edicao|pessoa|termo):([^|\]]+)\|([^|\]]+)(?:\|([^\]]+))?\]\]")
    _exists = {"obra": lambda i: i in idx["works"], "edicao": lambda i: i in idx["publications"],
               "pessoa": lambda i: i in idx["authors"] or i in idx["cited"],
               "termo": lambda i: i in idx["terms"]}
    used = set()
    def _walk(where, v):
        if isinstance(v, str):
            for m in REF.finditer(v):
                used.add((m.group(1), m.group(2)))
                if not _exists[m.group(1)](m.group(2)):
                    issues.append({"kind": "referencia-desconhecida", "where": where,
                                   "ref": "%s:%s" % (m.group(1), m.group(2))})
        elif isinstance(v, dict):
            for x in v.values(): _walk(where, x)
        elif isinstance(v, list):
            for x in v: _walk(where, x)
    for coll in ("works", "collections", "publications", "cited", "terms", "authors"):
        for k, v in idx[coll].items():
            _walk("%s/%s" % (coll, k), v)
    for tid, t in idx["terms"].items():
        for w in t.get("works") or []:
            if w not in idx["works"]:
                issues.append({"kind": "termo-obra-inexistente", "where": "terms/" + tid, "ref": w})

    # Aviso (não reprova): nome de autor ou título de obra da biblioteca
    # citado sem marcação no texto que o leitor vê. Ver §19.
    def _sections(body_md):
        out, cur = {}, None
        for ln in body_md.split("\n"):
            h = re.match(r"^##\s+(.*)$", ln)
            if h: cur = h.group(1).strip(); out[cur] = []; continue
            if cur: out[cur].append(ln)
        return {k: "\n".join(v) for k, v in out.items()}
    units = []
    # A página da obra é um texto só: basta marcar a primeira menção nela
    # ("Sobre a obra", "Como ler" e as notas das relações, que a página mostra juntas).
    for wid, w in idx["works"].items():
        sec = _sections(WORK_BODIES.get(wid, ""))
        own, ow = set(w.get("authors") or []), {wid}
        parts = [sec.get(n) or "" for n in ("Sobre a obra", "Como ler")]
        for r in w.get("relations") or []:
            if isinstance(r, dict) and r.get("note"):
                parts.append(r["note"]); tg = r.get("target"); ow.add(tg)
                own |= set((idx["works"].get(tg) or {}).get("authors") or [])
        if any(parts): units.append(("obra %s" % wid, "\n".join(parts), own, ow))
    for cid, c in idx["collections"].items():
        for s_ in c.get("sequence") or []:
            if not isinstance(s_, dict): continue
            ww = idx["works"].get(s_.get("work")) or {}
            for k in ("why_here", "purpose"):
                if isinstance(s_.get(k), str):
                    units.append(("coleção %s · %s" % (cid, s_.get("work") or s_.get("title") or k),
                                  s_[k], set(ww.get("authors") or []), {s_.get("work")}))
    for pid, pb in idx["publications"].items():
        cs = [c_ for c_ in pb.get("contains") or [] if isinstance(c_, dict)]
        pw = {c_.get("work") for c_ in cs}           # obras do próprio volume
        pa = set()
        for w_ in pw: pa |= set((idx["works"].get(w_) or {}).get("authors") or [])
        for c_ in cs:
            if isinstance(c_.get("why"), str):
                units.append(("edição %s" % pid, c_["why"], pa, pw))
    amb = set((load_yaml(os.path.join(ROOT, "config/referencias.yaml")) or {}).get("surnames_ambiguous") or [])
    people_pat = []
    for aid, a in idx["authors"].items():
        if not a.get("works"): continue
        nm = (a.get("name_display") or "").replace(" Jr.", "").strip()
        sur = nm.split()[-1] if nm else ""
        pat = nm if (sur in amb or len(sur) < 4) else sur
        if pat: people_pat.append((aid, re.compile(r"(?<![\w-])%s(?![\w-])(?!\s+[A-ZÁÂÃÉÊÍÓÔÚÇ])" % re.escape(pat))))
    for cid_, c_ in idx["cited"].items():
        nm = c_.get("name") or ""
        sur = nm.split()[-1] if nm else ""
        pat = nm if (sur in amb or len(sur) < 4) else sur
        if pat: people_pat.append((cid_, re.compile(r"(?<![\w-])%s(?![\w-])(?!\s+[A-ZÁÂÃÉÊÍÓÔÚÇ])" % re.escape(pat))))
    amb_t = set((load_yaml(os.path.join(ROOT, "config/referencias.yaml")) or {}).get("titles_ambiguous") or [])
    title_pat = []
    for wid, w in idx["works"].items():
        if wid in amb_t: continue
        t = (w.get("title_pt") or w.get("title_en") or "").split(":")[0].strip()
        if len(t) >= 7 and " " in t:
            title_pat.append((wid, re.compile(r"(?<![\w-])%s(?![\w-])" % re.escape(t))))
    warns = []
    for where, txt, own_a, own_w in units:
        refd = set(m.group(2) for m in REF.finditer(txt))
        for m in REF.finditer(txt):          # obra marcada cobre os seus autores
            if m.group(1) == "obra":
                refd |= set((idx["works"].get(m.group(2)) or {}).get("authors") or [])
        plain = REF.sub(" ", txt)
        for aid, rx in people_pat:
            if aid in own_a or aid in refd: continue
            if rx.search(plain): warns.append({"where": where, "ref": "pessoa:" + aid})
        for wid, rx in title_pat:
            if wid in own_w or wid in refd: continue
            if rx.search(plain): warns.append({"where": where, "ref": "obra:" + wid})
    idx["ref_warnings"] = warns

    # ---- planos de leitura (plans/<ano>.yaml) ---------------------------
    # Lidos pela página "Guia do ano". A build só confere as referências: obra,
    # edição e mês precisam existir. Ver config/interface-rules.md §16.
    idx["plans"] = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "plans/*.yaml"))):
        pl = load_yaml(f) or {}
        where = os.path.relpath(f, ROOT)
        year = str(pl.get("year") or os.path.basename(f)[:-5])
        months = {}
        for m, items in (pl.get("months") or {}).items():
            try:
                mi = int(m)
            except (TypeError, ValueError):
                mi = 0
            if not 1 <= mi <= 12:
                issues.append({"kind": "plano-mes-invalido", "where": where, "ref": m})
                continue
            for it in items or []:
                ws = it.get("works") or ([it["work"]] if it.get("work") else [])
                if not ws:
                    issues.append({"kind": "plano-leitura-sem-obra", "where": where, "ref": mi})
                for w in ws:
                    if w not in idx["works"]:
                        issues.append({"kind": "plano-obra-inexistente", "where": where, "ref": w})
                if it.get("publication") and it["publication"] not in idx["publications"]:
                    issues.append({"kind": "plano-edicao-inexistente", "where": where,
                                   "ref": it["publication"]})
                for k in ("before", "after"):
                    w = (it.get(k) or {}).get("work")
                    if w and w not in idx["works"]:
                        issues.append({"kind": "plano-obra-inexistente", "where": where, "ref": w})
            months[str(mi)] = items or []
        for t in pl.get("threads") or []:
            for m in t.get("months") or []:
                if not (isinstance(m, int) and 1 <= m <= 12):
                    issues.append({"kind": "plano-mes-invalido", "where": where, "ref": m})
        notes = pl.get("thread_notes") or {}
        for k in notes:
            if k not in _pl and k not in _th and k not in (lt.get("thread_merge") or {}):
                issues.append({"kind": "plano-nota-de-fio-desconhecida", "where": where, "ref": k})
        idx["plans"][year] = {"year": year, "months": months, "thread_notes": notes,
                              "threads": pl.get("threads") or [], "path": where}

    # ---- obras sem coleção ----------------------------------------------
    for wid, w in idx["works"].items():
        if not w["memberships"]:
            w["orphan"] = not bool(w.get("pending_assignment"))
            if w["orphan"]:
                issues.append({"kind": "obra-sem-colecao", "where": wid, "ref": None})

    idx["counts"] = {
        "works": len(idx["works"]), "collections": len(idx["collections"]),
        "conversations": len(idx.get("conversations") or {}),
        "publications": len(idx["publications"]),
        # `authors` conta quem ASSINA obra. Tradutores e estabelecedores de
        # texto vivem no mesmo arquivo por não haver outro lugar para pessoas
        # que não são autores, e são contados à parte — somá-los a autores fazia
        # a interface anunciar mais autores do que obras. Corrigido 2026-09-12.
        "authors": len([a for a in idx["authors"].values()
                        if (a.get("role") or "author") == "author" and a.get("works")]),
        "people": len(idx["authors"]),
        "translators": len([a for a in idx["authors"].values()
                            if (a.get("role") or "author") != "author"]),
        "ref_warnings": len(idx.get("ref_warnings") or []),
        "order_warnings": len(idx.get("order_warnings") or []),
        # Pesquisa da OBRA (data, gênero, tradição, relações) e existência de
        # EDIÇÃO são coisas diferentes. O painel antigo fundia as duas e por
        # isso negava trabalho que estava feito.
        "works_researched_any": len([w for w in idx["works"].values()
                                     if w.get("research_status") in
                                     ("partially_researched", "fully_researched")]),
        "works_with_publication": len({c["work"] for pb in idx["publications"].values()
                                       for c in (pb.get("contains") or [])
                                       if c.get("work") in idx["works"]}),
        "gaps_open": len([g for g in idx["gaps"] if g.get("status") == "open"]),
        "gaps_stale": len([g for g in idx["gaps"] + idx["proposals"]
                           if (g.get("revalidation") or {}).get("status") == "stale"]),
        "gaps_unverifiable": len([g for g in idx["gaps"] + idx["proposals"]
                                  if (g.get("revalidation") or {}).get("status") == "unverifiable"]),
        "covers": len([p for p in idx["publications"].values() if (p.get("cover") or {}).get("embedded")]),
        "acquisition_sources": sum(len(p.get("acquisition") or [])
                                   for p in idx["publications"].values()),
        "acquisition_stale": sum(1 for p in idx["publications"].values()
                                 for a in (p.get("acquisition") or [])
                                 if a.get("freshness") == "stale"),
        "proposals": len(idx["proposals"]),
        "proposals_open": len([p for p in idx["proposals"] if p.get("status") == "open"]),
        "proposals_approved": len([p for p in idx["proposals"] if p.get("status") == "approved"]),
        "proposals_rejected": len([p for p in idx["proposals"] if p.get("status") == "rejected"]),
        "checks_run": sum(len(e.get("checks") or [])
                          for g in idx["gaps"]
                          for e in (g.get("revalidation") or {}).get("evidence") or [])
                     + sum(len(e.get("checks") or [])
                           for p in idx["proposals"]
                           for e in (p.get("revalidation") or {}).get("evidence") or []),
        "researched": len([w for w in idx["works"].values()
                           if w.get("research_status") == "fully_researched"]),
        "pending_assignment": len([w for w in idx["works"].values()
                                   if w.get("pending_assignment")]),
        "issues": len(issues),
    }
    # Falhas de LEITURA entram como problema, e entram por último para que
    # nenhuma etapa anterior possa engoli-las. Um arquivo que não foi lido não
    # tem referências pendentes — é por isso que a checagem referencial sozinha
    # dá `problemas 0` sobre um registro destruído.
    for path, motivo in FRONTMATTER_FAILURES:
        issues.append({"kind": "cabecalho-ilegivel",
                       "where": os.path.relpath(path, ROOT), "ref": motivo})
    idx["counts"]["issues"] = len(issues)
    idx["counts"]["unreadable"] = len(FRONTMATTER_FAILURES)
    return idx


# --------------------------------------------------------------------------
def jdefault(o):
    if isinstance(o, (datetime.date, datetime.datetime)):
        return o.isoformat()
    return str(o)


def main():
    idx = build()
    os.makedirs(GEN, exist_ok=True)
    with io.open(os.path.join(GEN, "index.json"), "w", encoding="utf-8") as f:
        json.dump(idx, f, ensure_ascii=False, indent=1, default=jdefault)

    tpl = read(os.path.join(ROOT, "tools/ui.template.html"))
    # O visual mora em tools/ui.styles.css (docs/interface.md).
    tpl = tpl.replace("/*__STYLES__*/", read(os.path.join(ROOT, "tools/ui.styles.css")), 1)
    # Gravura do alto do Início (a Biblioteca de Alexandria), embutida como as
    # fotos das coleções. Fica fora do index.json para não pesá-lo.
    home_path = os.path.join(ROOT, "images/home.webp")
    if os.path.exists(home_path):
        with open(home_path, "rb") as fh:
            idx["home_image"] = "data:image/webp;base64,%s" % base64.b64encode(fh.read()).decode()
    data = json.dumps(idx, ensure_ascii=False, default=jdefault).replace("</", "<\\/")
    page = tpl.replace("/*__DATA__*/null", data)

    # Favicon embutido, como as fontes e as capas: o documento continua sendo
    # um arquivo só. artifact.html não leva, porque quem o publica põe o head.
    fav = ""
    fav_path = os.path.join(ROOT, "images/favicon.svg")
    if os.path.exists(fav_path):
        with open(fav_path, "rb") as fh:
            fav = ("<link rel=\"icon\" type=\"image/svg+xml\" href=\"data:image/svg+xml;base64,%s\">\n"
                   % base64.b64encode(fh.read()).decode())
    with io.open(os.path.join(GEN, "bibliotheca.html"), "w", encoding="utf-8") as f:
        f.write("<!doctype html>\n<html lang=\"pt-BR\">\n<head>\n"
                "<meta charset=\"utf-8\">\n"
                "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n"
                + fav +
                # Aplicativo instalável (PWA): o manifesto e os ícones são
                # arquivos que tools/pages.py põe ao lado do index.html no site.
                # Abrindo o arquivo solto, os links só não acham nada.
                "<link rel=\"manifest\" href=\"manifest.webmanifest\">\n"
                "<link rel=\"apple-touch-icon\" href=\"icon-maskable-512.png\">\n"
                "<meta name=\"theme-color\" content=\"#0C0D10\">\n"
                "</head>\n<body>\n" + page + "\n</body>\n</html>\n")
    with io.open(os.path.join(GEN, "artifact.html"), "w", encoding="utf-8") as f:
        f.write(page)

    c = idx["counts"]
    print("obras %(works)d · coleções %(collections)d · publicações %(publications)d "
          "· autores %(authors)d · lacunas abertas %(gaps_open)d "
          "· pendentes %(pending_assignment)d · problemas %(issues)d" % c)
    print("aquisição: %(acquisition_sources)d fonte(s) · %(acquisition_stale)d desatualizada(s) "
          "· %(covers)d capa(s) embutida(s)" % c)
    print("propostas estruturais: %(proposals)d "
          "(abertas %(proposals_open)d · aprovadas %(proposals_approved)d "
          "· recusadas %(proposals_rejected)d)" % c)
    if not _pillow_available():
        print("   ⚠ Pillow ausente: as capas vão em tamanho original e a interface sai"
              " bem mais pesada (pip install -r requirements.txt)")
    print("revalidação: %(checks_run)d checks · %(gaps_stale)d lacuna(s) stale "
          "· %(gaps_unverifiable)d sem evidência verificável" % c)
    for g in idx["gaps"] + idx["proposals"]:
        rv = g.get("revalidation") or {}
        if rv.get("status") == "stale":
            print("   ~ STALE", g["id"])
            for e in rv.get("evidence") or []:
                if e.get("checkable") and not e.get("holds"):
                    for ch in e.get("checks") or []:
                        if ch.get("ok") is not True:
                            print("       %s: esperado %r, atual %r %s" % (
                                ch.get("type"), ch.get("expect"), ch.get("actual"),
                                ch.get("error") or ""))
    if idx["counts"].get("unreadable"):
        print("   ARQUIVO CANÔNICO NÃO LIDO — o índice está incompleto:")
        for path, motivo in FRONTMATTER_FAILURES:
            print("   ✖", os.path.relpath(path, ROOT), "—", motivo)
    for it in idx["issues"][:20]:
        print("   !", it["kind"], it["where"], it.get("ref") or "")


if __name__ == "__main__":
    main()
