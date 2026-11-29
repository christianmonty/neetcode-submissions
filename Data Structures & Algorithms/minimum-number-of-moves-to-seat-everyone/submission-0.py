class Solution:
    def minMovesToSeat(self, seats: List[int], students: List[int]) -> int:

        # sort both, then match by moving each student to next seat
        seats.sort()
        students.sort()

        count = 0
        for i in range(len(students)):
            count += abs(students[i] - seats[i])
        return count
        