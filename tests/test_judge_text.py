import json
import unittest

from eval.lwm_eval_utils import SCORE_DIMENSIONS, parse_judge_output


class JudgeTextTests(unittest.TestCase):
    def test_valid_json_keeps_literal_syntax_in_explanations(self):
        strengths = ["Reported {label: value} and 'count': 2 correctly."]
        weaknesses = ["Left the literal delimiter ,] in the output."]
        verdict = {"scores": dict.fromkeys(SCORE_DIMENSIONS, 4),
                   "strengths": strengths, "weaknesses": weaknesses}
        result = parse_judge_output(json.dumps(verdict), "final_evaluation")
        self.assertTrue(result["success"])
        self.assertEqual(result["strengths"], strengths)
        self.assertEqual(result["weaknesses"], weaknesses)
        self.assertEqual(result["total_score"], 4)

    def test_malformed_keys_still_use_the_repair_path(self):
        raw = '{"scores": {format:4, factuality:4, consistency:4, realism:4, quality:4,}}'
        result = parse_judge_output(raw, "final_evaluation")
        self.assertTrue(result["success"])
        self.assertEqual(result["total_score"], 4)
