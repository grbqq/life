"""life testleri."""

import io
import unittest
from contextlib import redirect_stdout

from life import cli
from life.game import PATTERNS, Board, make_board


class RuleTests(unittest.TestCase):
    def test_blinker_oscillates(self):
        board = Board(5, 5)
        board.place(["###"], 1, 2)
        first = set(board.cells)
        second = board.step()
        third = second.step()
        self.assertEqual(second.population(), 3)
        self.assertEqual(third.cells, first)

    def test_block_is_stable(self):
        board = Board(6, 6)
        board.place(["##", "##"], 2, 2)
        self.assertEqual(board.step().cells, board.cells)

    def test_glider_moves_diagonally(self):
        board = Board(20, 20, wrap=False)
        board.place(PATTERNS["glider"], 2, 2)
        after = board
        for _ in range(4):
            after = after.step()
        self.assertEqual(after.cells, {(3, 5), (4, 3), (4, 5), (5, 4), (5, 5)})

    def test_population(self):
        board = Board(5, 5)
        board.place(["###"], 0, 0)
        self.assertEqual(board.population(), 3)

    def test_center_places_pattern(self):
        board = make_board("blinker", width=9, height=5)
        self.assertEqual(board.population(), 3)


class BoardTests(unittest.TestCase):
    def test_toggle(self):
        board = Board(4, 4)
        board.toggle(1, 1)
        self.assertTrue(board.alive(1, 1))
        board.toggle(1, 1)
        self.assertFalse(board.alive(1, 1))

    def test_wrap_around(self):
        board = Board(5, 5, wrap=True)
        for x, y in [(4, 4), (0, 4), (4, 0), (0, 0)]:
            board.toggle(x, y)
        after = board.step()
        self.assertEqual(after.cells, board.cells)

    def test_invalid_size(self):
        with self.assertRaises(ValueError):
            Board(0, 5)

    def test_unknown_pattern(self):
        with self.assertRaises(ValueError):
            make_board("boyle-bir-sey")

    def test_render_dimensions(self):
        board = make_board("glider", width=12, height=6)
        lines = board.render(color=False)
        self.assertEqual(len(lines), 6)
        self.assertTrue(all(len(line) == 12 for line in lines))


class CliTests(unittest.TestCase):
    def run_cli(self, argv):
        stdout = io.StringIO()
        with redirect_stdout(stdout):
            code = cli.main(argv)
        return code, stdout.getvalue()

    def test_list(self):
        code, out = self.run_cli(["list"])
        self.assertEqual(code, 0)
        self.assertIn("glider", out)
        self.assertIn("pulsar", out)

    def test_run_frames(self):
        code, out = self.run_cli(["run", "--pattern", "blinker", "--width", "10", "--height", "5", "--frames", "3", "--no-color"])
        self.assertEqual(code, 0)
        self.assertIn("nesil", out.replace("nesil", "nesil"))
        self.assertIn("nüfus 3", out)
        self.assertEqual(len(out.splitlines()), 1 + 5)

    def test_invalid_pattern(self):
        import sys
        from contextlib import redirect_stderr

        stderr = io.StringIO()
        with redirect_stderr(stderr):
            code = cli.main(["run", "--pattern", "yok", "--frames", "1"])
        self.assertEqual(code, 2)
        self.assertIn("bilinmeyen", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
