# лягушка на камнях
def frog_jumps(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    if n == 2:
        return 1  # 1->2
    if n == 3:
        return 2  # 1->2->3, 1->3

    dp = [0] * (n + 1)
    dp[1] = 1
    dp[2] = 1
    dp[3] = 2

    for i in range(4, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2] + dp[i - 3]

    return dp[n]

# Примеры
print(frog_jumps(4))  # 4: 1-2-3-4, 1-2-4, 1-3-4, 1-4
print(frog_jumps(5))  # 7



# Минимальная сумма пути в матрице

def min_path_sum(matrix):
    if not matrix or not matrix[0]:
        return 0

    m, n = len(matrix), len(matrix[0])
    dp = [[0] * n for _ in range(m)]

    dp[0][0] = matrix[0][0]

    # Заполняем первую строку
    for j in range(1, n):
        dp[0][j] = dp[0][j - 1] + matrix[0][j]

    # Заполняем первый столбец
    for i in range(1, m):
        dp[i][0] = dp[i - 1][0] + matrix[i][0]

    # Заполняем остальные ячейки
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = min(dp[i - 1][j], dp[i][j - 1]) + matrix[i][j]

    return dp[m - 1][n - 1]


# Пример
matrix = [
    [1, 3, 1],
    [1, 5, 1],
    [4, 2, 1]
]
print(min_path_sum(matrix))  # 7 (1->1->1->1->1?)
# Правильный путь: 1→3→1→1→1? Нет, 1→3→1→1→1 = 7




# Размен монет (минимальное количество)


def coin_change(coins, amount):
    INF = float('inf')
    dp = [INF] * (amount + 1)
    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if i - coin >= 0:
                dp[i] = min(dp[i], dp[i - coin] + 1)

    return dp[amount] if dp[amount] != INF else -1


# Примеры
print(coin_change([1, 2, 5], 11))  # 3 (5+5+1)
print(coin_change([2], 3))  # -1
print(coin_change([1], 0))  # 0




# Наибольшая строго возрастающая подпоследовательность (LIS)


def length_of_lis(nums):
    if not nums:
        return 0

    n = len(nums)
    dp = [1] * n

    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)

# Пример
nums = [10, 9, 2, 5, 3, 7, 101, 18]
print(length_of_lis(nums))  # 4 ([2,3,7,101])




# Рюкзак 0/1 (максимальная ценность)


def knapsack_01(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i - 1] <= w:
                # Можем взять i-й предмет
                dp[i][w] = max(dp[i - 1][w],
                               dp[i - 1][w - weights[i - 1]] + values[i - 1])
            else:
                # Не можем взять
                dp[i][w] = dp[i - 1][w]

    return dp[n][capacity]


# Оптимизация по памяти (одномерный массив)
def knapsack_01_optimized(weights, values, capacity):
    """
    Одномерный DP для экономии памяти.
    """
    dp = [0] * (capacity + 1)

    for i in range(len(weights)):
        # Идём справа налево, чтобы не переиспользовать предмет
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])

    return dp[capacity]


# Пример
weights = [2, 3, 4, 5]
values = [3, 4, 5, 6]
capacity = 5

print(knapsack_01(weights, values, capacity))  # 7 (предметы 2 и 3: вес 2+3=5, ценность 3+4=7)
print(knapsack_01_optimized(weights, values, capacity))  # 7
