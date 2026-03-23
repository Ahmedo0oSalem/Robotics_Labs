#include <iostream>
#include <Eigen/Dense>
#include <cmath>
using namespace Eigen;

Matrix3d RotX(double t) {
    double c = cos(t), s = sin(t);
    Matrix3d R;
    R << 1, 0,  0,
         0, c, -s,
         0, s,  c;
    return R;
}

Matrix3d RotY(double t) {
    double c = cos(t), s = sin(t);
    Matrix3d R;
    R <<  c, 0, s,
          0, 1, 0,
         -s, 0, c;
    return R;
}

Matrix3d RotZ(double t) {
    double c = cos(t), s = sin(t);
    Matrix3d R;
    R << c, -s, 0,
         s,  c, 0,
         0,  0, 1;
    return R;
}

void verifySO3(const Matrix3d& R, const std::string& name) {
    std::cout << "--- " << name << " ---" << std::endl;
    std::cout << "R^T R:\n" << R.transpose() * R << std::endl;
    std::cout << "det(R): " << R.determinant() << std::endl << std::endl;
}

int main() {
    double angles[] = {30.0, 90.0, 150.0};
    const double pi = M_PI;

    for (double deg : angles) {
        double theta = deg * pi / 180.0;
        verifySO3(RotX(theta), "RotX(" + std::to_string((int)deg) + "deg)");
        verifySO3(RotY(theta), "RotY(" + std::to_string((int)deg) + "deg)");
        verifySO3(RotZ(theta), "RotZ(" + std::to_string((int)deg) + "deg)");
    }
    return 0;
}

// Compile: g++ -I /usr/include/eigen3 ex4_2.cpp -o ex4_2
