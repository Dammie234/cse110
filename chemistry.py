# Program: Molar mass and molecular composition calculator
# Purpose: Chemistry helper functions for periodic table and molecular calculations
# Author: Damilare Adewunmi
# Year: 2026
# CREATIVITY / EXCEEDS REQUIREMENTS:
# 1. Looks up the entered formula in a list of known compounds and
#    prints the compound's name if it is found (get_compound_name).
# 2. Prints the total number of protons in one molecule of the
#    compound (count_protons).
# 3. Prints the percent composition by mass of each element
#    (compute_percent_composition).
# 4. Input validation: the program keeps asking until it receives a
#    valid formula and a positive numeric mass.

from formula import FormulaError, parse_formula

# Indexes of the values stored for each element
# in the periodic table dictionary.
NAME_INDEX = 0
ATOMIC_MASS_INDEX = 1

# Indexes of the values in each item of a symbol quantity list.
SYMBOL_INDEX = 0
QUANTITY_INDEX = 1

def make_periodic_table():
    """Return a dictionary containing the elements of the periodic table.

    The key is the element's symbol and the value is a list:
    [name, atomic_mass].

    Parameters: none
    Return: a dictionary of elements
    """
    periodic_table = {
        "Ac": ["Actinium", 227],
        "Ag": ["Silver", 107.8682],
        "Al": ["Aluminum", 26.9815386],
        "Ar": ["Argon", 39.948],
        "As": ["Arsenic", 74.9216],
        "At": ["Astatine", 210],
        "Au": ["Gold", 196.966569],
        "B": ["Boron", 10.811],
        "Ba": ["Barium", 137.327],
        "Be": ["Beryllium", 9.012182],
        "Bi": ["Bismuth", 208.9804],
        "Br": ["Bromine", 79.904],
        "C": ["Carbon", 12.0107],
        "Ca": ["Calcium", 40.078],
        "Cd": ["Cadmium", 112.411],
        "Ce": ["Cerium", 140.116],
        "Cl": ["Chlorine", 35.453],
        "Co": ["Cobalt", 58.933195],
        "Cr": ["Chromium", 51.9961],
        "Cs": ["Cesium", 132.9054519],
        "Cu": ["Copper", 63.546],
        "Dy": ["Dysprosium", 162.5],
        "Er": ["Erbium", 167.259],
        "Eu": ["Europium", 151.964],
        "F": ["Fluorine", 18.9984032],
        "Fe": ["Iron", 55.845],
        "Fr": ["Francium", 223],
        "Ga": ["Gallium", 69.723],
        "Gd": ["Gadolinium", 157.25],
        "Ge": ["Germanium", 72.64],
        "H": ["Hydrogen", 1.00794],
        "He": ["Helium", 4.002602],
        "Hf": ["Hafnium", 178.49],
        "Hg": ["Mercury", 200.59],
        "Ho": ["Holmium", 164.93032],
        "I": ["Iodine", 126.90447],
        "In": ["Indium", 114.818],
        "Ir": ["Iridium", 192.217],
        "K": ["Potassium", 39.0983],
        "Kr": ["Krypton", 83.798],
        "La": ["Lanthanum", 138.90547],
        "Li": ["Lithium", 6.941],
        "Lu": ["Lutetium", 174.9668],
        "Mg": ["Magnesium", 24.305],
        "Mn": ["Manganese", 54.938045],
        "Mo": ["Molybdenum", 95.96],
        "N": ["Nitrogen", 14.0067],
        "Na": ["Sodium", 22.98976928],
        "Nb": ["Niobium", 92.90638],
        "Nd": ["Neodymium", 144.242],
        "Ne": ["Neon", 20.1797],
        "Ni": ["Nickel", 58.6934],
        "Np": ["Neptunium", 237],
        "O": ["Oxygen", 15.9994],
        "Os": ["Osmium", 190.23],
        "P": ["Phosphorus", 30.973762],
        "Pa": ["Protactinium", 231.03588],
        "Pb": ["Lead", 207.2],
        "Pd": ["Palladium", 106.42],
        "Pm": ["Promethium", 145],
        "Po": ["Polonium", 209],
        "Pr": ["Praseodymium", 140.90765],
        "Pt": ["Platinum", 195.084],
        "Pu": ["Plutonium", 244],
        "Ra": ["Radium", 226],
        "Rb": ["Rubidium", 85.4678],
        "Re": ["Rhenium", 186.207],
        "Rh": ["Rhodium", 102.9055],
        "Rn": ["Radon", 222],
        "Ru": ["Ruthenium", 101.07],
        "S": ["Sulfur", 32.065],
        "Sb": ["Antimony", 121.76],
        "Sc": ["Scandium", 44.955912],
        "Se": ["Selenium", 78.96],
        "Si": ["Silicon", 28.0855],
        "Sm": ["Samarium", 150.36],
        "Sn": ["Tin", 118.71],
        "Sr": ["Strontium", 87.62],
        "Ta": ["Tantalum", 180.94788],
        "Tb": ["Terbium", 158.92535],
        "Tc": ["Technetium", 98],
        "Te": ["Tellurium", 127.6],
        "Th": ["Thorium", 232.03806],
        "Ti": ["Titanium", 47.867],
        "Tl": ["Thallium", 204.3833],
        "Tm": ["Thulium", 168.93421],
        "U": ["Uranium", 238.02891],
        "V": ["Vanadium", 50.9415],
        "W": ["Tungsten", 183.84],
        "Xe": ["Xenon", 131.293],
        "Y": ["Yttrium", 88.90585],
        "Yb": ["Ytterbium", 173.054],
        "Zn": ["Zinc", 65.38],
        "Zr": ["Zirconium", 91.224],
    }
    return periodic_table

# Atomic number (number of protons) for each element symbol.
ATOMIC_NUMBERS = {
    "Ac": 89, "Ag": 47, "Al": 13, "Ar": 18, "As": 33, "At": 85,
    "Au": 79, "B": 5, "Ba": 56, "Be": 4, "Bi": 83, "Br": 35,
    "C": 6, "Ca": 20, "Cd": 48, "Ce": 58, "Cl": 17, "Co": 27,
    "Cr": 24, "Cs": 55, "Cu": 29, "Dy": 66, "Er": 68, "Eu": 63,
    "F": 9, "Fe": 26, "Fr": 87, "Ga": 31, "Gd": 64, "Ge": 32,
    "H": 1, "He": 2, "Hf": 72, "Hg": 80, "Ho": 67, "I": 53,
    "In": 49, "Ir": 77, "K": 19, "Kr": 36, "La": 57, "Li": 3,
    "Lu": 71, "Mg": 12, "Mn": 25, "Mo": 42, "N": 7, "Na": 11,
    "Nb": 41, "Nd": 60, "Ne": 10, "Ni": 28, "Np": 93, "O": 8,
    "Os": 76, "P": 15, "Pa": 91, "Pb": 82, "Pd": 46, "Pm": 61,
    "Po": 84, "Pr": 59, "Pt": 78, "Pu": 94, "Ra": 88, "Rb": 37,
    "Re": 75, "Rh": 45, "Rn": 86, "Ru": 44, "S": 16, "Sb": 51,
    "Sc": 21, "Se": 34, "Si": 14, "Sm": 62, "Sn": 50, "Sr": 38,
    "Ta": 73, "Tb": 65, "Tc": 43, "Te": 52, "Th": 90, "Ti": 22,
    "Tl": 81, "Tm": 69, "U": 92, "V": 23, "W": 74, "Xe": 54,
    "Y": 39, "Yb": 70, "Zn": 30, "Zr": 40,
}

# A list of known compounds: formula -> name.
KNOWN_COMPOUNDS = {
    "H2": "Hydrogen gas",
    "O2": "Oxygen gas",
    "N2": "Nitrogen gas",
    "H2O": "Water",
    "H2O2": "Hydrogen peroxide",
    "CO2": "Carbon dioxide",
    "CH4": "Methane",
    "NH3": "Ammonia",
    "HCl": "Hydrochloric acid",
    "NaCl": "Sodium chloride (table salt)",
    "NaOH": "Sodium hydroxide",
    "H2SO4": "Sulfuric acid",
    "CaCO3": "Calcium carbonate",
    "Fe2O3": "Iron(III) oxide (rust)",
    "C2H6O": "Ethanol",
    "C6H12O6": "Glucose",
    "C12H22O11": "Sucrose (table sugar)",
    "C9H8O4": "Aspirin",
    "C8H10N4O2": "Caffeine",
}


def get_compound_name(symbol_quantity_list, periodic_table_dict):
    """Look for a compound in KNOWN_COMPOUNDS that has the same atoms
    as symbol_quantity_list and return its name. Comparing atoms (not
    text) means "H2O" and "OH2" both match Water.

    Parameters
        symbol_quantity_list: a compound list like [["H", 2], ["O", 1]]
        periodic_table_dict: the dictionary returned by
            make_periodic_table
    Return: the compound's name, or None if it is not a known compound
    """
    target = dict(symbol_quantity_list)
    for known_formula, name in KNOWN_COMPOUNDS.items():
        known_list = parse_formula(known_formula, periodic_table_dict)
        if dict(known_list) == target:
            return name
    return None


def count_protons(symbol_quantity_list):
    """Return the total number of protons in one molecule.

    Parameters
        symbol_quantity_list: a compound list like [["H", 2], ["O", 1]]
    Return: the total number of protons as an integer
    """
    total = 0
    for item in symbol_quantity_list:
        total += ATOMIC_NUMBERS[item[SYMBOL_INDEX]] * item[QUANTITY_INDEX]
    return total


def compute_percent_composition(symbol_quantity_list, periodic_table_dict):
    """Compute the percent by mass of each element in the compound.

    Parameters
        symbol_quantity_list: a compound list like [["H", 2], ["O", 1]]
        periodic_table_dict: the dictionary returned by
            make_periodic_table
    Return: a list of [symbol, percent] items
    """
    molar_mass = compute_molar_mass(symbol_quantity_list,
            periodic_table_dict)
    result = []
    for item in symbol_quantity_list:
        symbol = item[SYMBOL_INDEX]
        mass = periodic_table_dict[symbol][ATOMIC_MASS_INDEX] \
                * item[QUANTITY_INDEX]
        result.append([symbol, mass / molar_mass * 100])
    return result


def get_formula(periodic_table_dict):
    """Keep asking the user for a formula until a valid one is entered.

    Parameters
        periodic_table_dict: the dictionary returned by
            make_periodic_table
    Return: the compound list for the formula
    """
    while True:
        formula = input("Enter the chemical formula: ").strip()
        if formula == "":
            print("Error: please enter a formula.")
            continue
        try:
            return parse_formula(formula, periodic_table_dict)
        except FormulaError as error:
            print(f"Error: {error.args[0]}. Please try again.")


def get_sample_mass():
    """Keep asking the user for a sample mass until a positive number
    is entered.

    Parameters: none
    Return: the sample mass in grams as a float
    """
    while True:
        text = input("Enter the mass of the sample in grams: ").strip()
        try:
            mass = float(text)
        except ValueError:
            print("Error: the mass must be a number. Please try again.")
            continue
        if mass <= 0:
            print("Error: the mass must be greater than zero. "
                    "Please try again.")
            continue
        return mass


def compute_molar_mass(symbol_quantity_list, periodic_table_dict):
    """Compute and return the total molar mass of all the elements
    listed in symbol_quantity_list.

    Parameters
        symbol_quantity_list: a compound list like [["H", 2], ["O", 1]]
        periodic_table_dict: the dictionary returned by
            make_periodic_table
    Return: the total molar mass as a float
    """
    total_mass = 0
    for item in symbol_quantity_list:
        symbol = item[SYMBOL_INDEX]
        quantity = item[QUANTITY_INDEX]
        atomic_mass = periodic_table_dict[symbol][ATOMIC_MASS_INDEX]
        total_mass += atomic_mass * quantity
    return total_mass

def main():
    """Ask the user for a chemical formula and a sample mass, then
    display the molar mass and the number of moles in the sample.

    Parameters: none
    Return: nothing
    """
    periodic_table_dict = make_periodic_table()

    symbol_quantity_list = get_formula(periodic_table_dict)
    sample_mass = get_sample_mass()

    print()
    name = get_compound_name(symbol_quantity_list, periodic_table_dict)
    if name is not None:
        print(f"Compound name: {name}")

    molar_mass = compute_molar_mass(symbol_quantity_list,
            periodic_table_dict)
    print(f"Molar mass: {molar_mass:.5f} grams/mole")

    number_of_moles = sample_mass / molar_mass
    print(f"Number of moles: {number_of_moles:.5f} moles")

    protons = count_protons(symbol_quantity_list)
    print(f"Protons in one molecule: {protons}")

    print("Percent composition by mass:")
    for symbol, percent in compute_percent_composition(
            symbol_quantity_list, periodic_table_dict):
        element_name = periodic_table_dict[symbol][NAME_INDEX]
        print(f"  {symbol} ({element_name}): {percent:.2f}%")
    
if __name__ == "__main__":
    main()