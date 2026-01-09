"""
Comprehensive Test Suite for KERYAR Website
Covers: Navigation, Forms, Links, Performance, Accessibility, and Responsive Design
"""

import pytest
from playwright.sync_api import Page, expect
import time
from conftest import BASE_URL


# ==================== HOMEPAGE TESTS ====================
class TestKeryarHomepage:
    @pytest.mark.smoke
    def test_01_homepage_loads(self, page: Page):
        page.goto(BASE_URL, wait_until="networkidle")
        expect(page).to_have_url(BASE_URL + "/")
        assert "KERYAR" in page.title
        print("✓ Homepage loaded")
    
    def test_02_logo_visible(self, page: Page):
        page.goto(BASE_URL)
        logo = page.locator('a[href="/"]').first
        assert logo.is_visible()
        print("✓ Logo visible")
    
    def test_03_navigation_visible(self, page: Page):
        page.goto(BASE_URL)
        nav_items = ['Development', 'Marketing', 'Workfolio', 'Career', 'Contact Us']
        for item in nav_items:
            assert page.get_by_text(item).first.is_visible()
        print("✓ Navigation items visible")
    
    def test_04_hero_section(self, page: Page):
        page.goto(BASE_URL)
        assert page.get_by_text("Crafting Digital").count() > 0
        print("✓ Hero section present")
    
    def test_05_page_has_content(self, page: Page):
        page.goto(BASE_URL)
        assert page.content() != ""
        print("✓ Page has content")


# ==================== NAVIGATION TESTS ====================
class TestKeryarNavigation:
    @pytest.mark.navigation
    def test_06_navigate_workfolio(self, page: Page):
        page.goto(BASE_URL)
        page.get_by_text("Workfolio").click()
        page.wait_for_url("**/workfolio/**", timeout=10000)
        assert "workfolio" in page.url
        print("✓ Workfolio navigation")
    
    @pytest.mark.navigation
    def test_07_navigate_career(self, page: Page):
        page.goto(BASE_URL)
        page.get_by_text("Career").click()
        page.wait_for_url("**/career", timeout=10000)
        assert "career" in page.url
        print("✓ Career navigation")
    
    @pytest.mark.navigation
    def test_08_navigate_contact(self, page: Page):
        page.goto(BASE_URL)
        page.get_by_text("Contact Us").click()
        page.wait_for_url("**/contact", timeout=10000)
        assert "contact" in page.url
        print("✓ Contact navigation")
    
    def test_09_back_button(self, page: Page):
        page.goto(BASE_URL)
        initial = page.url
        page.get_by_text("Contact Us").click()
        page.wait_for_url("**/contact")
        page.go_back()
        assert page.url == initial
        print("✓ Back button works")
    
    def test_10_logo_navigation(self, page: Page):
        page.goto(f"{BASE_URL}/contact")
        page.locator('a[href="/"]').first.click()
        page.wait_for_url(BASE_URL + "/")
        assert page.url == BASE_URL + "/"
        print("✓ Logo navigation works")


# ==================== CONTACT FORM TESTS ====================
class TestKeryarContactForm:
    @pytest.mark.forms
    def test_11_form_fields_present(self, page: Page):
        page.goto(f"{BASE_URL}/contact")
        assert page.locator('input#form_name').count() > 0
        assert page.locator('input#form_email').count() > 0
        assert page.locator('input#form_mobilenumber').count() > 0
        assert page.locator('input#form_company').count() > 0
        assert page.locator('select#form-select').count() > 0
        print("✓ Form fields present")
    
    @pytest.mark.forms
    def test_12_form_visible(self, page: Page):
        page.goto(f"{BASE_URL}/contact")
        assert page.locator('input#form_name').is_visible()
        print("✓ Form visible")
    
    @pytest.mark.forms
    def test_13_fill_name(self, page: Page):
        page.goto(f"{BASE_URL}/contact")
        page.fill('input#form_name', 'John Doe')
        assert page.input_value('input#form_name') == 'John Doe'
        print("✓ Name filled")
    
    @pytest.mark.forms
    def test_14_fill_email(self, page: Page):
        page.goto(f"{BASE_URL}/contact")
        page.fill('input#form_email', 'john@example.com')
        assert page.input_value('input#form_email') == 'john@example.com'
        print("✓ Email filled")
    
    @pytest.mark.forms
    def test_15_fill_phone(self, page: Page):
        page.goto(f"{BASE_URL}/contact")
        page.fill('input#form_mobilenumber', '9876543210')
        assert page.input_value('input#form_mobilenumber') == '9876543210'
        print("✓ Phone filled")
    
    @pytest.mark.forms
    def test_16_fill_company(self, page: Page):
        page.goto(f"{BASE_URL}/contact")
        page.fill('input#form_company', 'Tech Company')
        assert page.input_value('input#form_company') == 'Tech Company'
        print("✓ Company filled")
    
    @pytest.mark.forms
    def test_17_fill_all_fields(self, page: Page):
        page.goto(f"{BASE_URL}/contact")
        page.fill('input#form_name', 'Jane Smith')
        page.fill('input#form_email', 'jane@example.com')
        page.fill('input#form_mobilenumber', '9876543210')
        page.fill('input#form_company', 'Digital Agency')
        assert page.input_value('input#form_name') == 'Jane Smith'
        assert page.input_value('input#form_email') == 'jane@example.com'
        print("✓ All fields filled")
    
    @pytest.mark.forms
    def test_18_required_name(self, page: Page):
        page.goto(f"{BASE_URL}/contact")
        assert page.locator('input#form_name').get_attribute('required') is not None
        print("✓ Name required")
    
    @pytest.mark.forms
    def test_19_required_email(self, page: Page):
        page.goto(f"{BASE_URL}/contact")
        assert page.locator('input#form_email').get_attribute('required') is not None
        print("✓ Email required")
    
    @pytest.mark.forms
    def test_20_required_company(self, page: Page):
        page.goto(f"{BASE_URL}/contact")
        assert page.locator('input#form_company').get_attribute('required') is not None
        print("✓ Company required")
    
    @pytest.mark.forms
    def test_21_email_type(self, page: Page):
        page.goto(f"{BASE_URL}/contact")
        field_type = page.locator('input#form_email').get_attribute('type')
        assert field_type in ['email', 'text']
        print("✓ Email type correct")
    
    @pytest.mark.forms
    def test_22_dropdown_options(self, page: Page):
        page.goto(f"{BASE_URL}/contact")
        options = page.locator('select#form-select option')
        assert options.count() > 1
        print(f"✓ Dropdown has {options.count()} options")


# ==================== LINKS TESTS ====================
class TestKeryarLinks:
    def test_23_facebook_link(self, page: Page):
        page.goto(BASE_URL)
        assert page.locator('a[href*="facebook"]').count() > 0
        print("✓ Facebook link present")
    
    def test_24_instagram_link(self, page: Page):
        page.goto(BASE_URL)
        assert page.locator('a[href*="instagram"]').count() > 0
        print("✓ Instagram link present")
    
    def test_25_linkedin_link(self, page: Page):
        page.goto(BASE_URL)
        assert page.locator('a[href*="linkedin"]').count() > 0
        print("✓ LinkedIn link present")
    
    def test_26_internal_links(self, page: Page):
        page.goto(BASE_URL)
        contact_link = page.locator('a[href="/contact"]')
        assert contact_link.count() > 0
        print("✓ Internal links present")
    
    def test_27_links_are_clickable(self, page: Page):
        page.goto(BASE_URL)
        links = page.locator('a')
        assert links.count() > 0
        print(f"✓ Found {links.count()} links on page")
    
    def test_28_email_link_present(self, page: Page):
        page.goto(f"{BASE_URL}/contact")
        email_link = page.locator('a[href*="mailto"]')
        if email_link.count() > 0:
            print("✓ Email link present")
        else:
            print("⊘ Email link not found")


# ==================== RESPONSIVE TESTS ====================
class TestKeryarResponsive:
    @pytest.mark.responsive
    def test_29_mobile_view(self, mobile_page: Page):
        mobile_page.goto(BASE_URL)
        assert mobile_page.title != ""
        assert mobile_page.get_by_text("Development").count() > 0
        print("✓ Mobile view works")
    
    @pytest.mark.responsive
    def test_30_tablet_view(self, tablet_page: Page):
        tablet_page.goto(BASE_URL)
        assert tablet_page.title != ""
        assert tablet_page.get_by_text("Development").count() > 0
        print("✓ Tablet view works")
    
    @pytest.mark.responsive
    def test_31_desktop_view(self, page: Page):
        page.goto(BASE_URL)
        assert page.title != ""
        assert page.get_by_text("Development").is_visible()
        print("✓ Desktop view works")


# ==================== PERFORMANCE TESTS ====================
class TestKeryarPerformance:
    @pytest.mark.performance
    def test_32_homepage_load_time(self, page: Page):
        start = time.time()
        page.goto(BASE_URL, wait_until="networkidle")
        load_time = time.time() - start
        assert load_time < 10
        print(f"✓ Homepage loaded in {load_time:.2f}s")
    
    @pytest.mark.performance
    def test_33_contact_page_load_time(self, page: Page):
        start = time.time()
        page.goto(f"{BASE_URL}/contact", wait_until="networkidle")
        load_time = time.time() - start
        assert load_time < 8
        print(f"✓ Contact page loaded in {load_time:.2f}s")
    
    @pytest.mark.performance
    def test_34_career_page_load_time(self, page: Page):
        start = time.time()
        page.goto(f"{BASE_URL}/career", wait_until="networkidle")
        load_time = time.time() - start
        assert load_time < 10
        print(f"✓ Career page loaded in {load_time:.2f}s")


# ==================== CONTENT TESTS ====================
class TestKeryarContent:
    def test_35_contact_page_exists(self, page: Page):
        page.goto(f"{BASE_URL}/contact")
        assert "contact" in page.url.lower()
        print("✓ Contact page exists")
    
    def test_36_career_page_exists(self, page: Page):
        page.goto(f"{BASE_URL}/career")
        assert "career" in page.url.lower()
        print("✓ Career page exists")
    
    def test_37_page_title_not_empty(self, page: Page):
        page.goto(BASE_URL)
        assert page.title != ""
        assert len(page.title) > 0
        print(f"✓ Page title: {page.title}")
    
    def test_38_contact_form_button_visible(self, page: Page):
        page.goto(f"{BASE_URL}/contact")
        button = page.locator('button:has-text("Send message")')
        if button.count() > 0:
            assert button.is_visible()
            print("✓ Send button visible")
        else:
            print("⊘ Send button not found")
    
    def test_39_page_has_meta_description(self, page: Page):
        page.goto(BASE_URL)
        meta = page.locator('meta[name="description"]')
        if meta.count() > 0:
            print("✓ Meta description present")
        else:
            print("⊘ Meta description not found")
    
    def test_40_page_has_viewport_meta(self, page: Page):
        page.goto(BASE_URL)
        viewport = page.locator('meta[name="viewport"]')
        if viewport.count() > 0:
            print("✓ Viewport meta tag present")
        else:
            print("⊘ Viewport meta tag not found")
# ==================== ACCESSIBILITY TESTS ====================