#include "quantum_math.hpp"

#include <cmath>

double QuantumMath::poissonProbability(
    double mu,
    int n
)
{
    return std::exp(-mu)
           * std::pow(mu, n)
           / std::tgamma(n + 1);
}

double QuantumMath::binaryEntropy(
    double x
)
{
    if (x <= 0.0 || x >= 1.0)
        return 0.0;

    return
        -x * std::log2(x)
        - (1.0 - x) * std::log2(1.0 - x);
}

double QuantumMath::secretKeyRate(
    double q,
    double Qmu,
    double f,
    double Emu,
    double Q1,
    double e1
)
{
    return q *
    (
        -Qmu
        * f
        * binaryEntropy(Emu)
        + Q1
        * (
            1.0
            - binaryEntropy(e1)
          )
    );
}
