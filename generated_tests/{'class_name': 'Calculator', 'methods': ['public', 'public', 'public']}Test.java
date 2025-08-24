package com.example;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class CalculatorTest {

    @Test
    void testAdd() {
        Calculator calculator = new Calculator();
        assertEquals(3, calculator.add(1, 2));
        assertThrows(IllegalArgumentException.class, () -> calculator.add(-1, 0));
    }

    @Test
    void testConcat() {
        Calculator calculator = new Calculator();
        assertEquals("hello world", calculator.concat("hello ", "world"));
        assertThrows(NullPointerException.class, () -> calculator.concat(null, null));
    }

    @Test
    void testIsPrime() {
        Calculator calculator = new Calculator();
        assertTrue(calculator.isPrime(3));
        assertFalse(calculator.isPrime(4));
        assertThrows(IllegalArgumentException.class, () -> calculator.isPrime(-1));
    }
}