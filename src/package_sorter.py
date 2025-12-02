# src/package_sorter.py

def sort(width, height, length, mass):
    """
    Decide em qual pilha o pacote deve ser colocado.

    Parâmetros
    ----------
    width : int ou float
        Largura em centímetros.
    height : int ou float
        Altura em centímetros.
    length : int ou float
        Comprimento em centímetros.
    mass : int ou float
        Massa em quilogramas.

    Retorno
    -------
    str
        Nome da pilha: "STANDARD", "SPECIAL" ou "REJECTED".
    """

    # Calcula o volume do pacote (em cm³).
    # Conteúdo de retorno da expressão: número (int ou float) representando o volume total.
    volume = width * height * length

    # Verifica se o pacote é volumoso (bulky).
    # bulky será True se o volume for >= 1_000_000 cm³
    #   OU se qualquer dimensão for >= 150 cm.
    # Conteúdo de retorno: bool indicando se o pacote é volumoso.
    bulky = (volume >= 1_000_000) or (
        width >= 150 or height >= 150 or length >= 150
    )

    # Verifica se o pacote é pesado (heavy).
    # heavy será True se a massa for >= 20 kg.
    # Conteúdo de retorno: bool indicando se o pacote é pesado.
    heavy = mass >= 20

    # Se o pacote for AO MESMO TEMPO volumoso e pesado,
    # ele deve ser REJEITADO (REJECTED).
    if bulky and heavy:
        # Conteúdo de retorno: string "REJECTED".
        return "REJECTED"

    # Se ele for volumoso OU pesado (mas não os dois),
    # ele é considerado SPECIAL.
    if bulky or heavy:
        # Conteúdo de retorno: string "SPECIAL".
        return "SPECIAL"

    # Se não for nem volumoso nem pesado,
    # ele é um pacote STANDARD.
    # Conteúdo de retorno: string "STANDARD".
    return "STANDARD"
