import re
from pathlib import Path
from playwright.sync_api import Browser, Page, expect

def test_pest_app(browser: Browser, page: Page):
    print("\n")
    print("==================================================================")
    print(f"Pest add/edit/delete tests")
    print("==================================================================")
    #-----------------------------------------------------------------------
    # Go to Home page (uses baseURL from playwright.config.ts)
    #-----------------------------------------------------------------------
    page.goto('/')
    #-----------------------------------------------------------------------
    # Go to Pests page
    #-----------------------------------------------------------------------
    page.get_by_role("link", name="Pests", exact=True).click()
    expect(page).to_have_url('/pest_summary/')
    expect(page).to_have_title('Gateway Gardens | Pest Summary')
    #-----------------------------------------------------------------------
    # Test "Add Pest" page
    #-----------------------------------------------------------------------
    print("STEP: Add new pest")
    # Open the 'Pest' drop-down menu
    page.get_by_role('button', name='menu', exact=True ).click()

    # Open the 'Add Pest' page which will redirect to 'Edit Pest'
    # Check that 'Edit Pest' was navigated to
    page.get_by_role('link', name='Add Pest', exact=True ).click()
    expect(page).to_have_url(re.compile(r"/pest_edit/\d+/$"))   
    expect(page).to_have_title('Gateway Gardens | Pest Edit')

    # Verify default input values
    print("STEP: Verify default input values")
    pest_name = page.get_by_label('Pest Name')
    expect(pest_name).to_have_value(re.compile(r"^< New Pest \d+ >$"))

    pest_family = page.get_by_label('Family')
    expect(pest_family).to_have_value('tbd')

    pest_genus = page.get_by_label('Genus')
    expect(pest_family).to_have_value('tbd')

    pest_species = page.get_by_label('Species')
    expect(pest_family).to_have_value('tbd')

    pest_type_radio_tbd = page.locator("#id_pest_type_0")
    expect(pest_type_radio_tbd).to_be_checked()

    pest_lifecycle_radio_tbd = page.locator("#id_life_cycle_0")
    expect(pest_lifecycle_radio_tbd).to_be_checked()

    description_quill_editor = page.locator('#quill-id_management .ql-editor')
    expect(description_quill_editor).to_be_empty()

    management_quill_editor = page.locator('#quill-id_management .ql-editor')
    expect(management_quill_editor).to_be_empty()

    # Setup the pest test data
    print("STEP: Setup the pest test data")
    test_pest_name        = 'Playwright test pest 1'
    test_pest_family      = 'Playwright family'
    test_pest_genus       = 'Playwright genus'
    test_pest_species     = 'Playwright species'
    test_pest_type        = 'Insect'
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

    # Check that the preview images were created and exist
    image_preview_pattern = r"^blob:http://127\.0\.0\.1:8000/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$"

    page.locator("#id_image_1").set_input_files(test_pest_photo_path_1)
    image_1_preview = page.locator("#id_image_1_preview")
    expect(image_1_preview).to_be_visible()
    expect(image_1_preview).to_have_attribute("src", re.compile(pattern = image_preview_pattern))

    page.locator("#id_image_2").set_input_files(test_pest_photo_path_2)
    image_2_preview = page.locator("#id_image_2_preview")
    expect(image_2_preview).to_be_visible()
    expect(image_2_preview).to_have_attribute("src", re.compile(pattern = image_preview_pattern))

    page.locator("#id_image_3").set_input_files(test_pest_photo_path_3)
    image_3_preview = page.locator("#id_image_3_preview")
    expect(image_3_preview).to_be_visible()
    expect(image_3_preview).to_have_attribute("src", re.compile(pattern = image_preview_pattern))

    page.locator("#id_image_4").set_input_files(test_pest_photo_path_4)
    image_4_preview = page.locator("#id_image_4_preview")
    expect(image_4_preview).to_be_visible()
    expect(image_4_preview).to_have_attribute("src", re.compile(pattern = image_preview_pattern))

    # Add the new pest to the db
    # Browser will be redirected to the "Pest Details" page for the new pest
    print("STEP: Add the new pest to the db")
    # Need to fix race condiion
    page.locator("#id_submit").click()
    # Recommended: Auto-retries until the URL matches
    expect(page).to_have_url(re.compile(r"/pest_details/\d+/$"))
    #-----------------------------------------------------------------------
    # Test "Pest Details" page
    #-----------------------------------------------------------------------
    print('STEP: Test "Pest Details" page')
    expect(page).to_have_url(re.compile(r"/pest_details/\d+/$"))
    expect(page).to_have_title("Pest | Details")

    # Verify that the pest was correctly added to the db
    name        = page.locator("p").filter(has_text="Name:")
    expect(name).to_contain_text(test_pest_name)

    family      = page.locator("p").filter(has_text="Family:")
    expect(family).to_contain_text(test_pest_family)

    genus       = page.locator("p").filter(has_text="Genus:")
    expect(genus).to_contain_text(test_pest_genus)

    species     = page.locator("p").filter(has_text="Species:")
    expect(species).to_contain_text(test_pest_species)

    type        = page.locator("p").filter(has_text="Type:")
    expect(type).to_contain_text(test_pest_type)

    lifecycle   = page.locator("p").filter(has_text="Life cycle:")
    expect(lifecycle).to_contain_text(test_pest_lifecycle)

    uc_ipm_url  = page.locator("p").filter(has_text="UC IPM URL:")
    expect(uc_ipm_url).to_contain_text(test_uc_ipm_url)

    description = page.locator("p").filter(has_text="Test description")
    expect(description).to_contain_text(test_pest_description)

    management  = page.locator("p").filter(has_text="Test management")
    expect(management).to_contain_text(test_pest_management)

    # Verify that the images were compressed, uploaded and stored in db
    # Compile the image UUID regex once outside the loop
    image_pattern = re.compile(
        r"/media/images/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\.webp$"
    )
    max_size_kb = 500
    image_indices = [1, 2, 3, 4]

    for index in image_indices:
        image = page.locator("img").nth(index)
        
        # Web-first assertions for visibility and URL format
        expect(image).to_be_visible()
        expect(image).to_have_attribute("src", image_pattern)
        
        # Verify the image file size via Playwright's APIRequestContext
        image_url = image.get_attribute("src")
        assert image_url is not None, f"Image {index} is missing a src attribute"
        
        response = page.request.get(image_url)
        assert response.ok, f"Failed to fetch image {index}: HTTP {response.status}"
        
        size_in_bytes = len(response.body())
        size_in_kb = size_in_bytes / 1024

        assert size_in_kb < max_size_kb, (
            f"Image {index} exceeds {max_size_kb} KB ({size_in_kb:.2f} KB)"
        )
        print(f"      > Image {index} size: {size_in_bytes} bytes ({size_in_kb:.2f} KB)")
    #-----------------------------------------------------------------------
    # Test "Edit Pest" page
    #-----------------------------------------------------------------------
    print("STEP: Go to Pest Edit page")
    # Open the page drop-down menu
    page.get_by_role('button', name='menu', exact=True ).click()
    # Click on the 'Update' button
    page.get_by_role('link', name='update', exact=True ).click()
    expect(page).to_have_url(re.compile(r"/pest_edit/\d+/$"))   
    expect(page).to_have_title('Gateway Gardens | Pest Edit')

    # Verify that the pest data has been properly prepopulated
    print("STEP: Verify that the pest data has been properly prepopulated")
    pest_name = page.get_by_label('Pest Name')
    expect(pest_name).to_have_value(test_pest_name)

    pest_family = page.get_by_label('Family')
    expect(pest_family).to_have_value(test_pest_family)

    pest_genus = page.get_by_label('Genus')
    expect(pest_genus).to_have_value(test_pest_genus)

    pest_species = page.get_by_label('Species')
    expect(pest_species).to_have_value(test_pest_species)

    pest_type_radio_tbd     = page.locator("#id_pest_type_0")
    pest_type_radio_insect  = page.locator("#id_pest_type_1")
    pest_type_radio_mollusk = page.locator("#id_pest_type_2")
    pest_type_radio_disease = page.locator("#id_pest_type_3")
    pest_type_radio_weed    = page.locator("#id_pest_type_4")
    
    expect(pest_type_radio_tbd).not_to_be_checked()
    expect(pest_type_radio_insect).to_be_checked()
    expect(pest_type_radio_mollusk).not_to_be_checked()
    expect(pest_type_radio_disease).not_to_be_checked()
    expect(pest_type_radio_weed).not_to_be_checked()

    # Setup new pest data
    print("STEP: Setup the new pest test data")
    test_pest_name        = 'Playwright test pest 1 - new'
    test_pest_family      = 'Playwright family - new'
    test_pest_genus       = 'Playwright genus - new'
    test_pest_species     = 'Playwright species - new'
    test_pest_type        = 'Weed'
    test_pest_lifecycle   = 'perennial'
    test_uc_ipm_url       = 'https://uc-ipm-new.com'
    test_pest_description = 'Test description - new'
    test_pest_management  = 'Test management - new'

    # Populate inputs with new pest data
    print("STEP: Populate the input fields with new data")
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

    # Verify new pest data

    # page.pause()

    # Navigate to the Pest Summary page
    page.get_by_role("link", name="Pests", exact=True).click()

    #-----------------------------------------------------------------------
    # Delete the pest from the db
    #-----------------------------------------------------------------------
    print("STEP: Delete the pest from the db")
    target_row = page.get_by_role("row").filter(has_text="Playwright test pest 1")
    target_row.get_by_role("button", name="Delete").click()
    page.get_by_role("button", name="Confirm", exact=True).click()
    #-----------------------------------------------------------------------
    print("==================================================================")
    # page.pause()