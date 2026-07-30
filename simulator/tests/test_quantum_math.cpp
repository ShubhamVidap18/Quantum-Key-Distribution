#include <gtest/gtest.h>

#include "quantum_math.hpp"

TEST(PoissonTest, ZeroPhoton)
{
    EXPECT_NEAR(
        QuantumMath::poissonProbability(
            0.5,
            0
        ),
        0.6065306597,
        1e-6
    );
}

TEST(PoissonTest, OnePhoton)
{
    EXPECT_NEAR(
        QuantumMath::poissonProbability(
            0.5,
            1
        ),
        0.3032653298,
        1e-6
    );
}

TEST(BinaryEntropyTest, HalfProbability)
{
    EXPECT_NEAR(
        QuantumMath::binaryEntropy(
            0.5
        ),
        1.0,
        1e-6
    );
}

TEST(SecretKeyRateTest, PositiveKey)
{
    double rate =
        QuantumMath::secretKeyRate(
            0.5,
            0.02,
            1.16,
            0.02,
            0.015,
            0.01
        );

    EXPECT_GT(rate, 0.0);
}
