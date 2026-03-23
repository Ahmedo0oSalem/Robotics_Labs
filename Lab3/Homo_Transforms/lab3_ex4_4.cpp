#include <iostream>
#include <Eigen/Dense>
#include <cmath>
using namespace Eigen;

// ── Reuse rotation functions from ex4_2 ───────────────────────────────────────
Matrix3d RotZ(double t) {
    double c = cos(t), s = sin(t);
    Matrix3d R;
    R << c, -s, 0,
         s,  c, 0,
         0,  0, 1;
    return R;
}

Matrix3d RotX(double t) {
    double c = cos(t), s = sin(t);
    Matrix3d R;
    R << 1, 0,  0,
         0, c, -s,
         0, s,  c;
    return R;
}

Matrix4d RpToTrans(const Matrix3d& R, const Vector3d& p) {
    Matrix4d T = Matrix4d::Identity();
    T.block<3,3>(0,0) = R;
    T.block<3,1>(0,3) = p;
    return T;
}

Matrix4d TransInv(const Matrix4d& T) {
    Matrix3d R = T.block<3,3>(0,0);
    Vector3d p = T.block<3,1>(0,3);
    return RpToTrans(R.transpose(), -R.transpose() * p);
}

int main() {
    const double pi = M_PI;

    Matrix4d T1  = RpToTrans(RotZ(pi/4), Vector3d(1, 0, 0));
    Matrix4d T2  = RpToTrans(RotX(pi/6), Vector3d(0, 1, 0));
    Matrix4d T12 = T1 * T2;

    std::cout << "T1 =\n"  << T1  << "\n\n";
    std::cout << "T2 =\n"  << T2  << "\n\n";
    std::cout << "T12 =\n" << T12 << "\n\n";

    Matrix4d identity_check = T12 * TransInv(T12);
    std::cout << "T12 @ TransInv(T12) (should be Identity):\n"
              << identity_check << std::endl;

    return 0;
}

// Compile: g++ -I /usr/include/eigen3 ex4_4.cpp -o ex4_4
