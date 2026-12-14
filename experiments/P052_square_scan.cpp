#include <stdexcept>
// Finite square-scale scan for P052.
// g++ -O3 -std=c++17 P052_square_scan.cpp -o p052scan
// ./p052scan 10000000
// The seven deterministic Miller-Rabin bases are valid below 2^64:
// https://miller-rabin.appspot.com/
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using U = uint64_t;
using W = __uint128_t;

U mul(U a,U b,U n){return W(a)*b%n;}
U powm(U a,U b,U n){
    U r=1;
    while(b){if(b&1)r=mul(r,a,n);a=mul(a,a,n);b>>=1;}
    return r;
}
bool prime(U n){
    if(n<2)return false;
    for(U p:{2,3,5,7,11,13,17,19,23,29,31,37})
        if(n%p==0)return n==p;
    U d=n-1,s=0;
    while(!(d&1))d>>=1,++s;
    for(U a:{2ULL,325ULL,9375ULL,28178ULL,450775ULL,9780504ULL,1795265022ULL}){
        if(a%n==0)continue;
        U x=powm(a%n,d,n);
        if(x==1||x==n-1)continue;
        bool ok=false;
        for(U j=1;j<s;j++){
            x=mul(x,x,n);
            if(x==n-1){ok=true;break;}
        }
        if(!ok)return false;
    }
    return true;
}
// Pollard rho only proposes divisors; a successful divisor is checked by gcd.
// Recursion terminates in deterministically tested prime factors.
U rho(U n){
    if(n%2==0)return 2;
    if(n%3==0)return 3;
    for(U c=1;;c++){
        U a=2,b=2,g=1;
        auto f=[&](U x){return U((W(mul(x,x,n))+c)%n);};
        for(int i=0;i<200000&&g==1;i++){
            a=f(a);b=f(f(b));
            g=std::gcd(a>b?a-b:b-a,n);
        }
        if(g>1&&g<n)return g;
    }
}
U lpf(U n){
    if(n==1)return 1;
    U m=1;
    for(U p:{2,3,5,7,11,13,17,19,23,29,31,37,41,43,47})
        while(n%p==0){n/=p;m=p;}
    if(n==1)return m;
    if(prime(n))return std::max(m,n);
    U f=rho(n);
    return std::max({m,lpf(f),lpf(n/f)});
}
U step(U p){
    U q=p*p+1;
    if(!(q&1))++q;
    while(!prime(q))q+=2;
    return lpf(p+q);
}
void residue_check(){
    std::vector<bool> S(29,true);S[0]=false;
    const std::vector<int> expected{28,26,24,23,21,17,14,9,3,0};
    for(int j=0;j<=9;j++){
        int count=std::count(S.begin(),S.end(),true);
        if(count!=expected[j])throw std::runtime_error("residue count");
        if(j==8){
            for(int x=1;x<29;x++)
                if(S[x]!=(x==4||x==7||x==21))
                    throw std::runtime_error("residue set");
        }
        std::vector<bool> T(29,false);
        for(int x=1;x<29;x++)
            T[x]=(x*x+4)%29!=0 && S[15*(x*x+x+4)%29];
        S=T;
    }
}
int main(int argc,char**argv){
    const int N=argc>1?std::stoi(argv[1]):10000000;
    if(N<2||N>10000000)return 2;
    residue_check();
    std::vector<bool> sieve(N+1,true);
    sieve[0]=sieve[1]=false;
    for(int i=2;i*(long long)i<=N;i++)
        if(sieve[i])for(int j=i*i;j<=N;j+=i)sieve[j]=false;
    std::vector<U> next(N+1);
    std::vector<int> primes;
    for(int p=2;p<=N;p++)if(sieve[p])primes.push_back(p);
    long long up=0,esc=0;
    U maxval=0;
    for(int p:primes){
        next[p]=step(p);up+=next[p]>U(p);esc+=next[p]>U(N);
        maxval=std::max(maxval,next[p]);
    }
    std::vector<int> vis(N+1,0);
    int cycles=0;
    for(int p:primes){
        if(vis[p])continue;
        U a=p;
        std::vector<int> path;
        while(a<=U(N)&&!vis[a]){
            vis[a]=p;path.push_back(int(a));a=next[a];
        }
        if(a<=U(N)&&vis[a]==p){
            cycles++;
            std::cout<<"cycle";
            U b=a;
            do{std::cout<<" "<<b;b=next[b];}while(b!=a);
            std::cout<<"\n";
        }
        for(int b:path)vis[b]=-1;
    }
    std::cout<<"N "<<N<<" primes "<<primes.size()<<" up "<<up
             <<" escaped one step "<<esc<<" max "<<maxval
             <<" cycles "<<cycles<<"\n";
    if(N==10000000 &&
       (primes.size()!=664579||up!=459779||esc!=411475||
        maxval!=49994195168513ULL||cycles!=0))return 1;
}
