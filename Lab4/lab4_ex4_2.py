import numpy as np

# ── Dependencies ──────────────────────────────────────────────────────────────
def VecToso3(omg):
    return np.array([[ 0,       -omg[2],  omg[1]],
                     [ omg[2],   0,      -omg[0]],
                     [-omg[1],   omg[0],  0     ]])

def so3ToVec(so3mat):
    return np.array([so3mat[2,1], so3mat[0,2], so3mat[1,0]])

def RotZ(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c,-s,0],[s,c,0],[0,0,1]])

# ── Exercise 4.2 ─────────────────────────────────────────────────────────────

def MatrixExp3(so3mat):
    """Rodrigues formula: e^([ω̂]θ) = I + sin(θ)[ω̂] + (1-cos(θ))[ω̂]²"""
    omgtheta = so3ToVec(so3mat)
    theta = np.linalg.norm(omgtheta)
    if theta < 1e-9:
        return np.eye(3)
    omghat = so3mat / theta
    return (np.eye(3)
            + np.sin(theta) * omghat
            + (1 - np.cos(theta)) * omghat @ omghat)

def MatrixLog3(R):
    """Inverse of MatrixExp3: SO(3) → so(3)"""
    acosinput = np.clip((np.trace(R) - 1) / 2.0, -1, 1)
    theta = np.arccos(acosinput)
    if abs(theta) < 1e-9:
        return np.zeros((3, 3))
    return theta / (2 * np.sin(theta)) * (R - R.T)

# Pre-lab Q17: e^([ẑ]·π/2)
omg_hat   = np.array([0.0, 0.0, 1.0])
so3_input = VecToso3(omg_hat) * (np.pi / 2)
R_exp     = MatrixExp3(so3_input)
print('e^([ẑ]·π/2) =\n', np.round(R_exp, 6))
print('Expected RotZ(π/2):\n', np.round(RotZ(np.pi/2), 6))
print('Match:', np.allclose(R_exp, RotZ(np.pi/2), atol=1e-6))

# Round-trip test: Exp(Log(R)) ≈ R
R_test      = RotZ(np.pi / 3)
R_recovered = MatrixExp3(MatrixLog3(R_test))
print('\nExp(Log(RotZ(π/3))) =\n', np.round(R_recovered, 6))
print('Round-trip match:', np.allclose(R_test, R_recovered, atol=1e-9))
