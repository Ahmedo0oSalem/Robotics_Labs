#include <iostream>
#include <Eigen/Dense>
#include <cmath>
using namespace Eigen;

Matrix3d VecToso3(const Vector3d& omg) {
    Matrix3d m;
    m <<      0, -omg(2),  omg(1),
         omg(2),       0, -omg(0),
        -omg(1),  omg(0),       0;
    return m;
}

Matrix3d RotZ(double t) {
    double c = cos(t), s = sin(t);
    Matrix3d R;
    R << c, -s, 0,
         s,  c, 0,
         0,  0, 1;
    return R;
}

Matrix4d RpToTrans(const Matrix3d& R, const Vector3d& p) {
    Matrix4d T = Matrix4d::Identity();
    T.block<3,3>(0,0) = R;
    T.block<3,1>(0,3) = p;
    return T;
}

Matrix<double,6,6> Adjoint(const Matrix4d& T) {
    Matrix3d R = T.block<3,3>(0,0);
    Vector3d p = T.block<3,1>(0,3);
    Matrix<double,6,6> AdT = Matrix<double,6,6>::Zero();
    AdT.block<3,3>(0,0) = R;
    AdT.block<3,3>(3,3) = R;
    AdT.block<3,3>(3,0) = VecToso3(p) * R;
    return AdT;
}

int main() {
    const double pi = M_PI;

    // Expected result: Adjoint(I4) = I6
    std::cout << "Adjoint(eye(4)) =\n"
              << Adjoint(Matrix4d::Identity()) << "\n\n";

    // Transform body twist V_b → space twist V_s
    Matrix4d T_sb = RpToTrans(RotZ(pi/4), Vector3d(1, 0, 0));
    Matrix<double,6,1> V_b;
    V_b << 0, 0, 1, 0.5, 0, 0;

    Matrix<double,6,1> V_s = Adjoint(T_sb) * V_b;

    std::cout << "T_sb =\n" << T_sb << "\n\n";
    std::cout << "V_b = " << V_b.transpose() << "\n";
    std::cout << "V_s = Adjoint(T_sb) * V_b = " << V_s.transpose() << std::endl;

    return 0;
}

// Compile: g++ -I /usr/include/eigen3 ex4_5.cpp -o ex4_5
