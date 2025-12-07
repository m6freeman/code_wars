
def encode_rail_fence_cipher(string, n):
    pass


def decode_rail_fence_cipher(string, n):
    pass


if __name__ == '__main__':
    string = "WEAREDISCOVEREDFLEEATONCE"
    n = 3
    enc = encode_rail_fence_cipher(string, n)
    print(enc)
    dec = decode_rail_fence_cipher(enc, n)
    print(dec)
