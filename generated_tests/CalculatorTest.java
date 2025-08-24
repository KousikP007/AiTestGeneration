package com.example;

import org.junit.jupiter.api.Test;

class CalculatorTest {
    @Test
    void testAdd() {
        Calculator calculator = new Calculator();
        assertEquals(5, calculator.add(2, 3));
    }

    @Test
    void testConcat() {
        Calculator calculator = new Calculator();
        String result = calculator.concat("hello", "world");
        assertEquals("helloworld", result);
    }

    @Test
    void testIsPrime() {
        Calculator calculator = new Calculator();
        assertTrue(calculator.isPrime(2));
        assertFalse(calculator.isPrime(4));
    }
}