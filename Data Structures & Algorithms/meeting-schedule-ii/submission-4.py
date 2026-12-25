"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        return self.__min_meeting_rooms_min_heap(intervals)

    # TC -> O(N * log(N))
    # SC -> O(N)
    # N -> len of the intervals list
    def __min_meeting_rooms_min_heap(self, intervals: List[Interval]) -> int:
        if len(intervals) == 0:
            return 0

        intervals_sorted = sorted(intervals, key = lambda x: x.start)

        rooms = [intervals_sorted[0].end]

        for interval in intervals_sorted[1:]:
            if rooms[0] <= interval.start:
                heapq.heappop(rooms)
            heapq.heappush(rooms, interval.end)

        return len(rooms)

