def count_in_list(botte_de_foin: list, aiguille) -> int:
    """Compte le nombre d'occurrence d'aiguille dans btf"""
    compteur = 0
    for x in botte_de_foin:
        if x == aiguille:
            compteur += 1
    return compteur
