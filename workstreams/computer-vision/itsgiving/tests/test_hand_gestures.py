import unittest
from hand_gestures import classify_hand


def synthetic_hand(extended=(False, False, False, False), thumb=False):
    p = [[0.0, 0.0, 0.0] for _ in range(21)]
    p[5] = [0.10, 0.10, 0]; p[9] = [0.0, 0.12, 0]
    p[13] = [-0.08, 0.10, 0]; p[17] = [-0.14, 0.08, 0]
    chains = [(5,6,7,8), (9,10,11,12), (13,14,15,16), (17,18,19,20)]
    for is_up, (mcp,pip,dip,tip) in zip(extended, chains):
        base = p[mcp]
        p[pip] = [base[0]*0.3, base[1]*0.3, 0]
        p[dip] = [base[0]*(1.5 if is_up else 0.4), base[1]*(1.5 if is_up else 0.4), 0]
        p[tip] = [base[0]*(2.5 if is_up else 0.2), base[1]*(2.5 if is_up else 0.2), 0]
    p[4] = [0.32 if thumb else 0.11, 0.08, 0]
    return p


class HandGestureTests(unittest.TestCase):
    def test_peace(self):
        self.assertEqual(classify_hand(synthetic_hand((1,1,0,0))).gesture, "peace")
    def test_point(self):
        self.assertEqual(classify_hand(synthetic_hand((1,0,0,0))).gesture, "point")
    def test_open_palm(self):
        self.assertEqual(classify_hand(synthetic_hand((1,1,1,1), True)).gesture, "open_palm")
    def test_invalid_landmark_count(self):
        self.assertIsNone(classify_hand([[0,0]] * 20))


if __name__ == "__main__":
    unittest.main()
