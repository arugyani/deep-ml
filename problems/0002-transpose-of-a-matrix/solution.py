def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    rows = len(a)
    cols = len(a[0])
    outs = []
    for i in range(cols):
        arr = []
        for j in range(rows):
            arr.append(a[j][i])
        outs.append(arr)
    return outs



    