// Modernized matrix input/output example
#include <iostream>
#include <array>
#include <limits>
#include <iomanip>

constexpr std::size_t kRows = 3;
constexpr std::size_t kCols = 3;
using Matrix = std::array<std::array<int, kCols>, kRows>;

void PrintMatrix(const Matrix& m) {
    std::cout << "Los valores de la matriz son:\n";
    for (std::size_t i = 0; i < kRows; ++i) {
        for (std::size_t j = 0; j < kCols; ++j) {
            std::cout << std::setw(6) << m[i][j];
        }
        std::cout << '\n';
    }
}

void ReadMatrix(Matrix& m) {
    for (std::size_t i = 0; i < kRows; ++i) {
        for (std::size_t j = 0; j < kCols; ++j) {
            while (true) {
                std::cout << "Ingrese el valor para la posicion [" << (i + 1)
                          << "][" << (j + 1) << "]: ";
                int value;
                if (std::cin >> value) {
                    m[i][j] = value;
                    break;
                }
                // invalid input: clear and prompt again
                std::cin.clear();
                std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
                std::cerr << "Entrada invalida. Por favor ingrese un numero entero.\n";
            }
        }
    }
}

int main() {
    Matrix matrix{};
    std::cout << "Captura de valores a una Matriz " << kRows << "x" << kCols << "\n\n";
    ReadMatrix(matrix);
    PrintMatrix(matrix);
    return 0;
}
