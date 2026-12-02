#
# @lc app=leetcode.cn id=232 lang=python3
#
# [232] 用栈实现队列
#

# @lc code=start
class MyQueue:
    def __init__(self):
        self.instack = []
        self.outstack = []
        self.count = 0

    def push(self, x: int) -> None:
        self.instack.append(x)
        self.count += 1

    def pop(self) -> int | None:
        if self.empty():
            return
        if self.outstack:
            self.count -= 1
            return self.outstack.pop()
        while self.instack:
            self.outstack.append(self.instack.pop())
        ret = self.outstack.pop()
        self.count -= 1
        return ret

    def peek(self) -> int | None:
        ret = self.pop()
        if ret:
            self.outstack.append(ret)
            self.count += 1
        return ret

    def empty(self) -> bool:
        return self.count == 0


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()
# @lc code=end


if __name__ == "__main__":
    q = MyQueue()
    q.push(1)
    q.push(2)
    q.peek()
    q.pop()
    q.pop()
