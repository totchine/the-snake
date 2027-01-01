from random import choice, randint

import pygame

# Константы для размеров поля и сетки:
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Направления движения:
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Цвет фона - черный:
BOARD_BACKGROUND_COLOR = (0, 0, 0)

# Цвет границы ячейки
BORDER_COLOR = (93, 216, 228)

# Цвет яблока
APPLE_COLOR = (255, 0, 0)

# Цвет змейки
SNAKE_COLOR = (0, 255, 0)

# Скорость движения змейки:
SPEED = 10

# Настройка игрового окна:
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

# Заголовок окна игрового поля:
pygame.display.set_caption('Змейка')

# Настройка времени:
clock = pygame.time.Clock()


# Тут опишите все классы игры.
class GameObject():
    """
    Класс-родитель для объектов в игре.

    Атрибуты:
    position - положение на экране, единица измерения - пиксели

    Методы:
    draw() - отрисовка на экране (затычка, должно быть переопределено
        в дочених классах)
    """

    def __init__(self):
        self.position = (
            GRID_WIDTH // 2 * GRID_SIZE,
            GRID_HEIGHT // 2 * GRID_SIZE
        )
        self.body_color = None

    def draw(self):
        """
        Отрисовка объекта. В GameObject только затычка pass. Дочерние классы
        должны переопределить в собственные функции отрисовке
        """
        pass


class Apple(GameObject):
    """
    Класс яблоко: положение, отрисовка

    Атрибуты:
    color - цвет
    position - положение на экране, единица измерения - пиксели

    Методы:
    draw() - отрисовка
    randomize_position() - генерация случайного положения
    """

    def __init__(self):
        super().__init__()
        self.body_color = APPLE_COLOR
        self.randomize_position()

    def randomize_position(self):
        """
        Устанавливает случайное положение. Не содержит проверки
        наложения на другие объекты
        """
        x = randint(0, GRID_WIDTH - 1) * GRID_SIZE
        y = randint(0, GRID_HEIGHT - 1) * GRID_SIZE
        self.position = (x, y)

    def draw(self):
        """Отрисовка объекта на экране"""
        rect = pygame.Rect(self.position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, rect)
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)


class Snake(GameObject):
    """
    Объект змея. Хранит цвет, длину, положение. Отвечает за отрисовку,
    поиск начального состояния, перемещение

    Атрибуты:
    positions[(x,y)] - расположение змеи, единица  x и y - пиксель
    direction - направление движения (UP, DOWN, RIGHT, LEFT)
    next_direction - новое направление как обработанное событие

    Методы:
    update_direction() - реализация нового направления после отработки
        события нажатия клавиш пользователем
    move() - перемещение
    draw() - отрисовка

    Функции:
    get_head_position() - расположение головы
    """

    def __init__(self):
        super().__init__()
        self.positions = []
        self.body_color = SNAKE_COLOR
        self.reset()

    def get_head_position(self):
        """Возвращает tuple(x, y) положения головы змеи, координаты пиксели"""
        return self.positions[0]

    def draw(self):
        """Отрисовка замейки на экрене"""
        for position in self.positions:
            rect = (pygame.Rect(position, (GRID_SIZE, GRID_SIZE)))
            pygame.draw.rect(screen, self.body_color, rect)
            pygame.draw.rect(screen, BORDER_COLOR, rect, 1)
        # Затирание последнего сегмента
        if self.last is not None:
            rect = pygame.Rect(self.last, (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(screen, BOARD_BACKGROUND_COLOR, rect)

    def update_direction(self):
        """Метод обновления направления после нажатия на кнопку"""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def move(self):
        """Перемещение змеи. Не включает отрисовку"""
        position_x, position_y = self.get_head_position()
        if self.direction == LEFT:
            position_x = position_x - GRID_SIZE
            if position_x < 0:
                position_x = position_x + SCREEN_WIDTH
        elif self.direction == RIGHT:
            position_x = position_x + GRID_SIZE
            if position_x >= SCREEN_WIDTH:
                position_x = position_x - SCREEN_WIDTH
        elif self.direction == UP:
            position_y = position_y - GRID_SIZE
            if position_y < 0:
                position_y = position_y + SCREEN_HEIGHT
        elif self.direction == DOWN:
            position_y = position_y + GRID_SIZE
            if position_y >= SCREEN_HEIGHT:
                position_y = position_y - SCREEN_HEIGHT
        list.insert(self.positions, 0, (position_x, position_y))
        if len(self.positions) > self.length:
            self.last = self.positions[len(self.positions) - 1]
            list.pop(self.positions, len(self.positions) - 1)
        else:
            self.last = None

    def reset(self):
        """Приводит змейку в начальное состояние"""
        self.length = 1
        self.positions = [(
            GRID_WIDTH // 2 * GRID_SIZE,
            GRID_HEIGHT // 2 * GRID_SIZE
        )]
        self.direction = RIGHT
        self.next_direction = choice([UP, DOWN, LEFT, RIGHT])
        self.last = None


def handle_keys(game_object):
    """Функция обработки действий пользователя"""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and game_object.direction != DOWN:
                game_object.next_direction = UP
            elif event.key == pygame.K_DOWN and game_object.direction != UP:
                game_object.next_direction = DOWN
            elif event.key == pygame.K_LEFT and game_object.direction != RIGHT:
                game_object.next_direction = LEFT
            elif event.key == pygame.K_RIGHT and game_object.direction != LEFT:
                game_object.next_direction = RIGHT


def main():
    """
    Инициализирует объекты. Основной цикл игры: задержка, вызов событий,
    логика игры, вызов отрисовки.
    """
    # Инициализация PyGame:
    pygame.init()
    # Создаем экземпляры классов
    snake = Snake()
    apple = Apple()
    while True:
        # Игровой цикл: задержка, обработка клавиш, перемещения,
        # съел яблоко, отрисовка.
        # задержка
        clock.tick(SPEED)
        # обработка клавиш
        handle_keys(snake)
        # перемещение
        snake.update_direction()
        snake.move()
        # наехал на свой хвост
        if snake.get_head_position() in snake.positions[1:]:
            # рестарт игры
            snake.__init__()
            apple.randomize_position()
            screen.fill(BOARD_BACKGROUND_COLOR)
        # съел яблоко
        if snake.get_head_position() == apple.position:
            snake.length += 1
            apple.randomize_position()
        # отрисовка
        apple.draw()
        snake.draw()
        pygame.display.update()


if __name__ == '__main__':

    main()
