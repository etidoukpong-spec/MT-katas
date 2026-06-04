import unittest

class TestBowlingCounter(unittest.TestCase):

    def test_no_rolls(self):
        assert calculate_total_score("") == 0

    def test_one_roll(self):
        assert calculate_total_score("5") == 5
    
    def test_one_frame(self):
        assert calculate_total_score("26") == 8

    def test_two_frames(self):
        assert calculate_total_score("26 33") == 14

    def test_two_different_frames(self):
        assert calculate_total_score("54 18") == 18
    
    def test_three_frames(self):
        assert calculate_total_score("32 27 51") == 20

    # def test_X_frame_equals_10(self):
    #     assert calculate_total_score("X") == 0
    
    # def test_X_then_1_then_0_frame_equals_12(self):
    #     assert calculate_total_score("X 10") == 12

def total_for_a_frame(roll_1, roll_2):
    return roll_1 + roll_2     

def calculate_total_score(pin_sequence):
    # interpret pin sequence
    symbols = {"X":10}
    if "X" in pin_sequence:
        frame = symbols["X"]

    if pin_sequence == "" or pin_sequence == "X":
        return 0

    if len(pin_sequence) == 1:
        return int(pin_sequence)
    
    if len(pin_sequence) > 1:
        frames = pin_sequence.split(" ")
        runningTotal = 0
        for frame in frames:
            runningTotal = runningTotal + total_for_a_frame(int(frame[0]), int(frame[1]))
        print(runningTotal)
        return runningTotal

if __name__ == '__main__':
    unittest.main()

