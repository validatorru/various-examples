"""
Алгоритм скользящего окна - 1.

Полимеразная цепная реакция (ПЦР) - фундаментальный метод молекулярной биологии, позволяющий амплифицировать определенные участки ДНК. Ключевым этапом ПЦР является подбор праймеров - коротких одноцепочечных фрагментов ДНК, которые комплементарно связываются с целевой последовательностью. Важнейшим параметром праймера является GC-состав, который должен находиться в оптимальном диапазоне 40-60% для обеспечения эффективной гибридизации.

Задача. Напишите программу на Python, которая находит в последовательности ДНК все потенциальные праймеры заданной длины L с GC-составом в диапазоне от P_min до P_max процентов. Программа получает на вход одну строку через функцию input(). В этой строке через пробел записаны: последовательность ДНК, длина праймера, минимальный ГЦ состав (число от 0 до 1), максимальный ГЦ состав (число от 0 до 1). Программа должна вывести количество найденных подходящих праймеров в последовательности ДНК.

Input format
Программа должна принять (через input()) последовательность ДНК, длину праймера, минимальный ГЦ состав, максимальный ГЦ состав.
Пример: ATGCCGTAGCATGC 6 45 55.

Output format
Программа должна вывести (через print()) количество раз, которое сайт связывания рестриктазы встречается в последовательности.
"""


def get_data() -> dict:
    """Collect input from the console.
    
    returns: Dict with keys: "sequence", "length", "min_gc", "max_gc"
    """

    intro = """Input sequence, length, min_gc, max_gc (space separated)\n"""
    intro += """example: ATGCCGTAGCATGC 6 45 55"""

    raw_parameters = input(intro + ": ").split()

    try:
        # ask for input
        return validate_input(raw_parameters)
    except ValueError:
        # politely ask again if the input is incorrect
        print("Invalid input. Please try again.")
        return get_data()


def validate_input(raw_parameters) -> dict:
    """Check input parameters 

    return dict with keys: "sequence", "length", "min_gc", "max_gc"
    shout out an error if the input is invalid
    """

    if len(raw_parameters) != 4:
        raise ValueError(
            "Input sequence, length, min_gc, max_gc (space separated)"
        )
    
    try:
        """We could validate each key, but I am lazy"""
        # TODO: check that max and min percentage stay between 0 and 100
        return {
            "sequence": str(raw_parameters[0]),
            "length": int(raw_parameters[1]),
            "min_gc": float(raw_parameters[2]),
            "max_gc": float(raw_parameters[3]),
        }
    except ValueError:
        raise ValueError("Invalid input. Please try again.")


def get_gc_percentage(primer_sequence: str) -> float:
    """Return GC content as a percentage."""

    gc_count = 0
    for char in primer_sequence:
        if char in ["G", "C"]:
            gc_count += 1
    return gc_count / len(primer_sequence) * 100


def find_primers(data: dict) -> int:
    """Find primers in the sequence."""

    dna_sequence = data["sequence"]
    primer_length = data["length"]
    p_min = data["min_gc"]
    p_max = data["max_gc"]

    count = 0

    # Find and count primers containing GC content between p_min and p_max
    for i in range(len(dna_sequence) - primer_length + 1):
        primer = dna_sequence[i:i + primer_length]
        gc_percent = get_gc_percentage(primer)
        if p_min <= gc_percent <= p_max:
            count += 1
    return count


def output_result(data):
    print("Number of primers:", find_primers(data))


def main():
    """Introiduce ourselves and proceed to the main"""
    print("\nPOLYMERASE CHAIN REACTION PRIMER FINDING PROGRAM\n")
    data = get_data()
    output_result(data)


if __name__ == "__main__":
    main()
