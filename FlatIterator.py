class FlatIterator:

    def __init__(self, list_of_list):
        self.stack = [iter(list_of_list)]
        self.start = None

    def __iter__(self):
        return self

    def __next__(self):
        while self.stack:
            if self.start is None:
                self.start = self.stack[-1]
            try:
                item = next(self.start)
                
                if isinstance(item, list):
                    self.stack.append(iter(item))
                    self.start = None

                else:
                    return item

            except AttributeError:
                item = item[-1]
            except StopIteration:
                self.stack.pop()
                self.start = None
                continue
                
        raise StopIteration


def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]


if __name__ == '__main__':
    test_1()