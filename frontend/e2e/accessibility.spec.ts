import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test.describe('Accessibility - WCAG AA Compliance', () => {
  test('homepage passes axe-core WCAG AA checks', async ({ page }) => {
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.goto('/');
    await page.waitForLoadState('networkidle');

    const accessibilityScanResults = await new AxeBuilder({ page })
      .withTags(['wcag2a', 'wcag2aa'])
      .analyze();

    expect(accessibilityScanResults.violations).toEqual([]);
  });

  test('color contrast ratios meet WCAG AA for all text elements', async ({ page }) => {
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.goto('/');
    await page.waitForLoadState('networkidle');

    const contrastResults = await new AxeBuilder({ page })
      .withRules(['color-contrast'])
      .analyze();

    expect(contrastResults.violations).toEqual([]);
  });
});

test.describe('Accessibility - Keyboard Navigation', () => {
  test('all interactive elements are keyboard focusable', async ({ page }) => {
    await page.goto('/');
    await page.waitForLoadState('networkidle');

    // Tab through elements and verify focus is visible
    await page.keyboard.press('Tab');
    const firstFocused = page.locator(':focus');
    await expect(firstFocused).toBeVisible();

    // Continue tabbing to verify multiple elements are reachable
    await page.keyboard.press('Tab');
    const secondFocused = page.locator(':focus');
    await expect(secondFocused).toBeVisible();

    // Verify focused element is interactive (link, button, or input)
    const tagName = await secondFocused.evaluate(el => el.tagName.toLowerCase());
    const role = await secondFocused.getAttribute('role');
    const tabIndex = await secondFocused.getAttribute('tabindex');
    const isInteractive = ['a', 'button', 'input', 'select', 'textarea'].includes(tagName)
      || role === 'button'
      || role === 'link'
      || tabIndex === '0';
    expect(isInteractive).toBe(true);
  });

  test('all buttons have accessible names', async ({ page }) => {
    await page.goto('/');
    await page.waitForLoadState('networkidle');

    const buttons = page.locator('button');
    const count = await buttons.count();

    for (let i = 0; i < count; i++) {
      const button = buttons.nth(i);
      const ariaLabel = await button.getAttribute('aria-label');
      const ariaLabelledBy = await button.getAttribute('aria-labelledby');
      const textContent = await button.textContent();
      const title = await button.getAttribute('title');

      const hasAccessibleName = !!(
        ariaLabel?.trim() ||
        ariaLabelledBy?.trim() ||
        textContent?.trim() ||
        title?.trim()
      );
      expect(hasAccessibleName, `Button at index ${i} lacks an accessible name`).toBe(true);
    }
  });

  test('all links have accessible names', async ({ page }) => {
    await page.goto('/');
    await page.waitForLoadState('networkidle');

    const links = page.locator('a');
    const count = await links.count();

    for (let i = 0; i < count; i++) {
      const link = links.nth(i);
      const ariaLabel = await link.getAttribute('aria-label');
      const ariaLabelledBy = await link.getAttribute('aria-labelledby');
      const textContent = await link.textContent();
      const title = await link.getAttribute('title');

      const hasAccessibleName = !!(
        ariaLabel?.trim() ||
        ariaLabelledBy?.trim() ||
        textContent?.trim() ||
        title?.trim()
      );
      expect(hasAccessibleName, `Link at index ${i} lacks an accessible name`).toBe(true);
    }
  });
});

test.describe('Accessibility - Touch Targets (Mobile)', () => {
  test('touch targets are at least 44x44px on mobile viewport', async ({ page }) => {
    // Set mobile viewport (iPhone 14 size)
    await page.setViewportSize({ width: 390, height: 844 });
    await page.goto('/');
    await page.waitForLoadState('networkidle');

    // Check visible buttons meet minimum touch target size
    const buttons = page.locator(
      'button:visible:not([aria-label="Open Next.js Dev Tools"])'
    );
    const buttonCount = await buttons.count();

    for (let i = 0; i < Math.min(buttonCount, 15); i++) {
      const el = buttons.nth(i);
      const box = await el.boundingBox();
      if (box) {
        expect(
          box.height >= 44,
          `Button ${i} height is ${box.height}px, expected >= 44px`
        ).toBe(true);
        expect(
          box.width >= 44,
          `Button ${i} width is ${box.width}px, expected >= 44px`
        ).toBe(true);
      }
    }
  });

  test('touch targets are at least 44x44px on tablet viewport', async ({ page }) => {
    await page.setViewportSize({ width: 768, height: 1024 });
    await page.goto('/');
    await page.waitForLoadState('networkidle');

    // Check visible interactive elements
    const interactiveElements = page.locator('button:visible, a:visible');
    const count = await interactiveElements.count();

    for (let i = 0; i < Math.min(count, 15); i++) {
      const el = interactiveElements.nth(i);
      const box = await el.boundingBox();
      if (box && box.width > 0 && box.height > 0) {
        // Verify minimum touch target for primary navigation and CTA elements
        const tagName = await el.evaluate(el => el.tagName.toLowerCase());
        if (tagName === 'button') {
          expect(
            box.height >= 44,
            `Interactive element ${i} height is ${box.height}px, expected >= 44px`
          ).toBe(true);
          expect(
            box.width >= 44,
            `Interactive element ${i} width is ${box.width}px, expected >= 44px`
          ).toBe(true);
        }
      }
    }
  });
});
