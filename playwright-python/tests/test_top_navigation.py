from playwright.sync_api import Page, expect

def test_top_navigation(page: Page):
    print("\n")
    print("==================================================================")
    print("Top-Level Navigation Tests")
    print("==================================================================")
    #-----------------------------------------------------------------------
    # Go to Home page
    #-----------------------------------------------------------------------
    print("STEP: Navigate to 'Home' page")
    page.goto('http://127.0.0.1:8000/')
    expect(page).to_have_url('/')
    expect(page).to_have_title("Gateway Gardens | Home")
    #-----------------------------------------------------------------------
    # Go to My Garden page
    #-----------------------------------------------------------------------
    print("STEP: Navigate to 'My Garden' page")
    page.get_by_role("link", name="My Garden", exact=True).click()
    expect(page).to_have_url('/mygarden_summary/')
    expect(page).to_have_title('Gateway Gardens | My Garden Summary')
    #-----------------------------------------------------------------------
    # Go to My Garden Plan page
    #-----------------------------------------------------------------------
    print("STEP: Navigate to 'My Garden Plan' page")
    page.get_by_role('link', name='My Garden Plan', exact=True ).click()
    expect(page).to_have_url('/mygarden_plan/')
    expect(page).to_have_title('Gateway Gardens | My Garden Plan')
    #-----------------------------------------------------------------------
    # Go to My ToDo's page
    #-----------------------------------------------------------------------
    print("STEP: Navigate to 'My ToDos' page")
    page.get_by_role("link", name="My ToDo's", exact=True).click()
    expect(page).to_have_url('/mygarden_todo/')
    expect(page).to_have_title("Gateway Gardens | My ToDo's")
    #-----------------------------------------------------------------------
    # Go to My Plants page
    #-----------------------------------------------------------------------
    print("STEP: Navigate to 'My Plants' page")
    page.get_by_role("link", name="My Plants", exact=True).click()
    expect(page).to_have_url('/myplants_summary/')
    expect(page).to_have_title("Gateway Gardens | My Plants Summary")
    #-----------------------------------------------------------------------
    # Go to Plants page
    #-----------------------------------------------------------------------
    print("STEP: Navigate to 'Plants' page")
    page.get_by_role("link", name="Plants", exact=True).click()
    expect(page).to_have_url('/plants_summary/')
    expect(page).to_have_title("Gateway Gardens | Plant Summary")
    #-----------------------------------------------------------------------
    # Go to Pests page
    #-----------------------------------------------------------------------
    print("STEP: Navigate to 'Pests' page")
    page.get_by_role("link", name="Pests", exact=True).click()
    expect(page).to_have_url('/pest_summary/')
    expect(page).to_have_title("Gateway Gardens | Pest Summary")
    #-----------------------------------------------------------------------
    # Go to Glossary page
    #-----------------------------------------------------------------------
    print("STEP: Navigate to 'Glossary' page")
    page.get_by_role("link", name="Glossary", exact=True).click()
    expect(page).to_have_url('/glossary/')
    expect(page).to_have_title("Gateway Gardens | Glossary")
    #-----------------------------------------------------------------------
    # Go to Reference page
    #-----------------------------------------------------------------------
    print("STEP: Navigate to 'Reference' page")
    page.get_by_role("link", name="Reference", exact=True).click()
    expect(page).to_have_url('/reference/')
    expect(page).to_have_title("Gateway Gardens | Reference")
    #-----------------------------------------------------------------------
    # Go to About page
    #-----------------------------------------------------------------------
    print("STEP: Navigate to 'About' page")
    page.get_by_role("link", name="About", exact=True).click()
    expect(page).to_have_url('/about/')
    expect(page).to_have_title("Gateway Gardens | About")
    #-----------------------------------------------------------------------
    
    print("==================================================================")

    # page.pause()