"""
快速排序实现
"""


def quick_sort(arr):
    """
    快速排序 - 递归实现

    参数:
        arr: 待排序的列表

    返回:
        排序后的新列表
    """
    if len(arr) <= 1:
        return arr

    # 选择基准值（这里选择中间元素）
    pivot = arr[len(arr) // 2]

    # 分区
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    # 递归排序左右两部分
    return quick_sort(left) + middle + quick_sort(right)


def quick_sort_inplace(arr, low=0, high=None):
    """
    快速排序 - 原地排序版本（节省空间）

    参数:
        arr: 待排序的列表
        low: 起始索引
        high: 结束索引

    返回:
        None (直接修改原列表)
    """
    if high is None:
        high = len(arr) - 1

    if low < high:
        # 分区操作，返回基准值的最终位置
        pivot_index = partition(arr, low, high)

        # 递归排序基准值左右两侧
        quick_sort_inplace(arr, low, pivot_index - 1)
        quick_sort_inplace(arr, pivot_index + 1, high)


def partition(arr, low, high):
    """
    分区函数 - 将数组分为小于基准和大于基准的两部分

    参数:
        arr: 待分区的列表
        low: 起始索引
        high: 结束索引

    返回:
        基准值的最终位置索引
    """
    # 选择最右侧元素作为基准
    pivot = arr[high]
    i = low - 1  # i 指向小于 pivot 区域的最后一个元素

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    # 将基准值放到正确位置
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


if __name__ == "__main__":
    # 简单测试
    test_data = [64, 34, 25, 12, 22, 11, 90]
    print(f"原始数据：{test_data}")
    sorted_data = quick_sort(test_data.copy())
    print(f"排序结果：{sorted_data}")
