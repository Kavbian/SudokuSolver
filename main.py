from traceback import format_tb


class Sudoku:
    def __init__(self, size):
        self.size = size
        self.board = [[self.square(size) for _ in range(size)] for _ in range(size)]
        self.notes = [[self.square_note(size) for _ in range(size)] for _ in range(size)]
        self.not_filled = 1

    @staticmethod
    def square(size):
        return [[0 for _ in range(size)] for _ in range(size)]

    @staticmethod
    def square_note(size):
        return [[[] for _ in range(size)] for _ in range(size)]

    def __str__(self):
        res = f""

        for i in range(self.size):
            for row in range(self.size):
                for j in range(self.size):
                    res += str(self.board[i][j][row]) + "   "
                res += "\n"
            res += "\n"

        return res

    def fill_input(self):
        for i in range(self.size):
            for j in range(self.size):
                for a in range(self.size):
                    for b in range(self.size):
                        self.board[i][j][a][b] = input()

    def fill_saved(self, saved_board):
        self.board = saved_board

    def row(self, row_num):
        result = []
        third_order = row_num % self.size
        first_order = int((row_num - third_order) / self.size)

        for j in range(self.size):
            result.extend(self.board[first_order][j][third_order])

        return result

    def column(self, column_num):
        result = []

        fourth_order = column_num % self.size
        second_order = int((column_num - fourth_order) / self.size)

        for i in range(self.size):
            for j in range(self.size):
                    result.append(self.board[i][second_order][j][fourth_order])

        return result

    def box(self, row_num, col_num):
        result = []

        for i in range(self.size):
            result.extend(self.board[row_num][col_num][i])

        return result


    def notes_fill(self):
        for i in range(self.size):
            for j in range(self.size):
                box = self.box(i, j)
                for a in range(self.size):
                    row = self.row(a + self.size * i)
                    for b in range(self.size):
                        if self.board[i][j][a][b] != 0:
                            continue

                        col = self.column(b + self.size * j)
                        for possible_number in range(1, self.size**2 + 1):
                            banned_numbers = set()
                            banned_numbers.update(box)
                            banned_numbers.update(col)
                            banned_numbers.update(row)

                            if possible_number not in banned_numbers:
                                self.notes[i][j][a][b].append(possible_number)

    def row_notes(self, row_num):
        result = []
        third_order = row_num % self.size
        first_order = int((row_num - third_order) / self.size)

        for j in range(self.size):
            for i in range(self.size):
                result.extend(self.notes[first_order][j][third_order][i])

        return result

    def column_notes(self, column_num):
        result = []

        fourth_order = column_num % self.size
        second_order = int((column_num - fourth_order) / self.size)

        for i in range(self.size):
            for j in range(self.size):
                    result.extend(self.notes[i][second_order][j][fourth_order])

        return result

    def box_notes(self, row_num, col_num):
        result = []

        for i in range(self.size):
            for j in range(self.size):
                result.extend(self.notes[row_num][col_num][i][j])

        return result

    def fill_board_update_num_not_filled(self):
        not_filled = 0

        for i in range(self.size):
            for j in range(self.size):
                box = self.box_notes(i, j)
                box_board = self.box(i, j)
                for a in range(self.size):
                    row = self.row_notes(a + self.size * i)
                    row_board = self.row(a + self.size * i)
                    row_board.extend(box_board)
                    for b in range(self.size):
                        col = self.column_notes(b + self.size * j)
                        col_board = self.column(b + self.size * j)
                        col_board.extend(row_board)

                        number_possible_numbers = len(self.notes[i][j][a][b])
                        if number_possible_numbers == 0:
                            continue
                        elif number_possible_numbers == 1:
                            self.board[i][j][a][b] = self.notes[i][j][a][b][0]
                        elif number_possible_numbers > 1:
                            not_filled += 1

                        for possible_number in range(1, self.size**2 + 1):
                            num_box = box.count(possible_number)
                            num_row = row.count(possible_number)
                            num_col = col.count(possible_number)

                            if (((num_box == 1 and num_row == 1) or
                                (num_row == 1 and num_col == 1) or
                                (num_box == 1 and num_col == 1) or
                                (num_box == 1 and num_row == 1 and num_col == 1)) and
                                    possible_number not in col_board):
                                self.board[i][j][a][b] = possible_number

        self.not_filled = not_filled

    def clear_notes(self):
        self.notes = [[self.square_note(self.size) for _ in range(self.size)] for _ in range(self.size)]



a = Sudoku(3)

board = [
    [
        [
            [0, 0, 1],
            [4, 0, 5],
            [0, 0, 2]
        ],
        [
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0]
        ],
        [
            [2, 0, 3],
            [0, 0, 0],
            [6, 0, 7]
        ]
    ],
    [
        [
            [7, 0, 0],
            [6, 8, 9],
            [0, 0, 0]
        ],
        [
            [2, 0, 0],
            [3, 0, 0],
            [0, 7, 0]
        ],
        [
            [0, 0, 0],
            [0, 0, 2],
            [0, 5, 9]
        ]
    ],
    [
        [
            [0, 0, 0],
            [2, 0, 0],
            [0, 0, 0]
        ],
        [
            [8, 0, 0],
            [1, 0, 7],
            [0, 0, 0]
        ],
        [
            [4, 0, 7],
            [9, 0, 0],
            [0, 0, 0]
        ]
    ]
]

empty_board = [
    [
        [
            [],
            [],
            []
        ],
        [
            [],
            [],
            []
        ],
        [
            [],
            [],
            []
        ],
    ],
    [
        [
            [],
            [],
            []
        ],
        [
            [],
            [],
            []
        ],
        [
            [],
            [],
            []
        ],
    ],
    [
        [
            [],
            [],
            []
        ],
        [
            [],
            [],
            []
        ],
        [
            [],
            [],
            []
        ],
    ],
]

board_1 = [
    [
        [
            [0, 0, 1],
            [0, 4, 0],
            [6, 5, 3]
        ],
        [
            [0, 2, 3],
            [0, 0, 0],
            [0, 0, 7]
        ],
        [
            [0, 4, 0],
            [0, 0, 5],
            [8, 0, 0]
        ],
    ],
    [
        [
            [0, 0, 2],
            [1, 3, 0],
            [7, 9, 0]
        ],
        [
            [0, 7, 0],
            [0, 0, 6],
            [0, 4, 0]
        ],
        [
            [4, 0 ,0],
            [9, 0, 0],
            [0, 6, 3]
        ],
    ],
    [
        [
            [0, 2, 5],
            [0, 0, 0],
            [0, 0, 9]
        ],
        [
            [0, 9, 0],
            [0, 0, 5],
            [0, 0, 1]
        ],
        [
            [3, 0, 7],
            [2, 0, 0],
            [0, 0, 8]
        ],
    ],
]

a.fill_saved(board_1)

print(a)

while a.not_filled:
    a.notes_fill()
    a.fill_board_update_num_not_filled()
    a.clear_notes()

    print("------------------------------------\n", a)

print("------------        SOLUTION             ----------------")
print(a)
