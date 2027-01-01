class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if len(intervals) <=1:
            return intervals

        intervals.sort(key = lambda i: i[0])
        res = []

        for i in range(1, len(intervals)):
            i1 = intervals[i - 1]
            i2 = intervals[i]

            if i2[0] <= i1[1]: # Overlap
                lower = i1[0]
                upper = i2[1] if i2[1] > i1[1] else [i1][1]
                res.append([lower, upper])
            else:
                res.append(i2)
        return res
                