"""Lists

Every position of the maximum or minimum, runs of neighboring elements,
frequencies, partitioning, duplicates, differences, peaks, chunks, merging
and binary search.
"""


def max_indices(items, key=None) -> list:
    """Return every position where the largest value occurs.

    >>> max_indices([3, 7, 2, 7])
    [1, 3]
    >>> max_indices(["fig", "banana", "cherry"], key=len)
    [1, 2]
    """
    values = [key(item) for item in items] if key else list(items)
    if not values:
        return []
    best = max(values)
    return [i for i, value in enumerate(values) if value == best]


def min_indices(items, key=None) -> list:
    """Return every position where the smallest value occurs.

    >>> min_indices([3, 1, 2, 1])
    [1, 3]
    """
    values = [key(item) for item in items] if key else list(items)
    if not values:
        return []
    best = min(values)
    return [i for i, value in enumerate(values) if value == best]


def runs(items, condition=None) -> list:
    """Return the runs (blocks of neighboring elements) as (start, length) pairs.

    Without a condition a run is a block of equal elements. With a condition
    a run is a block of elements for which condition(element) is True.

    >>> runs([0, 5, 6, 0, 7], lambda x: x > 0)
    [(1, 2), (4, 1)]
    >>> runs("aaabcc")
    [(0, 3), (3, 1), (4, 2)]
    """
    items = list(items)
    result = []
    start = 0
    while start < len(items):
        if condition is not None and not condition(items[start]):
            start += 1
            continue
        end = start + 1
        while end < len(items) and (
            condition(items[end]) if condition is not None else items[end] == items[start]
        ):
            end += 1
        result.append((start, end - start))
        start = end
    return result


def longest_run(items, condition=None):
    """Return the longest run as (start, length), or None if there is no run.

    Works like runs(). If two runs are equally long, the first one wins.

    >>> longest_run([0, 5, 6, 0, 7], lambda x: x > 0)
    (1, 2)
    >>> longest_run([1, 1, 2, 2, 2, 1])
    (2, 3)
    """
    all_runs = runs(items, condition)
    if not all_runs:
        return None
    return max(all_runs, key=lambda run: run[1])


def frequencies(items) -> dict:
    """Count how many times each element occurs, most frequent first.

    >>> frequencies("abca")
    {'a': 2, 'b': 1, 'c': 1}
    >>> frequencies([3, 1, 3, 2, 3, 1])
    {3: 3, 1: 2, 2: 1}
    """
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return dict(sorted(counts.items(), key=lambda pair: pair[1], reverse=True))


def most_common(items) -> list:
    """Return the most frequent element; in a tie, every one of them.

    >>> most_common([1, 2, 2, 3, 3])
    [2, 3]
    >>> most_common("hello")
    ['l']
    """
    counts = frequencies(items)
    if not counts:
        return []
    top = max(counts.values())
    return [item for item, count in counts.items() if count == top]


def partition(items, condition) -> tuple:
    """Split the items into those that meet the condition and those that don't.

    >>> partition([1, 2, 3, 4], lambda x: x % 2 == 0)
    ([2, 4], [1, 3])
    """
    matching, rest = [], []
    for item in items:
        if condition(item):
            matching.append(item)
        else:
            rest.append(item)
    return matching, rest


def unique(items) -> list:
    """Remove repeated elements but keep the original order.

    >>> unique([3, 1, 3, 2, 1])
    [3, 1, 2]
    """
    return list(dict.fromkeys(items))


def duplicates(items) -> list:
    """Return the elements that occur more than once, each listed once.

    >>> duplicates([1, 2, 2, 3, 3, 3])
    [2, 3]
    """
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return [item for item, count in counts.items() if count > 1]


def differences(items) -> list:
    """Return the differences between neighboring elements (next - previous).

    >>> differences([1, 4, 9, 16])
    [3, 5, 7]
    """
    items = list(items)
    return [items[i + 1] - items[i] for i in range(len(items) - 1)]


def is_sorted(items, reverse: bool = False, strict: bool = False) -> bool:
    """Return True if the items are in increasing order.

    reverse=True checks for decreasing order, strict=True forbids equal
    neighbors.

    >>> is_sorted([1, 2, 2, 5])
    True
    >>> is_sorted([1, 2, 2, 5], strict=True)
    False
    >>> is_sorted([9, 4, 1], reverse=True)
    True
    """
    items = list(items)
    for a, b in zip(items, items[1:]):
        if reverse:
            a, b = b, a
        if a > b or (strict and a == b):
            return False
    return True


def peaks(items) -> list:
    """Return the positions of the elements that are larger than both neighbors.

    The first and the last element are never peaks.

    >>> peaks([1, 3, 2, 5, 4])
    [1, 3]
    """
    items = list(items)
    return [i for i in range(1, len(items) - 1) if items[i - 1] < items[i] > items[i + 1]]


def chunks(items, size: int) -> list:
    """Cut the items into pieces of the given size; the last may be shorter.

    >>> chunks([1, 2, 3, 4, 5, 6, 7], 3)
    [[1, 2, 3], [4, 5, 6], [7]]
    >>> chunks("abcdef", 2)
    ['ab', 'cd', 'ef']
    """
    if size < 1:
        raise ValueError(f"the size must be at least 1, got {size!r}")
    if not isinstance(items, (list, tuple, str)):
        items = list(items)
    return [items[i:i + size] for i in range(0, len(items), size)]


def merge_sorted(first, second) -> list:
    """Merge two sorted lists into one sorted list.

    >>> merge_sorted([1, 4, 9], [2, 3, 10])
    [1, 2, 3, 4, 9, 10]
    """
    result = []
    i = j = 0
    while i < len(first) and j < len(second):
        if first[i] <= second[j]:
            result.append(first[i])
            i += 1
        else:
            result.append(second[j])
            j += 1
    result.extend(first[i:])
    result.extend(second[j:])
    return result


def binary_search(items, target) -> int:
    """Find target in a sorted list by binary search; return its first index.

    Returns -1 if target is not in the list.

    >>> binary_search([1, 3, 5, 7, 9], 7)
    3
    >>> binary_search([1, 3, 5, 7, 9], 4)
    -1
    """
    low, high = 0, len(items)
    while low < high:
        middle = (low + high) // 2
        if items[middle] < target:
            low = middle + 1
        else:
            high = middle
    if low < len(items) and items[low] == target:
        return low
    return -1
