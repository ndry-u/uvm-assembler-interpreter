"""Интерпретатор УВМ."""

from __future__ import annotations

import csv

from src.isa import (
    COMMAND_SIZE,
    OPCODE_LOAD,
    OPCODE_MOD,
    OPCODE_READ,
    OPCODE_WRITE,
)

REGISTERS_COUNT = 64
MEMORY_SIZE = 65536


class ExecutionError(Exception):
    """Ошибка выполнения программы."""


class UVM:
    """Учебная виртуальная машина."""

    def __init__(self) -> None:
        """Инициализирует память УВМ."""
        self.registers = [0] * REGISTERS_COUNT
        self.memory = [0] * MEMORY_SIZE
        self.pc = 0

    def unpack_instruction(self, data: bytes) -> tuple[int, int, int, int]:
        """Распаковывает 6 байт в поля A, B, C, D."""
        val = int.from_bytes(data, byteorder="little")
        a = val & 0x1F
        b = (val >> 5) & 0x3F
        c = (val >> 11) & 0x3FFFF
        d = (val >> 29) & 0x3FFFF
        return a, b, c, d

    def execute(self, binary_data: bytes) -> None:
        """Выполняет бинарный код."""
        self.pc = 0
        while self.pc < len(binary_data):
            chunk = binary_data[self.pc:self.pc + COMMAND_SIZE]
            if len(chunk) < COMMAND_SIZE:
                break

            a, b, c, d = self.unpack_instruction(chunk)
            self._execute_instruction(a, b, c, d)
            self.pc += COMMAND_SIZE

    def _execute_instruction(self, a: int, b: int, c: int, d: int) -> None:
        """Выполняет одну команду."""
        if a == OPCODE_LOAD:
            self.registers[b] = c
        elif a == OPCODE_READ:
            self.registers[b] = self.memory[c]
        elif a == OPCODE_WRITE:
            self.memory[c] = self.registers[b]
        elif a == OPCODE_MOD:
            if self.registers[b] == 0:
                raise ExecutionError("Деление на ноль при взятии остатка")
            self.memory[c] = self.memory[d] % self.registers[b]
        else:
            raise ExecutionError(f"Неизвестный опкод: {a}")

    def dump_memory(self, path: str, start_addr: int, end_addr: int) -> None:
        """Сохраняет диапазон памяти в CSV."""
        with open(path, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["address", "value"])
            for addr in range(start_addr, end_addr + 1):
                writer.writerow([addr, self.memory[addr]])
