from random import randrange

ROWS = 23
COLS = 79

dungeon = [[' ']*COLS for i in range(ROWS)]

def make_room(x, y, w, h):
    for row in range(y, y+h):
        for col in range(x, x+w):
            if row == y or row == y+h-1: dungeon[row][col] = '-'
            elif col == x or col == x+w-1: dungeon[row][col] = '|'
            else: dungeon[row][col] = '.'
def make_passage_hori(x, y):
    step = 1
    hit_wall = False
    while x+step < COLS - 1:
        if dungeon[y][x+step] == '|':
            hit_wall = True
            break
        step += 1
    if not hit_wall:return
    step = 1
    while x+step < COLS-1:
        if dungeon[y][x+step] == '-': return
        step += 1
    step = 0
    while x + step < COLS - 1:
        if step == 0:
            dungeon[y][x + step] = '+'
            step += 1
            continue
        elif dungeon[y][x+step] == '|':
            dungeon[y][x+step] = '+'
            break
        else:
            dungeon[y][x+step] = '#'
        step += 1
def make_passage_ver(x, y):
    step = 1
    hit_wall = False
    while y+step < ROWS-1:
        if dungeon[y+step][x] == '-':
            hit_wall = True
            break
        step += 1
    if not hit_wall: return

    step = 1
    while y+step < ROWS-1:
        if dungeon[y+step][x] == '|': return
        step += 1
    step = 0
    while y + step < ROWS - 1:
        if step == 0:
            dungeon[y + step][x] = '+'
            step += 1
            continue
        elif dungeon[y + step][x] == '-':
            dungeon[y + step][x] = '+'
            break
        else:
            dungeon[y + step][x] = '#'
        step += 1
def make_level():
    for row in range(ROWS):
        for col in range(COLS):
            dungeon[row][col] = ' '
    doors_v = []
    doors_h = []
    for r in range(3):
        for c in range(3):
            w = randrange(10, 20)
            h = randrange(5, 7)
            x = randrange(c*27, c*27+(26-w))
            y = randrange(r*8, r*8+(7-h))
            doors_v.append([x + w -1, y + int(h/2)])
            doors_h.append([x+int(w/2), y+h-1])
            make_room(x, y, w, h)
    for door in doors_v: make_passage_hori(door[0], door[1])
    for door in doors_h: make_passage_ver(door[0], door[1])

def print_level():
    for row in dungeon:
        for col in row:
            print(col, end = '')
        print()

while True:
    make_level()
    print_level()  
    input()