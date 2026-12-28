import unittest
from unittest.mock import patch
import server


class ProjectBenchmarkTests(unittest.TestCase):
    def setUp(self):
        self.cases = [
            dict(label='A', path='Example.lean', declaration='a', sha256='a' * 64),
            dict(label='B', path='Example.lean', declaration='b', sha256='a' * 64),
        ]

    @patch('server.semantic.compare_project_statements', return_value={'statementDefEq': True})
    @patch('server.semantic.project_narrative_context')
    def test_separate_evidence(self, extract, compare):
        extract.side_effect = [
            {'evidence': [{'id': 'declaration'}], 'coverage': {'partial': True}},
            {'evidence': [{'id': 'declaration'}], 'coverage': {'partial': False}},
        ]
        result = server.project_benchmark_evidence('project', self.cases)
        self.assertEqual([c['label'] for c in result['cases']], ['A', 'B'])
        self.assertTrue(result['cases'][0]['context']['coverage']['partial'])
        self.assertFalse(result['cases'][1]['context']['coverage']['partial'])
        self.assertEqual(result['referenceScope'], 'case-local')
        self.assertEqual(result['statementEquivalence'], 'definitionally_equal')
        compare.assert_called_once()
        self.assertEqual(result['argumentRecovery'], 'not_performed')
        self.assertEqual(extract.call_count, 2)

    @patch('server.semantic.project_narrative_context')
    def test_invalid_pair_never_extracts(self, extract):
        for cases in (
            self.cases[:1],
            [self.cases[0], dict(self.cases[1], label='A')],
            [self.cases[0], dict(self.cases[0], label='B')],
            [self.cases[0], dict(self.cases[1], explanation='reference answer')],
        ):
            with self.assertRaises(ValueError):
                server.project_benchmark_evidence('project', cases)
        extract.assert_not_called()

    def test_observed_references_keep_evidence_roles(self):
        result = server.benchmark_observed_references({'coverage': {'partial': True}, 'evidence': [
            {'id': 'term:root', 'reference': 'Nat.add_comm'},
            {'id': 'source:0', 'referencedDeclarations': ['Nat.add_comm', 'Nat.add_comm']},
            {'id': 'source:1', 'referencedDeclarations': ['Nat.add_assoc']},
        ]})
        self.assertEqual(result['term'], {'Nat.add_comm': ['term:root']})
        self.assertEqual(result['source'], {'Nat.add_assoc': ['source:1'], 'Nat.add_comm': ['source:0']})
        self.assertTrue(result['partial'])

    @patch('server.semantic.compare_project_statements', return_value={'statementDefEq': True})
    @patch('server.semantic.project_narrative_context', return_value={'evidence': []})
    def test_four_cases_compare_all_pairs(self, extract, compare):
        cases = self.cases + [dict(self.cases[0], label='C', declaration='c'),
                              dict(self.cases[0], label='D', declaration='d')]
        result = server.project_benchmark_evidence('project', cases)
        self.assertEqual(extract.call_count, 4)
        self.assertEqual(compare.call_count, 6)
        self.assertEqual([x['labels'] for x in result['statementComparisons']],
                         [['A','B'], ['A','C'], ['A','D'], ['B','C'], ['B','D'], ['C','D']])
        self.assertIsNone(result['statementComparison'])

    def test_local_observations_do_not_merge_indices(self):
        result = server.benchmark_local_observations({'evidence': [
            {'id': 'term:0', 'scope': [{'contextIndex': 0, 'name': 'h', 'usedInTerm': True}]},
            {'id': 'term:1', 'scope': [{'contextIndex': 0, 'name': 'k', 'usedInType': True}]},
            {'id': 'source:0', 'sourceRange': {'startByte': 1, 'endByte': 2}, 'opaque': True},
        ]})
        self.assertEqual(result['stepAlignment'], 'not_established')
        self.assertEqual([x['locals'][0]['name'] for x in result['observations'][:2]], ['h','k'])
        self.assertEqual(result['observations'][2]['localization'], 'unavailable')
