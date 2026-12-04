#include <algorithm>
#include <iostream>
double roofline(double ops,double bytes,double peak,double bandwidth){return std::max(ops/peak,bytes/bandwidth);}
int main(){std::cout<<roofline(1e12,1e9,1e13,1e11)<<" seconds\n";}
