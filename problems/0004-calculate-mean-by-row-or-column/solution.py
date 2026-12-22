def calculate_matrix_mean(matrix: list[list[float]],
                          mode: str) -> list[float]:

    if not matrix or not matrix[0]:
        return []

    if mode == "row":
        return [sum(row) / len(row) for row in matrix]

    elif mode == "column":
        return [
            sum(row[i] for row in matrix) / len(matrix)
            for i in range(len(matrix[0]))
        ]

    raise ValueError("Invalid mode")