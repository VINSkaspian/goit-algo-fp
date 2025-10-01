
class BinaryHeap:
    def __init__(self):
        self.a = []  # min-heap

    def __len__(self): return len(self.a)

    def push(self, x):
        self.a.append(x)
        self._sift_up(len(self.a)-1)

    def pop(self):
        if not self.a: raise IndexError("pop from empty heap")
        x = self.a[0]
        self.a[0] = self.a[-1]
        self.a.pop()
        if self.a:
            self._sift_down(0)
        return x

    def _sift_up(self, i):
        while i > 0:
            p = (i-1)//2
            if self.a[p] <= self.a[i]: break
            self.a[p], self.a[i] = self.a[i], self.a[p]
            i = p

    def _sift_down(self, i):
        n = len(self.a)
        while True:
            l = 2*i+1; r = 2*i+2; s = i
            if l < n and self.a[l] < self.a[s]: s = l
            if r < n and self.a[r] < self.a[s]: s = r
            if s == i: break
            self.a[i], self.a[s] = self.a[s], self.a[i]
            i = s
