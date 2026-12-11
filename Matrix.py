"""
Computer Science X - Assignment 3: Matrices


Your job: fill in every method marked TODO.

Notes:
  * Row numbers are 1-based, matching the assignment wording
    (e.g. trixie.switchRows(3, 5) exchanges rows three and five).
  * Every operation should return a NEW Matrix and leave the original
    matrix unchanged. Use copy() to help with this.
  * Test your work by running:  python matrix_test.py
"""


class Matrix:

    # ------------------------------------------------------------------
    # Constructor
    # ------------------------------------------------------------------
    def __init__(self, rows, cols=None):
        """
        Two ways to build a Matrix:

            Matrix([[1, 2], [3, 4]])   # from a list of rows
            Matrix(3, 4)               # a 3 x 4 matrix of zeros
        """
        if cols is None:
            self.data = rows
            self.rows = len(rows)
            self.cols = len(rows[0])
        else:
            self.rows = rows
            self.cols = cols
            self.data = [[0] * cols for _ in range(rows)]

    # ------------------------------------------------------------------
    # Provided helpers (already done for you)
    # ------------------------------------------------------------------
    def copy(self):
        """
        Returns a copy of a matrix
        """
        return Matrix([row[:] for row in self.data])
    
    @staticmethod
    def identity(n):
        """Returns the n x n identity matrix."""
        result = Matrix(n, n)
        for i in range(n):
            result.data[i][i] = 1
        return result

    def __eq__(self, other):
        """Lets you compare matrices with ==. Allows tiny round-off differences."""
        if self.rows != other.rows or self.cols != other.cols:
            return False
        return all(
            abs(self.data[i][j] - other.data[i][j]) < 1e-9
            for i in range(self.rows)
            for j in range(self.cols)
        )

    # ------------------------------------------------------------------
    # 1) print
    # ------------------------------------------------------------------
    def print(self):
        """Prints the matrix to the screen, one row per line."""
        for row in self.data:
                    print(row)

    # ------------------------------------------------------------------
    # 3) times
    # ------------------------------------------------------------------
    
    def add(self, y):
            """
            add together 2 matrices
            """
            sum_matrix = Matrix(int(self.rows), int(self.cols))
            
            for r in range(self.rows):
                for c in range(self.cols):
                    sum_matrix.data[r][c] = self.data[r][c] + y.data[r][c]
            sum_matrix.print()
    
    def times(self, y):
        """Returns the product of this matrix times y."""
        product_matrix = Matrix(int(self.rows), int(self.cols))

        for r in range(product_matrix.rows):
             for c in range(product_matrix.cols):
                  for j in range(self.rows):
                       product_matrix.data[r][c] = product_matrix.data[r][c]+(self.data[r][j]*y.data[j][c])
        product_matrix.print()


    def scalarTimesRow(self, scalar, rownumber):
        """
        Returns a matrix with row `rownumber` multiplied by `scalar`
        """
        scalar_matrix = self.copy()
        for c in range(self.cols):
            scalar_matrix.data[rownumber][c] = self.data[rownumber][c] * scalar

        scalar_matrix.print()
        
            
    # ------------------------------------------------------------------
    # 5) switchRows
    # ------------------------------------------------------------------
    def switchRows(self, firstrow, secondrow):
        """Returns a matrix with rows `firstrow` and `secondrow` exchanged."""
        switched_matrix = self.copy()
        for c in range(self.cols):
             switched_matrix[firstrow][c] = switched_matrix[secondrow][c]
             switched_matrix[secondrow][c] = switched_matrix[firstrow][c]
        switched_matrix.print()

    # ------------------------------------------------------------------
    # 6) linearCombRows
    # ------------------------------------------------------------------
    def linearCombRows(self, scalar, firstrow, secondrow):
        """Returns a matrix where scalar times row `firstrow` is added to row `secondrow`."""

        new_matrix = self.copy()

        scaled = Matrix(new_matrix.scalarTimesRow(scalar, firstrow))
        added = scaled.copy()
        for i in range(scaled.cols):
            added_row = scaled.data[firstrow][i] + scaled.data[secondrow][i]
        for i in range(added.cols)
        #make the 'added' matrix the first row stays the same and the second row is 'added_row'

        added.print()
    # ------------------------------------------------------------------
    # 7) rowreduce
    # ------------------------------------------------------------------
    def rowreduce(self):
        """
        Returns the reduced row echelon form of the matrix and prints it.
        Must work for matrices of any size.
        Hint: build it from switchRows, scalarTimesRow, and linearCombRows.
        """
        # TODO
        pass

    # ------------------------------------------------------------------
    # 8) invert
    # ------------------------------------------------------------------
    def invert(self):
        """
        Returns the inverse of a square, invertible matrix and prints it.
        Hint: row reduce the matrix placed side by side with the identity matrix.
        """
        inverted_matrix = Matrix(self.copy())
        a = inverted_matrix.data[0][0]
        b = inverted_matrix.data[0][1]
        c = inverted_matrix.data[1][0]
        d = inverted_matrix.data[1][1]
        determinant = (a*d) - (b*c)                         #make determinant ad - bc
        a = d   #swap positions of a and d
        d = a   #swap positions of a and d
        c = c*-1                      #make c negativa   
        d = d*-1                      #make d negative
        inverted_matrix = [a, b][c, d]
        inverted_matrix.data = inverted_matrix.times(1/determinant)
        inverted_matrix.print()
# ----------------------------------------------------------------------
# Test class
# ----------------------------------------------------------------------
if __name__ == "__main__":
    x = Matrix([1, 2], [3, 4])
    y = Matrix([[3, 2, 2], [3, 4, 2], [1, 2, 1]])

    x.invert()

