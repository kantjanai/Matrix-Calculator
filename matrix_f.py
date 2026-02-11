"""Matrix class module"""

from fractions import Fraction


class Matrix:
    """Matrix class"""

    def __init__(self, data: list[list]) -> None:
        self.data = data
        self.n = len(data)  # Num rows
        self.m = len(data[0])  # Num columns
        self.__index = 0

    def transpose_m(self) -> "Matrix":
        """transpose the matrix"""
        return self.__transpose_m().__clean_matrix()

    def determinante_rec(self) -> int:
        """calculate the determinant recursively"""
        return self.__determinante_matrix()

    def determinante_tri(self) -> int:
        """calculate the determinant from a triangular form"""
        triangular = self.__turn_triangular()
        return triangular.__mult_diagonal()

    def rank_gauss(self) -> int:
        """calculate the rank of the matrix using gaussian elimination"""
        matrix_triangular = self.__turn_triangular()
        mat_range = 0
        for row in matrix_triangular:
            null: bool = True
            for element in row:
                if Fraction(element) != 0:
                    null = False
            if not null:
                mat_range += 1
        return mat_range

    def inverse_gauss_jordan(self) -> "Matrix":
        """calculate inverse matrix using gauss jordan method"""
        if self.__determinante_matrix() == 0:
            raise ValueError("The matrix is not invertible (determinant = 0).")
        if self.n != self.m:
            raise ValueError("The matrix is not invertible (not square).")
        augmented_matrix = self.__augment_matrix()
        for i in range(self.n):
            pivot = augmented_matrix[i][i]
            if pivot == 0:
                augmented_matrix.__partial_pivot(i)
            for j in range(i, len(augmented_matrix[i])):
                augmented_matrix[i][j] = Fraction(
                    augmented_matrix[i][j], pivot
                )
            for k in range(augmented_matrix.n):
                if k == i:
                    continue
                augmented_matrix.__substract_rows(k, i, augmented_matrix[k][i])
        inverse = augmented_matrix.__get_inverse_from_aug()
        return inverse.__clean_matrix()

    def system_gauss_jordan(self) -> str:
        """resolve equation system using gauss jordan method"""
        for i in range(self.n):
            if self.data[i][i] == 0:
                self.__partial_pivot(i)
            pivot = self.data[i][i]
            if pivot == 0:
                raise ValueError("No unique solution")
            for j in range(i, self.m):
                self.data[i][j] = Fraction(self.data[i][j], pivot)
            for k in range(self.n):
                if k == i:
                    continue
                self.__substract_rows(k, i, self.data[k][i])
        return self.__get_results()

    def adjungate(self) -> "Matrix":
        """calculate the adjugate matrix"""
        mat_adjunta = []
        for i in range(self.n):
            row_adj = []
            for j in range(self.n):
                sign = pow(-1, i + j)
                row_adj.append(
                    self.__get_minor(j, i).__determinante_matrix() * sign
                )
            mat_adjunta.append(row_adj)
        return Matrix(mat_adjunta).__transpose_m()

    def __augment_matrix(self) -> "Matrix":
        augmented = []
        add: list[list[int]] = self.__identity_matrix()
        for i in range(self.n):
            row = []
            for number in self.data[i]:
                row.append(number)
            for number in add[i]:
                row.append(number)
            augmented.append(row)
        return Matrix(augmented)

    def __identity_matrix(self):
        identity: list = []
        for i in range(self.n):
            row = []
            for _ in range(self.n):
                row.append(0)
            identity.append(row)
        for k in range(self.n):
            identity[k][k] += 1
        return identity

    def __get_results(self) -> str:
        letters = "xyzwvutsrqponmlkjihgfedcba"
        result_string = ""
        for row, letter in zip(self.data, letters):
            result_string += f"{letter} = {row[-1]}\n"
        return result_string

    def __substract_rows(self, index1: int, index2: int, mult) -> None:
        row1 = self.data[index1]
        row2 = self.data[index2]

        for i in range(len(row1)):
            row1[i] = row1[i] - (row2[i] * mult)

    def __partial_pivot(self, index) -> None:
        for j in range(index, self.n):
            # If the pivot element is 0, we look for another row to swap with.
            if self.data[j][j] != 0:
                self.data[index], self.data[j] = self.data[j], self.data[index]
                break

    def __get_inverse_from_aug(self) -> "Matrix":
        inverse = []
        for i in range(self.n):
            fila = []
            for j in range(self.n, self.m):
                fila.append(self.data[i][j])
            inverse.append(fila)
        return Matrix(inverse)

    def __turn_triangular(self) -> "Matrix":
        sign: int = 1
        for i in range(self.n - 1):
            pivot = self.data[i][i]
            if pivot == 0:
                self.__partial_pivot(i)
                sign *= -1
                pivot = self.data[i][i]
                if pivot == 0:  # If the pivot can't be changed, return 0.
                    return Matrix([[0]])
            for j in range(i + 1, self.n):
                self.__substract_rows(j, i, Fraction(self.data[j][i], pivot))
        self.data[0][0] *= sign
        return self

    def __mult_diagonal(self) -> int:
        mult: int = 1
        for i in range(self.n):
            mult *= Fraction(self.data[i][i])
        return mult

    def __transpose_m(self) -> "Matrix":
        trasp: list[list] = []
        for i in range(self.m):
            row_transp: list = []
            for row in self:
                row_transp.append(row[i])
            trasp.append(row_transp)
        return Matrix(trasp)

    def __clean_matrix(self) -> "Matrix":
        nueva_matrix = []
        for row in self:
            new_row = []
            for element in row:
                # Fraction module used to make the matrix more readable
                new_row.append(str(Fraction(element)))
            nueva_matrix.append(new_row)
        return Matrix(nueva_matrix)

    def __get_minor(self, col, row) -> "Matrix":
        minor1 = []
        for i in range(0, self.n):
            if i != row:
                minor1.append(self.data[i][:])
        trasp_minor = Matrix(minor1).__transpose_m()
        trasp_minor.__delete_row(col)
        return trasp_minor.__transpose_m()

    def __determinante_matrix(self) -> int:
        determinante = 0
        if self.n == 1:
            return self.data[0][0]
        else:
            for i in range(self.n):
                determinante += (
                    pow(-1, i)
                    * self.data[0][i]
                    * self.__get_minor(i, 0).__determinante_matrix()
                )
            return determinante

    def __delete_row(self, row) -> None:
        del self.data[row]
        self.n -= 1

    def __str__(self) -> str:
        return str(self.data)

    def __iter__(self) -> "Matrix":
        self.__index = 0
        return self

    def __next__(self) -> list[int]:
        if self.__index < self.n:
            row = self.data[self.__index]
            self.__index += 1
            return row
        raise StopIteration

    def __getitem__(self, index) -> list[int]:
        return self.data[index]
