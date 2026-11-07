"""Adresse IPv4 en notation décimale pointée."""

from z3 import (String, StringVal, Range, Union, Concat, InRe, Length, PrefixOf, StrToInt, Not, And, Solver, sat)

from src.specs.plaque import contraintes

NOM = 'ipv4'

def chiffres(n):
    """n chiffres consécutifs"""
    return Concat(*[Range('0', '9') for _ in range(n)]) if n > 1 else Range('0', '9')


def contraintres(s):
    octets = [String(f'{s}_o{i}') for i in range(1, 5)]
    point = String('.')
    un_a_trois = Union(chiffres(1), chiffres(2), chiffres(3))
    return {
        'format': And(
            s == Concat(octets[0], point, octets[1], point, octets[2], point, octets[3]),
            *[InRe(o, un_a_trois) for o in octets]),
        'max_255': And(*[StrToInt(o) <= 255 for o in octets]),
        'pas_zero_tete': And(*[Not(And(Length(o) > 1, PrefixOf(StringVal('0'), o)))
                               for o in octets]),
    }

def spec(s):
    return And(list(contraintes(s).values()))


def est_valide(chaine):
    s = String ('.')
    solveur = Solver()
    solveur.add(s == StringVal(chaine), spec(s))
    return solveur.check() == sat


