package com.example;

public class Calculator {

    public int add(int a, int b) {
        if (a < 0 || b < 0) throw new IllegalArgumentException("negative not allowed");
        return a + b;
    }

    public String concat(String a, String b) {
        if (a == null || b == null) throw new NullPointerException("inputs cannot be null");
        return a + b;
    }

    public boolean isPrime(int n) {
        if (n <= 1) throw new IllegalArgumentException("Invalid number");
        for (int i = 2; i <= Math.sqrt(n); i++) {
            if (n % i == 0) return false;
        }
        return true;
    }
}
