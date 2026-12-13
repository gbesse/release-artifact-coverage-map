import unittest
from release_artifact_coverage_map import run
fixture = {'expected': ['arm', 'x86'], 'artifacts': [{'target': 'arm', 'name': 'a.whl'}, {'target': 'arm', 'name': 'b.whl'}]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'missing': ['x86'], 'extra': [], 'multiple': [{'target': 'arm', 'names': ['a.whl', 'b.whl']}]})
    
    def test_duplicate_filename_is_not_extra_coverage(self):
        with self.assertRaises(ValueError):
            run({"expected":[],"artifacts":[{"target":"a","name":"x"},{"target":"b","name":"x"}]})
