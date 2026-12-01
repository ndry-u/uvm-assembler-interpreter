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


class TestUVM:
    """Тесты виртуальной машины."""

    def test_load_instruction(self) -> None:
        """Проверяет команду загрузки константы."""
        vm = UVM()
        instr = pack_instruction(OPCODE_LOAD, 4, 758, 0)
        vm.execute(instr)
        assert vm.registers[4] == 758

    def test_write_read_memory(self) -> None:
        """Проверяет запись в память и чтение из нее."""
        vm = UVM()
        instr1 = pack_instruction(OPCODE_LOAD, 1, 42, 0)
        instr2 = pack_instruction(OPCODE_WRITE, 1, 100, 0)
        instr3 = pack_instruction(OPCODE_READ, 2, 100, 0)

        vm.execute(instr1 + instr2 + instr3)
        assert vm.memory[100] == 42
        assert vm.registers[2] == 42

    def test_mod_instruction(self) -> None:
        """Проверяет бинарную операцию взятия остатка."""
        vm = UVM()
        vm.registers[48] = 3
        vm.memory[957] = 10
        instr = pack_instruction(OPCODE_MOD, 48, 22, 957)

        vm.execute(instr)
        assert vm.memory[22] == 1

    def test_mod_by_zero(self) -> None:
        """Проверяет ошибку при делении на ноль."""
        vm = UVM()
        vm.registers[1] = 10
        instr = pack_instruction(OPCODE_MOD, 0, 1, 2)
        with pytest.raises(ExecutionError):
            vm.execute(instr)
