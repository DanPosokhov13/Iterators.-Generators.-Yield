import types

def flat_generator(list_of_lists):
    item_list = iter(list_of_lists)
    while item_list:
        try:
            item = next(item_list)
            if isinstance(item, list):
                for i in item:
                    yield i
            else:
                yield item

        except AttributeError:
            item = item[-1]
            
        except StopIteration:
            break

            
def test_2():
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

    assert isinstance(flat_generator(list_of_lists_1), types.GeneratorType)


if __name__ == '__main__':
    test_2()
    
