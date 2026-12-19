def http_status(status):
    match status:
        case 200:
            return"ok"
        case 404:
            return "server not reached"
        case 432:
            return"invalid char...."
        case _:
            return"unknown status"
print(http_status(40))
dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}

merged_dict = dict1 | dict2
print(merged_dict)  