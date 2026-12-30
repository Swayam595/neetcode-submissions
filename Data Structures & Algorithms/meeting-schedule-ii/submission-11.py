"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # return self.__min_heap(intervals)
        # return self.__two_pointer(intervals)
        return self.__greedy(intervals)

    # TC -> O(N * log(N))
    # SC -> O(N)
    # N -> len of the intervals list
    def __greedy(self, intervals: List[Interval]) -> int:
        time = []
        for interval in intervals:
            time.append((interval.start, 1))
            time.append((interval.end, -1))
        
        time.sort(key = lambda x: (x[0], x[1]))

        ans, count = 0, 0
        for t in time:
            count += t[1]
            ans = max(ans, count)
        
        return ans

    # TC -> O(N * log(N))
    # SC -> O(N)
    # N -> len of the intervals list
    def __two_pointer(self, intervals: List[Interval]) -> int:
        start = sorted([interval.start for interval in intervals])
        end = sorted([interval.end for interval in intervals])

        res, count = 0, 0
        s, e = 0, 0

        while s < len(intervals):
            if start[s] < end[e]:
                s += 1
                count += 1
            else:
                e += 1
                count -= 1
            res = max(res, count)
        
        return res

    # TC -> O(N * log(N))
    # SC -> O(N)
    # N -> len of the intervals list
    def __min_heap(self, intervals: List[Interval]) -> int:
        if len(intervals) == 0:
            return 0

        intervals_sorted = sorted(intervals, key = lambda x: x.start)

        rooms = [intervals_sorted[0].end]

        for interval in intervals_sorted[1:]:
            if rooms[0] <= interval.start:
                heapq.heappop(rooms)
            heapq.heappush(rooms, interval.end)

        return len(rooms)

