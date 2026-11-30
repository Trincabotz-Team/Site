#!/usr/bin/env python3
import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page(viewport={"width": 1440, "height": 900})
        
        errors = []
        page.on("pageerror", lambda exc: errors.append(str(exc)))

        import os
        cwd = os.getcwd()
        url = f"file://{cwd}/index.html"
        await page.goto(url, wait_until="networkidle")

        print("--- Testing Initial Language (PT) ---")
        html_lang = await page.get_attribute("html", "lang")
        btn_label = await page.inner_text("#lang-toggle-label")
        hero_title_2 = await page.inner_text("[data-i18n='hero_title_2']")
        nav_about = await page.inner_text("[data-i18n='nav_about']")
        search_ph = await page.get_attribute("#project-search-input", "placeholder")
        print(f"HTML lang: {html_lang}, Button: {btn_label}")
        print(f"Hero Title 2: {hero_title_2}")
        print(f"Nav About: {nav_about}")
        print(f"Search PH: {search_ph}")
        assert btn_label == "PT", f"Expected PT, got {btn_label}"
        assert "COMBATE" in hero_title_2, "Expected Portuguese combat title"

        # Capture screenshot PT
        await page.screenshot(path=f"{cwd}/screenshot_lang_pt.png")

        print("\n--- Testing Switch to English (EN) ---")
        await page.click("#lang-toggle-btn")
        await page.wait_for_timeout(300)
        
        html_lang = await page.get_attribute("html", "lang")
        btn_label = await page.inner_text("#lang-toggle-label")
        hero_title_1 = await page.inner_text("[data-i18n='hero_title_1']")
        hero_title_2 = await page.inner_text("[data-i18n='hero_title_2']")
        nav_about = await page.inner_text("[data-i18n='nav_about']")
        search_ph = await page.get_attribute("#project-search-input", "placeholder")
        print(f"HTML lang: {html_lang}, Button: {btn_label}")
        print(f"Hero Title: {hero_title_1} {hero_title_2}")
        print(f"Nav About: {nav_about}")
        print(f"Search PH: {search_ph}")
        assert btn_label == "EN", f"Expected EN, got {btn_label}"
        assert html_lang == "en", f"Expected lang=en, got {html_lang}"
        assert nav_about == "About", f"Expected About, got {nav_about}"

        # Capture screenshot EN
        await page.screenshot(path=f"{cwd}/screenshot_lang_en.png")

        # Open Robot Modal in EN to check technical specs translation
        await page.evaluate("openRobotModal('asterion')")
        await page.wait_for_timeout(300)
        modal_content = await page.inner_text("#robot-modal-content")
        print("\nModal in EN:")
        print("Contains 'Weapon / Principle':", "Weapon / Principle" in modal_content)
        print("Contains 'Armor / Material':", "Armor / Material" in modal_content)
        print("Contains 'Specifications & Manufacturing':", "Specifications & Manufacturing" in modal_content)
        assert "Weapon / Principle" in modal_content, "Expected English weapon spec label"

        await page.screenshot(path=f"{cwd}/screenshot_modal_en.png")
        await page.evaluate("closeRobotModal()")
        await page.wait_for_timeout(200)

        print("\n--- Testing Switch to Spanish (ES) ---")
        await page.click("#lang-toggle-btn")
        await page.wait_for_timeout(300)

        html_lang = await page.get_attribute("html", "lang")
        btn_label = await page.inner_text("#lang-toggle-label")
        hero_title_1 = await page.inner_text("[data-i18n='hero_title_1']")
        hero_title_2 = await page.inner_text("[data-i18n='hero_title_2']")
        nav_about = await page.inner_text("[data-i18n='nav_about']")
        search_ph = await page.get_attribute("#project-search-input", "placeholder")
        print(f"HTML lang: {html_lang}, Button: {btn_label}")
        print(f"Hero Title: {hero_title_1} {hero_title_2}")
        print(f"Nav About: {nav_about}")
        print(f"Search PH: {search_ph}")
        assert btn_label == "ES", f"Expected ES, got {btn_label}"
        assert html_lang == "es", f"Expected lang=es, got {html_lang}"
        assert nav_about == "Acerca", f"Expected Acerca, got {nav_about}"

        # Capture screenshot ES
        await page.screenshot(path=f"{cwd}/screenshot_lang_es.png")

        # Open Robot Modal in ES
        await page.evaluate("openRobotModal('celeritas')")
        await page.wait_for_timeout(300)
        modal_content_es = await page.inner_text("#robot-modal-content")
        print("\nModal in ES:")
        print("Contains 'Arma / Principio':", "Arma / Principio" in modal_content_es)
        print("Contains 'Blindaje / Material':", "Blindaje / Material" in modal_content_es)
        print("Contains 'Especificaciones & Manufactura':", "Especificaciones & Manufactura" in modal_content_es)
        assert "Blindaje / Material" in modal_content_es, "Expected Spanish armor spec label"
        await page.screenshot(path=f"{cwd}/screenshot_modal_es.png")
        await page.evaluate("closeRobotModal()")
        await page.wait_for_timeout(200)

        print("\n--- Testing Cycle Back to PT ---")
        await page.click("#lang-toggle-btn")
        await page.wait_for_timeout(300)
        btn_label = await page.inner_text("#lang-toggle-label")
        print(f"Button after cycle: {btn_label}")
        assert btn_label == "PT", f"Expected PT after 3rd click, got {btn_label}"

        # Test mobile viewport dock labels
        print("\n--- Testing Mobile Viewport Dock Labels ---")
        await page.set_viewport_size({"width": 375, "height": 812})
        await page.wait_for_timeout(200)
        dock_text_pt = await page.inner_text("#mobile-dock")
        print(f"Mobile Dock PT: {dock_text_pt.split()}")

        await page.click("#lang-toggle-btn") # switch to EN
        await page.wait_for_timeout(200)
        dock_text_en = await page.inner_text("#mobile-dock")
        print(f"Mobile Dock EN: {dock_text_en.split()}")

        await page.click("#lang-toggle-btn") # switch to ES
        await page.wait_for_timeout(200)
        dock_text_es = await page.inner_text("#mobile-dock")
        print(f"Mobile Dock ES: {dock_text_es.split()}")

        print(f"\nErrors captured: {len(errors)}")
        if errors:
            for err in errors:
                print("Console error:", err)
        assert len(errors) == 0, "Console errors were encountered!"

        await browser.close()
        print("\nALL I18N TESTS PASSED WITH 100% SUCCESS!")

asyncio.run(main())
