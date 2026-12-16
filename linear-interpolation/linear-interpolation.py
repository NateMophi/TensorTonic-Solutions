def linear_interpolation(values: list) -> list:
    """
    Returns a copy with every missing value interpolated.
    """
    # Write code here
    n = len(values)
    for j in range(n):
        # if values[j]==None:
        #     left=j-1
        for val in values[j:]:
            if values[j]==None and val!=None: 
            # if val!= None:
                    # left=j-1
                left = j-1
                right = values.index(val)
                values[j]= values[left] + (j - left)/(right-left) * (values[right] - values[left])
    return values
