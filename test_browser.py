def test_open_django(driver):
    driver.get("http://127.0.0.1:8000/")
    assert "Digital Grievance" in driver.title