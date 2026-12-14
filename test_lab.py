import asyncio, json
from playwright.async_api import async_playwright

SRC = "/home/ubuntu/upload/laboratorio_contabil(3).html"

PAGES = ["Painel","Empresas","Plano","Config","Lancamentos","Encerramento","Livros",
         "Diario","Razao","Balancete","Balanco","DRE","DMPL","DFC","Notas",
         "Tributos","Simulador","Agenda","Legislacao","SPED","Exercicios","Backup"]

async def main():
    errors, logs = [], []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width":1440,"height":900})
        pg.on("console", lambda m: logs.append(f"{m.type}: {m.text}") if m.type in ("error","warning") else None)
        pg.on("pageerror", lambda e: errors.append(str(e)))
        await pg.goto("file://" + SRC)
        await pg.wait_for_timeout(500)
        # capa
        await pg.screenshot(path="/home/ubuntu/shots/01_capa.png")
        await pg.fill("#studentName", "Aluno Teste")
        await pg.fill("#studentPolo", "Polo SP")
        await pg.click("#cover button[type=submit], #cover .btn.big")
        await pg.wait_for_timeout(400)
        await pg.screenshot(path="/home/ubuntu/shots/02_menu.png", full_page=True)
        results = {}
        for i, name in enumerate(PAGES):
            try:
                await pg.evaluate(f"go('{name}')")
                await pg.wait_for_timeout(250)
                txt = await pg.inner_text("#view")
                results[name] = {"ok": len(txt.strip()) > 20, "chars": len(txt.strip())}
                if name in ("Painel","Balanco","DRE","Tributos","Simulador","Diario","Exercicios","Backup","Livros","Balancete"):
                    await pg.screenshot(path=f"/home/ubuntu/shots/{i+3:02d}_{name}.png", full_page=True)
            except Exception as e:
                results[name] = {"ok": False, "error": str(e)}
        # teste de lançamento rápido
        await pg.evaluate("go('Lancamentos')")
        await pg.wait_for_timeout(200)
        html = await pg.inner_text("#view")
        # reload persistence
        await pg.reload(); await pg.wait_for_timeout(400)
        persisted = await pg.evaluate("state.student.name")
        await b.close()
    print(json.dumps({"pages": results, "errors": errors, "warnings": logs[:10],
                      "persisted_student": persisted,
                      "lancamentos_sample": html[:200]}, ensure_ascii=False, indent=1))

asyncio.run(main())
