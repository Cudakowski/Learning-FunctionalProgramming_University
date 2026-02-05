#include <iostream>
#include "LazyFunctionalVector.h"
using namespace lfv;
using namespace std::string_literals;

int main() {
    int data1 [8] = {1,4,5,6,7,-7,0,-1};
    int data2 [7] = {5,4,3,6,7,4,4};
    auto d1 = lazy_view(data1, 8);
    d1.foreach(S(std::cout << _ << ", "));
    auto d2 = lazy_view(data2, 7);
    d2.foreach(S(std::cout << _ << ":"));
    std::cout << std::endl << d1.filter(F(_<0)).sum() << std::endl;

    std::vector<std::string>words{"celinka", "ma", "kota", "pies", "myszka", "chomik"};
    auto lazywords = lazy_view(words);

//1
    std::cout << lazywords.filter(F(_.length()>3)).map(F(_.length())).sum() ;
    std::cout <<" = suma liter slow dluzszych niz 3 litery\n";
//2
    std::cout << lazywords.min(F(_.length())).get().value() ;
    std::cout <<" = najkrotsze slowo\n";
//3
    std::cout << lazywords.filter(F(_[0]=='c')).min(F(_.length())).get().value() ;
    std::cout <<" = najkrotsze slowo na litere 'c'\n";
//4
    std::cout << lazywords.filter(F(_[0]=='m')).accumulate([]( auto total, auto el){ return total+el; }, ""s);//albo sum() zamiast accumulate
    std::cout <<" = zlaczone slowa na 'm' \n";
//5
    std::cout << lazywords.all(F(_.find('a')!=std::string::npos));
    std::cout <<" = czy we wszystkich slowach jest litera 'a' \n";
//6
    std::cout << lazywords.contains(F(_.length()<3));
    std::cout <<" = czy jakies slowo jest krotsze niz 3 \n";


    return 0;
}
