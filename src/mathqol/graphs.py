"""Graphs and groups

Groups that can be merged (union-find), for friend circles, connected
components and road networks, and putting jobs in an order that respects
every "a before b" rule.
"""

import heapq


class UnionFind:
    """Keep track of groups that can be merged ("disjoint sets", union-find).

    UnionFind(n) starts with the items 0 .. n-1, each in its own group; you
    can also give a list of items, or nothing. Unknown items join as new
    one-element groups when you first use them. pairs are merged right away.

    union(a, b) merges the groups of a and b and returns False if they were
    already together. same(a, b) tells whether a and b are in one group,
    size(a) is the size of a's group, groups() lists the groups and
    group_count() counts them.

    >>> UnionFind(5, [(0, 1), (3, 4)]).groups()
    [[0, 1], [2], [3, 4]]
    >>> friends = UnionFind()
    >>> friends.union("Amy", "Ben")
    True
    >>> friends.union("Cleo", "Dan")
    True
    >>> friends.same("Amy", "Dan")
    False
    >>> friends.union("Ben", "Dan")
    True
    >>> friends.same("Amy", "Dan"), friends.size("Amy"), friends.group_count()
    (True, 4, 1)
    """

    def __init__(self, items=(), pairs=()):
        self._parent = {}
        self._size = {}
        self._count = 0
        for item in range(items) if isinstance(items, int) else items:
            self.add(item)
        for a, b in pairs:
            self.union(a, b)

    def add(self, item):
        """Add item as a new one-element group, unless it is already known."""
        if item not in self._parent:
            self._parent[item] = item
            self._size[item] = 1
            self._count += 1

    def find(self, item):
        """Return the item that stands for the whole group of item."""
        self.add(item)
        root = item
        while self._parent[root] != root:
            root = self._parent[root]
        while self._parent[item] != root:
            next_item = self._parent[item]
            self._parent[item] = root
            item = next_item
        return root

    def union(self, a, b):
        """Merge the groups of a and b; return False if they were already one group."""
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False
        if self._size[root_a] < self._size[root_b]:
            root_a, root_b = root_b, root_a
        self._parent[root_b] = root_a
        self._size[root_a] += self._size[root_b]
        self._count -= 1
        return True

    def same(self, a, b):
        """Return True if a and b are in the same group."""
        return self.find(a) == self.find(b)

    def size(self, item):
        """Return the number of items in the group of item."""
        return self._size[self.find(item)]

    def groups(self):
        """Return the groups as lists, ordered by the item added first."""
        result = {}
        for item in self._parent:
            result.setdefault(self.find(item), []).append(item)
        return list(result.values())

    def group_count(self):
        """Return the number of groups."""
        return self._count

    def __repr__(self):
        return f"<UnionFind {self.groups()!r}>"


def topological_sort(pairs, items=()):
    """Order things so that in every (before, after) pair, before comes first.

    Use it for jobs with prerequisites. When several things could come next,
    the smallest one goes first, so the answer is always the same. Things in
    no pair can be given in items. Returns None if no order is possible
    because the rules go round in a circle.

    >>> topological_sort([(1, 3), (2, 3)])
    [1, 2, 3]
    >>> topological_sort([(4, 1)], items=range(1, 5))
    [2, 3, 4, 1]
    >>> topological_sort([("socks", "shoes"), ("pants", "shoes"), ("pants", "belt")])
    ['pants', 'belt', 'socks', 'shoes']
    >>> print(topological_sort([(1, 2), (2, 3), (3, 1)]))
    None
    """
    followers = {}
    waiting = {}  # how many things must still come before each thing
    for item in items:
        followers.setdefault(item, [])
        waiting.setdefault(item, 0)
    for before, after in pairs:
        followers.setdefault(before, []).append(after)
        followers.setdefault(after, [])
        waiting.setdefault(before, 0)
        waiting[after] = waiting.get(after, 0) + 1
    ready = [item for item, count in waiting.items() if count == 0]
    heapq.heapify(ready)
    order = []
    while ready:
        item = heapq.heappop(ready)
        order.append(item)
        for after in followers[item]:
            waiting[after] -= 1
            if waiting[after] == 0:
                heapq.heappush(ready, after)
    return order if len(order) == len(waiting) else None
