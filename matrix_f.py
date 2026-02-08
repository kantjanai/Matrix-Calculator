from fractions import Fraction


def transpose_m(matrix: list[list]) -> list[list]:
    trasp: list[list] = []
    for i in range(len(matrix[0])):
        row_transp: list = []
        for row in matrix:
            row_transp.append(row[i])
        trasp.append(row_transp)
    return trasp


def mult_diagonal(matrix):
    mult: int = 1
    for i in range(len(matrix)):
        mult *= Fraction(matrix[i][i])
    return mult


def partial_pivot(matrix, index):
    for j in range(
        index, len(matrix)
    ):  # If the pivot element is 0, we look for another row to swap with.
        if matrix[j][j] != 0:
            matrix[index], matrix[j] = matrix[j], matrix[index]
            break
    return matrix


def clean_matrix(matrix):
    nueva_matrix = []
    for row in matrix:
        new_row = []
        for element in row:
            new_row.append(
                str(Fraction(element))
            )  # Fraction module used to make the matrix more readable
        nueva_matrix.append(new_row)
    return nueva_matrix


def substract_rows(row1, row2, mult):
    for i in range(len(row1)):
        row1[i] = row1[i] - (row2[i] * mult)


def turn_triangular(matrix):
    sign: int = 1
    for i in range(len(matrix) - 1):
        pivot = matrix[i][i]
        if pivot == 0:
            matrix = partial_pivot(matrix, i)
            sign *= -1
            pivot = matrix[i][i]
            if pivot == 0:  # If the pivot can't be changed, return 0.
                return [[0]]
        for j in range(i + 1, len(matrix)):
            substract_rows(
                matrix[j], matrix[i], Fraction(matrix[j][i], pivot)
            )  # With Fraction i avoid losing accuracy with decimal digits.
    matrix[0][0] *= sign
    return matrix


def get_minor(matrix, col, row):
    minor1 = []
    for i in range(0, len(matrix)):
        if i != row:
            minor1.append(matrix[i][:])
    trasp_minor = transpose_m(minor1)
    del trasp_minor[col]
    return transpose_m(trasp_minor)


def determinante_matrix(matrix: list[list]) -> int:
    determinante = 0
    if len(matrix) == 1:
        return matrix[0][0]
    else:
        for i in range(len(matrix)):
            determinante += (
                pow(-1, i) * matrix[0][i] * determinante_matrix(get_minor(matrix, i, 0))
            )
        return determinante


def adjunta(matrix):
    mat_adjunta = []
    for i in range(len(matrix)):
        row_adj = []
        for j in range(len(matrix)):
            sign = pow(-1, i + j)
            row_adj.append(determinante_matrix(get_minor(matrix, j, i)) * sign)
        mat_adjunta.append(row_adj)
    return transpose_m(mat_adjunta)


def gauss_mat_range(matrix):
    matrix_triangular = turn_triangular(matrix)
    mat_range = 0
    for row in matrix_triangular:
        null: bool = True
        for element in row:
            if Fraction(element) != 0:
                null = False
        if not null:
            mat_range += 1
    return mat_range


def identity_matrix(matrix):
    identity: list = []
    for i in range(len(matrix)):
        row = []
        for j in range(len(matrix)):
            row.append(0)
        identity.append(row)
    for k in range(len(matrix)):
        identity[k][k] += 1
    return identity


def augment_matrix(matrix, add):
    augmented = []
    for i in range(len(matrix)):
        row = []
        for number in matrix[i]:
            row.append(number)
        for number in add[i]:
            row.append(number)
        augmented.append(row)
    return augmented


def get_inverse_from_aug(matrix):
    inverse = []
    for i in range(len(matrix)):
        fila = []
        for j in range(len(matrix), len(matrix[0])):
            fila.append(matrix[i][j])
        inverse.append(fila)
    return inverse


def inverse_gauss_jordan(matrix):
    if determinante_matrix(matrix) == 0:
        raise ValueError("The matrix is not invertible (determinant = 0).")
    if len(matrix) != len(matrix[0]):
        raise ValueError("The matrix is not invertible (not square).")
    augmented_matrix = augment_matrix(matrix, identity_matrix(matrix))
    for inverse_gauss_jordan in range(len(matrix)):
        pivot = augmented_matrix[inverse_gauss_jordan][inverse_gauss_jordan]
        if pivot == 0:
            partial_pivot(augmented_matrix, inverse_gauss_jordan)
        for j in range(
            inverse_gauss_jordan, len(augmented_matrix[inverse_gauss_jordan])
        ):
            augmented_matrix[inverse_gauss_jordan][j] = Fraction(
                augmented_matrix[inverse_gauss_jordan][j], pivot
            )
        for k in range(len(augmented_matrix)):
            if k == inverse_gauss_jordan:
                continue
            substract_rows(
                augmented_matrix[k],
                augmented_matrix[inverse_gauss_jordan],
                augmented_matrix[k][inverse_gauss_jordan],
            )
    inverse = get_inverse_from_aug(augmented_matrix)
    return clean_matrix(inverse)


def system_gauss_jordan(augmented_matrix):
    for i in range(len(augmented_matrix)):
        if augmented_matrix[i][i] == 0:
            partial_pivot(augmented_matrix, i)
        pivot = augmented_matrix[i][i]
        if pivot == 0:
            raise ValueError("No unique solution")
        for j in range(i, len(augmented_matrix[i])):
            augmented_matrix[i][j] = Fraction(augmented_matrix[i][j], pivot)
        for k in range(len(augmented_matrix)):
            if k == i:
                continue
            substract_rows(
                augmented_matrix[k], augmented_matrix[i], augmented_matrix[k][i]
            )
    return get_results(augmented_matrix)


class Matrix:
    def __init__(self, data: list[list]) -> None:
        self.data = data
        self.__index = 0

    def transpose_m(self) -> "Matrix":
        return Matrix(clean_matrix(transpose_m(self.data)))

    def determinante_rec(self) -> int:
        return determinante_matrix(self.data)

    def determinante_tri(self) -> int:
        triangular = turn_triangular(self.data)
        return mult_diagonal(triangular)

    def rank_gauss(self) -> int:
        return gauss_mat_range(self.data)

    def inverse_gauss_jordan(self) -> list[list[int]]:
        if determinante_matrix(self.data) == 0:
            raise ValueError("The matrix is not invertible (determinant = 0).")
        if len(self.data) != len(self.data[0]):
            raise ValueError("The matrix is not invertible (not square).")
        augmented_matrix = augment_matrix(self.data, identity_matrix(self.data))
        for i in range(len(self.data)):
            pivot = augmented_matrix[i][i]
            if pivot == 0:
                partial_pivot(augmented_matrix, i)
            for j in range(i, len(augmented_matrix[i])):
                augmented_matrix[i][j] = Fraction(augmented_matrix[i][j], pivot)
            for k in range(len(augmented_matrix)):
                if k == i:
                    continue
                substract_rows(
                    augmented_matrix[k], augmented_matrix[i], augmented_matrix[k][i]
                )
        inverse = get_inverse_from_aug(augmented_matrix)
        return clean_matrix(inverse)

    def system_gauss_jordan(self) -> str:
        for i in range(len(self.data)):
            if self.data[i][i] == 0:
                self.__partial_pivot(i)
            pivot = self.data[i][i]
            if pivot == 0:
                raise ValueError("No unique solution")
            for j in range(i, len(self.data[i])):
                self.data[i][j] = Fraction(self.data[i][j], pivot)
            for k in range(len(self.data)):
                if k == i:
                    continue
                self.__substract_rows(k, i, self.data[k][i])
        return self.__get_results()

    def __get_results(self) -> str:
        letters = "xyzwvutsrqponmlkjihgfedcba"
        result_string = ""
        for row, letter in zip(self.data, letters):
            result_string += f"{letter} = {row[-1]}\n"
        return result_string

    def __partial_pivot(self, index: int) -> None:
        for j in range(index, len(self.data)):
            # If the pivot element is 0, we look for another row to swap with.
            if self.data[j][j] != 0:
                self.data[index], self.data[j] = self.data[j], self.data[index]
                break

    def __substract_rows(self, index1: int, index2: int, mult) -> None:
        row1 = self.data[index1]
        row2 = self.data[index2]

        for i in range(len(row1)):
            row1[i] = row1[i] - (row2[i] * mult)

    def __str__(self) -> str:
        return str(self.data)

    def __iter__(self) -> "Matrix":
        self.__index = 0
        return self

    def __next__(self) -> list[int]:
        if self.__index < len(self.data):
            row = self.data[self.__index]
            self.__index += 1
            return row
        raise StopIteration
