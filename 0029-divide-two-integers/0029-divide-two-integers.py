class Solution:
    def divide(self, dividend, divisor):

        INT_MAX = 2**31 - 1
        INT_MIN = -(2**31)

        # Handle overflow case
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX

        # Determine the sign of the result
        negative = (dividend < 0) ^ (divisor < 0)

        # Convert both numbers to positive values
        dividend = abs(dividend)
        divisor = abs(divisor)

        quotient = 0

        # Check shifts from 31 down to 0
        for shift in range(31, -1, -1):

            # Find the largest shifted divisor that fits
            if dividend >= (divisor << shift):

                dividend -= (divisor << shift)

                quotient += (1 << shift)

        # Restore the correct sign
        if negative:
            quotient = -quotient

        return quotient
