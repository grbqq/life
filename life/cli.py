"""life komut satırı."""

from __future__ import annotations

import argparse
import sys
import time

from . import __version__
from .game import PATTERNS, make_board

CLEAR = "\033[H\033[2J"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"


def cmd_list(_args: argparse.Namespace) -> int:
    for name in sorted(PATTERNS):
        print(name)
    return 0


def cmd_run(args: argparse.Namespace) -> int:
    try:
        board = make_board(args.pattern, args.width, args.height, wrap=not args.no_wrap)
    except ValueError as exc:
        print(f"life: {exc}", file=sys.stderr)
        return 2

    interactive = sys.stdout.isatty() and not args.no_clear
    color = not args.no_color and sys.stdout.isatty()
    frames = args.frames if args.frames > 0 else (0 if interactive else 1)

    if interactive:
        sys.stdout.write(HIDE_CURSOR)
        try:
            index = 0
            while frames == 0 or index < frames:
                sys.stdout.write(CLEAR + f"life · {args.pattern} · nesil {index} · nüfus {board.population()}\n")
                sys.stdout.write("\n".join(board.render(color=color)) + "\n")
                sys.stdout.flush()
                board = board.step()
                index += 1
                time.sleep(1.0 / max(1.0, args.fps))
        except KeyboardInterrupt:
            pass
        finally:
            sys.stdout.write(SHOW_CURSOR)
        return 0

    for _ in range(frames):
        board = board.step()
    print(f"# {args.pattern} · {frames} nesil · nüfus {board.population()}")
    print("\n".join(board.render(color=color)))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="life",
        description="Conway'in Yaşam Oyunu — terminalde ASCII/ANSI.",
    )
    parser.add_argument("--version", action="version", version=f"life {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="hazır desenleri listele")
    p_list.set_defaults(func=cmd_list)

    p_run = sub.add_parser("run", help="simülasyonu çalıştır")
    p_run.add_argument("--pattern", default="glider", help="hazır desen adı")
    p_run.add_argument("--width", type=int, default=40)
    p_run.add_argument("--height", type=int, default=20)
    p_run.add_argument("--frames", type=int, default=1, help="kaç nesil (0 = sonsuz, TTY)")
    p_run.add_argument("--fps", type=float, default=8.0)
    p_run.add_argument("--no-wrap", action="store_true", help="kenarlarda sarma yok")
    p_run.add_argument("--no-color", action="store_true")
    p_run.add_argument("--no-clear", action="store_true", help="animasyon yerine akış")
    p_run.set_defaults(func=cmd_run)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
