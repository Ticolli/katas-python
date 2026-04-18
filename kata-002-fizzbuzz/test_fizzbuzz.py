# Test du script FizzBuzz
from Kata002 import fizzbuzz_stage1, fizzbuzz_stage2

def test_fizzbuzz_stage1():
    assert fizzbuzz_stage1(1) == "1"
    assert fizzbuzz_stage1(2) == "2"
    assert fizzbuzz_stage1(3) == "Fizz"
    assert fizzbuzz_stage1(4) == "4"
    assert fizzbuzz_stage1(5) == "Buzz"
    assert fizzbuzz_stage1(6) == "Fizz"
    assert fizzbuzz_stage1(10) == "Buzz"
    assert fizzbuzz_stage1(15) == "FizzBuzz"

def test_fizzbuzz_stage2():
    assert fizzbuzz_stage2(1) == "1"
    assert fizzbuzz_stage2(2) == "2"
    assert fizzbuzz_stage2(3) == "FizzFizz"
    assert fizzbuzz_stage2(4) == "4"
    assert fizzbuzz_stage2(5) == "BuzzBuzz"
    assert fizzbuzz_stage2(6) == "Fizz"
    assert fizzbuzz_stage2(10) == "Buzz"
    assert fizzbuzz_stage2(15) == "FizzBuzzBuzz"
    assert fizzbuzz_stage2(30) == "FizzFizzBuzz"
    assert fizzbuzz_stage2(35) == "FizzBuzzBuzz"
    assert fizzbuzz_stage2(53) == "FizzBuzz"