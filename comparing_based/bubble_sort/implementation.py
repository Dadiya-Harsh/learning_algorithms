from typing import Any, List, Callable, Optional
import asyncio

async def bubble_sort(elements_to_sort: List[Any], key_to_be_used: Optional[Callable[[Any], Any]] = lambda x: x) -> List[Any]:
    """
    This is my basic implementation for the bubble sort to sort elemennts.
    Args:
        elements_to_sort: it can be elments of any object.
        key_to_be_used: for complex data structure like class use key, attribute
    Returns:
        sorted list object
    """
    for i in range(0, len(elements_to_sort)):
        for j in range(i, len(elements_to_sort)):
            if key_to_be_used:
                if key_to_be_used(elements_to_sort[j]) < key_to_be_used(elements_to_sort[i]):
                    tmp = elements_to_sort[j]
                    elements_to_sort[j] = elements_to_sort[i]
                    elements_to_sort[i] = tmp
                else:
                    continue
            else:
                if elements_to_sort[j] < elements_to_sort[i]:
                    tmp = elements_to_sort[j]
                    elements_to_sort[j] = elements_to_sort[i]
                    elements_to_sort[i] = tmp
                else:
                    continue
    return elements_to_sort

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __repr__(self):
        return f"Person(name='{self.name}', age={self.age})"

async def main():
    l1: List[str] = ["cherry", "apple", "blueberry", "banana", "watermelon", "zucchini", "kiwi", "pear"]
    l2 = [1, 5, 3, 2, 4, 11, 19, 9, 2, 5, 6, 7, 4, 2, 6]
    l3 = [3.14, 2.82, 6.433, 7.9, 21.555, 21.554]
    people = [Person("A", 30), Person("B", 20), Person("C", 25)]
    print(f"The list of string before sorting:\n{l1}\n\nAfter Sorting:")
    print(f'{await bubble_sort(l1)}\n')
    print(f"The list of int before sorting:\n{l2}\n\nAfter Sorting:")
    print(f'{await bubble_sort(l2)}\n')
    print(f"The list of float before sorting:\n{l3}\n\nAfter Sorting:")
    print(f"{await bubble_sort(l3)}\n")
    print(f"This the person objects list before sorting:\n{people}")
    print(f"{await bubble_sort(people, key_to_be_used=lambda x : x.age)}")
if __name__ == '__main__':
    asyncio.run(main())