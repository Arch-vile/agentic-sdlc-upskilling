import { test, expect } from '@playwright/test';

test('Open the greeting from a local checkout', async ({ page }) => {
  await page.goto('/');

  await expect(page.getByText('Hello, world!', { exact: true })).toBeVisible();
  await expect(page.locator('input[type="password"]')).toHaveCount(0);
  await expect(page.getByText(/sign in|log in/i)).toHaveCount(0);

  if (process.env.SCREENSHOT_PATH) {
    await page.screenshot({ path: process.env.SCREENSHOT_PATH });
  }
});
