#include <iostream>
#include <functional>

double ulamek(double e,double buff=0,double buff2=0.0)
{
    buff+=1;

    if(1.0/buff<e)
    {
        return buff2;
    }

    buff2+=1.0/buff;
    return ulamek(e,buff,buff2);
}

double suma_ulamkow(double e)
{
    return ulamek(e);
}

int main()
{


    std::cout<< suma_ulamkow(1e-6) <<'\n';

    return 0;
}
