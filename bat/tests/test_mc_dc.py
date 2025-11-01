import unittest
from src.business_logic import can_borrow_carpentry_tool

'''
Possible tests:

# Decision: (fees_owed > 0) or (patron_age <= 18) or (patron_age >= 90)

Test | fees_owed>0 (A) | age<=18 (B) | age>=90 (C) | Expected outcome
-----------------------------------------------------------------------
1    | F               | F           | F           | True  (allowed)
2    | T               | F           | F           | False (not allowed)
3    | F               | T           | F           | False (not allowed)
4    | F               | F           | T           | False (not allowed)

Possible optimal sets of tests using MC/DC:
- {1,2,3,4} achieves 100% MC/DC

Set chosen: {1,2,3,4}
'''


class TestMCDCCarpentryTool(unittest.TestCase):

    # Test 1: A=F, B=F, C=F
    # No fees, adult age, not elderly, has training → should be allowed
    def test_1_no_fees_adult_not_elderly(self):
        result = can_borrow_carpentry_tool(
            patron_age=30,               # adult, not elderly
            length_of_loan=10,           # within 2 weeks
            outstanding_fees=0,          # no fees
            carpentry_tool_training=True # training completed
        )
        # Expect True because all conditions are False → borrowing allowed
        self.assertTrue(result)

    # Test 2: A=T, B=F, C=F (only A changes from Test 1)
    # Patron owes fees → should NOT be allowed
    def test_2_has_fees(self):
        result = can_borrow_carpentry_tool(
            patron_age=30, 
            length_of_loan=10, 
            outstanding_fees=10,         # fees owed → A=True
            carpentry_tool_training=True
        )
        # Expect False because A=True → borrowing denied
        self.assertFalse(result)

    # Test 3: A=F, B=T, C=F (only B changes from Test 1)
    # Patron is under 18 → should NOT be allowed
    def test_3_underage(self):
        result = can_borrow_carpentry_tool(
            patron_age=17,               # underage → B=True
            length_of_loan=10, 
            outstanding_fees=0, 
            carpentry_tool_training=True
        )
        # Expect False because B=True → borrowing denied
        self.assertFalse(result)

    # Test 4: A=F, B=F, C=T (only C changes from Test 1)
    # Patron is elderly (age 90) → should NOT be allowed
    def test_4_elderly(self):
        result = can_borrow_carpentry_tool(
            patron_age=90,               # elderly → C=True
            length_of_loan=10, 
            outstanding_fees=0, 
            carpentry_tool_training=True
        )
        # Expect False because C=True → borrowing denied
        self.assertFalse(result)


if __name__ == '__main__':
    unittest.main()
