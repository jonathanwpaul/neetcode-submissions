"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        sorted_ivls = sorted(intervals, key=lambda x: x.start)

        i = 1
        while i < len(intervals):
            if sorted_ivls[i - 1].end > sorted_ivls[i].start:
                return False
            i += 1

        return True