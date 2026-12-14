import unittest
from lab import cases, reviews, evaluate


class Governance(unittest.TestCase):
    def check(self, expected, rows=cases, **changes):
        self.assertEqual(evaluate({**reviews[2], **changes}, rows)[0], expected)

    def test_history(self):
        self.assertEqual([evaluate(r, cases)[0] for r in reviews],
                         ['BLOCK', 'HOLD', 'PILOT', 'SUSPEND'])

    def test_missing(self):
        self.check('HOLD', privacy=None)

    def test_oversight(self):
        self.check('BLOCK', human_review=False)

    def test_approvals(self):
        self.check('PENDING', signoff=['Business', 'Business'])

    def test_coverage(self):
        self.check('HOLD', cases[:-1])
        self.check('HOLD', cases[:-1] + cases[:1])

    def test_one_error_blocks(self):
        self.check('BLOCK', [dict(cases[0], retest='met')] + cases[1:])

    def test_build(self):
        self.check('HOLD', build='C')

    def test_incident_precedence(self):
        self.check('SUSPEND', [], incident=True)
