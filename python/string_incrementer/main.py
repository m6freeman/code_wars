import string

def increment_string(strng):
    nums = strng.lstrip(string.ascii_letters)
    words = strng.rstrip(string.digits + string.punctuation)
    return words + str(int(float(nums) + 1)).zfill(len(nums) - 1) if nums else words + "1"




print(increment_string("test000.1"))
