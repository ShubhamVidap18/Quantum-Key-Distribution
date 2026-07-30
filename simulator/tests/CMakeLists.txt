add_executable(
    QuantumMathTests
    test_quantum_math.cpp
)

target_link_libraries(
    QuantumMathTests
    PRIVATE
    QuantumMath
    GTest::gtest_main
)

include(GoogleTest)

gtest_discover_tests(
    QuantumMathTests
)
