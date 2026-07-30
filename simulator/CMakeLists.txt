cmake_minimum_required(VERSION 3.20)

project(
    BB84Engine
    VERSION 1.0
    DESCRIPTION "BB84 Quantum Key Distribution Engine"
    LANGUAGES CXX
)

# ---------------------------------------------------------
# C++ Standard
# ---------------------------------------------------------

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# ---------------------------------------------------------
# Include Directories
# ---------------------------------------------------------

include_directories(include)

# ---------------------------------------------------------
# Library
# ---------------------------------------------------------

add_library(
    QuantumMath
    src/quantum_math.cpp
)

target_include_directories(
    QuantumMath
    PUBLIC
    include
)

# ---------------------------------------------------------
# Testing
# ---------------------------------------------------------

enable_testing()

find_package(GTest REQUIRED)

add_subdirectory(tests)
