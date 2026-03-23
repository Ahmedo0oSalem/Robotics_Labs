import numpy as np

def VecToso3(omg):
    return np.array([[ 0,       -omg[2],  omg[1]],
                     [ omg[2],   0,      -omg[0]],
                     [-omg[1],   omg[0],  0     ]])

def so3ToVec(so3mat):
    return np.array([so3mat[2,1], so3mat[0,2], so3mat[1,0]])

# Round-trip test
w = np.array([1.0, 2.0, 3.0])
print('Original w:     ', w)
print('Round-trip test:', so3ToVec(VecToso3(w)))

# Expected result from lab manual
print('\nVecToso3([0,0,1]) =\n', VecToso3(np.array([0, 0, 1.0])))
