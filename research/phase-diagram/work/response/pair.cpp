// 十六步禁圈与附加弦的计数证书，用 c++ -std=c++17 -O3 编译。
#ifdef NDEBUG
#error 证书需要启用断言
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>

using namespace std;
constexpr int M=16;
constexpr size_t states=12994573;
using Index=uint32_t;
using Row=array<Index,6>;
vector<Row> trie, matrix;

struct Point {
    int x[3]={};
    int norm() const {return abs(x[0])+abs(x[1])+abs(x[2]);}
    bool operator==(const Point& y) const {
        return x[0]==y.x[0] && x[1]==y.x[1] && x[2]==y.x[2];
    }
    Point step(int d) const {
        Point y=*this;
        y.x[d/2]+=1-2*(d%2);
        return y;
    }
};

// 方向 0,...,5 按正负配对。路径起点总在当前点，沿旧路倒读。
int path[M+1];
Point pts[M+1];

void build(int l,int axes){
    assert(trie.size()<=states && l<M);
    Index row=trie.size();
    trie.push_back({});
    // 尚未使用的轴只取下一条的正向。
    for(int d=0;d<6 && d<=2*axes;d++) {
        Point y=pts[l].step(d);
        if(l+1+y.norm()>M) continue;
        bool hit=false;
        for(int j=0;j<=l;j++) if(y==pts[j]) hit=true;
        if(hit) continue;
        pts[l+1]=y;
        trie[row][d]=trie.size();
        build(l+1,max(axes,1+d/2));
    }
}

Index successor(int l,int d) {
    Point y=pts[0].step(d);
    for(int j=0;j<=l;j++) if(y==pts[j]) return 0;
    int axes=0, table[6]={};
    Point p;
    Index u=0;
    // 把新步反向插到最前，重编轴序，保留满足距离限制的最长前段。
    for(int j=0;j<=l;j++){
        int a=(j==0?(d^1):path[j-1]);
        p=p.step(a);
        if(j+1+p.norm()>M) break;
        if(!table[a]){
            table[a]=2*axes+1;
            table[a^1]=2*axes+2;
            axes++;
        }
        u=trie[u][table[a]-1];
        assert(u);
    }
    return u;
}

void fill_rows(int l,Index i) {
    if(i){
        int k=0;
        for(int d=0;d<6;d++){
            Index t=successor(l,d);
            if(t) matrix[i][k++]=t;
        }
        assert(k<=5);
        matrix[i][5]=k;
    }
    for(int d=0;d<6;d++) if(trie[i][d]){
        pts[l+1]=pts[l].step(d);
        path[l]=d;
        fill_rows(l+1,trie[i][d]);
    }
}

void certificate(bool weighted) {
    const size_t size=matrix.size();
    vector<uint64_t> v(size,100000000), w(size);
    v[0]=0;
    for(int k=0;k<=29;k++) {
        // 全程 v_i < 10^9，所有乘积均小于 6*10^16。
        const uint64_t high=*max_element(v.begin(),v.end());
        assert(high<1000000000);
        for(size_t i=1;i<size;i++) {
            const auto &r=matrix[i];
            uint64_t num=0;
            for(int j=0;j<5;j++) num+=v[r[j]];
            uint64_t den=1000+21*(5-r[5]);
            if(k<29) {
                const uint64_t floor=weighted ? 33*high/100 : 1000;
                w[i]=max(floor,1000000*num/(den*4720));
            } else if(weighted) {
                assert(10000000*num<47165*den*v[i]);
                assert(100*v[i]>33*high);
            } else {
                assert(10000000*num<47137*den*v[i]);
                constexpr uint64_t lower[]={330,220,143,59,0,0};
                assert(1000*v[i]>lower[5-r[5]]*high);
            }
        }
        v.swap(w);
    }
}
int main(){
    trie.reserve(states+1);
    build(0,0);
    assert(trie.size()==states+1);
    matrix.resize(trie.size());
    fill_rows(0,0);
    vector<Row>().swap(trie);
    certificate(false);
    certificate(true);
    printf("十六步禁圈 %zu 个状态，逐行检验通过。\n",states);
}
