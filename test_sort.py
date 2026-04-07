"""
快速排序测试用例
"""
import unittest
from sort import quick_sort, quick_sort_inplace


class TestQuickSort(unittest.TestCase):
    """快速排序测试类"""

    def test_empty_list(self):
        """测试空列表"""
        self.assertEqual(quick_sort([]), [])

    def test_single_element(self):
        """测试单个元素"""
        self.assertEqual(quick_sort([5]), [5])

    def test_sorted_list(self):
        """测试已排序列表"""
        self.assertEqual(quick_sort([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])

    def test_reverse_sorted(self):
        """测试逆序列表"""
        self.assertEqual(quick_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_random_order(self):
        """测试随机顺序列表"""
        self.assertEqual(quick_sort([64, 34, 25, 12, 22, 11, 90]), 
                         [11, 12, 22, 25, 34, 64, 90])

    def test_with_duplicates(self):
        """测试包含重复元素的列表"""
        self.assertEqual(quick_sort([3, 1, 4, 1, 5, 9, 2, 6, 5]), 
                         [1, 1, 2, 3, 4, 5, 5, 6, 9])

    def test_negative_numbers(self):
        """测试包含负数的列表"""
        self.assertEqual(quick_sort([-5, 3, 0, -1, 10]), [-5, -1, 0, 3, 10])

    def test_inplace_sort(self):
        """测试原地排序"""
        arr = [64, 34, 25, 12, 22, 11, 90]
        quick_sort_inplace(arr)
        self.assertEqual(arr, [11, 12, 22, 25, 34, 64, 90])

    def test_inplace_empty(self):
        """测试原地排序空列表"""
        arr = []
        quick_sort_inplace(arr)
        self.assertEqual(arr, [])

    def test_original_unchanged(self):
        """测试原列表不变（函数式版本）"""
        original = [5, 2, 8, 1, 9]
        original_copy = original.copy()
        quick_sort(original)
        self.assertEqual(original, original_copy)


if __name__ == "__main__":
    unittest.main()
