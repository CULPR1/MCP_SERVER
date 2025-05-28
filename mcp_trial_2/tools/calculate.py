from server import mcp

@mcp.tool()
def calculate(calc_type: str, n: int, r: int) -> int:
    """
    Calculate combination or permutation based on input type.
    
    Args:
        calc_type: "combination" or "permutation"
        n: total number of items
        r: number of items to choose or arrange

    Returns:
        Result of combination(n, r) or permutation(n, r)
    """
    try:
        if calc_type == "combination":
            from utils.calculations import combination
            return combination(n, r)
        elif calc_type == "permutation":
            from utils.calculations import permutation
            return permutation(n, r)
        else:
            raise ValueError(f"Invalid calc_type: {calc_type}")
    except Exception as e:
        import sys
        print(f"[calculate] Error: {e}", file=sys.stderr)
        raise
