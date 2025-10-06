class Data:
    def __init__(self, nums):
        self.nums = nums
    def sum(self):
        output = 0
        for f in self.nums:
            output += f
        return output


a = Data([1, 2])

print(a)
