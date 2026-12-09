// Exact primitive-palette contraction certificates at the critical length.
// C++17: ./verify exhaustive k Qmax; ./verify random k trials; ./verify near-ap
#include <bits/stdc++.h>
using namespace std;

struct Dinic {
    struct Edge { int v, c, rev; };
    vector<vector<Edge>> g;
    vector<int> level, it;
    explicit Dinic(int n): g(n), level(n), it(n) {}
    void add(int a,int b,int c) {
        g[a].push_back({b,c,(int)g[b].size()});
        g[b].push_back({a,0,(int)g[a].size()-1});
    }
    bool bfs(int s,int t) {
        fill(level.begin(),level.end(),-1);
        queue<int> q; q.push(s); level[s]=0;
        while(!q.empty()) {
            int u=q.front(); q.pop();
            for(auto e:g[u]) if(e.c && level[e.v]<0) {
                level[e.v]=level[u]+1; q.push(e.v);
            }
        }
        return level[t]>=0;
    }
    int dfs(int u,int t,int c) {
        if(u==t) return c;
        for(int &i=it[u]; i<(int)g[u].size(); i++) {
            auto &e=g[u][i];
            if(e.c && level[e.v]==level[u]+1) {
                int f=dfs(e.v,t,min(c,e.c));
                if(f) { e.c-=f; g[e.v][e.rev].c+=f; return f; }
            }
        }
        return 0;
    }
    int flow(int s,int t,int cap) {
        int f=0;
        while(f<cap && bfs(s,t)) {
            fill(it.begin(),it.end(),0);
            while(f<cap) {
                int x=dfs(s,t,cap-f);
                if(!x) break;
                f+=x;
            }
        }
        return f;
    }
};

bool kconn(const vector<vector<int>>& J,int k) {
    int n=J.size();
    if(n<=k) return false;
    int r=min_element(J.begin(),J.end(),[](auto&a,auto&b){
        return a.size()<b.size();
    })-J.begin();
    int delta=J[r].size();
    if(delta<k) return false;
    // A cut S with |S|<k requires two components of size >=delta-|S|+1.
    if(2*delta>=n+k-2) return true;
    auto test=[&](int a,int b) {
        if(binary_search(J[a].begin(),J[a].end(),b)) return true;
        Dinic f(2*n);
        for(int u=0;u<n;u++) {
            f.add(2*u,2*u+1,1);
            for(int v:J[u]) f.add(2*u+1,2*v,k);
        }
        return f.flow(2*a+1,2*b,k)>=k;
    };
    for(int u=0;u<n;u++) if(u!=r && !test(r,u)) return false;
    for(int u:J[r]) for(int v:J[r]) if(u<v && !test(u,v)) return false;
    return true;
}

int mod(int a,int L) { return (a%L+L)%L; }
int modulus(const vector<int>& D) {
    int h=0; for(int d:D) h=gcd(h,d-D[0]); return h;
}
bool translated(const vector<int>& D,int k) {
    for(int i=1;i<k;i++) if(D[i+k]-D[i]!=D[k]-D[0]) return false;
    return true;
}
bool cert(const vector<int>& D,int k) {
    if(translated(D,k)) return true;
    int m=D.back()-D.front()-k+1,n=2*m+1;
    vector<vector<pair<int,int>>> G(n);
    vector<pair<int,int>> E;
    for(int i=0;i<=m;i++) for(int z=0;z<2*k;z++) {
        int j=i+D[z];
        if(j>=0 && j<m) {
            j+=m+1; G[i].push_back({j,z}); G[j].push_back({i,z});
            E.push_back({i,j});
        }
    }
    for(int x=k-1;x>=0;x--) for(int y=k;y<2*k;y++) {
        int L=D[y]-D[x];
        if(L<k+1 || L>m) continue;
        vector<int> lab(n);
        for(int i=0;i<=m;i++) lab[i]=i%L;
        for(int j=0;j<m;j++) lab[m+1+j]=mod(j-D[x],L);
        bool yes=true;
        for(int v=0;v<n;v++) {
            set<int> ext; int deg=0;
            for(auto [w,z]:G[v]) {
                if(lab[w]!=lab[v]) ext.insert(lab[w]);
                if(z==x || z==y) deg++;
            }
            if((int)ext.size()<k-2 || (deg<=1 && (int)ext.size()<k-1)) {
                yes=false; break;
            }
        }
        if(!yes) continue;
        vector<vector<int>> J(L);
        for(auto [u,v]:E) if(lab[u]!=lab[v]) {
            J[lab[u]].push_back(lab[v]); J[lab[v]].push_back(lab[u]);
        }
        for(auto &ne:J) {
            sort(ne.begin(),ne.end()); ne.erase(unique(ne.begin(),ne.end()),ne.end());
        }
        if(kconn(J,k)) return true;
    }
    return false;
}
void require_cert(const vector<int>& D,int k) {
    if(cert(D,k)) return;
    cerr<<"FAIL k="<<k<<" D=";
    for(int d:D) cerr<<d<<' ';
    cerr<<endl;
    exit(1);
}
void exhaustive(int k,int Qmax) {
    long long done=0;
    for(int Q=2*k-1;Q<=Qmax;Q++) {
        vector<int>D={0};
        function<void(int,int)> rec=[&](int l,int left) {
            if(!left) {
                D.push_back(Q);
                if(modulus(D)==1) {
                    vector<int> F=D;
                    for(int a=D[k-1]+1;a<=D[k];a++) {
                        for(int j=0;j<2*k;j++) F[j]=D[j]-a;
                        require_cert(F,k); done++;
                    }
                }
                D.pop_back(); return;
            }
            for(int x=l;x<=Q-left;x++) {
                D.push_back(x); rec(x+1,left-1); D.pop_back();
            }
        };
        rec(1,2*k-2);
        cout<<"k="<<k<<" Q="<<Q<<" tested="<<done<<endl;
    }
}
void random_palettes(int k,int trials) {
    mt19937 gen(23121+k); int done=0;
    for(int t=0;t<trials;t++) {
        int Q=2*k-1+gen()%(12*k+50),a=k+gen()%(Q-2*k+2),b=Q-a;
        set<int>s={-a,b}; int mode=t%6;
        auto add=[&](int lo,int hi,int count) {
            set<int>p; int width=hi-lo+1;
            while((int)p.size()<count) {
                int x=lo+gen()%width;
                if(mode==1) x=lo+gen()%min(width,k+2);
                if(mode==2) x=hi-gen()%min(width,k+2);
                if(mode==3) x=gen()%2?lo+gen()%min(width,k+1):hi-gen()%min(width,k+1);
                p.insert(x);
            }
            s.insert(p.begin(),p.end());
        };
        add(-a+1,-1,k-1); add(0,b-1,k-1);
        vector<int>D(s.begin(),s.end());
        if(mode>=4) {
            int g=2+gen()%6,r=gen()%g,skip=gen()%(2*k);
            for(int i=0;i<2*k;i++) if(i!=skip) D[i]-=mod(D[i]-r,g);
            sort(D.begin(),D.end());
            if(unique(D.begin(),D.end())!=D.end() || D[k-1]>=0 || D[k]<0) continue;
        }
        if(modulus(D)!=1) continue;
        require_cert(D,k); done++;
    }
    cout<<"PASS k="<<k<<" "<<done<<" palettes\n";
}
void near_ap() {
    mt19937 rng(92386);
    for(int k=3;k<=12;k++) {
        int count=0;
        for(int t=0;t<500;t++) {
            int g=1+rng()%12,c=1+rng()%50,p=rng()%50;
            set<int>N,P;
            for(int i=0;i<k;i++) { N.insert(-c-i*g); P.insert(p+i*g); }
            for(int j=0;j<1+t%4;j++) {
                auto& S=(rng()%2)?N:P; int z=rng()%k;
                auto it=S.begin(); advance(it,z);
                int x=*it,y=x+(int)(rng()%7)-3;
                if((x<0)==(y<0) && !S.count(y)) { S.erase(x); S.insert(y); }
            }
            vector<int>D(N.begin(),N.end()); D.insert(D.end(),P.begin(),P.end());
            if(modulus(D)!=1) continue;
            require_cert(D,k); count++;
        }
        cout<<"PASS k="<<k<<" near AP "<<count<<endl;
    }
}
int main(int argc,char**argv) {
    if(argc==2 && string(argv[1])=="near-ap") near_ap();
    else if(argc==4 && string(argv[1])=="exhaustive") exhaustive(atoi(argv[2]),atoi(argv[3]));
    else if(argc==4 && string(argv[1])=="random") random_palettes(atoi(argv[2]),atoi(argv[3]));
    else { cerr<<"Usage: verify exhaustive k Qmax | random k trials | near-ap\n"; return 2; }
}
