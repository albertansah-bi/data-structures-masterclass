"""Tools for the Episode 1 preview. All names are invented combinations."""
import random

FIRST_NAMES = (
    "Abena Adam Aisha Alice Amara Amir Ana Andre Anita Ben Bianca Bola Carlos "
    "Chen Chidi Clara Daniel David Deepa Diego Dina Elena Emeka Emma Eric Eva "
    "Farah Femi Fiona Frank Gabriel Grace Hana Hassan Helen Henry Ibrahim "
    "Ines Isaac Ivy Jack Jamal Jane Javier Jin Joan Joseph Julia Kaito Karim "
    "Kate Kofi Kwame Laila Lara Leo Li Lina Lucas Lucy Malik Maria Marta Mei "
    "Miguel Mina Musa Nadia Naomi Nina Noah Nora Oliver Omar Oscar Paul Peter "
    "Priya Rahul Raj Ravi Rosa Ruth Sam Sara Sofia Sunil Tara Tariq Tom Tunde "
    "Uma Victor Wei Yara Yusuf Zainab Zane Zoe Zuri "
).split()

LAST_NAMES = (
    "Abbas Adams Adeyemi Ahmed Ali Allen Bailey Baker Bello Bianchi Brown "
    "Campos Carter Chan Chen Clark Cohen Costa Cruz Davis Diallo Diaz Dube "
    "Evans Eze Fischer Flores Foster Garcia Gomez Gray Green Gupta Hall "
    "Harris Hill Hughes Hussain Ito James Jones Kamau Kaur Khan Kim King "
    "Kumar Lee Lewis Lim Lopez Mahmoud Martin Mensah Miller Molina Moore "
    "Morgan Moyo Nair Ndlovu Nguyen Novak Obi Ochieng Okafor Okoro Ortiz Osei "
    "Owusu Park Patel Perez Phillips Ramos Reed Reyes Roberts Rossi Sato "
    "Schmidt Shah Sharma Silva Singh Smith Suzuki Tan Taylor Tran Turner "
    "Walker Wang Ward White Williams Wilson Wood Wright Young "
).split()


def make_contacts():
    """Return 1,000,000 different names in alphabetical order."""
    return sorted(
        f"{first} {last_a}-{last_b}"
        for first in FIRST_NAMES
        for last_a in LAST_NAMES
        for last_b in LAST_NAMES
    )


def jumble(names, seed=1):
    """Return the same names in a mixed-up order. A fixed seed repeats it exactly."""
    mixed = list(names)
    random.Random(seed).shuffle(mixed)
    return mixed


def one_by_one(names, target):
    """Check from the beginning. Return how many checks it took."""
    checks = 0
    for name in names:
        checks += 1
        if name == target:
            return checks
    return None


def by_halving(names, target):
    """Check the middle, then drop half. The names must be in order."""
    low = 0
    high = len(names) - 1
    checks = 0
    while low <= high:
        checks += 1
        middle = (low + high) // 2
        if names[middle] == target:
            return checks
        if names[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return None
