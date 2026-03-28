import collections


st = collections.deque()

def stack_push(st, val):
    st.append(val)

def stack_pop(st):
    return st.pop()


