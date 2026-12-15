import curses
import random
import time

FRAME_DELAY = 0.15

def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)  

    height, width = 15, 30

    monkey_x, monkey_y = width // 2, height // 2
    snake_x, snake_y = 2, 2
    banana_x = random.randint(1, width - 2)
    banana_y = random.randint(1, height - 2)

    score = 0
    lifes = 3

    def safe_addstr(y, x, text):
        
        try:
            stdscr.addstr(y, x, text)
        except curses.error:
            pass

    while True:
        stdscr.clear()

        safe_addstr(0, 0, f"🍌 Score: {score} | ❤️ Lives: {lifes}")
        safe_addstr(1, 0, "-" * (width + 2))

        for y in range(height):
            safe_addstr(y + 2, 0, "|")
            safe_addstr(y + 2, width + 1, "|")

        safe_addstr(height + 2, 0, "-" * (width + 2))

        safe_addstr(banana_y + 2, banana_x + 1, "🍌")
        safe_addstr(snake_y + 2, snake_x + 1, "🐍")
        safe_addstr(monkey_y + 2, monkey_x + 1, "🐵")

        stdscr.refresh()

        
        key = -1
        while True:
            k = stdscr.getch()
            if k == -1:
                break
            key = k

        if key == curses.KEY_UP and monkey_y > 0:
            monkey_y -= 1
        elif key == curses.KEY_DOWN and monkey_y < height - 1:
            monkey_y += 1
        elif key == curses.KEY_LEFT and monkey_x > 0:
            monkey_x -= 1
        elif key == curses.KEY_RIGHT and monkey_x < width - 1:
            monkey_x += 1
        elif key == ord('q'):
            break

        
        if snake_x < monkey_x:
            snake_x += 1
        elif snake_x > monkey_x:
            snake_x -= 1

        if snake_y < monkey_y:
            snake_y += 1
        elif snake_y > monkey_y:
            snake_y -= 1

        
        if monkey_x == banana_x and monkey_y == banana_y:
            score += 1
            banana_x = random.randint(1, width - 2)
            banana_y = random.randint(1, height - 2)

        
        if monkey_x == snake_x and monkey_y == snake_y:
            lifes -= 1
            monkey_x, monkey_y = width // 2, height // 2
            snake_x, snake_y = 2, 2

        if lifes <= 0:
            stdscr.clear()
            safe_addstr(height // 2, width // 4, "💀 GAME OVER! 💀")
            safe_addstr(height // 2 + 1, width // 4, f"Final Score: {score}")
            stdscr.refresh()
            curses.napms(2000)
            break

    
        time.sleep(FRAME_DELAY)

if __name__ == "__main__":
    curses.wrapper(main)