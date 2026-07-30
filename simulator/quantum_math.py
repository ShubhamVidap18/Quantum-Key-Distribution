import math


class QuantumMath:
    """
    Mathematical helper functions for
    Decoy-State BB84 Quantum Key Distribution.
    """

    @staticmethod
    def poisson_probability(mu: float, n: int) -> float:
        """
        P(n|μ) = e^(-μ) * μ^n / n!

        Probability that a weak coherent pulse
        contains exactly n photons.
        """

        return math.exp(-mu) * (mu ** n) / math.factorial(n)

    @staticmethod
    def photon_number_distribution(mu: float, max_photons: int = 10):
        """
        Compute photon number probabilities
        from n = 0 to max_photons.
        """

        distribution = {}

        for n in range(max_photons + 1):
            distribution[n] = QuantumMath.poisson_probability(mu, n)

        return distribution

    @staticmethod
    def lower_bound_single_photon_yield(
        Q_mu,
        Q_nu,
        mu,
        nu,
        Y0,
    ):
        """
        Approximate lower bound of
        single photon yield (Y1).

        Decoy-State BB84 approximation.
        """

        numerator = (
            mu
            / (mu * nu - nu ** 2)
        ) * (
            Q_nu * math.exp(nu)
            - Q_mu * math.exp(mu) * (nu ** 2 / mu ** 2)
            - ((mu ** 2 - nu ** 2) / mu ** 2) * Y0
        )

        return max(numerator, 0.0)

    @staticmethod
    def upper_bound_single_photon_error(
        E_nu,
        Q_nu,
        nu,
        Y1,
        Y0,
    ):
        """
        Upper bound on
        single-photon error rate.
        """

        if Y1 == 0:
            return 0

        numerator = (
            E_nu * Q_nu * math.exp(nu)
            - 0.5 * Y0
        )

        denominator = nu * Y1

        return numerator / denominator

    @staticmethod
    def binary_entropy(x):
        """
        Binary Shannon entropy.
        """

        if x <= 0 or x >= 1:
            return 0

        return (
            -x * math.log2(x)
            - (1 - x) * math.log2(1 - x)
        )

    @staticmethod
    def secret_key_rate(
        q,
        Q_mu,
        f,
        E_mu,
        Q1,
        e1,
    ):
        """
        Secret key rate

        R = q[
                -Qμ f(Eμ) H2(Eμ)
                +Q1(1-H2(e1))
             ]
        """

        return q * (
            -Q_mu
            * f
            * QuantumMath.binary_entropy(E_mu)
            + Q1
            * (
                1
                - QuantumMath.binary_entropy(e1)
            )
        )
