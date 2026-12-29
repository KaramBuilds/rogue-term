import sys
import json
import string
from random import randrange, choice

ROWS = 23
COLS = 79
AMULET_LEVEL = 1

dungeon = [[' ']*COLS for i in range(ROWS)]
dungeon_level = 1
monsters = string.ascii_uppercase
player_x = 0
player_y = 0

#=================== FUNCTIONS ======================

def get_floor_tiles():
  floor_tiles = []
  for row in range(ROWS):
    for col in range(COLS):
      if dungeon[row][col] == '.':
        floor_tiles.append([col, row])
  return floor_tiles

def get_blocking_tiles():
    floor_tiles = []
    for row in range(ROWS):
        for col in range(COLS):
            if dungeon[row][col] == '.':
                try:
                    if dungeon[row + 1][col] == '+' or \
                    dungeon[row-1][col] == '+' or \
                    dungeon[row][col+1] == '+' or \
                    dungeon[row][col-1] == '+':
                        floor_tiles.append([col, row])
                except: pass
    return floor_tiles    

#=========================== LEVEL INIT ==============================    

def fill_dungeon():
    stair_pos = choice(get_floor_tiles())
    dungeon[stair_pos[1]][stair_pos[0]] = '%'

    weapons = randrange(0, 3)
    for i in range(weapons):
        weapon_pos = choice(get_floor_tiles())
        dungeon[weapon_pos[1]][weapon_pos[0]] = ')'
    armors = randrange(0, 3)
    for i in range(armors):
        armor_pos = choice(get_floor_tiles())
        dungeon[armor_pos[1]][armor_pos[0]] = ']'
    foods = randrange(0, 3)
    for i in range(foods):
        food_pos = choice(get_floor_tiles())
        dungeon[food_pos[1]][food_pos[0]] = '*'

    idle_monsters = randrange(6, 12 + dungeon_level)
    guard_monsters = randrange(2, min(12, 5 + int(dungeon_level/2)))
    for i in range(idle_monsters):
        monster = choice(monsters[dungeon_level - 1: dungeon_level +3])
        monster_pos = choice(get_floor_tiles())
        dungeon[monster_pos[1]][monster_pos[0]] = monster
    for i in range(guard_monsters):
        monster = choice(monsters[dungeon_level - 1: dungeon_level +3])
        monster_pos = choice(get_blocking_tiles())
        dungeon[monster_pos[1]][monster_pos[0]] = monster
    if dungeon_level == AMULET_LEVEL:
        amulet_pos = choice(get_floor_tiles())
        dungeon[amulet_pos[1]][amulet_pos[0]] = '!'

    player_pos = choice(get_floor_tiles())
    player_x = player_pos[0]
    player_y = player_pos[1]

#======================== MAIN LEVEL CREATION ========================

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

    fill_dungeon()

#=========================== MAIN LOOP ==================

def print_level():
    for row in dungeon:
        for col in row:
            print(col, end = '')
        print()

while True:
    make_level()
    print_level()  
    input()