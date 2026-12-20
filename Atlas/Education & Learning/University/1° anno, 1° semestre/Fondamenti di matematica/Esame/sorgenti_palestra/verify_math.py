#!/usr/bin/env python3
"""
verify_math.py — Verifica simbolica e numerica completa (SymPy + mpmath)
di tutti i calcoli, controesempi e vincoli formali della Palestra di
Fondamenti di Matematica (0-10 Stelle, 154 esercizi).
"""
import math
import os
import re
import sys
import mpmath as mp
import sympy as sp

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

passed = 0
failed = 0
failures = []


def check(name, cond, detail=""):
    global passed, failed
    if cond:
        passed += 1
    else:
        failed += 1
        failures.append((name, detail))
        print(f"[FAIL] {name}: {detail}")


x, y, t, u, h, a, b, alpha, q = sp.symbols("x y t u h a b alpha q", real=True)
n, k = sp.symbols("n k", integer=True, positive=True)

# ============================================================================
# LIVELLO 0
# ============================================================================
# 0.1c: f(x)=x^2+1 non iniettiva (f(1)=f(-1)=2), non suriettiva (f(x)>=1 > 0)
f01 = x**2 + 1
check("0.1c non-inj", f01.subs(x, 1) == f01.subs(x, -1) == 2)
check("0.1c non-surj", sp.minimum(f01, x, sp.S.Reals) == 1)

# 0.2: f(x)=(2x-1)/(x+3), f^-1(y)=(3y+1)/(2-y)
f02 = (2 * x - 1) / (x + 3)
finv02 = (3 * y + 1) / (2 - y)
check("0.2 finv(f(x))=x", sp.simplify(finv02.subs(y, f02) - x) == 0)
check("0.2 f(finv(y))=y", sp.simplify(f02.subs(x, finv02) - y) == 0)

# 0.3c: (g o f)(x)=(x+1)^2 != x^2+1=(f o g)(x)
check("0.3c non-comm", ((x + 1) ** 2).subs(x, 1) == 4 and (x**2 + 1).subs(x, 1) == 2)

# 0.4: h(g(f(x))) = 1/(sqrt(x+2)^2 - 3) = 1/(x-1) on [-2, 1) U (1, +oo)
check("0.4 comp", sp.simplify(1 / (sp.sqrt(x + 2) ** 2 - 3) - 1 / (x - 1)) == 0)

# 0.6: C = {x^2 < 9} = (-3, 3)
check("0.6 C", sp.solveset(x**2 < 9, x, sp.S.Reals) == sp.Interval.open(-3, 3))

# 0.8: log(4-x^2)+sqrt(x+1) => [-1, 2)
d08 = sp.solveset(4 - x**2 > 0, x, sp.S.Reals) & sp.solveset(x + 1 >= 0, x, sp.S.Reals)
check("0.8 domain", d08 == sp.Interval.Ropen(-1, 2))

# 0.10: parity / periodicity
f10_1 = x**3 * sp.cos(x) / (1 + x**4)
f10_2 = sp.log(x + sp.sqrt(x**2 + 1))
f10_3 = sp.cos(3 * x) + sp.sin(x) ** 2
check("0.10 f1 odd", sp.simplify(f10_1.subs(x, -x) + f10_1) == 0)
check("0.10 f2 odd", sp.simplify(sp.logcombine(f10_2.subs(x, -x) + f10_2, force=True)) == 0)
check("0.10 f3 even", sp.simplify(f10_3.subs(x, -x) - f10_3) == 0)
check("0.10 f3 period 2pi", sp.simplify(f10_3.subs(x, x + 2 * sp.pi) - f10_3) == 0)

# 0.12: factorials & binomial
check("0.12a1", sp.simplify((sp.factorial(n + 2) - sp.factorial(n + 1)) / sp.factorial(n) - (n + 1) ** 2) == 0)
check("0.12a2", sp.simplify(sp.factorial(2 * (n + 1)) / sp.factorial(2 * n) - (4 * n**2 + 6 * n + 2)) == 0)
check("0.12b", sp.expand((2 * x - 1 / x) ** 4 - (16 * x**4 - 32 * x**2 + 24 - 8 / x**2 + 1 / x**4)) == 0)

# ============================================================================
# LIVELLO 1
# ============================================================================
# 1.1: sums
check("1.1b Gauss", sp.simplify(sp.summation(k, (k, 1, n)) - n * (n + 1) / 2) == 0)
check("1.1c geom", all(sum(2**j for j in range(m + 1)) == (1 - 2 ** (m + 1)) // (1 - 2) for m in range(10)))

# 1.2: induction checks
check("1.2a sum", sp.simplify(sp.summation(3 * k**2 - 3 * k + 1, (k, 1, n)) - n**3) == 0)
check("1.2b ineq", all(3**m >= 1 + 2 * m for m in range(25)))

# 1.3b: Bernoulli counterexample x=-3, n=5
check("1.3b counterex", (1 + (-3)) ** 5 == -32 < -14 == 1 + 5 * (-3))

# 1.4: binomial coeff & sums
expr14 = sp.expand((x**2 - 2 / x) ** 6)
check("1.4a coeff x^3", expr14.coeff(x, 3) == -160)
check("1.4b alt sum", all(sum((-1) ** j * math.comb(m, j) for j in range(m + 1)) == (1 if m == 0 else 0) for m in range(12)))
check("1.4b 2^k sum", all(sum(2**j * math.comb(m, j) for j in range(m + 1)) == 3**m for m in range(12)))

# 1.6: A = {(3n+2)/(n+1) : n >= 0}
vals16 = [(3 * m + 2) / (m + 1) for m in range(200)]
check("1.6 min=2, sup=3", vals16[0] == 2 and all(vals16[i] < vals16[i + 1] < 3 for i in range(199)) and sp.limit((3 * n + 2) / (n + 1), n, sp.oo) == 3)

# 1.8: sqrt(log_{1/2}(2x-3)) => (3/2, 2]
d18 = sp.solveset(2 * x - 3 > 0, x, sp.S.Reals) & sp.solveset(2 * x - 3 <= 1, x, sp.S.Reals)
check("1.8 domain", d18 == sp.Interval.Lopen(sp.Rational(3, 2), 2))

# 1.10: cosh(x) - 2 sinh(x) = 1 => x = 0; tan(asin(-3/5)) = -3/4; cos(atan(2)) = 1/sqrt(5)
sol110 = sp.solveset(sp.cosh(x) - 2 * sp.sinh(x) - 1, x, sp.S.Reals)
check("1.10a eq", sol110 == sp.FiniteSet(0))
check("1.10b1", sp.simplify(sp.tan(sp.asin(sp.Rational(-3, 5))) + sp.Rational(3, 4)) == 0)
check("1.10b2", sp.simplify(sp.cos(sp.atan(2)) - 1 / sp.sqrt(5)) == 0)

# 1.11b: asin(sin(5pi/6)) = pi/6
check("1.11b", sp.asin(sp.sin(5 * sp.pi / 6)) == sp.pi / 6)

# 1.12: domain of asin((x-1)/(2x+1)) => (-oo, -2] U [0, +oo)
d112 = sp.solveset((x - 1) / (2 * x + 1) >= -1, x, sp.S.Reals) & sp.solveset((x - 1) / (2 * x + 1) <= 1, x, sp.S.Reals)
check("1.12 domain", d112 == sp.Union(sp.Interval(-sp.oo, -2), sp.Interval(0, sp.oo)))

# 1.14: f(x)=(4x+3)/(2x+5) on (0, +oo): inf=3/5, sup=2
f114 = (4 * x + 3) / (2 * x + 5)
check("1.14 inf/sup", sp.limit(f114, x, 0, "+") == sp.Rational(3, 5) and sp.limit(f114, x, sp.oo) == 2 and sp.simplify(sp.diff(f114, x) - 14 / (2 * x + 5) ** 2) == 0)

# ============================================================================
# LIVELLO 2
# ============================================================================
# 2.4: limits
check("2.4a", sp.limit(3 * x - 1, x, 2) == 5)
check("2.4b", sp.limit((2 * n + 1) / (n + 3), n, sp.oo) == 2)

# 2.6: algebraic limits
check("2.6a", sp.limit((x**3 - 8) / (x**2 - 4), x, 2) == 3)
check("2.6b", sp.limit(sp.sqrt(n**2 + 5 * n) - n, n, sp.oo) == sp.Rational(5, 2))
check("2.6c+", sp.limit((x + 2) / (x**2 - 1), x, 1, "+") == sp.oo)
check("2.6c-", sp.limit((x + 2) / (x**2 - 1), x, 1, "-") == -sp.oo)

# 2.8: non-existence subsequences
check("2.8a", sp.cos(2 * n * sp.pi) == 1 and sp.cos(sp.pi + 2 * n * sp.pi) == -1)
check("2.8b", sp.limit(4 * k / (2 * k + 1), k, sp.oo) == 2 and sp.limit(-(4 * k + 2) / (2 * k + 2), k, sp.oo) == -2)

# 2.10: direct derivatives
check("2.10a", sp.simplify(sp.limit((1 / (2 * (x + h) + 1) - 1 / (2 * x + 1)) / h, h, 0) + 2 / (2 * x + 1) ** 2) == 0)
check("2.10b", sp.simplify(sp.diff(sp.sqrt(3 * x + 1), x) - 3 / (2 * sp.sqrt(3 * x + 1))) == 0)

# 2.12: tangents
f212a = sp.exp(2 * x - 2) + sp.log(x**2)
check("2.12a", f212a.subs(x, 1) == 1 and sp.diff(f212a, x).subs(x, 1) == 4)
f212b = x * sp.atan(x)
check("2.12b", f212b.subs(x, 1) == sp.pi / 4 and sp.simplify(sp.diff(f212b, x).subs(x, 1) - (sp.pi / 4 + sp.Rational(1, 2))) == 0)

# 2.14: inverse derivative
f214 = x**3 + 2 * x + sp.exp(x)
check("2.14", f214.subs(x, 0) == 1 and sp.diff(f214, x).subs(x, 0) == 3)

# ============================================================================
# LIVELLO 3
# ============================================================================
# 3.2: A = {(n^2+2)/(n^2+1), n>=1}: max=3/2, inf=1
check("3.2", sp.Rational(1 + 2, 1 + 1) == sp.Rational(3, 2) and sp.limit((n**2 + 2) / (n**2 + 1), n, sp.oo) == 1)

# 3.4: contiguous sets -> 2
check("3.4", sp.limit(2 - 3 / (n + 1), n, sp.oo) == 2 and sp.limit(2 + 1 / 2**n, n, sp.oo) == 2)

# 3.6: notable limits
check("3.6a", sp.limit(sp.sin(5 * x) * sp.log(1 + 2 * x) / ((sp.exp(3 * x) - 1) * sp.tan(4 * x)), x, 0) == sp.Rational(5, 6))
check("3.6b", sp.limit(((2 * x + 5) / (2 * x - 1)) ** (3 * x), x, sp.oo) == sp.exp(9))

# 3.8: hierarchies
check("3.8a d/b", sp.limit((1 / sp.sqrt(n)) / (1 / sp.log(n) ** 3), n, sp.oo) == 0)
check("3.8a a/d", sp.limit((sp.log(n) / n) / (1 / sp.sqrt(n)), n, sp.oo) == 0)
check("3.8a e/a", sp.limit((n**4 / 2**n) / (sp.log(n) / n), n, sp.oo) == 0)
check("3.8a c/e", sp.limit((2**n / sp.factorial(n)) / (n**4 / 2**n), n, sp.oo) == 0)
check("3.8b", sp.limit((sp.log(x) ** 5 + 2**x) / (x**10 + 3**x), x, sp.oo) == 0)

# 3.10: piecewise continuity -> a=-4, b=-2
check("3.10 left", sp.limit((sp.exp(-4 * x) - 1) / sp.log(1 + 2 * x), x, 0, "-") == -2)
check("3.10 right", sp.limit((1 - sp.cos(2 * x)) / x**2 - 4, x, 0, "+") == -2)

# 3.12: discontinuities
check("3.12a", sp.limit(sp.sin(x**2 - 1) / (x - 1), x, 1) == 2)
check("3.12b", sp.limit(sp.atan(1 / (x - 2)), x, 2, "+") == sp.pi / 2 and sp.limit(sp.atan(1 / (x - 2)), x, 2, "-") == -sp.pi / 2)
check("3.12c", sp.limit(sp.exp(1 / x), x, 0, "+") == sp.oo and sp.limit(sp.exp(1 / x), x, 0, "-") == 0)

# 3.14: (sqrt(1+4x)-1)/sin(x^alpha)
for al, expected in [(sp.Rational(1, 2), 0), (1, 2), (2, sp.oo)]:
    check(f"3.14 alpha={al}", sp.limit((sp.sqrt(1 + 4 * x) - 1) / sp.sin(x**al), x, 0, "+") == expected)

# ============================================================================
# LIVELLO 4
# ============================================================================
# 4.2: e^(2x) + x - 3 = 0 in [0, 1], bisections n=10
f42 = sp.exp(2 * x) + x - 3
check("4.2a", float(f42.subs(x, 0)) < 0 < float(f42.subs(x, 1)) and float(f42.subs(x, -1)) < 0 and float(f42.subs(x, 2)) > 0)
check("4.2b", 2**9 < 1000 < 2**10)

# 4.4: cos(x/2) = x in [0, 1]
h44 = sp.cos(x / 2) - x
check("4.4", float(h44.subs(x, 0)) > 0 and float(h44.subs(x, 1)) < 0)

# 4.6: series sums
check("4.6a", sp.summation(2 / ((2 * n - 1) * (2 * n + 1)), (n, 1, sp.oo)) == 1)
check("4.6b", sp.summation(3**n / 4 ** (n + 1), (n, 2, sp.oo)) == sp.Rational(9, 16))

# 4.8: series
check("4.8a", sp.limit((n**2 + 1) / (3 * n**2 + 5), n, sp.oo) == sp.Rational(1, 3))
check("4.8b", sp.summation(3 / n**2, (n, 1, sp.oo)) == sp.pi**2 / 2)

# 4.10: indefinite integrals (verify by differentiation!)
check("4.10a", sp.simplify(sp.diff(sp.sqrt(1 + sp.exp(2 * x)), x) - sp.exp(2 * x) / sp.sqrt(1 + sp.exp(2 * x))) == 0)
check("4.10b", sp.simplify(sp.diff(sp.atan(x) ** 2 / 2, x) - sp.atan(x) / (1 + x**2)) == 0)

# 4.11: sums <= 3 and <= 2
check("4.11 e<=3", float(sp.E) <= 3 and float(sp.pi**2 / 6) <= 2)

# 4.12: int_1^e x^2 log(x) dx = (2e^3 + 1)/9
check("4.12", sp.simplify(sp.integrate(x**2 * sp.log(x), (x, 1, sp.E)) - (2 * sp.E**3 + 1) / 9) == 0)

# 4.14: definite integrals (verify oddness + even part + mpmath quadrature)
odd414 = x**3 * sp.exp(x**2) / (1 + x**2)
check("4.14a odd+even+num",
      sp.simplify(odd414.subs(x, -x) + odd414) == 0
      and sp.integrate(1 / (1 + x**2), (x, -1, 1)) == sp.pi / 2
      and abs(mp.quad(lambda v: (v**3 * mp.exp(v**2) + 1) / (1 + v**2), [-1, 1]) - mp.pi / 2) < 1e-12)
check("4.14b", sp.simplify(sp.integrate(sp.sin(x) * sp.exp(sp.cos(x)), (x, 0, sp.pi / 2)) - (sp.E - 1)) == 0)

# ============================================================================
# LIVELLO 5
# ============================================================================
# 5.2: cusp & corner points
check("5.2a+", sp.limit((h**2) ** sp.Rational(1, 3) / h, h, 0, "+") == sp.oo)
check("5.2a-", sp.limit((h**2) ** sp.Rational(1, 3) / h, h, 0, "-") == -sp.oo)
check("5.2b x=2", sp.limit(sp.Abs((2 + h) ** 2 - 4) / h, h, 0, "+") == 4 and sp.limit(sp.Abs((2 + h) ** 2 - 4) / h, h, 0, "-") == -4)
check("5.2b x=-2", sp.limit(sp.Abs((-2 + h) ** 2 - 4) / h, h, 0, "+") == 4 and sp.limit(sp.Abs((-2 + h) ** 2 - 4) / h, h, 0, "-") == -4)

# 5.3 Lode: f(x)=(x-2)*sqrt(4-x^2) on [-2,2], Rolle point c=-1
f53 = (x - 2) * sp.sqrt(4 - x**2)
check("5.3 Lode", f53.subs(x, -2) == 0 == f53.subs(x, 2) and sp.simplify(sp.diff(f53, x).subs(x, -1)) == 0)

# 5.4: Lagrange on x^3-3x on [0, 2]
f54 = x**3 - 3 * x
c54 = 2 / sp.sqrt(3)
check("5.4 Lagrange", (f54.subs(x, 2) - f54.subs(x, 0)) / 2 == 1 and sp.simplify(sp.diff(f54, x).subs(x, c54) - 1) == 0)
check("5.4 tangent", sp.simplify(f54.subs(x, c54) + 1 * (x - c54) - (x - 16 * sp.sqrt(3) / 9)) == 0)

# 5.5 Lode: asin(x) + acos(x) = pi/2
check("5.5 Lode", sp.simplify(sp.diff(sp.asin(x) + sp.acos(x), x)) == 0 and sp.asin(0) + sp.acos(0) == sp.pi / 2)

# 5.6: asymptotic comparison
check("5.6a", sp.limit((sp.log(1 + 1 / sp.sqrt(n)) / n) / (1 / n ** sp.Rational(3, 2)), n, sp.oo) == 1)
check("5.6b", sp.limit((n * (1 - sp.cos(1 / n))) / (1 / (2 * n)), n, sp.oo) == 1)

# 5.8: max of 3n/(n^2+4) = 3/4 at n=2, inf=0
vals58 = [3 * m / (m**2 + 4) for m in range(1, 300)]
check("5.8", max(vals58) == 0.75 and vals58[1] == 0.75 and sp.limit(3 * n / (n**2 + 4), n, sp.oo) == 0)

# 5.10: int_0^(pi/2) e^(-x) cos(2x) dx = (1 + e^(-pi/2))/5
check("5.10", sp.simplify(sp.integrate(sp.exp(-x) * sp.cos(2 * x), (x, 0, sp.pi / 2)) - (1 + sp.exp(-sp.pi / 2)) / 5) == 0)

# 5.12: f(x)=(x^2+3)/(x-1)
f512 = (x**2 + 3) / (x - 1)
check("5.12 asymp", sp.limit(f512 - (x + 1), x, sp.oo) == 0 and sp.limit(f512 - (x + 1), x, -sp.oo) == 0)
check("5.12 f'", sp.simplify(sp.diff(f512, x) - (x - 3) * (x + 1) / (x - 1) ** 2) == 0)
check("5.12 f''", sp.simplify(sp.diff(f512, x, 2) - 8 / (x - 1) ** 3) == 0)
check("5.12 symm", sp.simplify(f512.subs(x, 1 + t) + f512.subs(x, 1 - t) - 4) == 0)

# 5.13b counterexample
check("5.13b", sp.limit((2 * x - sp.sin(x)) / (2 * x + sp.sin(x)), x, sp.oo) == 1)

# 5.14: int_0^4 atan(sqrt(x)) dx = 5*atan(2) - 2
check("5.14", sp.simplify(sp.integrate(sp.atan(sp.sqrt(x)), (x, 0, 4)) - (5 * sp.atan(2) - 2)) == 0)

# ============================================================================
# LIVELLO 6
# ============================================================================
# 6.2: (cos(2x) - e^(-2x^2))/x^4 -> -4/3
check("6.2", sp.limit((sp.cos(2 * x) - sp.exp(-2 * x**2)) / x**4, x, 0) == sp.Rational(-4, 3))

# 6.4: (tan(x) - sin(x) - a*x^3)/x^5
check("6.4 a=1/2", sp.limit((sp.tan(x) - sp.sin(x) - sp.Rational(1, 2) * x**3) / x**5, x, 0) == sp.Rational(1, 8))
check("6.4 a=0", sp.limit((sp.tan(x) - sp.sin(x)) / x**5, x, 0) == sp.oo)
check("6.4 a=1", sp.limit((sp.tan(x) - sp.sin(x) - x**3) / x**5, x, 0) == -sp.oo)

# 6.6: sum a^n n!/n^n ratio -> a/e; a=e increasing
check("6.6 ratio", sp.limit(a * sp.factorial(n + 1) / (n + 1) ** (n + 1) / (sp.factorial(n) / n**n), n, sp.oo) == a / sp.E)
b66 = [float(math.e**m * math.factorial(m) / (m**m)) for m in range(1, 25)]
check("6.6 Lode inc", all(b66[i] < b66[i + 1] for i in range(len(b66) - 1)))

# 6.10: Heron for sqrt(3)
an610 = 2.0
seq610 = [an610]
for _ in range(15):
    an610 = 0.5 * (an610 + 3.0 / an610)
    seq610.append(an610)
check("6.10 Heron", all(seq610[i] >= seq610[i + 1] >= math.sqrt(3) - 1e-15 for i in range(15)) and abs(seq610[-1] - math.sqrt(3)) < 1e-14)

# 6.12: rational integral (check by differentiation!)
F612 = x**2 / 2 - x + sp.Rational(3, 2) * sp.log(x**2 + 2 * x + 2) + sp.atan(x + 1)
check("6.12", sp.simplify(sp.diff(F612, x) - (x**3 + x**2 + 3 * x + 2) / (x**2 + 2 * x + 2)) == 0)

# 6.14: reducible to rational
check("6.14a", sp.simplify(sp.integrate(sp.exp(x) / (sp.exp(2 * x) + 3 * sp.exp(x) + 2), (x, 0, sp.log(2))) - sp.log(sp.Rational(9, 8))) == 0)
check("6.14b", sp.simplify(sp.integrate(1 / (2 + sp.cos(x)), (x, 0, sp.pi / 2)) - sp.pi * sp.sqrt(3) / 9) == 0)

# ============================================================================
# LIVELLO 7
# ============================================================================
# 7.2: improper integrals
check("7.2a", sp.integrate(x * sp.exp(-2 * x), (x, 0, sp.oo)) == sp.Rational(1, 4))
F72b = 2 * sp.sqrt(x) * sp.log(x) - 4 * sp.sqrt(x)
check("7.2b", sp.simplify(sp.diff(F72b, x) - sp.log(x) / sp.sqrt(x)) == 0
      and sp.limit(F72b, x, 1) - sp.limit(F72b, x, 0, "+") == -4)

# 7.4: int_0^oo atan(x)/(x^alpha (1+x^2)) dx converges iff -1 < alpha < 2
check("7.4 conv al=0", sp.integrate(sp.atan(x) / (1 + x**2), (x, 0, sp.oo)) == sp.pi**2 / 8)
check("7.4 conv al=1", sp.limit(sp.atan(x) / (x * (1 + x**2)), x, 0, "+") == 1)
check("7.4 div al=2", sp.limit(sp.atan(x) / (x**2 * (1 + x**2)) * x, x, 0, "+") == 1)
check("7.4 div al=-1", sp.limit(x * sp.atan(x) / (1 + x**2) * x, x, sp.oo) == sp.pi / 2)

# 7.6a: log(1+e^x) Lipschitz L=1
f76 = sp.log(1 + sp.exp(x))
check("7.6a", sp.simplify(sp.diff(f76, x) - sp.exp(x) / (1 + sp.exp(x))) == 0 and sp.limit(sp.diff(f76, x), x, sp.oo) == 1)

# 7.8: F(x) = int_0^x exp(-t^2)/(1+t^2) dt
f78 = sp.exp(-(x**2)) / (1 + x**2)
check("7.8 F''", sp.simplify(sp.diff(f78, x) + 2 * x * (x**2 + 2) * sp.exp(-(x**2)) / (1 + x**2) ** 2) == 0)

# 7.10b: pi/4 <= sum_{n>=1} 1/(1+n^2) <= 1/2 + pi/4
s710 = sum(1 / (1 + m**2) for m in range(1, 100000))
check("7.10b bounds", math.pi / 4 <= s710 <= 0.5 + math.pi / 4)

# 7.12a: int_-oo^oo e^x/(1+e^(2x)) dx = pi/2
F712a = sp.atan(sp.exp(x))
check("7.12a", sp.simplify(sp.diff(F712a, x) - sp.exp(x) / (1 + sp.exp(2 * x))) == 0
      and sp.limit(F712a, x, sp.oo) - sp.limit(F712a, x, -sp.oo) == sp.pi / 2)

# 7.14: G(x) = int_x^(x^2) sin(t)/t dt
check("7.14 G'(1)=sin(1)", sp.simplify((2 * sp.sin(x**2) - sp.sin(x)) / x).subs(x, 1) == sp.sin(1))

# ============================================================================
# LIVELLO 8
# ============================================================================
# 8.4: McLaurin limits
check("8.4a", sp.limit((sp.log(1 + sp.sin(x)) - x + x**2 / 2) / x**3, x, 0) == sp.Rational(1, 6))
for al, expected in [(2, 0), (4, sp.Rational(-1, 6)), (5, -sp.oo)]:
    check(f"8.4b alpha={al}", sp.limit((sp.sqrt(1 - x**2) - sp.cos(x)) / x**al, x, 0, "+") == expected)

# 8.6: log(n)/n decreasing for n >= 3, a2 < a3
check("8.6 mono", math.log(2) / 2 < math.log(3) / 3 and all(math.log(m) / m > math.log(m + 1) / (m + 1) for m in range(3, 50)))

# 8.8: sqrt(log((2-e^x)/(e^x-1))) => (0, log(3/2)]
d88 = sp.solveset((2 - sp.exp(x)) / (sp.exp(x) - 1) >= 1, x, sp.S.Reals)
check("8.8 domain", d88 == sp.Interval.Lopen(0, sp.log(sp.Rational(3, 2))))

# 8.10: int_0^1 1/sqrt(e^x + 1) dx
i810_sym = sp.integrate(1 / sp.sqrt(sp.exp(x) + 1), (x, 0, 1))
ans810 = sp.log((sp.sqrt(sp.E + 1) - 1) / (sp.sqrt(sp.E + 1) + 1)) - sp.log((sp.sqrt(2) - 1) / (sp.sqrt(2) + 1))
check("8.10", abs(float(i810_sym.evalf()) - float(ans810.evalf())) < 1e-12)

# 8.12: f(x) = x^2 e^(-x)
f812 = x**2 * sp.exp(-x)
check("8.12 f'", sp.simplify(sp.diff(f812, x) - x * (2 - x) * sp.exp(-x)) == 0)
check("8.12 f''", sp.simplify(sp.diff(f812, x, 2) - (x**2 - 4 * x + 2) * sp.exp(-x)) == 0)
check("8.12 flex", sp.solve(x**2 - 4 * x + 2, x) == [2 - sp.sqrt(2), 2 + sp.sqrt(2)])

# 8.14: f(x) = |x|/(1+x^2) (on x>0)
f814p = x / (1 + x**2)
check("8.14 f'", sp.simplify(sp.diff(f814p, x) - (1 - x**2) / (1 + x**2) ** 2) == 0)
check("8.14 f''", sp.simplify(sp.diff(f814p, x, 2) - 2 * x * (x**2 - 3) / (1 + x**2) ** 3) == 0)
check("8.14 max/flex", f814p.subs(x, 1) == sp.Rational(1, 2) and sp.simplify(f814p.subs(x, sp.sqrt(3)) - sp.sqrt(3) / 4) == 0)

# ============================================================================
# LIVELLO 9
# ============================================================================
# 9.1 Lode: g(x) = x + 1/x - 3*log(x) -> +oo at 0+ and +oo
g91 = x + 1 / x - 3 * sp.log(x)
check("9.1 Lode", sp.limit(g91, x, 0, "+") == sp.oo and sp.limit(g91, x, sp.oo) == sp.oo and g91.subs(x, 1) == 2)

# 9.2: (e^(x^2) - 1 - sin^2(x) - a*x^4)/x^6
check("9.2 a=5/6", sp.limit((sp.exp(x**2) - 1 - sp.sin(x) ** 2 - sp.Rational(5, 6) * x**4) / x**6, x, 0) == sp.Rational(11, 90))
check("9.2 a=0", sp.limit((sp.exp(x**2) - 1 - sp.sin(x) ** 2) / x**6, x, 0) == sp.oo)
check("9.2 a=1", sp.limit((sp.exp(x**2) - 1 - sp.sin(x) ** 2 - x**4) / x**6, x, 0) == -sp.oo)

# 9.3: f(x) = x^2 sin(1/x)
check("9.3 f'", sp.simplify(sp.diff(x**2 * sp.sin(1 / x), x) - (2 * x * sp.sin(1 / x) - sp.cos(1 / x))) == 0)

# 9.4: ((n+a)/(n+1))^(n^2) root -> e^(a-1)
check("9.4 root", sp.limit(((n + a) / (n + 1)) ** n, n, sp.oo) == sp.exp(a - 1))

# 9.6: int_0^oo (1-cos x)/(x^alpha (1+x)) dx -> 0 < alpha < 3
check("9.6 near 0", sp.limit((1 - sp.cos(x)) / (x**2 * (1 + x)), x, 0, "+") == sp.Rational(1, 2))

# 9.8: a0=1, a_{n+1}=sqrt(2+a_n) -> 2, and 0 < 2 - a_n <= 1/3^n
a98 = 1.0
ok98 = True
for idx in range(25):
    if not (0 < 2.0 - a98 <= 1.0 / (3**idx) + 1e-15):
        ok98 = False
    a98 = math.sqrt(2.0 + a98)
check("9.8 recurrence & bound", ok98 and abs(a98 - 2.0) < 1e-12)

# 9.10: alpha=1 integral = 1/log(2)
check("9.10 alpha=1", sp.integrate(1 / (x * sp.log(x) ** 2), (x, 2, sp.oo)) == 1 / sp.log(2))

# 9.12: trigonometric substitution integrals
check("9.12a", sp.integrate(x**2 / sp.sqrt(1 - x**2), (x, 0, 1)) == sp.pi / 4)
check("9.12b", sp.integrate(sp.asin(x) / sp.sqrt(1 - x**2), (x, 0, 1)) == sp.pi**2 / 8)

# 9.14: f(x) = cbrt(x^3 - 3x^2)
f914p = (x**3 - 3 * x**2) ** sp.Rational(1, 3)
df914_claim = (x - 2) / (x ** sp.Rational(1, 3) * (x - 3) ** sp.Rational(2, 3))
d2f914_claim = -2 / (x ** sp.Rational(4, 3) * (x - 3) ** sp.Rational(5, 3))
# verify numerically on x > 3, 0 < x < 3, x < 0 using real cube root
def cbrt_real(v):
    return math.copysign(abs(v) ** (1.0 / 3.0), v)
def f914_num(v):
    return cbrt_real(v**3 - 3 * v**2)
ok914 = True
for xv in [-2.0, -0.5, 0.5, 1.5, 2.0, 2.5, 3.5, 5.0]:
    eps = 1e-6
    df_num = (f914_num(xv + eps) - f914_num(xv - eps)) / (2 * eps)
    df_th = (xv - 2.0) / (cbrt_real(xv) * cbrt_real((xv - 3.0) ** 2))
    if abs(df_num - df_th) > 1e-4:
        ok914 = False
    d2_num = (f914_num(xv + eps) - 2 * f914_num(xv) + f914_num(xv - eps)) / (eps**2)
    d2_th = -2.0 / (cbrt_real(xv**4) * cbrt_real((xv - 3.0) ** 5))
    if abs(d2_num - d2_th) > 1e-3:
        ok914 = False
check("9.14 f' & f'' on all branches", ok914)
check("9.14 oblique asymp", sp.limit(f914p - x, x, sp.oo) == -1 and abs(f914_num(-1e5) - (-1e5 - 1)) < 1e-4)

# ============================================================================
# LIVELLO 10 — GEMELLI DA 30 E LODE
# ============================================================================
# 10.1 Lode: x^2 log(x) -> 0 at 0+, negative at 1/2
check("10.1 Lode", sp.limit(x**2 * sp.log(x), x, 0, "+") == 0 and float((x**2 * sp.log(x)).subs(x, sp.Rational(1, 2))) < 0)

# 10.2 Lode: |D atan(2x)| <= 2
check("10.2 Lode", sp.simplify(sp.diff(sp.atan(2 * x), x) - 2 / (1 + 4 * x**2)) == 0)

# 10.7a,b: 1/sqrt(x)
check("10.7a", sp.simplify(sp.diff(1 / sp.sqrt(x), x) + 1 / (2 * x ** sp.Rational(3, 2))) == 0)
check("10.7b", (1 / sp.sqrt(x)).subs(x, 4) == sp.Rational(1, 2))

# 10.9: (log(1+x^2) - a*sin^2(x))/x^4
check("10.9 a=1", sp.limit((sp.log(1 + x**2) - sp.sin(x) ** 2) / x**4, x, 0) == sp.Rational(-1, 6))
check("10.9 a=0", sp.limit(sp.log(1 + x**2) / x**4, x, 0) == sp.oo)
check("10.9 a=2", sp.limit((sp.log(1 + x**2) - 2 * sp.sin(x) ** 2) / x**4, x, 0) == -sp.oo)

# 10.10: piecewise continuity (a,b) in {(2,1), (-4,-2)}
for aa, bb in [(2, 1), (-4, -2)]:
    lim_l = sp.limit((sp.exp(aa * x) - 1) / sp.sin(2 * x), x, 0, "-")
    lim_r = sp.limit(sp.log(1 + 2 * x) / x - bb**2, x, 0, "+")
    check(f"10.10 ({aa},{bb})", lim_l == bb and lim_r == bb)

# 10.11: sum a^n (n!)^2 / (2n)!
u1011 = sp.Abs(a) ** n * sp.factorial(n) ** 2 / sp.factorial(2 * n)
check("10.11 ratio", sp.limit(sp.simplify(u1011.subs(n, n + 1) / u1011), n, sp.oo) == sp.Abs(a) / 4)
# Lode: u_n < 2*sqrt(2n-1) and c_n = u_n/n strictly decreasing and -> 0
ok1011 = True
prev_c = None
for m in range(1, 40):
    um = (4**m) * (math.factorial(m) ** 2) / math.factorial(2 * m)
    cm = um / m
    if m >= 2 and not (um < 2.0 * math.sqrt(2 * m - 1)):
        ok1011 = False
    if prev_c is not None and not (cm < prev_c):
        ok1011 = False
    prev_c = cm
check("10.11 Lode bound & decreasing", ok1011)

# 10.12: domain of log((2e^x-1)/(3-e^x)) + sqrt(1-x^2) = (-log 2, 1]
d1012 = sp.solveset((2 * sp.exp(x) - 1) / (3 - sp.exp(x)) > 0, x, sp.S.Reals) & sp.solveset(1 - x**2 >= 0, x, sp.S.Reals)
check("10.12a domain", d1012 == sp.Interval.Lopen(-sp.log(2), 1))
check("10.12b inf/sup", sp.sqrt(2 - sp.Rational(3, 2)) == 1 / sp.sqrt(2) and sp.limit(sp.sqrt(2 - 3 / (n + 2)), n, sp.oo) == sp.sqrt(2))

# 10.13: definite + improper integral
check("10.13a", sp.simplify(sp.integrate(x * sp.exp(sp.sqrt(x)), (x, 0, 1)) - (12 - 4 * sp.E)) == 0)
check("10.13b al=2", sp.integrate(sp.log(x) / x**2, (x, 1, sp.oo)) == 1)
check("10.13b al=3", sp.integrate(sp.log(x) / x**3, (x, 1, sp.oo)) == sp.Rational(1, 4))

# 10.14: f(x) = x + log(x^2 + 1)
f1014 = x + sp.log(x**2 + 1)
check("10.14 f'", sp.simplify(sp.diff(f1014, x) - (x + 1) ** 2 / (x**2 + 1)) == 0)
check("10.14 f''", sp.simplify(sp.diff(f1014, x, 2) - 2 * (1 - x**2) / (x**2 + 1) ** 2) == 0)
check("10.14 tang at 1", sp.simplify(f1014.subs(x, 1) + sp.diff(f1014, x).subs(x, 1) * (x - 1) - (2 * x - 1 + sp.log(2))) == 0)

# 10.15: f(x) = x e^(-1/x)
f1015 = x * sp.exp(-1 / x)
check("10.15 f'", sp.simplify(sp.diff(f1015, x) - (x + 1) * sp.exp(-1 / x) / x) == 0)
check("10.15 f''", sp.simplify(sp.diff(f1015, x, 2) - sp.exp(-1 / x) / x**3) == 0)
check("10.15 asymp", sp.limit(f1015 - (x - 1), x, sp.oo) == 0 and sp.limit(f1015 - (x - 1), x, -sp.oo) == 0)
check("10.15 Lode 0+", sp.limit(f1015, x, 0, "+") == 0 and sp.limit(f1015 / x, x, 0, "+") == 0)

# 10.16: f(x) = x - 2*atan(x)
f1016 = x - 2 * sp.atan(x)
check("10.16 f'", sp.simplify(sp.diff(f1016, x) - (x**2 - 1) / (1 + x**2)) == 0)
check("10.16 f''", sp.simplify(sp.diff(f1016, x, 2) - 4 * x / (1 + x**2) ** 2) == 0)
check("10.16 asymp", sp.limit(f1016 - (x - sp.pi), x, sp.oo) == 0 and sp.limit(f1016 - (x + sp.pi), x, -sp.oo) == 0)
check("10.16 Lode zero in (2,3)", float(f1016.subs(x, 2)) < 0 < float(f1016.subs(x, 3)))

# ============================================================================
# VERIFICA CONTROESEMPI TEORICI (tutti i livelli)
# ============================================================================
# 2.9 counterexamples: a_n*b_n, a_n+b_n, a_n^b_n
check("2.9 ce1", sp.limit(n * (1 / n), n, sp.oo) == 1)
check("2.9 ce3", sp.limit(2 * n - n, n, sp.oo) == sp.oo)
check("2.9 ce4", sp.limit((1 + 1 / n) ** n, n, sp.oo) == sp.E)
# 3.5c counterexample: x^2 < |x| on (-1,1)\{0} but same limit 0
check("3.5c ce", sp.limit(x**2, x, 0) == 0 == sp.limit(sp.Abs(x), x, 0) and (0.5**2 < abs(0.5)))
# 5.1 Lode counterexamples
check("5.1 ce3", sp.diff((x - 2) ** 3, x).subs(x, 2) == 0 and (1 - 2) ** 3 < 0 < (3 - 2) ** 3)
# 5.9 Lode Weierstrass counterexamples
check("5.9 ce2", sp.limit(sp.exp(-x), x, sp.oo) == 0 and float(sp.exp(-100)) > 0)
# 6.3 Lode substitution counterexamples
check("6.3 ce1", sp.limit((sp.sin(x) - x) / x**3, x, 0) == sp.Rational(-1, 6))
check("6.3 ce2", sp.limit(sp.exp(x + 1) / sp.exp(x), x, sp.oo) == sp.E)
# 6.5 Lode root/ratio = 1 counterexamples
check("6.5 ce root", sp.limit((1 / n) ** (1 / n), n, sp.oo) == 1 and sp.limit((1 / n**2) ** (1 / n), n, sp.oo) == 1)
# 6.9 Lode recurrence counterexample f(x) = -2x
check("6.9 ce", (-2 * x).subs(x, 0) == 0 and (-2) ** 10 == 1024 and (-2) ** 11 == -2048)
# 7.5 Lode sqrt(x) not Lipschitz, x^2 and 1/x not unif cont
check("7.5 ce sqrt", sp.limit(sp.sqrt(x) / x, x, 0, "+") == sp.oo)
check("7.5 ce x^2", sp.limit((n + 1 / n) ** 2 - n**2, n, sp.oo) == 2)
# 7.11 Lode non-interval primitives of 1/x
check("7.11 ce", sp.simplify(sp.diff(sp.log(x) + 1, x) - 1 / x) == 0 and sp.simplify(sp.diff(sp.log(-x) - 1, x) - 1 / x) == 0)
# 8.3 Lode convexity inequalities
check("8.3 ce exp", all(math.exp(v) >= 1 + v - 1e-15 for v in [-3, -1, -0.1, 0, 0.1, 1, 3]))
check("8.3 ce log", all(math.log(1 + v) <= v + 1e-15 for v in [-0.9, -0.5, 0, 0.5, 2, 10]))
# 9.7 Lode Cesaro converse counterexample f(t)=cos(t)
check("9.7 ce", sp.limit(sp.integrate(sp.cos(t), (t, 0, x)) / x, x, sp.oo) == 0)
# 9.9b triangle areas sum to 1/2
check("9.9b sum", sp.summation(1 / sp.Integer(2) ** (n + 1), (n, 1, sp.oo)) == sp.Rational(1, 2))
# 10.4 Lode ratio = 1 counterexamples
check("10.4 ce", sp.limit(((n / (n + 1)) ** sp.Rational(3, 2)), n, sp.oo) == 1 and sp.limit(sp.sqrt(n / (n + 1)), n, sp.oo) == 1)
# 10.7c counterexamples: -2*exp(-x) and -exp(-x)
check("10.7c ce", all(-2 * math.exp(-v) < 0 and -math.exp(-v) < 0 for v in [0, 1, 10, 100]))

# ============================================================================
# AUDIT FORMALE E CONFORMITA' SUI SORGENTI LATEX
# ============================================================================
ex_files = ["livelli_0_2.tex", "livelli_3_5.tex", "livelli_6_8.tex", "livelli_9_10.tex"]
sol_files = ["soluzioni_0_2.tex", "soluzioni_3_5.tex", "soluzioni_6_8.tex", "soluzioni_9_10.tex"]

all_ex_text = "\n".join(open(os.path.join(BASE_DIR, f), encoding="utf-8").read() for f in ex_files)
all_sol_text = "\n".join(open(os.path.join(BASE_DIR, f), encoding="utf-8").read() for f in sol_files)
mappa_text = open(os.path.join(BASE_DIR, "stima_e_mappa.tex"), encoding="utf-8").read()


def parse_cmd_args(text, cmd, n_args):
    """Brace-aware parser for \\cmd{arg1}{arg2}...{argN}."""
    results = []
    pos = 0
    needle = f"\\{cmd}{{"
    while True:
        idx = text.find(needle, pos)
        if idx == -1:
            break
        cur = idx + len(cmd) + 1
        args = []
        ok = True
        for _ in range(n_args):
            while cur < len(text) and text[cur].isspace():
                cur += 1
            if cur >= len(text) or text[cur] != "{":
                ok = False
                break
            depth = 0
            start = cur + 1
            while cur < len(text):
                if text[cur] == "{":
                    depth += 1
                elif text[cur] == "}":
                    depth -= 1
                    if depth == 0:
                        args.append(text[start:cur])
                        cur += 1
                        break
                cur += 1
        if ok and len(args) == n_args:
            results.append(tuple(args))
        pos = cur
    return results


# 1. Exact counts (brace-aware!)
ex_matches = parse_cmd_args(all_ex_text, "esercizio", 5)
sol_matches = parse_cmd_args(all_sol_text, "soluzione", 2)
lode_matches = re.findall(r"\\lodeitem\{", all_ex_text)
sol_lode_matches = re.findall(r"\\sollode", all_sol_text)

n_total = len(ex_matches)
n_T = sum(1 for m in ex_matches if m[2] == "T")
n_P = sum(1 for m in ex_matches if m[2] == "P")
ex_ids = [m[0] for m in ex_matches]
sol_ids = [m[0] for m in sol_matches]

check("Audit total exercises = 154", n_total == 154, f"got {n_total}")
check("Audit exact 50/50 Teoria/Pratica", n_T == 77 and n_P == 77, f"T={n_T}, P={n_P}")
check("Audit 1-to-1 exercise/solution IDs", ex_ids == sol_ids and len(set(ex_ids)) == 154, f"ex={len(ex_ids)}, sol={len(sol_ids)}")
check("Audit Lode count = 50 in ex & sol", len(lode_matches) == 50 and len(sol_lode_matches) == 50, f"ex_lode={len(lode_matches)}, sol_lode={len(sol_lode_matches)}")

# Per-level checks
expected_per_level = {
    0: (6, 6, 0), 1: (7, 7, 0), 2: (7, 7, 0), 3: (7, 7, 0), 4: (7, 7, 0),
    5: (7, 7, 5), 6: (7, 7, 7), 7: (7, 7, 8), 8: (7, 7, 8), 9: (7, 7, 10), 10: (8, 8, 12),
}
for lv, (eT, eP, eL) in expected_per_level.items():
    lv_T = sum(1 for m in ex_matches if m[0].startswith(f"{lv}.") and m[2] == "T")
    lv_P = sum(1 for m in ex_matches if m[0].startswith(f"{lv}.") and m[2] == "P")
    lv_block = re.split(rf"\\levelheader\{{{lv}\}}", all_ex_text)[1]
    lv_block = re.split(r"\\levelheader\{", lv_block)[0]
    lv_L = len(re.findall(r"\\lodeitem\{", lv_block))
    check(f"Audit Level {lv} ({eT}T/{eP}P/{eL}L)", (lv_T, lv_P, lv_L) == (eT, eP, eL), f"got {lv_T}T/{lv_P}P/{lv_L}L")

# 2. ZERO De l'Hopital used in solutions (exclude 5.13 theory statement & explicit "senza De l'Hôpital" prohibitions)
sol_without_513 = re.sub(r"\\soluzione\{5\.13\}.*?\\soluzione\{5\.14\}", "", all_sol_text, flags=re.S)
sol_cleaned = re.sub(r"senza\s+(?:usare\s+)?(?:la\s+regola\s+di\s+)?De\s+l'H[oô]pital", "", sol_without_513, flags=re.I)
hopital_hits = re.findall(r"h[oô]pital", sol_cleaned, flags=re.I)
check("Audit ZERO De l'Hopital used in solutions", len(hopital_hits) == 0, f"found {hopital_hits}")

# 3. ZERO hints/suggerimenti in exercise statements (exclude "senza indizi" meta-statement in Level 10 concettobox)
ex_no_concetto = re.sub(r"\\begin\{concettobox\}.*?\\end\{concettobox\}", "", all_ex_text, flags=re.S)
hint_hits = re.findall(r"suggeriment|indizi|hint|usa per parti|usa il criterio|studia la monotonia|applicare il criterio", ex_no_concetto, flags=re.I)
check("Audit ZERO hints in exercise statements", len(hint_hits) == 0, f"found {hint_hits}")

# 4. Docente notation compliance (no \sin, \tan, \arctan, \arcsin in math)
for fname in ex_files + sol_files + ["formulario.tex", "stima_e_mappa.tex"]:
    txt = open(os.path.join(BASE_DIR, fname), encoding="utf-8").read()
    txt_no_pgf = re.sub(r"\\begin\{axis\}.*?\\end\{axis\}", "", txt, flags=re.S)
    bad_trig = re.findall(r"\\(sin|tan|arctan|arcsin|sinh|tanh)\b", txt_no_pgf)
    check(f"Audit Italian trig notation in {fname}", len(bad_trig) == 0, f"found {bad_trig}")

# 5. Coverage table IDs all exist and cover 38 + 21 + 16
ex_id_set = set(ex_ids)
mappa_tables = mappa_text.split("2. Mappa")[1]
mappa_tables_clean = re.sub(r"\\renewcommand\{\\arraystretch\}\{[^}]+\}", "", mappa_tables)
referenced_ids = re.findall(r"\b(\d{1,2}\.\d{1,2})\b", mappa_tables_clean)
invalid_refs = [rid for rid in referenced_ids if rid not in ex_id_set]
check("Audit all IDs in Mappa/Coverage exist", len(invalid_refs) == 0, f"invalid: {invalid_refs}")

# Check all 38 numbered rows in Table A, 21 in L1, 16 in L2
tab_a = mappa_text.split("A) Definizioni")[1].split("B) Lista 1")[0]
nums_a = [int(x) for x in re.findall(r"^(\d{1,2})\s*&", tab_a, flags=re.M)]
check("Audit Coverage Table A has 1..38", nums_a == list(range(1, 39)), f"got {len(nums_a)} items")

tab_bc = mappa_text.split("B) Lista 1")[1]
nums_l1 = [int(x) for x in re.findall(r"^(\d{1,2})\s*&", tab_bc, flags=re.M)]
nums_l2 = [int(x) for x in re.findall(r"\|\s*(\d{1,2})\s*&", tab_bc)]
# Notice in Tabularx row, separator is '&' not '|' in body! Let's parse columns properly:
l1_found, l2_found = [], []
for line in tab_bc.splitlines():
    if "&" in line and not line.strip().startswith("\\textbf") and not line.strip().startswith("%"):
        cols = [c.strip() for c in line.split("&")]
        if len(cols) >= 4 and cols[0].isdigit():
            l1_found.append(int(cols[0]))
        if len(cols) >= 6 and cols[3].isdigit():
            l2_found.append(int(cols[3]))
check("Audit Coverage Lista 1 has 1..21", l1_found == list(range(1, 22)), f"got {l1_found}")
check("Audit Coverage Lista 2 has 1..16", l2_found == list(range(1, 17)), f"got {l2_found}")

# 6. Zero complex numbers exercises
complex_hits = re.findall(r"\\mathbb\{C\}|immaginari|coniugat", all_ex_text + all_sol_text, flags=re.I)
check("Audit ZERO out-of-syllabus complex numbers", len(complex_hits) == 0, f"found {complex_hits}")

print("=" * 68)
print(f"VERIFICA COMPLETATA: {passed}/{passed + failed} SUPERATE ({failed} fallite)")
print(f"Esercizi: {n_total} ({n_T} Teoria = {100*n_T/n_total:.1f}%, {n_P} Pratica = {100*n_P/n_total:.1f}%), Opzionali Lode: {len(lode_matches)}")
print("=" * 68)
if failed > 0:
    sys.exit(1)
