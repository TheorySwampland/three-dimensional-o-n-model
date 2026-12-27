# 任意阶球谐表的无内部边积和式

**研究推导，待复核。** 将[任意无迹二次词](twinword.md)的缩放用于不同的次数。这里另需证明所有无迹张量都能用同一根纵轴实现，并控制次数增大时的展开代价。以下不假设 W。

## 结论

固定 $N\ge3$，任意有限零场铁磁单位球面图。中心 $x_i$ 上给定 $d_i\ge1$ 阶的完全对称无迹实或复张量 $T_i$，写 $D=\sum_i d_i$。令 $G_{ij}=\mathbb E[z_{x_i}\bar z_{x_j}]$，$z=s^1+\mathrm i s^2$。按 $d_i$ 次复制各行列，删除同一中心编号的整个方块，得 $D$ 阶阵
$$
             B_{ia,jb}=\mathbf1_{i\ne j}G_{ij},
                      \qquad 1\le a\le d_i,\quad 1\le b\le d_j .
$$
中心编号不同而实际格点相同也允许。则
$$
   \boxed{\qquad
       \left|\mathbb E\prod_i T_i(s_{x_i},\ldots,s_{x_i})\right|
         \le C_N^D\sqrt{\operatorname{per} B}\,
                                      \prod_i\|T_i\|_{\rm HS}.
             \qquad}                                                \tag{1}
$$
若 $D$ 为奇数，左边恒零。各固定表可从有限图传到任意局部极限。右边是有向置换的积和式开方，允许没有对应逐腿完美配对的置换；本页没有对每种配对逐图作估计。只有二次中心时可直接用[不复制行列的上界](twinword.md#有限图)。

## 同一根纵轴的指数代价

取实单位向量 $e$。每个 $d$ 阶对称无迹张量 $T$ 都可写为
$$
   T=\sum_j c_j(e+\mathrm i u_j)^{\otimes d},\qquad
      u_j\perp e,\quad |u_j|=1,\qquad
                         \sum_j |c_j|\le C_N^d\|T\|_{\rm HS}.        \tag{2}
$$
为证此，先取同一空间的任意测试张量 $S$，写 $P(x)=S(x,\ldots,x)$，令 $M=\sup_{u\perp e,\ |u|=1}|P(e+\mathrm i u)|$，这里 $u$ 为实向量。若 $w\in e^\perp\otimes\mathbb C$ 满足双线性 $w\cdot w=1$，则
$$
                        |P(e+\mathrm i w)|
                              \le (2d+1)(2|w|)^d M .
$$
右侧 $|w|$ 为通常复欧氏范数。确实 $w=a\cosh t+\mathrm i b\sinh t$，$a,b$ 是两个正交的实横向单位向量，$t\ge0$。将次数至多 $d$ 的三角多项式 $P(e+\mathrm i(a\cos v+b\sin v))$ 在 $v=\mathrm i t$ 求值。每个 Fourier 系数模至多 $M$，且 $e^t\le 2|w|$。

再取任意两根正交实单位向量 $n,m$，令 $z=n+\mathrm i m$。当 $z\cdot e\ne0$，将 $z$ 除以 $z\cdot e$ 就得到上述 $e+\mathrm i w$，且 $|z\cdot e|\,|w|\le\sqrt2$。故 $|P(z)|\le C^d M$。零内积情形用连续性即可。

在固定 $n$ 的正交补内均匀平均 $m$。因为 $S$ 无迹，对一对槽在 $n^\perp$ 内缩并等于在两槽都填入 $n$ 再乘负一。于是
$$
  \mathbb E_m P(n+\mathrm i m)=
    P(n)\sum_{0\le k\le d/2}\binom d{2k}
          \frac{(2k-1)!!}{(N-1)(N+1)\cdots(N+2k-3)} .
$$
$k=0$ 的项取一。所有系数为正，故 $\sup_{|n|=1}|P(n)|\le C^d M$。实向量上的多线性极化将每个张量元以 $d^d/d!$ 乘这个上界控制。再乘 $N^{d/2}$ 得 $\|S\|_{\rm HS}\le C_N^d M$。

取所有 $(e+\mathrm i u)^{\otimes d}$ 及其单位复数倍的凸包。它在无迹张量空间内紧，且上面的对偶估计表明它包含半径 $C_N^{-d}$ 的 Hilbert–Schmidt 球。这里用实内积时，单位复数倍使支撑函数正好是绝对值上确界。由凸包定义得到 (2)。

## 缩放和重数

由 (2) 只需在各中心用 $T_i=(e+\mathrm i u_i)^{\otimes d_i}$。记 $Z_i=(e+\mathrm i u_i)\cdot s_{x_i}$。任取 $r_i>0$，按[同一纵轴零向量](twinword.md#每个中心各取一种零向量)的非负系数和一元 Hadamard 证明，
$$
       0\le\mathbb E\prod_i Z_i^{d_i}
             \le \exp\left(\tfrac12\sum_{i\ne j}G_{ij}r_i r_j\right)
                                          \prod_i d_i!\,r_i^{-d_i}.
$$
即使同一中心有许多腿，其二阶系数仍没有同编号项。

取 $A=B+\epsilon\mathbf1\mathbf1^{\mathsf T}$，在所有 $D$ 枚编号腿上按[对称缩放](twinword.md#两次同号给对称缩放)选 $v_{ia}>0$ 使 $\operatorname{diag}(v)A\operatorname{diag}(v)$ 为双随机阵。因同组的各行相同，组内 $v_{ia}$ 相同。令 $r_i=d_i v_{i1}$，则上式指数内的和至多 $v^\mathsf T A v=D$。又
$$
        \prod_i d_i!\,r_i^{-d_i}
             =\prod_i\frac{d_i!}{d_i^{d_i}}\prod_{ia} v_{ia}^{-1}
               \le \left(\frac{D^D}{D!}\operatorname{per}A\right)^{1/2}.
$$
最后送 $\epsilon\downarrow0$ 即得 (1)。此处每条腿只付一次固定常数；直接逐个选择不同纵轴以后再作三角不能保证这一点。
