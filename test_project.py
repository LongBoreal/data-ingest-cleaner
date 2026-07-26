from project import validate_name, validate_email, validate_phone


def test_validate_name():
    name, _, reasons = validate_name("Hoang Long Nguyen")
    assert name == "Hoang Long Nguyen"
    assert reasons == []

    name, _, reasons = validate_name("")
    assert name == ""
    assert "NAME_MISSING" in reasons

    name, _, reasons = validate_name("      ")
    assert name == ""
    assert "NAME_MISSING" in reasons

    name, _, reasons = validate_name("   hOanG lONg ngUYeN ")
    assert name == "Hoang Long Nguyen"
    assert reasons == []


def test_validate_email():
    email, _, reasons = validate_email("robloxcanva@gmail.com")
    assert email == "robloxcanva@gmail.com"
    assert reasons == []

    _, _, reasons = validate_email("robloxcanva@@@gmail.com")
    assert "INVALID_EMAIL_FORMAT" in reasons

    _, _, reasons = validate_email("robloxcanva?gmail.com")
    assert "INVALID_EMAIL_FORMAT" in reasons

    _, _, reasons = validate_email("@gmail.com")
    assert "INVALID_EMAIL_FORMAT" in reasons

    _, _, reasons = validate_email("")
    assert "INVALID_EMAIL_FORMAT" in reasons

    _, _, reasons = validate_email("robloxcanva@@@yahoo")
    assert "INVALID_EMAIL_FORMAT" in reasons


def test_validate_phone():
    _, _, reasons = validate_phone("+84965607850")
    assert reasons == []

    _, _, reasons = validate_phone("+84 965-60 7850")
    assert reasons == []

    _, _, reasons = validate_phone("+000")
    assert "INVALID_PHONE_NUMBER" in reasons

    _, _, reasons = validate_phone("+9999999999999999999999")
    assert "INVALID_PHONE_NUMBER" in reasons

    _, _, reasons = validate_phone("1234567890")
    assert "INVALID_PHONE_NUMBER" in reasons
