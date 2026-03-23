import numpy as np
from Lab3.Elemental_Rotations.lab3_ex4_1 import RotX, RotY, RotZ

def RpToTrans(R, p):
    T = np.eye(4)
    T[:3, :3] = R
    T[:3, 3]  = p
    return T

def TransInv(T):
    R = T[:3, :3]
    p = T[:3, 3]
    return RpToTrans(R.T, -R.T @ p)

T1  = RpToTrans(RotZ(np.pi/4), np.array([1, 0, 0]))
T2  = RpToTrans(RotX(np.pi/6), np.array([0, 1, 0]))
T12 = T1 @ T2

identity_check = T12 @ TransInv(T12)
print('T1 =\n', np.round(T1, 6))
print('T2 =\n', np.round(T2, 6))
print('T12 = T1 @ T2 =\n', np.round(T12, 6))
print('T12 @ T12_inv =\n', np.round(identity_check, 6))

# Expected result verification (from lab manual)
T_test = RpToTrans(RotZ(np.pi/2), np.array([1, 0, 0]))
print('\n--- Expected Result Verification ---')
print('RotZ(pi/2):\n', np.round(T_test[:3,:3], 6))
print('det =', np.round(np.linalg.det(T_test[:3,:3]), 6))
print('TransInv(RpToTrans(RotZ(pi/2), [1,0,0])):\n', np.round(TransInv(T_test), 6))
