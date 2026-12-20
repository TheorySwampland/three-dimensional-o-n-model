# Q1　缩放单轴振幅的条件随机序会反向

在三维最近邻 $O(3)$ 模型的任意偶周期立方体（边长 $n\ge8$）上，令
$$
                       u_i=\beta(s_i^1)^2 .
$$
给定 $u$，第一轴符号是边强 $\sqrt{u_i u_j}$ 的零场 Ising 模型。因此 $\beta\langle s_x\cdot s_y\rangle$ 是某个与 $\beta$ 无关的递增函数的期望，即 $3\sqrt{u_xu_y}\langle\sigma_x\sigma_y\rangle_u$。同温下 $u$ 的确有 FKG，见[分块半径](../continuity/permanent.md#对较高维度的推论)。

但是，设 $b=2/3$。存在任意接近 $b$ 的 $\beta'>b$、正阈值 $\tau$ 和公共支撑内部一个非空开集的外部振幅 $u_{\ne0}$，使
$$
 \Pr_{\beta'}(u_0\le\tau\mid u_{\ne0})
             >\Pr_b(u_0\le\tau\mid u_{\ne0}).                         \tag{1}
$$
反向不等式在两侧外部振幅作充分小的扰动时仍成立，包括使 $\beta'$ 一侧的外部振幅严格逐点更大。因此不能靠单点条件随机序耦合这两份振幅律。这不否定整体随机序，更不构成相图重入。

## 一个局部环境

置 $v_i=\beta-u_i$。积分掉符号和其余两轴的角度后，$u$ 的密度正比于
$$
 \prod_i u_i^{-1/2}\ Z_1(u) Z_2(v),
 \qquad Z_d(a)=\int\exp\Big(\sum_{i\sim j}^{\rm 无向}
       \sqrt{a_i a_j}\,\omega_i\cdot\omega_j\Big)\prod_i d\sigma_{d-1}(\omega_i).
$$
这是单轴投影均匀以及给定投影后剩余方向均匀的直接结果。两个配分函数对各平方半径解析，因为展开后每点奇次项消失。

先在闭支撑中取极限环境。六个邻点及六点 $\pm(e_i+e_j)$（$1\le i<j\le3$，两符号同向）的 $u$ 为零，其余非原点的 $u$ 为 $b$。变温时保持这些数不变。令 $x=u_0$，$w=1-x/b$。第一轴配分与 $x$ 无关。基准温度 $b$ 下，第二块中定住原点角为零，正、负两组独立，每组有三个邻点 $\theta_i$、三个连接点 $\psi_i$，后者依次连接 $\theta_i,\theta_{i+1}$，下标循环。写
$$
  F(h,c)=\int \exp\Big(h\sum_i\cos\theta_i
         +c\sum_i[\cos(\theta_i-\psi_i)+\cos(\psi_i-\theta_{i+1})]\Big)d\omega ,
$$
$d\omega$ 是六个圆周 Haar 概率的乘积。取 $h=b\sqrt w,\ c=b$，记 $T(w)=F(h,b)$，$M=b\partial_c F(h,b)$，$V$ 为在同一积分中插入 $\cos(\psi_1-\psi_2)$，$E=T'(w)$，$R=(M+(1+w)E)/b$。基准条件密度正比于 $x^{-1/2}T(w)^2$。

## 对逆温度求右导

固定 $x$。活跃的原点键强为 $\sqrt{(\beta-x)\beta}$，组内其它键强为 $\beta$，故每组的导数为 $R$。对基准 $v_i=0$ 的点，新增的一阶项为
$$
       \tfrac14\left|\sum_{j\sim i}\sqrt{v_j}\,\omega_j\right|^2 .
$$
这是单个圆周积分的二阶 Taylor 系数。涉及两个或以上零半径点的项若不消失，展开中每点次数至少二，合计至少二阶小量。上式中的单邻平方项只给与 $x$ 无关的倍数，因所有原点邻点均活跃。剩余交叉项分两种。

* 六个 $e_i-e_j$（$i\ne j$）各接两个异组邻点。每组邻点平均余弦为 $2\sqrt w\,E/(3bT)$，正弦平均为零，故总贡献为 $6(b/2)(2\sqrt w\,E/(3bT))^2 T^2$。
* 两点 $\pm(e_1+e_2+e_3)$ 各接同组三个连接点，给出 $6(b/2)TV$。其余零半径点至多接一个活跃点。

所以 $Z_2$ 的导数略去某个常数乘 $T^2$ 后为
$$
                B=2TR+\frac{4w}{3b}E^2+3bTV .
$$
设 $\mathcal L(P)=\int_0^1 P(1-r^2)dr$。对条件分布先将左尾概率除以 $\sqrt\tau$ 再令 $\tau\downarrow0$，所得是原点 $x=0$ 的光滑密度因子乘二除以归一化积分。后者在 $b$ 下等于 $2\sqrt b\,\mathcal L(T^2)$。对这个比值取对数再求右导，正号等价于
$$
 \boxed{\quad \frac{B(1)}{T(1)^2}\mathcal L(T^2)
                     -\mathcal L(B)-\frac{T(0)^2}{2b}>0 .\quad}       \tag{2}
$$
最后一项来自上限 $x=\beta$ 的移动。所略的常数乘 $T^2$ 自动抵消。式 (2) 成立即先选 $\beta'$，再取充分小的正 $\tau$，得到严格不等式。最后按外部振幅的连续性移入公共开支撑。连续性也可将积分中的 $x$ 换成 $\beta r^2$ 后直接看到。

## 有理数证书

将九条边各自的指数截至 12 次。对 $e^{b y\cos\phi}$ 的截断，频率 $i$ 的系数是
$$
 A_i(y)=\sum_{\substack{|i|\le k\le12\\ k-i\ {\rm 偶}}}
       \frac{(y/3)^k}{((k+i)/2)!((k-i)/2)!}.
$$
三条两段路在中点积分后各有一个整数频率 $i,j,k$。三个邻点积分要求径向键频率为三个循环差（符号无关）。记 $P=A_{i-j}(\sqrt w)A_{j-k}(\sqrt w)A_{k-i}(\sqrt w)$，$g_i=A_i(1),l_i=A'_i(1),u=g_i g_j g_k$。截断量为
$$
 (t,m,v)=\sum_{i,j,k=-12}^{12} Pu\,(u,6l_i g_jg_k,g_{i+1}g_{j+1}g_k).
$$
第二项按六条组内边对称求导。第三项用插入 $e^{\mathrm i(\psi_1-\psi_2)}$ 的实值积分，前两条路的两段频率分别为 $(i,i+1),(j+1,j)$，在共享邻点的偏移抵消。置 $e=t', r=(m+(1+w)e)/b$。

$T,R,E,V$ 分别在相应小写量和它加 $\epsilon=10^{-6}$ 之间。确实 Fourier 展开保留的系数非负，三个径向频率之和为零保证只含 $\sqrt w$ 的偶幂。设各边指数项的总阶为 $J$，在 $0\le w\le1$ 求导的额外因子至多 $(J+1)/b$，因为 $(1+w)E$ 至多消耗全部径向次数而 $M$ 消耗其余次数。任何遗漏至少有一边阶数达到 13，令该边阶数减去 13 并用阶乘界，余下九边总强度至多 $9b=6$，尾和至多
$$
             9 e^{6} b^{13}(14+6)/(13!\,b)<10^{-6}.
$$
这里指数中的 $e$ 为自然常数。取 $e^6<404$ 可由指数级数截到 24 项再几何估尾。以下只需整数和分数运算，使用 $\mathcal L(w^i)=4^i(i!)^2/(2i+1)!$。末行给 (2) 左端严格大于 $0.025$。

```python
from fractions import Fraction as F
from math import factorial as fac
from itertools import product
K = 12
b = F(2,3)
D = 3**K * fac(K)
def coefficient(i):
    a = [0]*(K+1)
    for k in range(abs(i),K+1,2):
        a[k] = D//(3**k*fac((k+i)//2)*fac((k-i)//2))
    return a
def add(*polys):
    p = [0]*max(map(len,polys))
    for a in polys:
        for i,x in enumerate(a):
            p[i] += x
    return p
def mul(*polys):
    p = [1]
    for a in polys:
        q = [0]*(len(p)+len(a)-1)
        for i,x in enumerate(p):
            if x:
                for j,y in enumerate(a):
                    if y:
                        q[i+j] += x*y
        p = q
    return p
I = range(-K,K+1)
A = {i: coefficient(i) for i in range(-2*K,2*K+1)}
g = {i: sum(a) for i,a in A.items()}
l = {i: sum(k*x for k,x in enumerate(a)) for i,a in A.items()}
acc = [[0]*(3*K//2+1) for _ in range(3)]
for i,j,k in product(I,repeat=3):
    if max(abs(i-j),abs(j-k),abs(k-i)) > K:
        continue
    P = mul(A[i-j],A[j-k],A[k-i])
    u = g[i]*g[j]*g[k]
    for row,c in zip(acc,(u,6*l[i]*g[j]*g[k],g[i+1]*g[j+1]*g[k])):
        for d,x in enumerate(P[::2]):
            row[d] += x*u*c
t,m,v = [[F(x,D**9) for x in row] for row in acc]
e = [i*t[i] for i in range(1,len(t))]
r = mul([1/b],add(m,mul([1,1],e)))
def B(t,r,e,v):
    return add(mul([2],t,r),mul([0,4/(3*b)],e,e),mul([3*b],t,v))
def L(a):
    return sum(x*F(4**i*fac(i)**2,fac(2*i+1)) for i,x in enumerate(a))
eps = F(1,10**6)
assert 9*404*b**13*20/(fac(13)*b)<eps
assert sum(B(t,r,e,v))/(sum(t)+eps)**2 > F('6.9726')
assert L(mul(t,t)) > F('6.3578')
assert L(B(*(add(a,[eps]) for a in (t,r,e,v)))) < F('41.5470')
assert (t[0]+eps)**2/(2*b) < F('2.7576')
assert F('6.9726')*F('6.3578')-F('41.5470')-F('2.7576') > F('0.025')
```
