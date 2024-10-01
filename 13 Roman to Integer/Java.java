// 13 Roman to Integer
// Language: Java
// First recorded: 2024-10-01 13:34:20 UTC
// Runtime: Not recorded
// Memory: Not recorded

import java.util.*;

class Solution {
    public int romanToInt(String s) {
        int[] RomanNumeralInt = new int[100];
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == 'I') {

                RomanNumeralInt[i] = 1;
            } else if (s.charAt(i) == 'V') {

                RomanNumeralInt[i] = 5;
            }else if (s.charAt(i) == 'X') {

                RomanNumeralInt[i] = 10;
            }else if (s.charAt(i) == 'L') {

                RomanNumeralInt[i] = 50;
            }else if (s.charAt(i) == 'C') {

                RomanNumeralInt[i] = 100;
            }else if (s.charAt(i) == 'D') {

                RomanNumeralInt[i] = 500;
            }else if (s.charAt(i) == 'M') {

                RomanNumeralInt[i] = 1000;
            }

        }
         int totalValue = 0;

		if (s.length() == 1) {
			totalValue = RomanNumeralInt[0];
			return totalValue;
		}

		for (int count = 0; count < s.length(); count++) {
			if (RomanNumeralInt[count] < RomanNumeralInt[count+1]) {
				totalValue += RomanNumeralInt[count+1] - RomanNumeralInt[count];
				count++;
			}
			else {
				totalValue += RomanNumeralInt[count];
			}
		}

		return totalValue;
    }
}
