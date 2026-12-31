from wp_plugin_insights_mcp.server import rating_fields, summarise_plugin


def test_rating_fields_uses_breakdown_and_five_to_one_order():
    result = rating_fields({"rating": 88, "ratings": {"5": 2, "1": 1}, "num_ratings": 3})
    assert result["rating_out_of_5"] == 3.67
    assert list(result["ratings_breakdown"]) == ["5", "4", "3", "2", "1"]
    assert result["ratings_breakdown"]["1"] == 1


def test_missing_rating_and_false_requires_php_are_null():
    result = summarise_plugin(
        {"name": "Example", "slug": "example", "ratings": {}, "num_ratings": 0, "requires_php": False}
    )
    assert result["rating_out_of_5"] is None
    assert result["number_of_ratings"] is None
    assert result["requires_php"] is None
