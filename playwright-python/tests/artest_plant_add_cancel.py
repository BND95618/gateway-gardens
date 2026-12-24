import re
from pathlib import Path
from playwright.sync_api import Browser, Page, expect

def test_plant_add_cancel(browser: Browser, page: Page):
    print("\n")
    print("==================================================================")
    print(f"Plant add cancel test")
    print("==================================================================")
    #-----------------------------------------------------------------------
    # Go to Home page (uses baseURL from playwright.config.ts)
    #-----------------------------------------------------------------------
    page.goto('/')
    #-----------------------------------------------------------------------
    # Go to Plants page
    #-----------------------------------------------------------------------
    page.get_by_role("link", name="Plants", exact=True).click()
    expect(page).to_have_url('/plants_summary/')
    expect(page).to_have_title('Gateway Gardens | Plant Summary')
    #-----------------------------------------------------------------------
    # Test "Add Plant" page
    #-----------------------------------------------------------------------
    print("STEP: Add new plant")
    # Open the 'Pest' drop-down menu
    page.get_by_role('button', name='menu', exact=True ).click()

    # Open the 'Add Plant' page which will redirect to 'Edit Pest'
    # Check that 'Edit Pest' was navigated to
    page.get_by_role('link', name='Add Pest', exact=True ).click()
    expect(page).to_have_url(re.compile(r"/pest_edit/\d+/$"))   
    expect(page).to_have_title('Gateway Gardens | Pest Edit')

    # Setup the plant test data
    print("STEP: Setup the pest test data")
    test_plant_name        = 'Playwright test pest 1'
    test_plant_family      = 'Playwright family'
    test_plant_genus       = 'Playwright genus'
    test_plant_species     = 'Playwright species'
    test_plant_type        = 'Insect'
    test_pest_lifecycle   = 'annual'
    test_uc_ipm_url       = 'https://uc-ipm.com'
    test_pest_description = 'Test description'
    test_pest_management  = 'Test management'

    test_pest_photo_path_1 = Path("tests/images/test_image_1.jpg").resolve()
    test_pest_photo_path_2 = Path("tests/images/test_image_2.jpg").resolve()
    test_pest_photo_path_3 = Path("tests/images/test_image_3.jpg").resolve()
    test_pest_photo_path_4 = Path("tests/images/test_image_4.jpg").resolve()
  
    # Populate the input fields
    print("STEP: Populate the input fields")
    page.get_by_label('Pest Name').fill(test_pest_name)
    page.get_by_label('Family').fill(test_pest_family)
    page.get_by_label('Genus').fill(test_pest_genus)
    page.get_by_label('Species').fill(test_pest_species)
    page.get_by_label(test_pest_type).check()
    page.get_by_label(test_pest_lifecycle).check()
    page.get_by_label('UC IPM URL').fill(test_uc_ipm_url)
    description_quill_editor = page.locator('#quill-id_description .ql-editor')
    description_quill_editor.fill(test_pest_description)
    management_quill_editor = page.locator('#quill-id_management .ql-editor')
    management_quill_editor.fill(test_pest_management)

    # Cancel the add new pest
    # Browser will be redirected to the "Pest Details" page for the new pest
    print("STEP: Cancel the add new pest to the db")
    # Need to fix race condiion
    page.locator("#id_cancel").click()
    # Recommended: Auto-retries until the URL matches
    expect(page).to_have_url(re.compile(r"/pest_summary/$"))