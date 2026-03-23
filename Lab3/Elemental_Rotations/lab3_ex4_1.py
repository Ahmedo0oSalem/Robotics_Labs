import numpy as np

def RotX(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[1, 0,  0],
                     [0, c, -s],
                     [0, s,  c]])

def RotY(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[ c, 0, s],
                     [ 0, 1, 0],
                     [-s, 0, c]])

def RotZ(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c, -s, 0],
                     [s,  c, 0],
                     [0,  0, 1]])

def verify_SO3(R, name):
    print(f'--- {name} ---')
    print('R^T R:\n', np.round(R.T @ R, 8))
    print('det(R):', np.round(np.linalg.det(R), 8))
    print()

angles = [30, 90, 150]
rot_funcs = [("RotX", RotX), ("RotY", RotY), ("RotZ", RotZ)]

for deg in angles:
    theta = np.deg2rad(deg)
    for fname, func in rot_funcs:
        verify_SO3(func(theta), f"{fname}({deg}°)")
