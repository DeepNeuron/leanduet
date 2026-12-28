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
