import heapq

def main(args):
    return sorted(heapq.nlargest(2, args))







if __name__ == "__main__":
    print(main([1, 5, 87, 45, 8, 8]))
