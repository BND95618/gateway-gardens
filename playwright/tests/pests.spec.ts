import { test, expect } from '@playwright/test';

test('pests page', async ({ page}) => {
  //-----------------------------------------------------------------------
  // Go to Home page (uses baseURL from playwright.config.ts)
  //-----------------------------------------------------------------------
  await page.goto('/');
  //-----------------------------------------------------------------------
  // Go to Pests page
  //-----------------------------------------------------------------------
  await page.getByRole('link', { name: 'Pests', exact: true }).click();
  await expect(page).toHaveURL('pest_summary/');
  await expect(page).toHaveTitle('Gateway Gardens | Pest Summary')
  //-----------------------------------------------------------------------
  // Test "Add Pest" page
  //-----------------------------------------------------------------------
  // Open the 'Pest' drop-down menu
  await page.getByRole('button', { name: 'menu', exact: true }).click();

  // Open the 'Add Pest' page and check that it was navigated to
  await page.getByRole('link', { name: 'Add Pest', exact: true }).click();
  await expect(page).toHaveTitle('Gateway Gardens | Pest Edit');
  // await expect(page).toHaveURL(^[^/]+/pest_edit/\d+/$);

  // Setup the pest test data
  const test_pest_name        = 'Playwright test pest 1';
  const test_pest_family      = 'Playwright family';
  const test_pest_genus       = 'Playwright genus';
  const test_pest_species     = 'Playwright species';
  const test_pest_type        = 'Insect';
  const test_pest_lifecycle   = 'annual';
  const test_uc_ipm_url       = 'https://uc-ipm.com'
  const test_pest_description = 'Test description'
  const test_pest_management  = 'Test management'
  
  // Populate the input fields
  await page.getByLabel('Pest Name').fill(test_pest_name);
  await page.getByLabel('Family').fill(test_pest_family);
  await page.getByLabel('Genus').fill(test_pest_genus);
  await page.getByLabel('Species').fill(test_pest_species);
  const pest_type_dropdown = page.getByLabel('Pest Type');
  await pest_type_dropdown.selectOption({ label: test_pest_type });
  const lifecycle_dropdown = page.getByLabel('Life cycle');
  await lifecycle_dropdown.selectOption({ label: test_pest_lifecycle });
  await page.getByLabel('UC IPM URL').fill(test_uc_ipm_url);
  const description_quillEditor = page.locator('#quill-id_description .ql-editor');
  await description_quillEditor.fill(test_pest_description);
  const management_quillEditor = page.locator('#quill-id_management .ql-editor');
  await management_quillEditor.fill(test_pest_management);

  // Add the new pest to the db
  // Browser will be redirected to the "Pest Details" page for the new pest
  await page.locator('#id_submit').click();
  await expect(page).toHaveTitle('Pest | Details');

  // Verify that the pest was correctly added to the db
  const name        = page.locator("p").filter({ hasText: 'Name:' });
  const family      = page.locator("p").filter({ hasText: 'Family:' });
  const genus       = page.locator("p").filter({ hasText: 'Genus:' });
  const species     = page.locator("p").filter({ hasText: 'Species:' });
  const type        = page.locator("p").filter({ hasText: 'Type:' });
  const lifecycle   = page.locator("p").filter({ hasText: 'Life cycle:' });
  const uc_ipm_url  = page.locator("p").filter({ hasText: 'UC IPM URL:' });
  const description = page.locator("p").filter({ hasText: 'Test description' });
  const management  = page.locator("p").filter({ hasText: 'Test management' });

  await expect(name).toContainText(test_pest_name);
  await expect(family).toContainText(test_pest_family);
  await expect(genus).toContainText(test_pest_genus);
  await expect(species).toContainText(test_pest_species);
  await expect(type).toContainText(test_pest_type);
  await expect(lifecycle).toContainText(test_pest_lifecycle);
  await expect(uc_ipm_url).toContainText(test_uc_ipm_url);
  await expect(description).toContainText(test_pest_description);
  await expect(management).toContainText(test_pest_management);

  await page.pause();

  //-----------------------------------------------------------------------
  // Test "Edit Pest" page
  //-----------------------------------------------------------------------

  // Navigate to the Pest Summary page
  await page.getByRole('link', { name: 'Pests', exact: true }).click();

  //-----------------------------------------------------------------------
  // Delete the pest from the db
  //-----------------------------------------------------------------------
  const targetRow = page.getByRole('row').filter({ hasText: 'Playwright test pest 1' });
  await targetRow.getByRole('button', { name: 'Delete' }).click();
  await page.getByRole('button', { name: 'Confirm', exact: true }).click();

  //-----------------------------------------------------------------------

  // await page.pause();
  
});