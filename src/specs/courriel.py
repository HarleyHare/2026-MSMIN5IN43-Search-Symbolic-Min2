"""Adresse email, RFC 5321 simplifiée."""
from z3 import (String, StringVal, Re, Range, Union, Concat, Plus, InRe, Length,
                IndexOf, PrefixOf, Contains, Not, And, Solver, sat)

NOM = 'email'


def contraintes(s):
    alnum = Union(Range('a', 'z'), Range('A', 'Z'), Range('0', '9'))
    car_local = Union(alnum, Re('.'), Re('_'), Re('%'), Re('+'), Re('-'))
    car_domaine = Union(alnum, Re('-'))
    fmt = Concat(Plus(car_local), Re('@'), Plus(car_domaine),
                 Plus(Concat(Re('.'), Plus(car_domaine))))
    return {
        'format': InRe(s, fmt),
        'longueur_totale': Length(s) <= 254,
        'longueur_locale': IndexOf(s, StringVal('@'), 0) <= 64,
        'pas_point_debut': Not(PrefixOf(StringVal('.'), s)),
        'pas_point_avant_arobase': Not(Contains(s, StringVal('.@'))),
        'pas_double_point': Not(Contains(s, StringVal('..'))),
    }


def spec(s):
    return And(list(contraintes(s).values()))


def est_valide(chaine):
    s = String('s')
    solveur = Solver()
    solveur.add(s == StringVal(chaine), spec(s))
    return solveur.check() == sat