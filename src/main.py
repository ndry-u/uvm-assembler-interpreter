"""Ассемблер и интерпретатор УВМ."""

from __future__ import annotations

import argparse
import sys

from src.codegen import format_bytes_hex, generate_binary
from src.interpreter import ExecutionError, UVM
from src.parser import ParseError, parse_program


def build_parser() -> argparse.ArgumentParser:
    """Создаёт argparse-парсер."""
    parser = argparse.ArgumentParser(
        description="УВМ: Ассемблер и Интерпретатор")
    parser.add_argument("--input", required=True, help="Путь к файлу .asm")
    parser.add_argument(
        "--output", required=True, help="Путь к бинарному файлу"
    )
    parser.add_argument(
        "--test-mode", action="store_true", help="Режим тестирования"
    )
    parser.add_argument(
        "--run", action="store_true", help="Запустить интерпретатор"
    )
    parser.add_argument("--dump", help="Путь к CSV файлу для дампа памяти")
    parser.add_argument("--start", type=int, default=0, help="Начало дампа")
    parser.add_argument("--end", type=int, default=10, help="Конец дампа")
    return parser


def _run_interpreter(binary_data: bytes, args) -> int:
    """Запускает интерпретатор и сохраняет дамп."""
    print("\n[Запуск интерпретатора]")
    vm = UVM()
    try:
        vm.execute(binary_data)
        print("Программа успешно выполнена.")
        if args.dump:
            vm.dump_memory(args.dump, args.start, args.end)
            print(f"Дамп памяти сохранен в {args.dump}")
    except ExecutionError as error:
        print(f"Ошибка выполнения: {error}", file=sys.stderr)
        return 1
    return 0


def main(argv: list[str] | None = None) -> int:
    """Точка входа."""
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        with open(args.input, "r", encoding="utf-8") as f:
            lines = f.readlines()
        instructions = parse_program(lines)
    except FileNotFoundError:
        print(f"Файл не найден: {args.input}", file=sys.stderr)
        return 1
    except ParseError as error:
        print(f"Ошибка разбора: {error}", file=sys.stderr)
        return 1

    binary_data = generate_binary(instructions)

    with open(args.output, "wb") as f:
        f.write(binary_data)

    if args.test_mode:
        print("Внутреннее представление программы:")
        for i, instr in enumerate(instructions):
            print(
                f"  {i}: A={instr.opcode}, B={instr.b}, "
                f"C={instr.c}, D={instr.d}"
            )
        print(f"\nРазмер бинарного файла: {len(binary_data)} байт")
        print(f"Байтовый код: {format_bytes_hex(binary_data)}")

    if args.run:
        return _run_interpreter(binary_data, args)

    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
