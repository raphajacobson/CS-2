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


    def multiply(self, cols_y, rows_x):
        """
        1. Verify 2 matrices are eligible to be multiplied and 
        2. Find their product matrices (if applicable)
        3. If ineligible, print error message and continue program
        """
        product_m = Matrix([[0, 0, 0], [0, 0, 0], [0, 0, 0]]) #figure out how to make this the dimensions of the inputted matrices, not just 3x3
        #if dimensions are eligible to add matrices:
        """
        cols_y[0] + rows_x[0] = product_m[0,0]
        cols_y[0] + rows_x[1] = product_m[1,0]
        cols_y[0] + rows_x[2] = product_m[2,0]
        cols_y[1] + rows_x[0] = product_m[0,1]
        cols_y[1] + rows_x[1] = product_m[1,1]
        cols_y[1] + rows_x[2] = product_m[2,1]
        cols_y[2] + rows_x[0] = product_m[0,2]
        cols_y[2] + rows_x[1] = product_m[1,2]
        cols_y[2] + rows_x[2] = product_m[2,2]
        #only for 3x3
        #need to add each col or row and then multiply together to get 1 product_m coordinate

        return product_m
        """
    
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
    
    def add(self, y, ):
            """
            add together 2 matrices
            """
            sum_matrix = Matrix(int(self.rows), int(self.cols))
            
            for r in range(self.rows):
                for c in range(self.cols):
                    sum_matrix.data[r][c] = self.data[r][c] + y.data[r][c]
            sum_matrix.print()
    
    def times(self, alice):
        """Returns the product of this matrix times alice."""
        # TODO
        pass


    def scalarTimesRow(self, scalar, rownumber):
        """
        Returns a matrix with row `rownumber` multiplied by `scalar`
        """
        scalar_matrix = self.copy()
        row = self.data[rownumber]
        cols = int(self.cols)
        for r in cols:
            scalar_matrix[row][cols] = self.data[row][r] * scalar

        print(scalar_matrix)
        
             
    # ------------------------------------------------------------------
    # 5) switchRows
    # ------------------------------------------------------------------
    def switchRows(self, firstrow, secondrow):
        """Returns a matrix with rows `firstrow` and `secondrow` exchanged."""
        # TODO
        pass

    # ------------------------------------------------------------------
    # 6) linearCombRows
    # ------------------------------------------------------------------
    def linearCombRows(self, scalar, firstrow, secondrow):
        """Returns a matrix where scalar times row `firstrow` is added to row `secondrow`."""
        # TODO
        pass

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
        # TODO
        pass


# ----------------------------------------------------------------------
# Test class
# ----------------------------------------------------------------------
if __name__ == "__main__":
    x = Matrix([[1, 2, 3], [3, 2, 1], [1, 3, 2], [2, 2, 1]])
    y = Matrix([[3, 2, 2], [3, 4, 2], [1, 2, 1], [3, 1, 3]])

    x.scalarTimesRow(2,1)

