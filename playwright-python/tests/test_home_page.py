import pytest
from playwright.sync_api import Page, expect

def test_plants_column_chooser( page: Page):
    print("\n")
    print("==================================================================")
    print(f"Home page test")
    print("==================================================================")
    #-----------------------------------------------------------------------
    # Go to Home page
    #-----------------------------------------------------------------------
    print("STEP: Navigate to 'Home' page")
    page.goto('http://127.0.0.1:8000/')
    expect(page).to_have_url('/')
    expect(page).to_have_title("Gateway Gardens | Home")
    #-----------------------------------------------------------------------
    # Image tests 
    # > select image
    # > Check that it enlarges
    # > Chech that it closes when page is clicked outside of image
    #-----------------------------------------------------------------------
    images_alt_txt = ["No sunset map found",
                      "Temperature Chart",
                      "Rainfall Chart",
                      "Davis Daylight Hours"]
    
    for image_alt_txt in images_alt_txt:
        print("------------------------------------------------------------------")
        print("TEST: Verify image modal operation for:", image_alt_txt)
        print("------------------------------------------------------------------")
        image = page.get_by_alt_text(image_alt_txt)
        expect(image).to_be_visible()

        print("STEP: Open image modal - click image")
        image.click()
        image_modal = page.locator("#image")
        expect(image_modal).to_be_visible()

        print("STEP: Close image modal - click outside of image")
        image_modal_background = page.locator("#image_modal")
        image_modal_background.click(position={"x": 5, "y": 200})
        expect(image_modal).to_be_hidden()

    print("==================================================================")