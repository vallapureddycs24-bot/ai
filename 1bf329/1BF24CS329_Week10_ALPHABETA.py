import math

tree = [
    [
        [10, 9],
        [14, 18]
    ],
    [
        [5, 4],
        [50, 3]
    ]
]

def alphabeta(node, alpha, beta, maximizing):

    if isinstance(node, int):
        return node

    if maximizing:
        value = -math.inf

        for child in node:
            value = max(value,
                        alphabeta(child, alpha, beta, False))
            alpha = max(alpha, value)

            if alpha >= beta:
                break

        return value

    else:
        value = math.inf

        for child in node:
            value = min(value,
                        alphabeta(child, alpha, beta, True))
            beta = min(beta, value)

            if beta <= alpha:
                break

        return value

result = alphabeta(tree, -math.inf, math.inf, True)

print("MAX(10,9) =", max(10,9))
print("MAX(14,18) =", max(14,18))
print("MIN(10,18) =", min(10,18))

print("MAX(5,4) =", max(5,4))
print("Subtree (50,3) Pruned")
print("MIN(5,50) =", 5)

print("MAX(10,5) =", result)

print("\nOptimal Value =", result)
