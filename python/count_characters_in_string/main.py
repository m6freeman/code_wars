def count(input_string):
    return {x: input_string.count(x) for x in input_string}


if __name__ == '__main__':
    # input_string = "abbcccdde"
    input_string = '' 
    print(count(input_string))
