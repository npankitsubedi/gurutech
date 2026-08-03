import { test, expect } from "@playwright/test";

test.describe("Homepage — All Sections Visible", () => {
  test("loads with all sections visible", async ({ page }) => {
    await page.goto("/");
    await page.waitForLoadState("networkidle");

    // New sections
    await expect(page.locator("#hero")).toBeVisible();
    await expect(page.locator("#services")).toBeVisible();
    await expect(page.locator("#sectors")).toBeVisible();
    await expect(page.locator("#case-studies")).toBeVisible();
    await expect(page.locator("#about")).toBeVisible();
    await expect(page.locator("#technology")).toBeVisible();
    await expect(page.locator("#trust")).toBeVisible();
    await expect(page.locator("#contact")).toBeVisible();
    await expect(page.locator("footer")).toBeVisible();
    await expect(page.locator('nav[aria-label="Main navigation"]')).toBeVisible();
  });
});

test.describe("Navigation — Smooth Scroll", () => {
  test("clicking nav links scrolls to target sections", async ({ page }) => {
    await page.goto("/");
    await page.waitForLoadState("networkidle");

    // Click "Services" nav link
    await page.click('nav[aria-label="Main navigation"] a:has-text("Services")');
    await page.waitForTimeout(900); // Wait for scroll

    // Services section should be near top of viewport
    const servicesBox = await page.locator("#services").boundingBox();
    expect(servicesBox!.y).toBeLessThan(120); // Should be near top (accounting for navbar)
  });
});

test.describe("Responsive — No Horizontal Overflow", () => {
  const viewports = [375, 768, 1024, 1440];

  for (const width of viewports) {
    test(`no horizontal overflow at ${width}px`, async ({ page }) => {
      await page.setViewportSize({ width, height: 800 });
      await page.goto("/");
      await page.waitForLoadState("networkidle");

      const hasOverflow = await page.evaluate(() => {
        return document.body.scrollWidth > document.body.clientWidth;
      });
      expect(hasOverflow).toBe(false);
    });
  }
});

test.describe("Mobile Menu", () => {
  test("hamburger opens menu with navigation links", async ({ page }) => {
    await page.setViewportSize({ width: 375, height: 812 });
    await page.goto("/");
    await page.waitForLoadState("domcontentloaded");

    const hamburger = page.getByLabel("Open navigation menu");
    await expect(hamburger).toBeVisible();
    await hamburger.click();

    // Mobile nav should be visible with all links
    const mobileNav = page.locator('nav[aria-label="Mobile navigation"]');
    await expect(mobileNav).toBeVisible();
    await expect(mobileNav.getByText("Services")).toBeVisible();
    await expect(mobileNav.getByText("Sectors")).toBeVisible();
    await expect(mobileNav.getByText("Case Studies")).toBeVisible();
    await expect(mobileNav.getByText("About")).toBeVisible();
    await expect(mobileNav.getByText("Contact")).toBeVisible();
  });
});

test.describe("Reduced Motion", () => {
  test("content visible immediately without animation delay", async ({ page }) => {
    await page.emulateMedia({ reducedMotion: "reduce" });
    await page.goto("/");
    await page.waitForLoadState("networkidle");

    // All sections should be immediately visible
    await expect(page.locator("#hero")).toBeVisible();
    await expect(page.locator("#services")).toBeVisible();
    await expect(page.locator("#sectors")).toBeVisible();
    await expect(page.locator("#contact")).toBeVisible();
    await expect(page.locator("footer")).toBeVisible();
  });
});

test.describe("Keyboard Navigation", () => {
  test("can tab through interactive elements", async ({ page }) => {
    await page.goto("/");
    await page.waitForLoadState("networkidle");

    // Tab to skip-to-content then nav links
    await page.keyboard.press("Tab");
    const firstFocused = page.locator(":focus");
    await expect(firstFocused).toBeVisible();

    await page.keyboard.press("Tab");
    const secondFocused = page.locator(":focus");
    await expect(secondFocused).toBeVisible();
  });
});
