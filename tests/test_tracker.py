import unittest
from datetime import date
from unittest.mock import Mock, patch

import api
from analytics import calculate_win_rate, calculate_tilt, filter_today, rank_players


def battle(time, own=0, enemy=1):
    return {"battleTime": time, "team": [{"crowns": own}], "opponent": [{"crowns": enemy}]}


class AnalyticsTests(unittest.TestCase):
    def test_win_rate(self):
        self.assertEqual(calculate_win_rate(3, 1), 75)
        self.assertEqual(calculate_win_rate(0, 0), 0)

    def test_rank(self):
        self.assertEqual(rank_players([{"x": 1}, {"x": 4}], "x")[0]["x"], 4)

    def test_tilt(self):
        battles = [battle("", a, b) for a, b in [(0, 1), (0, 2), (1, 0), (0, 1), (1, 1), (0, 1)]]
        self.assertEqual(calculate_tilt(battles), (4, 2))
        self.assertEqual(calculate_tilt([]), (0, 0))

    def test_local_date_and_order(self):
        log = [battle("20261201T080200.000Z"), battle("20261201T075900.000Z"), battle("20261201T080100.000Z")]
        self.assertEqual([b["battleTime"] for b in filter_today(log, date(2026, 12, 1))],
                         ["20261201T080100.000Z", "20261201T080200.000Z"])

    def test_latest_25(self):
        log = [battle(f"20261201T12{i:02}00.000Z") for i in range(30)]
        result = filter_today(list(reversed(log)), date(2026, 12, 1))
        self.assertEqual(len(result), 25)
        self.assertEqual(result[0]["battleTime"], "20261201T120500.000Z")


class ApiTests(unittest.TestCase):
    @patch.dict("os.environ", {"CLASH_API_KEY": "fake-test-key"})
    @patch("api.time.sleep")
    @patch("api.requests.get")
    def test_retry(self, get, sleep):
        unavailable = Mock(status_code=503)
        success = Mock(status_code=200)
        success.json.return_value = {"name": "21 Legend"}
        get.side_effect = [unavailable, unavailable, success]
        self.assertEqual(api.get_clan("#GGLV2CL"), {"name": "21 Legend"})
        self.assertEqual([call.args[0] for call in sleep.call_args_list], [5, 10])
        self.assertTrue(get.call_args.args[0].endswith("/clans/%23GGLV2CL"))


if __name__ == "__main__":
    unittest.main()
