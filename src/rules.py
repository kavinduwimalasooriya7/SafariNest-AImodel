import numpy as np

def get_base_zone(animal, time_of_day, season):

    # ==================================
    # ELEPHANT
    # ==================================
    if animal == "Elephant":

        if season == "Dry":

            if time_of_day == "Dawn":
                return np.random.choice(
                    ["Z1", "Z2"],
                    p=[0.7, 0.3]
                )

            elif time_of_day == "Midday":
                return np.random.choice(
                    ["Z2", "Z1"],
                    p=[0.7, 0.3]
                )

            else:  # Afternoon
                return np.random.choice(
                    ["Z3", "Z2"],
                    p=[0.6, 0.4]
                )

        else:  # Wet

            if time_of_day == "Dawn":
                return np.random.choice(
                    ["Z3", "Z6"],
                    p=[0.6, 0.4]
                )

            elif time_of_day == "Midday":
                return np.random.choice(
                    ["Z3", "Z6"],
                    p=[0.5, 0.5]
                )

            else:  # Afternoon
                return np.random.choice(
                    ["Z3", "Z6"],
                    p=[0.5, 0.5]
                )

    # ==================================
    # LEOPARD
    # ==================================
    elif animal == "Leopard":

        if season == "Dry":

            if time_of_day == "Dawn":
                return np.random.choice(
                    ["Z5", "Z4"],
                    p=[0.7, 0.3]
                )

            elif time_of_day == "Midday":
                return np.random.choice(
                    ["Z4", "Z5"],
                    p=[0.8, 0.2]
                )

            else:
                return np.random.choice(
                    ["Z5", "Z6"],
                    p=[0.7, 0.3]
                )

        else:  # Wet

            if time_of_day == "Dawn":
                return np.random.choice(
                    ["Z4", "Z5"],
                    p=[0.6, 0.4]
                )

            elif time_of_day == "Midday":
                return np.random.choice(
                    ["Z4", "Z6"],
                    p=[0.7, 0.3]
                )

            else:
                return np.random.choice(
                    ["Z4", "Z5"],
                    p=[0.5, 0.5]
                )

    # ==================================
    # SLOTH BEAR
    # ==================================
    elif animal == "Sloth Bear":

        if season == "Dry":

            if time_of_day == "Dawn":
                return np.random.choice(
                    ["Z5", "Z4"],
                    p=[0.6, 0.4]
                )

            elif time_of_day == "Midday":
                return np.random.choice(
                    ["Z4", "Z6"],
                    p=[0.8, 0.2]
                )

            else:
                return np.random.choice(
                    ["Z5", "Z6"],
                    p=[0.6, 0.4]
                )

        else:  # Wet

            if time_of_day == "Dawn":
                return np.random.choice(
                    ["Z4", "Z5"],
                    p=[0.7, 0.3]
                )

            elif time_of_day == "Midday":
                return np.random.choice(
                    ["Z4", "Z6"],
                    p=[0.9, 0.1]
                )

            else:
                return np.random.choice(
                    ["Z4", "Z5"],
                    p=[0.6, 0.4]
                )

    # ==================================
    # DEER
    # ==================================
    elif animal == "Deer":

        if season == "Dry":

            if time_of_day == "Dawn":
                return np.random.choice(
                    ["Z3", "Z6"],
                    p=[0.8, 0.2]
                )

            elif time_of_day == "Midday":
                return np.random.choice(
                    ["Z6", "Z4"],
                    p=[0.7, 0.3]
                )

            else:
                return np.random.choice(
                    ["Z3", "Z6"],
                    p=[0.7, 0.3]
                )

        else:  # Wet

            if time_of_day == "Dawn":
                return np.random.choice(
                    ["Z3", "Z6"],
                    p=[0.6, 0.4]
                )

            elif time_of_day == "Midday":
                return np.random.choice(
                    ["Z4", "Z6"],
                    p=[0.6, 0.4]
                )

            else:
                return np.random.choice(
                    ["Z3", "Z6"],
                    p=[0.5, 0.5]
                )

    # ==================================
    # PEACOCK
    # ==================================
    elif animal == "Peacock":

        if season == "Dry":

            if time_of_day == "Dawn":
                return np.random.choice(
                    ["Z3", "Z6"],
                    p=[0.7, 0.3]
                )

            elif time_of_day == "Midday":
                return np.random.choice(
                    ["Z6", "Z3"],
                    p=[0.7, 0.3]
                )

            else:
                return np.random.choice(
                    ["Z3", "Z6"],
                    p=[0.7, 0.3]
                )

        else:  # Wet

            if time_of_day == "Dawn":
                return np.random.choice(
                    ["Z6", "Z3"],
                    p=[0.6, 0.4]
                )

            elif time_of_day == "Midday":
                return np.random.choice(
                    ["Z6", "Z4"],
                    p=[0.8, 0.2]
                )

            else:
                return np.random.choice(
                    ["Z3", "Z6"],
                    p=[0.5, 0.5]
                )
    else:
        raise ValueError(
            f"Unknown animal: {animal}"
    )

def elephant_weather_adjust(zone, weather):

    if weather == "Sunny":
        return zone

    elif weather == "Overcast":

        if zone in ["Z1", "Z2"]:

            return np.random.choice(
                [zone, "Z3", "Z6"],
                p=[0.6, 0.2, 0.2]
            )

        return zone

    elif weather == "Rainy":

        if zone == "Z1":

            return np.random.choice(
                ["Z6", "Z3"],
                p=[0.7, 0.3]
            )

        elif zone == "Z2":

            return np.random.choice(
                ["Z6", "Z3"],
                p=[0.6, 0.4]
            )

        return zone

    return zone

def leopard_weather_adjust(zone, weather):

    if weather == "Sunny":
        return zone

    elif weather == "Overcast":

        if zone == "Z4":

            return np.random.choice(
                ["Z4", "Z5"],
                p=[0.7, 0.3]
            )

        return zone

    elif weather == "Rainy":

        return np.random.choice(
            ["Z4", "Z5"],
            p=[0.8, 0.2]
        )

    return zone

def slothbear_weather_adjust(zone, weather):

    if weather == "Sunny":
        return zone

    elif weather == "Overcast":

        return np.random.choice(
            [zone, "Z4"],
            p=[0.7, 0.3]
        )

    elif weather == "Rainy":

        return np.random.choice(
            ["Z4", "Z5"],
            p=[0.8, 0.2]
        )

    return zone

def deer_weather_adjust(zone, weather):

    if weather == "Sunny":
        return zone

    elif weather == "Overcast":

        if zone == "Z4":

            return np.random.choice(
                ["Z4", "Z6"],
                p=[0.5, 0.5]
            )

        return zone

    elif weather == "Rainy":

        return np.random.choice(
            ["Z6", "Z4"],
            p=[0.7, 0.3]
        )

    return zone

def peacock_weather_adjust(zone, weather):

    if weather == "Sunny":
        return zone

    elif weather == "Overcast":

        if zone == "Z3":

            return np.random.choice(
                ["Z3", "Z6"],
                p=[0.7, 0.3]
            )

        return zone

    elif weather == "Rainy":

        return np.random.choice(
            ["Z6", "Z4"],
            p=[0.8, 0.2]
        )

    return zone

def get_zone(animal, time_of_day, season, weather):

    base_zone = get_base_zone(
        animal,
        time_of_day,
        season
    )

    if animal == "Elephant":
        return elephant_weather_adjust(
            base_zone,
            weather
        )

    elif animal == "Leopard":
        return leopard_weather_adjust(
            base_zone,
            weather
        )

    elif animal == "Sloth Bear":
        return slothbear_weather_adjust(
            base_zone,
            weather
        )

    elif animal == "Deer":
        return deer_weather_adjust(
            base_zone,
            weather
        )

    elif animal == "Peacock":
        return peacock_weather_adjust(
            base_zone,
            weather
        )

    return base_zone