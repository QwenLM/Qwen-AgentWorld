import unittest

from eval.lwm_eval_utils import TASK_CONFIGS, clean_response_marker


class MarkerTests(unittest.TestCase):
    def test_marker_in_observation_is_literal_content(self):
        for domain, config in TASK_CONFIGS.items():
            marker = config["response_marker"]
            payload = f'Printed text: "{marker}"'
            with self.subTest(domain=domain):
                self.assertEqual(clean_response_marker(payload, domain), payload)
                self.assertEqual(clean_response_marker(f"  {marker} {payload}  ", domain), payload)
                self.assertEqual(clean_response_marker(f"{marker}\n{payload}", domain), payload)

    def test_unknown_domain_only_strips_whitespace(self):
        self.assertEqual(clean_response_marker("  data  ", "unknown"), "data")
