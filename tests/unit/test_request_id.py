from quarry.api.request_id import normalize_request_id


def test_valid_uuid_request_id_is_kept():
    value = "123e4567-e89b-12d3-a456-426614174000"
    assert normalize_request_id(value) == value


def test_hex_uuid_is_normalized_to_canonical_form():
    assert (
        normalize_request_id("123e4567e89b12d3a456426614174000")
        == "123e4567-e89b-12d3-a456-426614174000"
    )


def test_missing_or_invalid_request_id_is_replaced():
    generated = normalize_request_id("not-a-uuid")
    assert generated != "not-a-uuid"
    assert len(generated) == 36
    assert normalize_request_id(None) != normalize_request_id(None)
