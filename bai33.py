# Bài 33 :
from sympy import symbols, div, rem

# Định nghĩa các biến và hàm đa thức
x = symbols('x')

def poly_mod(f, g, p=2):
    """Tính phép chia đa thức f cho g và lấy dư theo modulo p."""
    q, r = div(f, g, domain='GF({})'.format(p))
    return rem(r, g, domain='GF({})'.format(p))

def extended_euclid(a, b, g, p=2):
    """Thuật toán Euclide mở rộng để tìm nghịch đảo đa thức."""
    x0, x1 = 1, 0
    y0, y1 = 0, 1

    while b != 0:
        q = div(a, b, domain='GF({})'.format(p))[0]
        a, b = b, poly_mod(a - q*b, g, p)
        x0, x1 = x1, x0 - q*x1
        y0, y1 = y1, y0 - q*y1

    return x0 % g, y0 % g

# Định nghĩa các đa thức
a = x**2 + x + 1
g = x**3 + x + 1

# Tìm nghịch đảo của a modulo g
a_inv, _ = extended_euclid(g, a, g)
print(f"Nghịch đảo của {a} trong GF(2^3) là: {a_inv}")
