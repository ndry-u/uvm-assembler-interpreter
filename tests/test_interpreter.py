"""Тесты для интерпретатора УВМ."""

import pytest

from src.interpreter import ExecutionError, UVM
from src.isa import (
    OPCODE_LOAD,
    OPCODE_MOD,
    OPCODE_READ,
    OPCODE_WRITE,
    pack_instruction,
)

LOAD_VALUE = 758
WRITE_VALUE = 42
MOD_LEFT = 10
MOD_RIGHT = 3
EXPECTED_MOD = 1
DUMP_ADDR = 100


class TestUVM:
    """Тесты виртуальной машины."""

    def test_load_instruction(self) -> None:
        """Проверяет команду загрузки константы."""
        vm = UVM()
        instr = pack_instruction(OPCODE_LOAD, 4, LOAD_VALUE, 0)
        vm.execute(instr)
        assert vm.registers[4] == LOAD_VALUE

    def test_write_read_memory(self) -> None:
        """Проверяет запись в память и чтение из нее."""
        vm = UVM()
        instr1 = pack_instruction(OPCODE_LOAD, 1, WRITE_VALUE, 0)
        instr2 = pack_instruction(OPCODE_WRITE, 1, DUMP_ADDR, 0)
        instr3 = pack_instruction(OPCODE_READ, 2, DUMP_ADDR, 0)

        vm.execute(instr1 + instr2 + instr3)
        assert vm.memory[DUMP_ADDR] == WRITE_VALUE
        assert vm.registers[2] == WRITE_VALUE

    def test_mod_instruction(self) -> None:
        """Проверяет бинарную операцию взятия остатка."""
        vm = UVM()
        vm.registers[48] = MOD_RIGHT
        vm.memory[957] = MOD_LEFT
        instr = pack_instruction(OPCODE_MOD, 48, 22, 957)

        vm.execute(instr)
        assert vm.memory[22] == EXPECTED_MOD

    def test_mod_by_zero(self) -> None:
        """Проверяет ошибку при делении на ноль."""
        vm = UVM()
        instr1 = pack_instruction(OPCODE_LOAD, 1, MOD_LEFT, 0)
        instr2 = pack_instruction(OPCODE_MOD, 0, 1, 2)
        with pytest.raises(ExecutionError):
            vm.execute(instr1 + instr2)
