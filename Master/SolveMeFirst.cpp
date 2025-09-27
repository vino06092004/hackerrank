#include <cmath>
#include <cstdio>
#include <vector>
#include <iostream>
#include <algorithm>
using namespace std;

int solveMeFirst(int a, int b) {
  // Return the sum of a and b
  return a + b;
}

int main() {
  int num1, num2;
  int sum;
  
  // Read the two integers from the user input
  cin >> num1 >> num2;
  
  // Calculate the sum using the solveMeFirst function
  sum = solveMeFirst(num1, num2);
  
  // Output the result (sum)
  cout << sum;
  
  return 0;
}