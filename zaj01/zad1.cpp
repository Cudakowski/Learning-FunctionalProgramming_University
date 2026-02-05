#include <iostream>
#include <functional>
using namespace std;

int main()
{
    int a=10;
    auto kwadrat = [](int x)->int {return x*x;};
    cout << "kwadrat: " << kwadrat(a)<<'\n';
    cout << "kwadrat z reki: " << [](int x){return x*x*x;}(6)<<'\n';
    return 0;
}
