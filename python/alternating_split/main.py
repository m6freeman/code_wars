class Node(object):
    def __init__(self, data=None):
        self.data = data
        self.next = None


class Context(object):
    def __init__(self, first, second):
        self.first = first
        self.second = second


def push(head, data):
    newNode = Node(data)
    newNode.next = head
    return newNode


def build_one_two_three_four():
    head = None
    head = push(head, 4)
    head = push(head, 3)
    head = push(head, 2)
    head = push(head, 1)
    return head


def build_list(data):
    data.reverse()
    head = None
    for num in data:
        head = push(head, num)
    return head


def alternating_split(head):
    list_one = Node()
    list_two = Node()
    while head and head.next:
        list_one.data = head.data
        list_two.data = head.next.data
        head = head.next2
    return Context(list_one, list_two)

# def alternating_split(head):
#     head_list = []
#     if head is None or head.next is None:
#         raise ValueError('Linked List head is None')
#     while head:
#         head_list.append(head.data)
#         head = head.next
#     return Context(list(a for a in head_list[::2]), list(b for b in head_list[1::2]))


# head = [1,2,3,4,5,6,7,8]
head = build_one_two_three_four()

print(alternating_split(head).first.data)
