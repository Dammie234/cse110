"""
Program to calculate the water pressure at a house, given the design of a
town water supply system (tower, tank, supply pipe, and household pipe).

Author: Damilare Adewunmi
Date: 2024-06-10

Enhancements (exceeding requirements):
  1. Constants for gravity, water density, and water viscosity are defined
     outside the functions and used by name inside them.
  2. Added kilopascals_to_psi(), and main() prints the final pressure in
     both kPa and psi.
  3. Added input validation so that negative or non-numeric entries are
     rejected and the user is asked again.
"""

EARTH_ACCELERATION_OF_GRAVITY = 9.80665  # meters / second^2
WATER_DENSITY = 998.2                    # kilogram / meter^3
WATER_DYNAMIC_VISCOSITY = 0.0010016      # Pascal seconds
KPA_PER_PSI = 6.894757                   # kilopascals in one psi

PVC_SCHED80_INNER_DIAMETER = 0.28687     # meters (11.294 inches)
PVC_SCHED80_FRICTION_FACTOR = 0.013      # unitless
SUPPLY_VELOCITY = 1.65                   # meters / second

HDPE_SDR11_INNER_DIAMETER = 0.048692     # meters (1.917 inches)
HDPE_SDR11_FRICTION_FACTOR = 0.018       # unitless
HOUSEHOLD_VELOCITY = 1.75                # meters / second


def water_column_height(tower_height, tank_height):
    """Return the height (meters) of the water column: h = t + 3w/4."""
    return tower_height + (3 * tank_height / 4)


def pressure_gain_from_water_height(height):
    """Return the pressure (kPa) gained from a water column of the
    given height (meters): P = rho * g * h / 1000."""
    return WATER_DENSITY * EARTH_ACCELERATION_OF_GRAVITY * height / 1000


def pressure_loss_from_pipe(pipe_diameter, pipe_length,
                            friction_factor, fluid_velocity):
    """Return the pressure lost (kPa, negative) due to friction in a
    pipe: P = -f * L * rho * v^2 / (2000 * d)."""
    return (-friction_factor * pipe_length * WATER_DENSITY
            * fluid_velocity ** 2) / (2000 * pipe_diameter)


def pressure_loss_from_fittings(fluid_velocity, quantity_fittings):
    """Return the pressure lost (kPa, negative) due to pipe fittings
    such as 90-degree angles: P = -0.04 * rho * v^2 * n / 2000."""
    return (-0.04 * WATER_DENSITY * fluid_velocity ** 2
            * quantity_fittings) / 2000


def reynolds_number(hydraulic_diameter, fluid_velocity):
    """Return the Reynolds number: R = rho * d * v / mu."""
    return (WATER_DENSITY * hydraulic_diameter
            * fluid_velocity) / WATER_DYNAMIC_VISCOSITY


def pressure_loss_from_pipe_reduction(larger_diameter, fluid_velocity,
                                      reynolds_number, smaller_diameter):
    """Return the pressure lost (kPa, negative) when water flows from a
    larger pipe into a smaller pipe."""
    k = (0.1 + 50 / reynolds_number) * \
        ((larger_diameter / smaller_diameter) ** 4 - 1)
    return -k * WATER_DENSITY * fluid_velocity ** 2 / 2000


def kilopascals_to_psi(kilopascals):
    """Convert a pressure in kilopascals to pounds per square inch."""
    return kilopascals / KPA_PER_PSI


def read_number(prompt, number_type=float):
    """Prompt until the user enters a non-negative number."""
    while True:
        try:
            value = number_type(input(prompt))
            if value >= 0:
                return value
            print("Please enter a number that is zero or greater.")
        except ValueError:
            print("Invalid entry. Please enter a number.")


def main():
    tower_height = read_number("Height of water tower (meters): ")
    tank_height = read_number("Height of water tank walls (meters): ")
    length1 = read_number(
        "Length of supply pipe from tank to lot (meters): ")
    quantity_angles = read_number(
        "Number of 90\u00b0 angles in supply pipe: ", int)
    length2 = read_number(
        "Length of pipe from supply to house (meters): ")

    water_height = water_column_height(tower_height, tank_height)
    pressure = pressure_gain_from_water_height(water_height)

    diameter = PVC_SCHED80_INNER_DIAMETER
    friction = PVC_SCHED80_FRICTION_FACTOR
    velocity = SUPPLY_VELOCITY
    reynolds = reynolds_number(diameter, velocity)

    pressure += pressure_loss_from_pipe(
        diameter, length1, friction, velocity)
    pressure += pressure_loss_from_fittings(velocity, quantity_angles)
    pressure += pressure_loss_from_pipe_reduction(
        diameter, velocity, reynolds, HDPE_SDR11_INNER_DIAMETER)

    diameter = HDPE_SDR11_INNER_DIAMETER
    friction = HDPE_SDR11_FRICTION_FACTOR
    velocity = HOUSEHOLD_VELOCITY

    pressure += pressure_loss_from_pipe(
        diameter, length2, friction, velocity)

    print(f"Pressure at house: {pressure:.1f} kilopascals")
    print(f"Pressure at house: {kilopascals_to_psi(pressure):.1f} psi")


if __name__ == "__main__":
    main()