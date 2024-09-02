from app.utils.pii_mask import mask_card, mask_email, scrub


def test_mask_card():
    assert mask_card("4242 4242 4242 4241") == "XXXX-XXXX-XXXX-4241"


def test_mask_email():
    assert mask_email("john.doe@example.com") == "j***@example.com"


def test_scrub_leaves_non_issuable_ssn():
    # 987-65-4320..4329 are reserved by SSA for advertising; 9xx areas are never SSNs
    assert scrub("ref 987-65-4320") == "ref 987-65-4320"
