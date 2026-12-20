import pytest
from playwright.sync_api import Page, expect

def test_myplants_column_chooser( page: Page):
    print("\n")
    print("==================================================================")
    print(f"My Plants column chooser test")
    print("==================================================================")
    #-----------------------------------------------------------------------
    # Go to Home page
    #-----------------------------------------------------------------------
    print("STEP: Navigate to 'Home' page")
    page.goto('http://127.0.0.1:8000/')
    expect(page).to_have_url('/')
    expect(page).to_have_title("Gateway Gardens | Home")
    #-----------------------------------------------------------------------
    # Go to My Plants page
    #-----------------------------------------------------------------------
    print("STEP: Navigate to 'My Plants' page")
    page.get_by_role("link", name="My Plants", exact=True).click()
    expect(page).to_have_url('/myplants_summary/')
    expect(page).to_have_title("Gateway Gardens | My Plants Summary")
    #-----------------------------------------------------------------------
    # Run column chooser test cases
    #-----------------------------------------------------------------------
    test_cases = [
        {
            "name": "Case: All columns checked and visible",
            "checkboxes": {
                "Common Name"                 : True,
                "Genus/Species"               : True,
                "Subspecies/Variety/Cultivar" : True,
                "Type"                        : True,
                "Height"                      : True,
                "Width"                       : True,
                "Bloom Color"                 : True,
                "Bloom Season"                : True,
                "Bloom Range"                 : True,
                "Pollinators"                 : True,
                "CA Native"                   : True,
                "UCD All-Star"                : True,
                "Davis Trees"                 : True,
                "Sunset Z14"                  : True,
                "Sun Exposure"                : True,
                "Water Rqmts"                 : True,
                "Soil Type"                   : True,
                "pH Range"                    : True,
                "Heat Tolerance"              : True,
                "Deer Resistance"             : True,
                "USDA Zones"                  : True,
                "Sunset Zones"                : True,
                "My Location"                 : True,
                "My Sun Exposure"             : True,
                "My Water Level"              : True,
                "My Soil Type"                : True,
                "My pH"                       : True,
                "My Bloom Color"              : True,
                "My Bloom Range"              : True,
                "Happy?"                      : True,
            }
        },
        {
            "name": "Case: Odd columns checked and visible",
            "checkboxes": {
                "Common Name"                 : True,
                "Genus/Species"               : False,
                "Subspecies/Variety/Cultivar" : True,
                "Type"                        : False,
                "Height"                      : True,
                "Width"                       : False,
                "Bloom Color"                 : True,
                "Bloom Season"                : False,
                "Bloom Range"                 : True,
                "Pollinators"                 : False,
                "CA Native"                   : True,
                "UCD All-Star"                : False,
                "Davis Trees"                 : True,
                "Sunset Z14"                  : False,
                "Sun Exposure"                : True,
                "Water Rqmts"                 : False,
                "Soil Type"                   : True,
                "pH Range"                    : False,
                "Heat Tolerance"              : True,
                "Deer Resistance"             : False,
                "USDA Zones"                  : True,
                "Sunset Zones"                : False,
                "My Location"                 : True,
                "My Sun Exposure"             : False,
                "My Water Level"              : True,
                "My Soil Type"                : False,
                "My pH"                       : True,
                "My Bloom Color"              : False,
                "My Bloom Range"              : True,
                "Happy?"                      : False,
            }
        },
        {
            "name": "Case: Even columns checked and visible",
            "checkboxes": {
                "Common Name"                 : False,
                "Genus/Species"               : True,
                "Subspecies/Variety/Cultivar" : False,
                "Type"                        : True,
                "Height"                      : False,
                "Width"                       : True,
                "Bloom Color"                 : False,
                "Bloom Season"                : True,
                "Bloom Range"                 : False,
                "Pollinators"                 : True,
                "CA Native"                   : False,
                "UCD All-Star"                : True,
                "Davis Trees"                 : False,
                "Sunset Z14"                  : True,
                "Sun Exposure"                : False,
                "Water Rqmts"                 : True,
                "Soil Type"                   : False,
                "pH Range"                    : True,
                "Heat Tolerance"              : False,
                "Deer Resistance"             : True,
                "USDA Zones"                  : False,
                "Sunset Zones"                : True,
                "My Location"                 : False,
                "My Sun Exposure"             : True,
                "My Water Level"              : False,
                "My Soil Type"                : True,
                "My pH"                       : False,
                "My Bloom Color"              : True,
                "My Bloom Range"              : False,
                "Happy?"                      : True,
            }
        },
        {
            "name": "Case: Plant attributes checked and visible",
            "checkboxes": {
                "Common Name"                 : True,
                "Genus/Species"               : True,
                "Subspecies/Variety/Cultivar" : True,
                "Type"                        : True,
                "Height"                      : True,
                "Width"                       : True,
                "Bloom Color"                 : True,
                "Bloom Season"                : True,
                "Bloom Range"                 : False,
                "Pollinators"                 : False,
                "CA Native"                   : False,
                "UCD All-Star"                : False,
                "Davis Trees"                 : False,
                "Sunset Z14"                  : False,
                "Sun Exposure"                : False,
                "Water Rqmts"                 : False,
                "Soil Type"                   : False,
                "pH Range"                    : False,
                "Heat Tolerance"              : False,
                "Deer Resistance"             : False,
                "USDA Zones"                  : False,
                "Sunset Zones"                : False,
                "My Location"                 : False,
                "My Sun Exposure"             : False,
                "My Water Level"              : False,
                "My Soil Type"                : False,
                "My pH"                       : False,
                "My Bloom Color"              : False,
                "My Bloom Range"              : False,
                "Happy?"                      : False,
            }
        },
        {
            "name": "Case: All columns unchecked and hidden",
            "checkboxes": {
                "Common Name"                 : False,
                "Genus/Species"               : False,
                "Subspecies/Variety/Cultivar" : False,
                "Type"                        : False,
                "Height"                      : False,
                "Width"                       : False,
                "Bloom Color"                 : False,
                "Bloom Season"                : False,
                "Bloom Range"                 : False,
                "Pollinators"                 : False,
                "CA Native"                   : False,
                "UCD All-Star"                : False,
                "Davis Trees"                 : False,
                "Sunset Z14"                  : False,
                "Sun Exposure"                : False,
                "Water Rqmts"                 : False,
                "Soil Type"                   : False,
                "pH Range"                    : False,
                "Heat Tolerance"              : False,
                "Deer Resistance"             : False,
                "USDA Zones"                  : False,
                "Sunset Zones"                : False,
                "My Location"                 : False,
                "My Sun Exposure"             : False,
                "My Water Level"              : False,
                "My Soil Type"                : False,
                "My pH"                       : False,
                "My Bloom Color"              : False,
                "My Bloom Range"              : False,
                "Happy?"                      : False,
            }
        },
    ]

    test_case_previous = {}
    for test_case in test_cases:
        print("------------------------------------------------------------------")
        print(f"{test_case['name']}")
        print("------------------------------------------------------------------")
        print(f"STEP: Open the column chooser modal")
        open_column_selection_modal(page)
        print("STEP: Select the columns to be displayed in the plant table")
        set_column_checkboxes(page, test_case["checkboxes"])
        print("STEP: Submit checkbox selections")
        submit_column_selection(page, test_case["checkboxes"])
        print("STEP: Verify correct columns are displayed in the Plant table")
        verify_column_heading_display(page, test_case["checkboxes"], test_case_previous)
        test_case_previous = test_case["checkboxes"]

    # Open the modal and subsequentially click outside of the modal to be sure
    # that the modal is closed without updating the columns selected
    print("------------------------------------------------------------------")
    print("Test that modal closes when clicked outside of modal")
    print("------------------------------------------------------------------")
    # Open column chooser modal and ensure that it is visible
    print(f"STEP: Open the column chooser modal")
    open_column_selection_modal(page)

    # click outside of modal and ensure that modal is hidden
    print(f"STEP: Close the column chooser modal - click outside of modal")
    column_chooser_modal = page.locator("#my_column_chooser_modal")
    column_chooser_modal.click(position={"x": 5, "y": 200})
    expect(column_chooser_modal).to_be_hidden()

    print("==================================================================")
#-----------------------------------------------------------------------
# Open the column chooser modal
#-----------------------------------------------------------------------
def open_column_selection_modal(page):
    page.get_by_role('button', name='menu', exact=True ).click()
    page.get_by_role("button", name="Column Chooser").click()
    column_chooser_modal = page.locator("#my_column_chooser_modal")
    expect(column_chooser_modal).to_be_visible()
#-----------------------------------------------------------------------
# Set the state of the column chooser checkboxes
#-----------------------------------------------------------------------
def set_column_checkboxes(page, checkboxes):
    for key, is_checked in checkboxes.items():
        checkbox = page.locator(f'input[name="my_column_selection"][value="{key}"]')
        if is_checked:
            checkbox.check()
        else:
            checkbox.uncheck()
#-----------------------------------------------------------------------
# Submit column selection and close modal
#-----------------------------------------------------------------------
def submit_column_selection(page, checkboxes):
    column_chooser_modal = page.locator("#my_column_chooser_modal")
    page.get_by_role("button", name="Confirm").click()
    # Determine if any checkboxes are checked
    box_checked = any(checkboxes.values())
    if box_checked:
        expect(column_chooser_modal).to_be_hidden()
    else:
        expect(column_chooser_modal).to_be_visible()
        # Check for error message
        error_msg = page.locator("#id_error_msg")

        page.pause()

        expect(error_msg).to_have_text("At least 1 column must be selected")
        # Cancel the column chooser operation
        column_chooser_modal = page.locator("#my_column_chooser_modal")
        page.get_by_role("button", name="Cancel").click()
        expect(column_chooser_modal).to_be_hidden()

        page.pause()
#-----------------------------------------------------------------------
# Verify correct columns are displayed in the table
#-----------------------------------------------------------------------
def verify_column_heading_display(page, checkboxes, previous_checkboxes):
    # Determine if any checkboxes are checked
    box_checked = any(checkboxes.values())
    if not box_checked:
        # get previous checked test data
        checkboxes = previous_checkboxes
    #
    for key, is_checked in checkboxes.items():
        column_header = page.get_by_role("columnheader", name=key, exact=True)
        if is_checked:
            expect(column_header).to_be_visible()
        else:
            expect(column_header).to_be_hidden() 