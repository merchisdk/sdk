from sdk.python.util.name_protocol import encode_backend_data, parse_json_key_camel


def test_camel_case_preserves_empty_keys_and_converts_their_children():
    payload = {"": [{"": {"skill_id": "abc"}, "version_id": 2}]}
    assert parse_json_key_camel(payload) == {
        "": [{"": {"skillId": "abc"}, "versionId": 2}]
    }


def test_empty_embed_key_does_not_interrupt_request_encoding():
    params = {"arguments": {"embed": {"versions": {"": {}}}, "id": "abc"}}
    fields = encode_backend_data({"params": params})
    assert fields["params-0-arguments-0-id"] == "abc"
