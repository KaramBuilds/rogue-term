import sys
import json
import curses
import string
from random import randrange, choice

ROWS = 23
COLS = 80
AMULET_LEVEL = 3

dungeon = [[' ']*COLS for i in range(ROWS)]
monster_hp = {}
dungeon_level = 1
monsters = string.ascii_uppercase
player_x = 0
player_y = 0
player_hp = 12
player_weapon = 1
player_armour = 1
player_food = 1200
player_steps = 0
player_amulet = 0

#======================= FUNCTIONS ============================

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
    global player_x, player_y
    monster_hp.clear()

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
        blocking_tiles = get_blocking_tiles()
        if blocking_tiles:
            monster = choice(monsters[dungeon_level - 1: dungeon_level +3])
            monster_pos = choice(blocking_tiles)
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
            x = randrange(c*26, c*26+(26-w))
            y = randrange(r*7, r*7+(8-h))
            doors_v.append([x + w -1, y + int(h/2)])
            doors_h.append([x+int(w/2), y+h-1])
            make_room(x, y, w, h)
    for door in doors_v: make_passage_hori(door[0], door[1])
    for door in doors_h: make_passage_ver(door[0], door[1])

    fill_dungeon()

def render_level(screen):
    max_y, max_x = screen.getmaxyx()


    if max_y < ROWS + 1 or max_x < COLS:
        screen.clear()
        msg = (
            f'Terminal too small ({max_x} x {max_y}). Resize to atleast'
            f'{COLS}x{ROWS + 1}.'
        )
        screen.addstr(0, 0, msg[: max_x - 1])
        screen.refresh()
        return

    curses.curs_set(0)
    for row in range(ROWS):
        for col in range(COLS):
            screen.addch(row, col, dungeon[row][col])
    status = (
        f'Level: {dungeon_level}    HP: {player_hp} Attack: {player_weapon} Defense: {player_armour}    Amulet of YENDOR: {player_amulet}    Food: {player_food}'
    )
    screen.addstr(ROWS, 0, status[: COLS - 1])
    screen.clrtoeol()

    screen.addch(player_y, player_x, "@")
    screen.refresh()

#========================= TAKE INPUT ============================

MOVES = {
    curses.KEY_LEFT: (-1, 0),
    curses.KEY_DOWN: (0, 1),
    curses.KEY_UP: (0, -1),
    curses.KEY_RIGHT: (1, 0),
}


def read_key(screen):
    global player_x, player_y, player_hp, player_food, player_steps
    global dungeon_level, player_weapon, player_armour, player_amulet

    ch = -1
    while ch == -1:
        ch = screen.getch()

    if ch == ord('q'):
        return False

    if ch in MOVES:
        dx, dy = MOVES[ch]
        new_x = player_x + dx
        new_y = player_y + dy

        if 0 <= new_x < COLS and 0 <= new_y < ROWS:
            target_tile = dungeon[new_y][new_x]
            if target_tile in monsters:
                pos = (new_x, new_y)
                tier = monsters.index(target_tile) + 1

                if pos not in monster_hp:
                    monster_hp[pos] = tier * 3

                dmg_to_monster = randrange(1, player_weapon + 3)
                monster_hp[pos] -= dmg_to_monster

                if monster_hp[pos] <= 0:
                    del monster_hp[pos]
                    dungeon[new_y][new_x] = '.'
                    player_x = new_x
                    player_y = new_y
                else:
                    raw_dmg = randrange(1, tier + 2)
                    dmg_to_player = max(1, raw_dmg - (player_armour - 1))
                    player_hp -= dmg_to_player
                    if player_hp <= 0:
                        return "DEAD"

                player_steps += 1
                player_food = max(0, player_food - 1)
                return True
            if target_tile not in ['|', '-', ' ']:
                if target_tile == '%':
                    if dungeon_level == AMULET_LEVEL and player_amulet == 1:
                        return "WIN"
                    elif dungeon_level < AMULET_LEVEL:
                        dungeon_level += 1
                        make_level()
                        return True
                    else:
                        return True

                if target_tile == '*':
                    player_food += 400
                    dungeon[new_y][new_x] = '.'
                elif target_tile == ')':
                    player_weapon += 1
                    dungeon[new_y][new_x] = '.'
                elif target_tile == ']':
                    player_armour += 1
                    dungeon[new_y][new_x] = '.'
                elif target_tile == '!':
                    player_amulet = 1
                    dungeon[new_y][new_x] = '.'

                player_x = new_x
                player_y = new_y
                player_steps += 1
                player_food = max(0, player_food - 1)

                if player_food > 0 and player_steps % 10 == 0 and player_hp < 12:
                    player_hp += 1

    return True

        

#=========================== MAIN LOOP ==================
def main(screen):
    curses.noecho()
    curses.raw()
    screen.keypad(1)
    curses.start_color()
    curses.use_default_colors()

    make_level()

    while True:
        render_level(screen)
        result = read_key(screen)
        if result == "WIN":
            screen.clear()
            screen.addstr(ROWS // 2, (COLS - 37) // 2, "VICTORY! You escaped with the Amulet!")
            screen.refresh()
            screen.getch()
            break
        elif result == "DEAD":
            screen.clear()
            screen.addstr(ROWS // 2, (COLS - 28) // 2, "GAME OVER! You were slain...")
            screen.refresh()
            screen.getch()
            break
        if not result:
            break

curses.wrapper(main)