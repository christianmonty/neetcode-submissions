class Solution:
    def missingNumber(self, arr: List[int]) -> int:
        # I think maybe we transform the array? Or have duplicate array
        # what we can do is subtract last from first, divide by (len(arr) since one missing)
        # that tells us what each arithmetic progression

        # try middle element, check left and right.
        # if abs(left) distance greater, fit number to the left
        # if abs(right) distance greater, fit number to the right
        # [ 3 5 7 x9 11]
        # check both left and right. Once we find num, return it. Else keep recursing down
        # if not left and not right of middle, and right - left <= 2, return -1?

        # wait, the info we have is that 5 - 3 == 2 (good), 11 - 5 == 6 // 2 == 3 (bad)
        # so we MUJST move to the right. Do need to recurse both

        left = 0
        right = len(arr) - 1
        first = arr[0]
        last = arr[len(arr)-1]
        gap = int((last - first) / len(arr))

        while right - left >= 2:
            # double check bounds
            mid = (left + right) // 2
            middle = arr[mid]
            nextl = arr[mid - 1]
            nextr = arr[mid + 1]
            if abs(nextr - middle) != abs(gap):
                return middle + gap
            elif abs(middle - nextl) != abs(gap):
                return middle - gap
            if ((arr[right] - middle) / (right - mid)) != gap:
                left = mid
            else:
                right = mid

        return first