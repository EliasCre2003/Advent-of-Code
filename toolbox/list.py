from collections import Counter
from typing import Iterable


def unique_by_frequency[T](iterable: Iterable[T], reverse: bool = False) -> list[T]:
    frequency = Counter(iterable)
    return sorted(frequency, key=frequency.__getitem__, reverse=reverse)



if __name__ == '__main__':
    print(unique_by_frequency([1, 2, 3, 3, 2, 2]))