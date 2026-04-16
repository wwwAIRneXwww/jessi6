def ShiftRight3(A, B, C):
    # A->B, B->C, C->A
    return C, A, B

# Sinov
A, B, C = 1, 2, 3
A, B, C = ShiftRight3(A, B, C)
print(f"O'ngga siljish: {A}, {B}, {C}") # 3, 1, 2 chiqadi