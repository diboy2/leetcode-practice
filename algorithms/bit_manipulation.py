# Time Complexity: O(1) for all bit operations
# Space Complexity: O(1) - uses constant extra space

def test_kth_bit_set(num, k):
    """Test if kth bit is set"""
    return (num & (1 << k)) != 0


def set_kth_bit(num, k):
    """Set kth bit"""
    return num | (1 << k)


def turn_off_kth_bit(num, k):
    """Turn off kth bit"""
    return num & ~(1 << k)


def toggle_kth_bit(num, k):
    """Toggle the kth bit"""
    return num ^ (1 << k)


def multiply_by_2k(num, k):
    """Multiply by 2^k"""
    return num << k


def divide_by_2k(num, k):
    """Divide by 2^k"""
    return num >> k


def is_power_of_2(num):
    """Check if a number is a power of 2"""
    return num > 0 and ((num & (num - 1)) == 0 or (num & (-num)) == num)


def xor_same_numbers(num1, num2):
    """XOR the same numbers to get 0"""
    return num1 ^ num2


if __name__ == "__main__":
    # Test kth bit is set
    assert test_kth_bit_set(5, 0) == True  # 101, bit 0 is set
    assert test_kth_bit_set(5, 1) == False  # 101, bit 1 is not set
    assert test_kth_bit_set(5, 2) == True  # 101, bit 2 is set
    print("test_kth_bit_set passed")

    # Set kth bit
    assert set_kth_bit(5, 1) == 7  # 101 -> 111
    assert set_kth_bit(0, 3) == 8  # 000 -> 1000
    print("set_kth_bit passed")

    # Turn off kth bit
    assert turn_off_kth_bit(7, 1) == 5  # 111 -> 101
    assert turn_off_kth_bit(8, 3) == 0  # 1000 -> 0000
    print("turn_off_kth_bit passed")

    # Toggle kth bit
    assert toggle_kth_bit(5, 1) == 7  # 101 -> 111
    assert toggle_kth_bit(7, 1) == 5  # 111 -> 101
    print("toggle_kth_bit passed")

    # Multiply by 2^k
    assert multiply_by_2k(5, 1) == 10  # 5 * 2 = 10
    assert multiply_by_2k(3, 2) == 12  # 3 * 4 = 12
    print("multiply_by_2k passed")

    # Divide by 2^k
    assert divide_by_2k(10, 1) == 5  # 10 / 2 = 5
    assert divide_by_2k(12, 2) == 3  # 12 / 4 = 3
    print("divide_by_2k passed")

    # Is power of 2
    assert is_power_of_2(1) == True
    assert is_power_of_2(2) == True
    assert is_power_of_2(4) == True
    assert is_power_of_2(8) == True
    assert is_power_of_2(3) == False
    assert is_power_of_2(6) == False
    assert is_power_of_2(0) == False
    print("is_power_of_2 passed")

    # XOR same numbers
    assert xor_same_numbers(5, 5) == 0
    assert xor_same_numbers(123, 123) == 0
    assert xor_same_numbers(7, 3) == 4  # 111 ^ 011 = 100
    print("xor_same_numbers passed")

    print("\nAll tests passed!")
