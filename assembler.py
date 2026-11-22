
import os

def clean_lines(filename):
    instructions = []

    with open(filename, "r") as file:
        for line in file:
            line = line.split("//")[0].strip()

            if line != "":
                instructions.append(line)

    return instructions


def first_pass(instructions):
    labels = {}
    rom_address = 0

    for line in instructions:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]
            labels[label] = rom_address
        else:
            rom_address += 1

    return labels


# Destination codes
DEST = {
    "": "000",
    "M": "001",
    "D": "010",
    "MD": "011",
    "DM": "011",
    "A": "100",
    "AM": "101",
    "MA": "101",
    "AD": "110",
    "DA": "110",
    "AMD": "111",
    "ADM": "111",
    "MAD": "111",
    "MDA": "111",
    "DAM": "111",
    "DMA": "111"
}


# Jump codes
JUMP = {
    "": "000",
    "JGT": "001",
    "JEQ": "010",
    "JGE": "011",
    "JLT": "100",
    "JNE": "101",
    "JLE": "110",
    "JMP": "111"
}


# Computation codes
COMP = {
    "0": "0101010",
    "1": "0111111",
    "-1": "0111010",
    "D": "0001100",
    "A": "0110000",
    "!D": "0001101",
    "!A": "0110001",
    "-D": "0001111",
    "-A": "0110011",
    "D+1": "0011111",
    "A+1": "0110111",
    "D-1": "0001110",
    "A-1": "0110010",
    "D+A": "0000010",
    "D-A": "0010011",
    "A-D": "0000111",
    "D&A": "0000000",
    "D|A": "0010101",
    "M": "1110000",
    "!M": "1110001",
    "-M": "1110011",
    "M+1": "1110111",
    "M-1": "1110010",
    "D+M": "1000010",
    "D-M": "1010011",
    "M-D": "1000111",
    "D&M": "1000000",
    "D|M": "1010101"
}


def create_symbol_table():
    symbols = {}

    # Predefined register symbols
    for i in range(16):
        symbols["R" + str(i)] = i

    # Predefined memory symbols
    symbols["SP"] = 0
    symbols["LCL"] = 1
    symbols["ARG"] = 2
    symbols["THIS"] = 3
    symbols["THAT"] = 4
    symbols["SCREEN"] = 16384
    symbols["KBD"] = 24576

    return symbols


def resolve_symbols(instructions):
    symbols = create_symbol_table()

    # Add labels from the first pass
    labels = first_pass(instructions)
    symbols.update(labels)

    # Variables start from RAM address 16
    next_variable = 16

    for line in instructions:
        if line.startswith("@"):
            symbol = line[1:]

            if not symbol.isdigit() and symbol not in symbols:
                symbols[symbol] = next_variable
                next_variable += 1

    return symbols


# EXTRA FEATURE: Save symbols to symbols.txt
def save_symbols(symbols):
    with open("symbols.txt", "w") as file:
        for symbol, address in sorted(symbols.items()):
            file.write(symbol + " = " + str(address) + "\n")

    print("Symbol table saved to symbols.txt")


def translate_a(line, symbols):
    symbol = line[1:]

    if symbol.isdigit():
        address = int(symbol)
    else:
        address = symbols[symbol]

    return format(address, "016b")


def translate_c(line):
    dest = ""
    jump = ""

    if "=" in line:
        dest, line = line.split("=")

    if ";" in line:
        comp, jump = line.split(";")
    else:
        comp = line

    return "111" + COMP[comp] + DEST[dest] + JUMP[jump]


def assemble(filename):
    # Clean the assembly file
    instructions = clean_lines(filename)

    # Create symbol table
    symbols = resolve_symbols(instructions)

    # Save symbol table to a file
    save_symbols(symbols)

    machine_code = []

    # Translate each instruction
    for line in instructions:

        # Skip labels
        if line.startswith("(") and line.endswith(")"):
            continue

        # Translate A-instruction
        elif line.startswith("@"):
            binary = translate_a(line, symbols)

        # Translate C-instruction
        else:
            binary = translate_c(line)

        machine_code.append(binary)

    # Create output filename
    output_file = os.path.splitext(filename)[0] + ".hack"

    # Write machine code
    with open(output_file, "w") as file:
        for instruction in machine_code:
            file.write(instruction + "\n")

    print("Assembly completed successfully!")
    print("Output file:", output_file)


if __name__ == "__main__":
    filename = input("Enter assembly filename: ")
    assemble(filename)
