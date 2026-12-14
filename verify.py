"""Verificação headless do RmdForge: exemplo, seções, badges, projetos, exportação, modelos, acessibilidade e mobile."""
import asyncio
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path("/home/hatch/workspace/rmdforge")
CHROME = "/home/hatch/workspace/mazora-run/chrome-headless-shell-linux64/chrome-headless-shell"


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        ctx = await browser.new_context(viewport={"width": 1280, "height": 900})
        page = await ctx.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        # Falha de rede ao carregar imagem externa (shields.io / stats) é
        # limitação do shell headless, não erro do app: o app mostra placeholder.
        page.on("console", lambda m: errors.append(m.text)
                if m.type == "error" and "Failed to load resource" not in m.text else None)

        await page.goto("http://127.0.0.1:8322/index.html", wait_until="networkidle")
        await page.wait_for_timeout(600)

        # 1) Exemplo carregado
        md = await page.evaluate("() => document.getElementById('mdOut').value")
        print("md começa com:", md.splitlines()[0])
        assert "Allyson Santos" in md, "exemplo não carregou"
        assert "github-readme-stats" in md and "allyxzs" in md, "stats não estão no md"
        assert "PianoMagic" in md and "PixelForge" in md, "projetos não estão no md"
        preview = await page.evaluate("() => document.getElementById('previewPane').innerText")
        assert "Allyson Santos" in preview, "prévia sem nome"
        print("exemplo ok; badges shields no md:", md.count("img.shields.io"))

        # 2) Desligar estatísticas -> some do markdown
        await page.click("#sStats")
        await page.click("#sLangs")
        md2 = await page.evaluate("() => document.getElementById('mdOut').value")
        assert "github-readme-stats" not in md2, "stats não sumiram"
        print("toggle de seções ok")
        await page.click("#sStats")
        await page.click("#sLangs")

        # 3) Trocar estilo do badge -> URLs mudam
        await page.select_option("#fBadgeStyle", "flat")
        md3 = await page.evaluate("() => document.getElementById('mdOut').value")
        assert "style=flat" in md3, "estilo flat não aplicado"
        print("estilo de badge ok")
        await page.select_option("#fBadgeStyle", "for-the-badge")

        # 4) Adicionar projeto manualmente
        await page.click("#btnAddProject")
        await page.fill(".proj:last-child input[data-k='name']", "Teste Projeto")
        await page.fill(".proj:last-child input[data-k='desc']", "Projeto de teste")
        await page.fill(".proj:last-child input[data-k='url']", "https://github.com/allyxzs/teste")
        md4 = await page.evaluate("() => document.getElementById('mdOut').value")
        assert "Teste Projeto" in md4 and "github.com/allyxzs/teste" in md4, "projeto manual não entrou"
        print("projeto manual ok")

        # 5) Baixar README.md: interceptar o blob
        await page.evaluate("""() => {
          window.__blobs = [];
          const orig = URL.createObjectURL.bind(URL);
          URL.createObjectURL = (b) => { window.__blobs.push(b); return orig(b); };
        }""")
        await page.click("#btnDownload")
        await page.wait_for_timeout(400)
        blob_text = await page.evaluate("async () => await window.__blobs[window.__blobs.length - 1].text()")
        textarea = await page.evaluate("() => document.getElementById('mdOut').value")
        assert blob_text == textarea, "download diferente do markdown exibido"
        print("download README.md ok,", len(blob_text), "chars")

        # 6) Modelo: salvar, recarregar, carregar
        await page.fill("#fTemplateName", "meu-perfil")
        await page.click("#btnSaveTemplate")
        await page.reload(wait_until="networkidle")
        await page.wait_for_timeout(500)
        # o autosave restaurou o estado; agora carregar o modelo salvo
        await page.select_option("#fTemplateSelect", "meu-perfil")
        await page.wait_for_timeout(300)
        name_after = await page.evaluate("() => document.getElementById('fName').value")
        assert name_after == "Allyson Santos", f"modelo não restaurou: {name_after}"
        print("modelo salvar/carregar ok")

        # 7) Buscar repos do GitHub (pode ser bloqueado no shell; o que vale é não quebrar)
        await page.click("#btnFetchRepos")
        await page.wait_for_timeout(5000)
        status = await page.evaluate("() => document.getElementById('fetchStatus').textContent")
        print("fetch repos status:", status)
        assert status, "fetch não deu retorno"

        # 8) Acessibilidade: nomes acessíveis, abas ARIA, aria-live, foco visível
        unnamed = await page.evaluate("""() => {
          const bad = [];
          document.querySelectorAll('input, select, textarea, button').forEach(el => {
            const name = (el.getAttribute('aria-label') || '').trim()
              || (el.labels && el.labels.length ? el.labels[0].textContent.trim() : '')
              || (el.textContent || '').trim() || (el.title || '').trim();
            if (!name) bad.push(el.tagName + '#' + (el.id || '?'));
          });
          return bad;
        }""")
        assert not unnamed, f"controles sem nome acessível: {unnamed}"
        proj_labels = await page.evaluate(
            "() => [...document.querySelectorAll('.proj input')].map(i => i.getAttribute('aria-label'))")
        assert proj_labels and all(l and "projeto" in l for l in proj_labels), proj_labels
        assert await page.evaluate("() => !document.querySelector('header img')"), "logo deveria ser emblema em código, sem imagem"

        tabs = await page.evaluate("""() => ({
          list: !!document.querySelector('[role="tablist"]'),
          previewSel: document.getElementById('tabPreview').getAttribute('aria-selected'),
          mdSel: document.getElementById('tabMd').getAttribute('aria-selected'),
          panels: document.querySelectorAll('[role="tabpanel"]').length,
          live: document.getElementById('liveStatus').getAttribute('aria-live'),
          fetchLive: document.getElementById('fetchStatus').getAttribute('aria-live'),
        })""")
        assert tabs == {"list": True, "previewSel": "true", "mdSel": "false",
                        "panels": 2, "live": "polite", "fetchLive": "polite"}, tabs
        await page.click("#tabMd")
        assert await page.evaluate(
            "() => document.getElementById('tabMd').getAttribute('aria-selected')") == "true"
        assert await page.evaluate(
            "() => document.getElementById('previewPane').classList.contains('hidden')")
        # seta esquerda volta para a prévia e move o foco
        await page.focus("#tabMd")
        await page.keyboard.press("ArrowLeft")
        assert await page.evaluate(
            "() => document.getElementById('tabPreview').getAttribute('aria-selected')") == "true"
        assert await page.evaluate("() => document.activeElement.id") == "tabPreview"
        print("abas ARIA + setas ok")

        # copiar anuncia no aria-live
        await page.click("#btnCopy")
        await page.wait_for_timeout(400)
        live_text = await page.evaluate("() => document.getElementById('liveStatus').textContent")
        assert live_text, "copiar não anunciou no aria-live"
        print("aria-live ok:", live_text)

        # foco visível ao navegar por teclado (skip link é o primeiro)
        await page.reload(wait_until="networkidle")
        await page.wait_for_timeout(500)
        await page.keyboard.press("Tab")
        focus_info = await page.evaluate("""() => {
          const el = document.activeElement;
          const cs = getComputedStyle(el);
          return {cls: el.className, style: cs.outlineStyle, width: cs.outlineWidth};
        }""")
        assert focus_info["cls"] == "skip", focus_info
        assert focus_info["style"] == "solid" and focus_info["width"] == "3px", focus_info
        await page.keyboard.press("Tab")
        focus2 = await page.evaluate("""() => {
          const cs = getComputedStyle(document.activeElement);
          return {id: document.activeElement.id, style: cs.outlineStyle, width: cs.outlineWidth};
        }""")
        assert focus2["style"] == "solid" and focus2["width"] == "3px", focus2
        print("foco visível ok:", focus_info, focus2)

        # 9) Mobile 390px sem overflow horizontal
        mob = await browser.new_context(viewport={"width": 390, "height": 844})
        mpage = await mob.new_page()
        await mpage.goto("http://127.0.0.1:8322/index.html", wait_until="networkidle")
        await mpage.wait_for_timeout(500)
        overflow = await mpage.evaluate(
            "() => document.documentElement.scrollWidth - window.innerWidth")
        assert overflow <= 1, f"overflow horizontal no mobile: {overflow}px"
        print("mobile 390px sem overflow ok")
        await mob.close()

        print("ERROS JS:", errors)
        assert not errors, f"erros de JS: {errors}"

        await page.screenshot(path=str(ROOT / "capturas" / "print-editor.png"))
        # aba Markdown
        await page.click("#tabMd")
        await page.wait_for_timeout(300)
        await page.screenshot(path=str(ROOT / "capturas" / "print-markdown.png"))
        print("prints ok")
        await browser.close()


asyncio.run(main())
print("TODOS OS TESTES PASSARAM")
