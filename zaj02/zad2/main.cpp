#include <iostream>
#include <functional>

bool czy_jest(int * tab_F, int* tab_L,std::function<bool(int)> f)
{
    if (tab_F!=tab_L)
    {
        if(f(*tab_F))
        {
            return true;
        }
        return czy_jest(tab_F+1,tab_L,f);
    }
    return false;
}

int main()
{
    int tab[]={1,2,3,4,5};

    std::cout<< czy_jest(tab,tab+5,[](int x){return x>2;}) <<'\n';
    std::cout<< czy_jest(tab,tab+5,[](int x){return x>6;}) <<'\n';

    return 0;
}
