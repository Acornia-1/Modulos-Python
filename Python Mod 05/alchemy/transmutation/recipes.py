from ..potions import strength_potion
from ..elements import create_air
from elements import create_fire


def lead_to_gold() -> str:
    potion = strength_potion()
    air = create_air()
    fire = create_fire()
    return (
        f"Recipe transmuting Lead to Gold : brew '{air}' "
        f"and '{potion}' mixed with '{fire}'"
        )
