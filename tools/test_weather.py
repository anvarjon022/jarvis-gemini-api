"""Offline weather checks. Run with python -m unittest tools.test_weather."""
import ssl
import unittest
from unittest.mock import patch
from urllib.error import URLError

from actions import weather_report
from core import weather_met


class WeatherTest(unittest.TestCase):
    def test_weather_uses_verified_tls_with_additional_roots(self):
        context = ssl.create_default_context()
        with patch.object(ssl, "create_default_context", return_value=context), \
                patch.object(context, "load_verify_locations", wraps=context.load_verify_locations) as load, \
                patch("urllib.request.urlopen", side_effect=URLError("offline")) as fetch:
            with self.assertRaises(URLError):
                weather_met._weather_fetch(weather_met.MET_FORECAST, {})
        load.assert_called_once()
        self.assertIs(fetch.call_args.kwargs["context"], context)
        self.assertTrue(context.check_hostname)
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)

    def test_bad_certificate_is_not_retried_without_verification(self):
        error = URLError(ssl.SSLCertVerificationError("untrusted issuer"))
        with patch("urllib.request.urlopen", side_effect=error) as fetch:
            with self.assertRaises(URLError):
                weather_met._weather_fetch(weather_met.MET_FORECAST, {})
        fetch.assert_called_once()

    def test_missing_city_asks_instead_of_guessing(self):
        with patch.object(weather_report, "_default_city", return_value=""), \
                patch.object(weather_report, "facts_for") as facts:
            result = weather_report.weather_action({})
        facts.assert_not_called()
        self.assertIn("status=ask", result)

    def test_explicit_city_overrides_preference(self):
        with patch.object(weather_report, "_default_city", return_value="Oslo"), \
                patch.object(weather_report, "remember_asked"), \
                patch.object(weather_report, "facts_for", return_value="forecast") as facts:
            weather_report.weather_action({})
            facts.assert_called_with("Oslo", "")
            weather_report.weather_action({"city": "Toshkent"})
            facts.assert_called_with("Toshkent", "")
