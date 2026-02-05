#include <iostream>
#include <functional>
#include <vector>
#include <algorithm>

int potega3(int x){return x*x*x;}

int main()
{
    int arr[]={1,2,3,4,5,6,7};

    int a=3;

    std::for_each(std::begin(arr),std::end(arr),[&a](int &x){x=x*a;std::cout<<x<<'\n';return x;});
    std::cout<<arr[4];
    return 0;
}
