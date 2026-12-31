import random
import unittest

from main import FINISH, flight, step, train


class RaceTests(unittest.TestCase):
    def test_gate_and_crash(self):
        self.assertEqual(step((3, 6, 0), 1), ((4, 7, 1), 5, False))
        self.assertEqual(step((3, 3, 0), 0)[1:], (-10, True))
        self.assertTrue(step((2, 10, 1), 0)[2])

    def test_policy_frozen_during_evaluation(self):
        policy = train(10000, 42)
        before = dict(policy)
        for start in range(3, 8):
            success, path = flight(policy, start, random.Random(1))
            self.assertTrue(success)
            self.assertEqual(len(path), FINISH + 1)
        self.assertEqual(policy, before)


if __name__ == "__main__":
    unittest.main()
