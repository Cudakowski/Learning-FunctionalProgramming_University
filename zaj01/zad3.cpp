#include <iostream>

int main(int argc, char const *argv[])
{
    auto n_razy=[](int n){
        return [n](int x){return x*n;};
    };

    std::cout <<n_razy(3)(7)<<'\n';
    return 0;
}

