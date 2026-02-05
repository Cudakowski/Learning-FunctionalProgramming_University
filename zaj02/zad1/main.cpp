#include <iostream>

bool czy_jest(int * tab_F, int* tab_L, int x)
{
    if (tab_F!=tab_L)
    {
        if(*tab_F==x)
        {
            return true;
        }
        return czy_jest(tab_F+1,tab_L,x);
    }
    return false;
}

int main()
{
    int tab[]={1,2,3,4,5};

    std::cout<< czy_jest(tab,tab+5,3) <<'\n';
    std::cout<< czy_jest(tab,tab+5,6) <<'\n';

    return 0;
}
