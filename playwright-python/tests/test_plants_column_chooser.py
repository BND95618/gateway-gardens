import re
from pathlib import Path
from playwright.sync_api import Browser, Page, expect

def test_plants_column_chooser(browser: Browser, page: Page):
    print("------------------------------------------------------------")
    print(f"Pest column chooser test")
    print("------------------------------------------------------------")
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
    # Open column chooser modal
    #-----------------------------------------------------------------------
    open_column_selection_modal(page)
    #-----------------------------------------------------------------------
    # Get all columm checkboxes
    #-----------------------------------------------------------------------
    checkbox_locator = page.get_by_role("checkbox")
    # Wait for the checkboxes to load
    expect(checkbox_locator.first).to_be_visible()
    #-----------------------------------------------------------------------
    # Check all columm checkboxes
    #-----------------------------------------------------------------------
    print("STEP: Check all column chooser checkboxes")
    checkboxes = checkbox_locator.all()
    for checkbox in checkboxes:
        checkbox.check()
    #-----------------------------------------------------------------------
    # Verify all columm chooser checkboxes are checked
    #-----------------------------------------------------------------------
    print("STEP: Verify all columm chooser checkboxes are checked")
    for checkbox in checkboxes:
        expect(checkbox).to_be_checked()
    #-----------------------------------------------------------------------
    # Uncheck all columm checkboxes
    #-----------------------------------------------------------------------
    print("STEP: Uncheck all column chooser checkboxes")
    for checkbox in checkboxes:
        checkbox.uncheck()
    #-----------------------------------------------------------------------
    # Verify all columm chooser checkboxes are unchecked
    #-----------------------------------------------------------------------
    print("STEP: Verify all columm chooser checkboxes are unchecked")
    for checkbox in checkboxes:
        expect(checkbox).not_to_be_checked()
    #-----------------------------------------------------------------------
    # Run column chooser test cases
    #-----------------------------------------------------------------------
    test_cases = [
        {
            "name": "Case 1 - Basic Plant Info & Bloom",
            "checkboxes": {
                "common_name"                 : True,
                "genus_species"               : True,
                "subspecies_variety_cultivar" : True,
                "type"                        : True,
                "height"                      : True,
                "width"                       : True,
                "bloom_color"                 : True,
                "bloom_season"                : True,
                "bloom_range"                 : False,
                "pollinators"                 : False,
                "ca_native"                   : False,
                "ucd_allstar"                 : False,
                "davis_trees"                 : False,
                "sunset_z14"                  : False,
                "sun_exposure"                : False,
                "water_rqmts"                 : False,
                "soil_type"                   : False,
                "ph_range"                    : False,
                "heat_tolerance"              : False,
            }
        },
        {
            "name": "Case 2 - Growing Conditions",
            "checkboxes": {
                "common_name"                 : True,
                   "genus_species"               : False,
                   "subspecies_variety_cultivar" : False,
                   "type"                        : True,
                   "height"                      : False,
                   "width"                       : False,
                   "bloom_color"                 : True,
                   "bloom_season"                : True,
                   "bloom_range"                 : False,
                   "pollinators"                 : True,
                   "ca_native"                   : True,
                   "ucd_allstar"                 : False,
                   "davis_trees"                 : False,
                   "sunset_z14"                  : False,
                   "sun_exposure"                : True,
                   "water_rqmts"                 : True,
                   "soil_type"                   : True,
                   "ph_range"                    : True,
                   "heat_tolerance"              : False,
            }
        }
    ]

    for test_case in test_cases:
        print("==================================================================")
        print(f"{test_case['name']}")
        print("==================================================================")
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

    page.pause()

    # browser.close()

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
    
    # for key, is_checked in checkboxes.items():
        # print(f"DEBUG: key        = {key}")
        # print(f"DEBUG: is_checked = {is_checked}")
        # checkbox = page.locator(f'input[name="column_selection"][value="{key}"]')
        # print(f"DEBUG: checkbox   = {checkbox}")
        # if is_checked:
        #     checkbox.check()
        # else:
        #     checkbox.uncheck()
   
 
    common_name_checkbox                 = page.locator('input[name="column_selection"][value="Common Name"]')
    genus_species_checkbox               = page.locator('input[name="column_selection"][value="Genus/Species"]')
    subspecies_variety_cultivar_checkbox = page.locator('input[name="column_selection"][value="Subspecies/Variety/Cultivar"]')
    type_checkbox                        = page.locator('input[name="column_selection"][value="Type"]')
    height_checkbox                      = page.locator('input[name="column_selection"][value="Height"]')
    width_checkbox                       = page.locator('input[name="column_selection"][value="Width"]')
    bloom_color_checkbox                 = page.locator('input[name="column_selection"][value="Bloom Color"]')
    bloom_season_checkbox                = page.locator('input[name="column_selection"][value="Bloom Season"]')
    bloom_range_checkbox                 = page.locator('input[name="column_selection"][value="Bloom Range"]')
    pollinators_checkbox                 = page.locator('input[name="column_selection"][value="Pollinators"]')
    ca_native_checkbox                   = page.locator('input[name="column_selection"][value="CA Native"]')
    ucd_allstar_checkbox                 = page.locator('input[name="column_selection"][value="UCD All-Star"]')
    davis_trees_checkbox                 = page.locator('input[name="column_selection"][value="Davis Trees"]')
    sunset_z14_checkbox                  = page.locator('input[name="column_selection"][value="Sunset Z14"]')
    sun_exposure_checkbox                = page.locator('input[name="column_selection"][value="Sun Exposure"]')
    water_rqmts_checkbox                 = page.locator('input[name="column_selection"][value="Water Rqmts"]')
    soil_type_checkbox                   = page.locator('input[name="column_selection"][value="Soil Type"]')
    ph_range_checkbox                    = page.locator('input[name="column_selection"][value="pH Range"]')
    heat_tolerance_checkbox              = page.locator('input[name="column_selection"][value="Heat Tolerance"]')

    if checkboxes["common_name"]:
        common_name_checkbox.check()
    else:
        common_name_checkbox.uncheck()

    if checkboxes["genus_species"]:
        genus_species_checkbox.check()
    else:
        genus_species_checkbox.uncheck()

    if checkboxes["subspecies_variety_cultivar"]:
        subspecies_variety_cultivar_checkbox.check()
    else:
        subspecies_variety_cultivar_checkbox.uncheck()

    if checkboxes["type"]:
        type_checkbox.check()
    else:
        type_checkbox.uncheck()

    if checkboxes["height"]:
        height_checkbox.check()
    else:
        height_checkbox.uncheck()

    if checkboxes["width"]:
        width_checkbox.check()
    else:
        width_checkbox.uncheck()

    if checkboxes["bloom_color"]:
        bloom_color_checkbox.check()
    else:
        bloom_color_checkbox.uncheck()

    if checkboxes["bloom_season"]:
        bloom_season_checkbox.check()
    else:
        bloom_season_checkbox.uncheck()

    if checkboxes["bloom_range"]:
        bloom_range_checkbox.check()
    else:
        bloom_range_checkbox.uncheck()

    if checkboxes["pollinators"]:
        pollinators_checkbox.check()
    else:
        pollinators_checkbox.uncheck()

    if checkboxes["ca_native"]:
        ca_native_checkbox.check()
    else:
        ca_native_checkbox.uncheck()

    if checkboxes["ucd_allstar"]:
        ucd_allstar_checkbox.check()
    else:
        ucd_allstar_checkbox.uncheck()

    if checkboxes["davis_trees"]:
        davis_trees_checkbox.check()
    else:
        davis_trees_checkbox.uncheck()

    if checkboxes["sunset_z14"]:
        sunset_z14_checkbox.check()
    else:
        sunset_z14_checkbox.uncheck()

    if checkboxes["sun_exposure"]:
        sun_exposure_checkbox.check()
    else:
        sun_exposure_checkbox.uncheck()

    if checkboxes["water_rqmts"]:
        water_rqmts_checkbox.check()
    else:
        water_rqmts_checkbox.uncheck()

    if checkboxes["soil_type"]:
        soil_type_checkbox.check()
    else:
        soil_type_checkbox.uncheck()

    if checkboxes["ph_range"]:
        ph_range_checkbox.check()
    else:
        ph_range_checkbox.uncheck()

    if checkboxes["heat_tolerance"]:
        heat_tolerance_checkbox.check()
    else:
        heat_tolerance_checkbox.uncheck()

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
    common_name_header                   = page.get_by_role("columnheader", name="Common Name")
    genus_species_header                 = page.get_by_role("columnheader", name="Genus/Species")
    subspecies_variety_cultivar_header   = page.get_by_role("columnheader", name="Subspecies/Variety/Cultivar")
    type_header                          = page.get_by_role("columnheader", name="Type", exact=True)
    height_header                        = page.get_by_role("columnheader", name="Height")
    width_header                         = page.get_by_role("columnheader", name="Width")
    bloom_color_header                   = page.get_by_role("columnheader", name="Bloom Color")
    bloom_season_header                  = page.get_by_role("columnheader", name="Bloom Season")
    bloom_range_header                   = page.get_by_role("columnheader", name="Bloom Range")
    bloom_range_header                   = page.get_by_role("columnheader", name="Bloom Range")
    pollinators_header                   = page.get_by_role("columnheader", name="Pollinators")
    ca_native_header                     = page.get_by_role("columnheader", name="CA Native")
    ucd_allstar_header                   = page.get_by_role("columnheader", name="UCD All-Star")
    davis_trees_header                   = page.get_by_role("columnheader", name="Davis Trees")
    sunset_z14_header                    = page.get_by_role("columnheader", name="Sunset Z14")
    sun_exposure_header                  = page.get_by_role("columnheader", name="Sun Exposure")
    water_rqmts_header                   = page.get_by_role("columnheader", name="Water Rqmts")
    soil_type_header                     = page.get_by_role("columnheader", name="Soil Type")
    ph_range_header                      = page.get_by_role("columnheader", name="pH Range")
    heat_tolerance_header                = page.get_by_role("columnheader", name="Heat Tolerance")

    if checkboxes["common_name"]:
        expect(common_name_header).to_be_visible()
    else:
        expect(common_name_header).to_be_hidden()

    if checkboxes["genus_species"]:
        expect(genus_species_header).to_be_visible()
    else:
        expect(genus_species_header).to_be_hidden()

    if checkboxes["subspecies_variety_cultivar"]:
        expect(subspecies_variety_cultivar_header).to_be_visible()
    else:
        expect(subspecies_variety_cultivar_header).to_be_hidden()

    if checkboxes["type"]:
        expect(type_header).to_be_visible()
    else:
        expect(type_header).to_be_hidden()

    if checkboxes["height"]:
        expect(height_header).to_be_visible()
    else:
        expect(height_header).to_be_hidden()
    
    if checkboxes["width"]:
        expect(width_header).to_be_visible()
    else:
        expect(width_header).to_be_hidden()

    if checkboxes["bloom_color"]:
        expect(bloom_color_header).to_be_visible()
    else:
        expect(bloom_color_header).to_be_hidden()

    if checkboxes["bloom_season"]:
        expect(bloom_season_header).to_be_visible()
    else:
        expect(bloom_season_header).to_be_hidden()

    if checkboxes["bloom_range"]:
        expect(bloom_range_header).to_be_visible()
    else:
        expect(bloom_range_header).to_be_hidden()

    if checkboxes["pollinators"]:
        expect(pollinators_header).to_be_visible()
    else:
        expect(pollinators_header).to_be_hidden()

    if checkboxes["ca_native"]:
        expect(ca_native_header).to_be_visible()
    else:
        expect(ca_native_header).to_be_hidden()

    if checkboxes["ucd_allstar"]:
        expect(ucd_allstar_header).to_be_visible()
    else:
        expect(ucd_allstar_header).to_be_hidden()

    if checkboxes["davis_trees"]:
        expect(davis_trees_header).to_be_visible()
    else:
        expect(davis_trees_header).to_be_hidden()

    if checkboxes["sunset_z14"]:
        expect(sunset_z14_header).to_be_visible()
    else:
        expect(sunset_z14_header).to_be_hidden()

    if checkboxes["sun_exposure"]:
        expect(sun_exposure_header).to_be_visible()
    else:
        expect(sun_exposure_header).to_be_hidden()

    if checkboxes["water_rqmts"]:
        expect(water_rqmts_header).to_be_visible()
    else:
        expect(water_rqmts_header).to_be_hidden()

    if checkboxes["soil_type"]:
        expect(soil_type_header).to_be_visible()
    else:
        expect(soil_type_header).to_be_hidden()

    if checkboxes["ph_range"]:
        expect(ph_range_header).to_be_visible()
    else:
        expect(ph_range_header).to_be_hidden()

    if checkboxes["heat_tolerance"]:
        expect(heat_tolerance_header).to_be_visible()
    else:
        expect(heat_tolerance_header).to_be_hidden()
