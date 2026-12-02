from unittest.mock import patch

from jobscout import freshness


@patch("jobscout.freshness.update_listing_status")
@patch("jobscout.freshness.is_listing_alive", return_value=False)
@patch("jobscout.freshness.list_pipeline_listings_legacy")
def test_sweep_checks_every_live_listing_not_just_the_top_100(list_rows, _alive, update):
    rows = [{"id": f"l{i}", "url": f"https://x/{i}", "source": "linkedin"} for i in range(600)]
    list_rows.side_effect = lambda statuses, limit=100: rows[:limit]

    assert freshness.sweep() == (600, 600, 0)
    assert update.call_count == 600
