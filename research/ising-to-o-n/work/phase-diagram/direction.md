# Q1　删路的半径损失和方向响应

固定偶周期立方体 $L\ge4$，取任意访问表 $v_i\in\mathbb Z_{\ge0}$。点 $i$ 的球面升至 $N+2v_i$ 维，只用前 $N$ 维作相互作用，将其写成 $R_i w_i$，其中 $|w_i|=1$。用 $\mathbb E_v$ 表示升维模型或相应配对图的期望。给定半径，方向的耦合是 $J_{ij}=\beta R_i R_j$。记 $U=\sum_{ij}w_i\cdot w_j$，无向近邻边只计一次，$g_{ij}(J)=\langle w_i\cdot w_j\rangle_J$，下标 $\beta$ 指方向模型的均匀耦合。

## 一　逐访问表的单侧界

将平均总副本数的损失拆为
$$
\begin{aligned}
 D(v)&=\beta\langle U\rangle_\beta-
                   \beta\mathbb E_v\sum_{ij}R_iR_jg_{ij}(J)=A(v)+B(v),\\
 A(v)&=\beta\{\langle U\rangle_\beta-\mathbb E_v\langle U\rangle_J\},\\
 B(v)&=\beta\mathbb E_v\sum_{ij}(1-R_iR_j)g_{ij}(J).
\end{aligned}
$$
$k_{ij}$ 为残图格边副本数，$k_i=\sum_{j\sim i}k_{ij}$。置 $a=N-3/2$，
$$
 W(v)=\sum_i v_i\mathbb E_v\frac{a}{a+k_i},\quad
 c_i=\prod_{j=0}^{v_i-1}\frac{N+k_i+2j}{N+k_i+2j-1},\quad
 E(v)=\frac12\mathbb E_v\sum_{ij}k_{ij}(c_i-c_j)^2 .
$$
对 $N\ge3,\ 0<\beta\le0.253N$，有
$$
 \boxed{\begin{aligned}
   0\le B(v)&\le\sum_i v_i-W(v)-E(v),\qquad
                  W(v)\ge\frac47\sum_i v_i ,\\
   W(v)&\ge\frac a6\,\mathbb E_v\sum_{ij}(1-R_iR_j) .
 \end{aligned}}                                                     \tag{1}
$$
故半径损失至多消耗总访问数的 $3/7$。证明不需要 $v$ 在真实的路径律下典型。

在[横向二次型](quadratic.md)的 $2q$ 标签图下，$\sum_i v_i=P+q$。给定路径后剩余闭环的平均总步数恰为原图无标签时的平均总步数减 $D(v)$，因此
$$
 \boxed{\quad NV(\langle H_Y\rangle_q-\langle H_Y\rangle)
   =\mathbb E_q[D(v)-P]
   \le q+\mathbb E_q[A(v)-W(v)-E(v)] .\quad}                        \tag{2}
$$
方向项有显式表示。令 $J_{ij}(t)=\beta[1-t(1-R_iR_j)]$，在固定半径下插值，得
$$
 A(v)=\beta^2\mathbb E_v\int_0^1
    \sum_{ij}(1-R_iR_j)
       \operatorname{Cov}_{J(t)}(w_i\cdot w_j,U)\,dt .              \tag{3}
$$
若 $\alpha<\theta$ 发生重入，沿[式 (2) 的标签列](quadratic.md)必有
$$
  \frac1q\int_\alpha^\theta\mathbb E_q[A(v)-W(v)-E(v)]
                                    \frac{d\beta}{\beta}\to+\infty .
$$
这里 $W+E$ 还可换成精确的 $\sum_i v_i-B$。有序点使用精确量时，方向响应和这部分在体积阶相消。因此仅用粗略的 $4/7$ 下界预计仍有损失。

## 二　用残图记录的逆半径

给定半径展开方向模型，则 $k_{ij}$ 的条件均值为 $\beta R_iR_jg_{ij}(J)$。反过来给定残图，半径独立，$R_i^2\sim\operatorname{Beta}((N+k_i)/2,v_i)$，第二参数为零时等于一。故 $\mathbb E[R_i^{-1}\mid\text{残图}]=c_i$。令 $u=N+k_i$，由
$$
 (w-1)^2(w+1/2)-w^2(w-3/2)=1/2
$$
逐因子相乘，得 $c_i^2\le 1+2v_i/(u-3/2)$。因此
$$
 B(v)=\mathbb E_v\sum_{ij} k_{ij}(c_i c_j-1)
     =\tfrac12\mathbb E_v\sum_i k_i(c_i^2-1)-E(v)
     \le\sum_i v_i-W(v)-E(v).
$$
$B(v)\ge0$ 也由此处第一个等号直接可见。另有
$$
 \mathbb E[R_i\mid\text{残图}]
    =\prod_{j=0}^{v_i-1}\frac{u+2j}{u+2j+1}
    \ge \prod_{j=0}^{v_i-1}\frac{u+j}{u+j+1}
    =\frac{u}{u+v_i}.
$$
用 $1-R_iR_j\le (1-R_i)+(1-R_j)$ 求和给出 (1) 末行。

## 三　邻居和的平方

写 $d_i=N+2v_i$，$H_i=\sum_{j\sim i}R_j w_j$，令 $\Phi_d(t)$ 为 $d$ 维单位球面第一分量的矩母函数，$f_d=(\log\Phi_d)'$。把与 $i$ 相接的全部边强同时乘 $t$，积分中心自旋，得到生成函数
$$
 \mathbb E_v t^{k_i}
 =\mathbb E_v\frac{\Phi_{d_i}(t\beta|H_i|)}{\Phi_{d_i}(\beta|H_i|)} .
$$
所以 $k_i$ 的边缘可先抽 $H_i$，再抽 $2n$，其权正比于
$$
            p_n(d,z)=\frac{(z/4)^n}{n!(d/2)_n},
         \qquad d=d_i,\quad z=\beta^2|H_i|^2 .
$$
$(x)_n$ 为上升阶乘。这只使用边缘混合表示。在 $v_i>0$ 时把 $d_i$ 降到 $N+2$ 会使 $2n$ 随机增大，由权的相邻比可见。对固定 $d$，
$$
  C_d(z)=\frac{\sum_n p_n(d,z)a/(a+2n)}{\sum_n p_n(d,z)}
     =\int_0^1 a t^{a-1}\frac{\Phi_d(t\sqrt z)}{\Phi_d(\sqrt z)}dt
$$
是下降凸函数。确实比值是 $d$ 维标准布朗运动从半径 $t$ 出发至首次离开单位球时间 $T$ 的 $\mathbb E e^{-zT/2}$，由径向函数 $\Phi_d(\sqrt z |x|)$ 是平面指数的球面平均，故 Laplace 算子作用为 $z$ 倍，再对停住的有界鞅取期望即可。

记 $M=\max_i\mathbb E_v|H_i|^2$。同一个中心的六个邻点给定另一子格后独立，各条件均值长度不超过 $f_N(\beta|H_j|)$。对三十个交叉项用 $2xy\le x^2+y^2$ 和 Jensen，得
$$
              M\le 6+30 f_N(\beta\sqrt M)^2.                         \tag{4}
$$
这里 $f_d(t)$ 随 $d$ 下降，因为外场下第一分量绝对值的密度正比于 $(1-x^2)^{(d-3)/2}\cosh(tx)$，而 $x\tanh(tx)$ 在正半轴递增。函数 $x\mapsto f_N(\sqrt x)^2$ 凹，理由如下。写 $f=f_N$。级数给
$$
 \frac{f(t)}t=\frac1{N+t f_{N+2}(t)},\qquad
 f'=1-(N-1)f/t-f^2 .
$$
第一式右侧下降，因 $f_{N+2}'$ 为正方差。$f''$ 在零点右邻域由展开 $f=t/N-t^3/[N^2(N+2)]+O(t^5)$ 为负。若在正半轴首次达到零，第二式给
$$
 f'''=-2(f')^2+\frac{2(N-1)}{t^2}(f'-f/t)<0 ,
$$
矛盾。因此 $f(t)f'(t)/t$ 递减，正是所需凹函数在 $x=t^2$ 的导数。

综上对 $v_i>0$ 均有 $\mathbb E_v[a/(a+k_i)]\ge C_{N+2}(\beta^2M)$。余下只需对这个单变量函数给数值下界。

## 四　常数

若 $N\ge24$，由 $f_N'>0$ 知 $f_N(t)/(1-f_N(t)^2)<t/(N-1)$。代入 $t=0.253N\sqrt{19}$ 得 $f_N(t)^2<13/30$，右边比值在 $N=24$ 最大。由 (4) 及右边关于 $M$ 的凹性得 $M<19$。对 $d=N+2,\ z=19(0.253N)^2$，上述分布的平均 $k$ 为 $\bar k=\sqrt z f_{N+2}(\sqrt z)$，满足
$$
 \bar k(N+1+\bar k)< z <\tfrac34 a (N+1+\tfrac34 a).
$$
后一不等式两侧除 $N^2$ 后只需验 $N=24$，右侧递增。于是 $\bar k<3a/4$，由 Jensen 得 $C_{N+2}(z)>4/7$。

对 $3\le N\le23$，下面用有理数检验。$B$ 是 (4) 的候选上界，$r$ 是 $f_N(\sqrt z)/\sqrt z$ 的偶阶连分式截断上界。对 $C_{N+2}$ 的级数，$n=64$ 起相邻比小于 $1/2$，括号下界为 $-4$，故尾部向下最多扣 $8p_{64}$。

为给[窗口上界](window.md)中的 $G(0)$ 同时提供足够精度，写 $6G(0)=\sum_{j\ge0}p_{2j}^{\rm rw}$，其中 $p_{2j}^{\rm rw}$ 为简单随机游走返回概率。这由傅里叶积分按对称性合并奇偶项即得。直接按各轴步数计数给下方代码中的有限和。用 $|\sum_i\cos k_i/3|^{2j}$ 在和非负时的指数上界及平移对称，
$$
 p_{2j}^{\rm rw}\le
 2\left[\int_{-\pi}^{\pi}e^{-2j(1-\cos t)/3}\frac{dt}{2\pi}\right]^3
 \le2\left[\sqrt{\frac3{4\pi j}}(1+3/(8j))+e^{-j/3}\right]^3.
$$
第二步在 $|y|=|2\sin(t/2)|\le1$ 用雅可比 $(1-y^2/4)^{-1/2}\le1+y^2/4$，补成整个实轴的高斯积分，其余部分直接取上界。对 $j>144$ 方括号至多 $1.003\sqrt{3/(4\pi j)}$，故余和小于 $0.473/12$。配合有限和小于 $1.478$ 得 $G(0)<0.253$。据此 (1) 确实覆盖整个候选窗口。

```python
from fractions import Fraction as F
from math import comb

for N,h in enumerate([43,42,41,40,40]+[39]*4+[38]*12,3):
    B=F(h,2)
    z=B*F(253*N,1000)**2
    r=F(0)
    for j in range(16,-1,-1):
        r=1/(N+2*j+z*r)
    assert 6+30*z*r*r < B
    a=F(2*N-3,2)
    p=F(1)
    v=0
    for j in range(64):
        v += p*(7*a/(a+2*j)-4)
        p *= z/(2*(j+1)*(N+2+2*j))
    assert z < 65*(N+130) and v > 8*p

partial=sum(F(comb(2*j,j),36**j)*sum(comb(j,k)**2*comb(2*k,k)
                    for k in range(j+1)) for j in range(145))
assert partial < F(1478,1000)
```
