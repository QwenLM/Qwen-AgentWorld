import unittest

from eval.lwm_eval_utils.output_parser import parse_model_output


class OutputParsingTest(unittest.TestCase):
    def test_nested_and_disjoint_thinking_blocks(self):
        text = ("<THINK>first<think>inner</think><answer>draft</answer></THINK>"
                "<think>second</think><answer>final</answer>")
        self.assertEqual(parse_model_output(text, "answer"), "final")

    def test_orphan_tags_and_repeated_response_boundaries(self):
        text = "discard</think>keep<think>draft<answer>one</answer><think>draft<answer>two"
        self.assertEqual(parse_model_output(text, "answer"), "two")
        self.assertEqual(parse_model_output("<think>" * 1024 + "draft", "answer"), "No output")
