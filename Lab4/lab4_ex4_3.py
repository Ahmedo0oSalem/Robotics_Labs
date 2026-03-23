import numpy as np

# ── Dependencies ──────────────────────────────────────────────────────────────
def VecToso3(omg):
    return np.array([[ 0,       -omg[2],  omg[1]],
                     [ omg[2],   0,      -omg[0]],
                     [-omg[1],   omg[0],  0     ]])

def so3ToVec(so3mat):
    return np.array([so3mat[2,1], so3mat[0,2], so3mat[1,0]])

def MatrixExp3(so3mat):
    omgtheta = so3ToVec(so3mat)
    theta = np.linalg.norm(omgtheta)
    if theta < 1e-9:
        return np.eye(3)
    omghat = so3mat / theta
    return (np.eye(3)
            + np.sin(theta) * omghat
            + (1 - np.cos(theta)) * omghat @ omghat)

# ── Exercise 4.3 ─────────────────────────────────────────────────────────────

def VecTose3(V):
    """Convert 6-vector V=[ω(3), v(3)] to 4×4 se(3) twist matrix."""
    return np.r_[np.c_[VecToso3(V[:3]), V[3:]], [[0, 0, 0, 0]]]

def se3ToVec(se3mat):
    """Extract 6-vector from 4×4 se(3) twist matrix."""
    return np.r_[so3ToVec(se3mat[:3, :3]), se3mat[:3, 3]]

def MatrixExp6(se3mat):
    """Matrix exponential of se(3) → SE(3) transform."""
    se3mat = np.array(se3mat)
    omgtheta = so3ToVec(se3mat[:3, :3])
    theta = np.linalg.norm(omgtheta)
    if theta < 1e-9:
        return np.r_[np.c_[np.eye(3), se3mat[:3, 3]], [[0, 0, 0, 1]]]
    omghat = se3mat[:3, :3] / theta
    R = MatrixExp3(se3mat[:3, :3])
    G = (np.eye(3) * theta
         + (1 - np.cos(theta)) * omghat
         + (theta - np.sin(theta)) * omghat @ omghat)
    return np.r_[np.c_[R, G @ (se3mat[:3, 3] / theta)], [[0, 0, 0, 1]]]

# Round-trip test
V_test    = np.array([0.0, 0.0, 1.0, 1.0, 0.0, 0.0])
V_recovered = se3ToVec(VecTose3(V_test))
print('Original V:   ', V_test)
print('Round-trip V: ', V_recovered)
print('Match:', np.allclose(V_test, V_recovered))

# Pre-lab Q18: twist matrix for ω=[0,0,1], v=[1,0,0]
print('\nPre-lab Q18 — VecTose3([0,0,1, 1,0,0]) =\n',
      VecTose3(np.array([0.0, 0.0, 1.0, 1.0, 0.0, 0.0])))
