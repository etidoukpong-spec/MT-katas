import unittest

class TestBowlingCounter(unittest.TestCase):

    def test_no_rolls(self):
        assert calculate_total_score("") == 0

    def test_one_roll(self):
        assert calculate_total_score("5") == 5
    
    def test_one_frame(self):
        assert calculate_total_score("26") == 8

    # def test_two_frames(self):
    #     assert calculate_total_score("26 33") == 14
     
def calculate_total_score(pin_sequence):
    # interpret pin sequence
    if pin_sequence == "":
        return 0

    if len(pin_sequence) == 1:
        return int(pin_sequence)
        
    total = int(pin_sequence[0]) + int(pin_sequence[1])
    return total

if __name__ == '__main__':
    unittest.main()