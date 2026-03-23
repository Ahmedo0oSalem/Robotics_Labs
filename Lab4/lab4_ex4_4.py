import numpy as np

# ── Dependencies ──────────────────────────────────────────────────────────────
def VecToso3(omg):
    return np.array([[ 0,       -omg[2],  omg[1]],
                     [ omg[2],   0,      -omg[0]],
                     [-omg[1],   omg[0],  0     ]])

def RotZ(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c,-s,0],[s,c,0],[0,0,1]])

def RpToTrans(R, p):
    T = np.eye(4); T[:3,:3] = R; T[:3,3] = p; return T

# ── Exercise 4.4 ─────────────────────────────────────────────────────────────

def Adjoint(T):
    """
    6×6 Adjoint matrix of T ∈ SE(3).
    Transforms body twist to space twist: V_s = Ad(T_sb) @ V_b
    Structure: [[R, 0], [[p]R, R]]
    """
    R = T[:3, :3]
    p = T[:3, 3]
    return np.r_[np.c_[R,               np.zeros((3, 3))],
                 np.c_[VecToso3(p) @ R, R              ]]

# Expected result: Adjoint(I) = I_6
print('Adjoint(eye(4)) =\n', np.round(Adjoint(np.eye(4)), 6))

# Transform body twist V_b → space twist V_s
T_sb = RpToTrans(RotZ(np.pi/4), np.array([1, 0, 0]))
V_b  = np.array([0, 0, 1, 0.5, 0, 0])
V_s  = Adjoint(T_sb) @ V_b

print('\nT_sb =\n', np.round(T_sb, 6))
print('V_b (body twist) =', V_b)
print('V_s = Adjoint(T_sb) @ V_b =', np.round(V_s, 6))
