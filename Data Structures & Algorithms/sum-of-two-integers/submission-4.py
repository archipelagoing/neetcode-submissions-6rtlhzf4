class Solution:
    def getSum(self, a: int, b: int) -> int:

        # what kind of bit manip operation could we do to do the addition?
        # what logical operation works? --> XOR ,if noth digits are 1 we will have 
        # we need to handle a carry 1 if we have a 2nd 1 1,,,, if (a & b) <<1 

        mask = 0xFFFFFFFF
        max_int = 0x7FFFFFFF

        while b != 0:
            carry = (a & b) << 1
            a = (a ^ b) & mask
            b = carry & mask
        
        return a if a <= max_int else ~(a ^ mask)
        