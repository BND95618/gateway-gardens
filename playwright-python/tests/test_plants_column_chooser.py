from playwright.sync_api import Browser, Page, expect

def test_plants_column_chooser(browser: Browser, page: Page):
    print("==================================================================")
    print(f"Pest column chooser test")
    print("==================================================================")
    #-----------------------------------------------------------------------
    # Go to Home page
    #-----------------------------------------------------------------------
    print("STEP: Navigate to 'Home' page")
    page.goto('http://127.0.0.1:8000/')
    expect(page).to_have_url('/')
    expect(page).to_have_title("Gateway Gardens | Home")
    #-----------------------------------------------------------------------
    # Go to Plants page
    #-----------------------------------------------------------------------
    print("STEP: Navigate to 'Plants' page")
    page.get_by_role("link", name="Plants", exact=True).click()
    expect(page).to_have_url('/plants_summary/')
    expect(page).to_have_title("Gateway Gardens | Plant Summary")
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
            }
        },
        {
            # At least one column has to be selected
            # AR: Flag error in HTML when no columns are selected
            "name": "Case: All columns unchecked and hidden",
            "checkboxes": {
                "Common Name"                 : True,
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
            }
        },
    ]

    for test_case in test_cases:
        print("------------------------------------------------------------------")
        print(f"{test_case['name']}")
        print("------------------------------------------------------------------")
        print(f"STEP: Open the column chooser modal")
        open_column_selection_modal(page)
        print("STEP: Select the columns to be displayed in the plant table")
        set_column_checkboxes(page, test_case["checkboxes"])
        print("STEP: Submit checkbox selections")
        submit_column_selection(page)
        print("STEP: Verify correct columns are displayed in the Plant table")
        verify_column_heading_display(page, test_case["checkboxes"])

    print("==================================================================")

    #-----------------------------------------------------------------------

    # page.pause()

#-----------------------------------------------------------------------
# Open the column chooser modal
#-----------------------------------------------------------------------
def open_column_selection_modal(page):
    page.get_by_role('button', name='menu', exact=True ).click()
    page.get_by_role("button", name="Column Chooser").click()
    column_chooser_modal = page.locator("#column_chooser_modal")
    expect(column_chooser_modal).to_be_visible()
#-----------------------------------------------------------------------
# Set the state of the column chooser checkboxes
#-----------------------------------------------------------------------
def set_column_checkboxes(page, checkboxes):
    for key, is_checked in checkboxes.items():
        checkbox = page.locator(f'input[name="column_selection"][value="{key}"]')
        if is_checked:
            checkbox.check()
        else:
            checkbox.uncheck()
#-----------------------------------------------------------------------
# Submit column selection and close modal
#-----------------------------------------------------------------------
def submit_column_selection(page):
    column_chooser_modal = page.locator("#column_chooser_modal")
    page.get_by_role("button", name="Confirm").click()
    expect(column_chooser_modal).to_be_hidden()
#-----------------------------------------------------------------------
# Verify correct columns are displayed in the table
#-----------------------------------------------------------------------
def verify_column_heading_display(page, checkboxes):
    for key, is_checked in checkboxes.items():
        checkbox = page.get_by_role("columnheader", name=key, exact=True)
        if is_checked:
            expect(checkbox).to_be_visible()
        else:
            expect(checkbox).to_be_hidden() 
   