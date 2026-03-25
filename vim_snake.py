from curses import * 
import random

stdscr = initscr()

def mv_c(i, c_y, c_x):
    # Move cursor left, down, up, right as h, j, k, l
    max_y, max_x = stdscr.getmaxyx()
    if i == "h" and c_x > 1:
        return c_y, c_x - 1
    elif i == "j" and y < max_y - 2:
        return c_y + 1, c_x
    elif i == "k" and c_y > 1:
        return c_y - 1, c_x
    elif i == "l" and x < max_x - 2:
        return c_y, c_x + 1
    else:
        return c_y, c_x

def back(c_y, c_x, a_lst):
    # Move cusor backward to first character of previous word
    a_lst.append([1, 1])
    a_lst.sort(reverse=True)
    try:
        for i in range(len(a_lst)):
            if c_y > a_lst[i][0] or (c_y == a_lst[i][0] and c_x > a_lst[i][1]):
                if a_lst[i][0] > a_lst[i+1][0]:
                    del a_lst[-1]
                    return a_lst[i][0], a_lst[i][1]
                elif a_lst[i][0] == a_lst[i+1][0]\
                and a_lst[i][1] - a_lst[i+1][1] > 1:
                    del a_lst[-1]
                    return a_lst[i][0], a_lst[i][1]
                else:
                    pass
            else:
                pass
        del a_lst[-1]
        return 1, 1
    except:
        del a_lst[-1]
        return 1, 1

def end(y, x, a_lst):
    # Move cursor forward to first character of next word
    max_y, max_x = stdscr.getmaxyx()
    a_lst.append([max_y - 2, max_x - 2])
    a_lst.sort()
    try:
        for i in range(len(a_lst)):
            if y < a_lst[i][0] or (y == a_lst[i][0] and x < a_lst[i][1]):
                if a_lst[i][0] < a_lst[i+1][0]:
                    del a_lst[-1]
                    return a_lst[i][0], a_lst[i][1]
                elif a_lst[i][0] == a_lst[i+1][0]\
                and a_lst[i][1] - a_lst[i+1][1] < -1:
                    del a_lst[-1]
                    return a_lst[i][0], a_lst[i][1]
                else:
                    pass
            else:
                pass
        del a_lst[-1]
        return max_y - 2, max_x - 2
    except:
        del a_lst[-1]
        return max_y - 2, max_x - 2

def frwrd(y, x, a_lst):
    # Move cursor forward to first character of next word
    max_y, max_x = stdscr.getmaxyx()
    a_lst.sort()
    # This will throw error for last listed character since it will be out
    # of range i + 1
    try:
        for i in range(len(a_lst)):
            # If word starts on next line
            if y < a_lst[i][0]:
                # Give y,x of first char of word
                return a_lst[i][0], a_lst[i][1]
            # Else if cursor is on same line but not on a character
            elif y == a_lst[i][0] and [y, x] not in a_lst:
                # Give y,x of first char of word
                return a_lst[i][0], a_lst[i][1]
            # Else if word is on same line and cursor is on a character
            elif y == a_lst[i][0] and x == a_lst[i][1]:
                # If cursor is on character at end of word
                if a_lst[i][1] - a_lst[i + 1][1] < -1:
                    # Give y,x of first char of word
                    return a_lst[i + 1][0], a_lst[i + 1][1]
                else:
                    # Check next character
                    pass
            # Else if next word is on same line and cursor is on a previous x
            elif y == a_lst[i][0] and x < a_lst[i][1]:
                # If character is one or more spaces away from next
                if a_lst[i][1] - a_lst[i + 1][1] < -1:
                    # Give y,x of that character
                    return a_lst[i + 1][0], a_lst[i + 1][1]
                else:
                    # Check next character
                    pass
            else:
                # Check next character
                pass
        # Give final space
        return max_y - 2, max_x - 2
    # If error is thrown
    except:
        # Give final space
        return max_y - 2, max_x - 2

def delete(c_y, c_x, a_lst, score, s_len):
    for i in range(len(a_lst)):
        if a_lst[i][0] == c_y and a_lst[i][1] > c_x: 
            a_lst[i][1] = a_lst[i][1] - 1
        if a_lst[i][0] == c_y and a_lst[i][1] == c_x:
            # Delete apple add to length and score
            del a_lst[i]
            for i in range(s_len):
                a_lst = random_apple(a_lst, c_y, c_x)
            s_len += 1
            score += 10
            return a_lst, score, s_len
        else:
            pass
    return a_lst, score, s_len

def draw_apple(stdscr, a_y, a_x):
    # Draw unicode apple
    stdscr.addstr(a_y, a_x, '\uF8FF')

def draw_apple_reverse(stdscr, a_y, a_x):
    # Draw unicode apple with grey background
    stdscr.addstr(a_y, a_x, '\uF8FF', A_REVERSE)

def draw_c(stdscr, c_y, c_x):
    # Draw grey rectangle
    stdscr.addstr(c_y, c_x, ' ', A_REVERSE)

def almost_random_coord(y, x):
    # Create random coordinates not under cursor
    max_y, max_x = stdscr.getmaxyx()
    rand_y = random.randrange(1, max_y - 1)
    rand_x = random.randrange(1, max_x - 1)
    while rand_y == y:
        rand_y = random.randrange(1, max_y - 1)
    while rand_x == x:
        rand_x = random.randrange(1, max_x - 1)
    return rand_y, rand_x

def random_apple(a_lst, c_y, c_x):
    y, x = almost_random_coord(c_y, c_x)
    a_lst.append([y, x])
    return a_lst

def main(stdscr):
    a_lst = []
    c_y, c_x = 1, 1  # Cursor coordinates 
    a_lst = random_apple(a_lst, c_y, c_x)
    snake_len = 1
    score = 0

    stdscr.clear()
    curs_set(0)  # Make curses cursor invisable
    max_y, max_x = stdscr.getmaxyx()

    while True:
        # Run main game loop
        draw_c(stdscr, c_y, c_x)
        # Draw apples highlighted or not
        for i in range(len(a_lst)):
            if a_lst[i][0] == c_y and a_lst[i][1] == c_x:
                draw_apple_reverse(stdscr, a_lst[i][0], a_lst[i][1])
            else:
                draw_apple(stdscr, a_lst[i][0], a_lst[i][1])
        stdscr.border("|", "|", "-", "-", "+", "+", "+", "+")  # Draw border
        stdscr.addstr(0, 0, str(score))  # Draw score
        stdscr.refresh()  # Update the screen to reflect changes
        usr_inpt = stdscr.getkey()  # Wait for user input
        stdscr.clear()  # Clear screen
        if usr_inpt == 'b':
            c_y, c_x = back(c_y, c_x, a_lst)  # Move cursor back
        if usr_inpt == 'e':
            c_y, c_x = end(c_y, c_x, a_lst)  # Move cursor to end of word
        elif usr_inpt == 'w':
            c_y, c_x = frwrd(c_y, c_x, a_lst)  # Move cursor forward
        elif usr_inpt == 'q':
            break  # Quit game
        elif usr_inpt == 'x':
            a_lst, score, snake_len = delete(c_y, c_x, a_lst, score, snake_len)
        elif   usr_inpt == 'h'\
            or usr_inpt == 'j'\
            or usr_inpt == 'k'\
            or usr_inpt == 'l':
            c_y, c_x = mv_c(usr_inpt, c_y, c_x)
        else:
            pass

if __name__ == "__main__":
    wrapper(main)
