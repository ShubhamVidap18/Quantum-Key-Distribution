#pragma once

class QuantumMath
{
public:

    static double poissonProbability(
        double mu,
        int n
    );

    static double binaryEntropy(
        double x
    );

    static double secretKeyRate(
        double q,
        double Qmu,
        double f,
        double Emu,
        double Q1,
        double e1
    );
};
