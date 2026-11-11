import os

# Helper so the sample file names in the tests have something to find.
for _name in ("exists.txt", "valid.txt"):
    if not os.path.exists(_name):
        with open(_name, "w") as _f:
            _f.write("hello world from a sample file")


# ======================================================================
# Lecture 1 - practice_3_complete_pattern()
# ======================================================================
def practice_3_complete_pattern():
    print("\n" + "=" * 50)
    print("EXERCISE 3: Complete Exception Pattern")
    print("=" * 50)

    # TODO 1: File processor with complete error handling
    def process_file(filename):
        """Read file, process content, ensure file is closed."""
        file = None
        try:
            file = open(filename, "r")              # only the risky call
        except FileNotFoundError:
            print(f"  ❌ '{filename}' not found")
            return None
        except PermissionError:
            print(f"  ❌ No permission to read '{filename}'")
            return None
        else:
            # Runs only if open() succeeded
            data = file.read()
            return data.upper().split()
        finally:
            # Runs no matter what, even after the returns above
            if file:
                print("  Closing file...")
                file.close()

    test_files = ["exists.txt", "missing.txt", "/root/file"]
    for filename in test_files:
        result = process_file(filename)
        print(f"Processing '{filename}': {result}")

    # TODO 2: Resource manager
    class ResourceManager:
        def __init__(self, name):
            self.name = name
            self.resource = None

        def acquire(self):
            """Acquire resource - might fail."""
            if self.resource is not None:
                raise RuntimeError(f"{self.name} already acquired")
            print(f"  Acquiring {self.name}...")
            self.resource = f"<{self.name} handle>"

        def release(self):
            """Release resource - must always happen."""
            if self.resource is not None:
                print(f"  Releasing {self.name}...")
                self.resource = None

        def use(self):
            """Use resource - only if acquired."""
            if self.resource is None:
                raise RuntimeError(f"{self.name} not acquired")
            print(f"  Using {self.resource}")
            return "done"

    rm = ResourceManager("Database")

    print("\nNormal use:")
    try:
        rm.acquire()
    except RuntimeError as e:
        print(f"  ❌ Could not acquire: {e}")
    else:
        print(f"  ✅ Result: {rm.use()}")
    finally:
        rm.release()

    print("\nUsing without acquiring:")
    try:
        rm.use()
    except RuntimeError as e:
        print(f"  ❌ {e}")
    finally:
        rm.release()


# ======================================================================
# Lecture 2 - practice_2_custom_exceptions()
# ======================================================================
def practice_2_custom_exceptions():
    print("\n" + "=" * 50)
    print("EXERCISE 5: Custom Exceptions")
    print("=" * 50)

    class GameError(Exception):
        """Base class for game exceptions."""
        pass

    class InvalidMoveError(GameError):
        """Invalid game move."""
        def __init__(self, position, reason):
            self.position = position
            self.reason = reason
            super().__init__(f"{position}: {reason}")

    class GameOverError(GameError):
        """Game has ended."""
        def __init__(self, winner):
            self.winner = winner
            msg = f"{winner} won" if winner else "it was a draw"
            super().__init__(f"Game is over, {msg}")

    class TicTacToe:
        def __init__(self):
            self.board = [[" " for _ in range(3)] for _ in range(3)]
            self.current_player = "X"
            self.game_over = False
            self.winner = None

        def make_move(self, row, col):
            if self.game_over:
                raise GameOverError(self.winner)
            if not (0 <= row < 3 and 0 <= col < 3):
                raise InvalidMoveError((row, col), "position out of bounds")
            if self.board[row][col] != " ":
                raise InvalidMoveError((row, col), "position already taken")

            self.board[row][col] = self.current_player
            self._check_game_over()
            if not self.game_over:
                self.current_player = "O" if self.current_player == "X" else "X"

        def _check_game_over(self):
            b = self.board
            lines = (
                [b[r] for r in range(3)]                          # rows
                + [[b[r][c] for r in range(3)] for c in range(3)]  # columns
                + [[b[i][i] for i in range(3)],                    # diagonals
                   [b[i][2 - i] for i in range(3)]]
            )
            for line in lines:
                if line[0] != " " and line.count(line[0]) == 3:
                    self.winner = line[0]
                    self.game_over = True
                    return
            if all(cell != " " for row in b for cell in row):
                self.game_over = True                              # draw

    game = TicTacToe()
    test_moves = [
        (0, 0),  # Valid
        (0, 0),  # Already taken
        (5, 5),  # Out of bounds
    ]
    for row, col in test_moves:
        try:
            game.make_move(row, col)
            print(f"✅ Move ({row}, {col}) successful")
        except InvalidMoveError as e:
            print(f"❌ Invalid move: {e}")
        except GameOverError as e:
            print(f"🏁 Game over: {e}")

    # Extra: play out a win to exercise GameOverError
    print("\nPlaying to a win:")
    game = TicTacToe()
    for row, col in [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2), (2, 2)]:
        try:
            game.make_move(row, col)
            print(f"✅ Move ({row}, {col}) successful")
        except InvalidMoveError as e:
            print(f"❌ Invalid move: {e}")
        except GameOverError as e:
            print(f"🏁 Game over: {e}")


# ======================================================================
# Lecture 2 - practice_3_complete_system()
# ======================================================================
def practice_3_complete_system():
    print("\n" + "=" * 50)
    print("EXERCISE 6: Complete Error Handler")
    print("=" * 50)

    class FileProcessor:
        def __init__(self):
            self.processed_files = []
            self.failed_files = []

        def process_file(self, filename):
            """Process a single file with complete error handling."""
            file = None
            try:
                file = open(filename, "r")
            except FileNotFoundError:
                print(f"❌ Not found: {filename}")
                self.failed_files.append((filename, "file not found"))
                return False
            except PermissionError:
                print(f"❌ Permission denied: {filename}")
                self.failed_files.append((filename, "permission denied"))
                return False
            except Exception as e:
                print(f"❌ Unexpected error opening {filename}: {e}")
                self.failed_files.append((filename, str(e)))
                return False
            else:
                try:
                    content = file.read()
                    word_count = len(content.split())
                except Exception as e:  # e.g. UnicodeDecodeError, IsADirectoryError
                    print(f"❌ Error reading {filename}: {e}")
                    self.failed_files.append((filename, str(e)))
                    return False
                print(f"✅ Processed {filename} ({word_count} words)")
                self.processed_files.append(filename)
                return True
            finally:
                if file:
                    file.close()

        def process_directory(self, directory):
            """Process all files in directory, collecting errors."""
            try:
                names = sorted(os.listdir(directory))
            except (FileNotFoundError, NotADirectoryError, PermissionError) as e:
                print(f"❌ Cannot read directory {directory}: {e}")
                self.failed_files.append((directory, str(e)))
                return
            for name in names:
                path = os.path.join(directory, name)
                if os.path.isfile(path):
                    self.process_file(path)      # failures are recorded; keep going

        def get_report(self):
            """Get processing report."""
            return {
                "processed": len(self.processed_files),
                "failed": len(self.failed_files),
                "processed_files": list(self.processed_files),
                "failures": list(self.failed_files),
            }

    processor = FileProcessor()
    test_files = [
        "valid.txt",
        "missing.txt",
        "/root/restricted.txt",
    ]
    for filename in test_files:
        processor.process_file(filename)

    report = processor.get_report()
    print(f"Report: {report}")


if __name__ == "__main__":
    practice_3_complete_pattern()
    practice_2_custom_exceptions()
    practice_3_complete_system()