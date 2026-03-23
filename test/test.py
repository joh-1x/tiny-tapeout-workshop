# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles

def xorshift32(state):
    # Ensure 32-bit integer
    state &= 0xFFFFFFFF
    
    # Algorithm steps
    state ^= (state << 13) & 0xFFFFFFFF
    state ^= (state >> 17) & 0xFFFFFFFF
    state ^= (state << 5) & 0xFFFFFFFF
    
    return state

def high_bits(value):
    return (value >> 24) & 0xFF

def mixed_value(value):
    return (value ^ (value >> 11) ^ (value >> 21)) & 0xFF

def seven_segment_output(value, modulus):
    if modulus == 0 or modulus > 16:
        modulus = 10
    value = value % modulus
    print(f"7 Segement expected value: {value}")
    print(f"7 Segement expected modulus: {modulus}")
    segments = 0
    if value == 0:
        segments = 0b0111111
    elif value == 1:
        segments = 0b0000110
    elif value == 2:
        segments = 0b1011011
    elif value == 3:
        segments = 0b1001111
    elif value == 4:
        segments = 0b1100110
    elif value == 5:
        segments = 0b1101101
    elif value == 6:
        segments = 0b1111101
    elif value == 7:
        segments = 0b0000111
    elif value == 8:
        segments = 0b1111111
    elif value == 9:
        segments = 0b1101111
    elif value == 10:
        segments = 0b1110111
    elif value == 11:
        segments = 0b1111100
    elif value == 12:
        segments = 0b0111001
    elif value == 13:
        segments = 0b1011110
    elif value == 14:
        segments = 0b1111001
    elif value == 15:
        segments = 0b1110001
    return segments

@cocotb.test()
async def test_project(dut):
    dut._log.info("Start")

    # Set the clock period to 10 ms (100 Hz)
    clock = Clock(dut.clk, 10, unit="ms")
    cocotb.start_soon(clock.start())

    # Reset
    dut._log.info("Reset")
    dut.ena.value = 1

    dut._log.info("Test project behavior")

    seed = 17
    # Write seed
    dut.ui_in.value = seed

    # Do reset
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 1)
    dut.rst_n.value = 1
    # 2 cycles for the seed to propagate and 1 cycle for the first prng output to be generated
    await ClockCycles(dut.clk, 3)

    rng_state = seed

    for i in range(20):
        dut._log.info(f"uo_out: {dut.uo_out.value}, uio_out: {dut.uio_out.value}")
        rng_state = xorshift32(rng_state)
        assert dut.uio_out.value == mixed_value(rng_state)

        # again, it takes 2 cycles for the maximum value to propagate
        assert dut.uo_out.value == seven_segment_output(rng_state,  3 + i - 2 if i > 1 else 17) 
        dut.ui_in.value = 3 + i
        #print(dut.uo_out.value)

        await ClockCycles(dut.clk, 1)