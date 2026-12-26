# 多份独立读数和高次同号荷的二次增压

研究推导，待复核。三维最近邻铁磁单位球面，固定有限 $N\ge2,\ \beta>0,\ m_*(\beta)=0$。在体积 $V=L^3$ 的偶周期盒上记零场律为 $\mu_L$。对单点实读数 $F$，用 $P_F(t)$ 记 $\log\mu_L e^{t\sum_i F_i}$ 除以 $V$ 的极限。也允许读数依赖有限份独立副本。

## 结论

取 $z=X+\mathrm i Y$，$X,Y$ 是两根正交轴。令
$$
     k_0=11\quad(N=2,3),\qquad k_0=6\quad(N\ge4).
$$
对每个固定 $k\ge k_0$ 都有
$$
 \boxed{\quad
     P_{\Re z^k}(t)\le C_k t^2,\qquad
     \log\mu_L\exp\Re\sum_{ij} v_{ij} z_i^{r_{ij}} z_j^{k-r_{ij}}
                 \le C_k\sum_{ij}|v_{ij}|^2+o_L(V).
       \quad}                                                       \tag{1}
$$
第二式可取任意确定复表，按有向最近邻键求和，$0\le r_{ij}\le k$ 任意取整。余项与表无关，只断言除以体积后消失。对 XY 且 $\beta<\beta_c$，[三份场的高斯尾](../xy/third.md)从三阶起已有全格有限支撑的更强结论，(1) 还包括零磁化的起点。

## 再添一份独立读数

称有界单点读数 $F$ 有指数 $a\in(0,1/2]$，若 $P_F(t)\le C|t|^{1/(1-a)}$ 对一切实 $t$ 成立。有界性使我们只需考虑小 $t$。按[实场棋盘](../centerstep/repeat.md#三维中两个独立副本)，
$$
       \log\mu_L e^{v\cdot F}\le C\sum_i |v_i|^{1/(1-a)}+o_L(V)
                                                                    \tag{2}
$$
对任意实表一致。有限份副本的层算子是原层算子的张量积，故单点读数可以是各份分量的乘积。于是[低秩估计 (2)](../response/entropy.md#任意低秩投影)对任一正交投影 $Q$、任一扰动概率 $\nu$ 仍给出
$$
       \limsup_L V^{-1}\nu\|Q F\|_2^2\le C(d+b)^{2a},
       \qquad
       \limsup_L V^{-1}D(\nu\Vert\mu_L)\le d,\quad
       \limsup_L V^{-1}\operatorname{rank}Q\le b .                 \tag{3}
$$
$a=1/2$ 时同一网点证明最后的 Jensen 步为等号。这里 $\mu_L$ 随读数包含所用全部副本。

设 $W$ 的指数为 $a$，另一份独立的 $F$ 指数为 $f$，且 $F$ 满足[零和表的梯度高斯上界](../center/dilate.md#结论)。取 $0<d\le1$，现在 $\nu$ 是联合扰动，熵密度上极限至多 $d$。按链式公式，两边缘及给定 $W$ 所在副本后的平均条件熵密度都至多有此上界。按 $\sqrt{-\Delta}<q=d^{1/3}$ 取低频投影 $Q$，秩至多 $C(1+V q^3)$。在两份边缘用 (3) 及 Cauchy 得
$$
       \limsup_L V^{-1}|\nu(W\cdot Q F)|\le C d^{a+f}.
$$
高频则给定第一组副本，在 $F$ 上用零和表 $s(I-Q)W$。熵变分付 $d/|s|$ 加上 $C|s|$ 乘相应的 Green 二次型每点均值。对 $u=2^j q$ 至格频上限，逐壳用 (3)，优化得
$$
 \begin{aligned}
    \limsup_L V^{-1}|\nu(W\cdot(I-Q) F)|
       &\le C\sqrt d\left(\sum_{u\ge q} u^{-2}(d+u^3)^{2a}\right)^{1/2}\\
       &\le C_a\begin{cases}
                d^{1/6+a}, &a<1/3,\\
                \sqrt{d\log(2/d)}, &a=1/3,\\
                \sqrt d,&a>1/3 .
              \end{cases}
 \end{aligned}                                                       \tag{4}
$$
由此 $a\ne1/3$ 时，点乘读数 $W_i F_i$ 可以取指数
$$
                 \min\{a+f,\ a+1/6,\ 1/2\}.                         \tag{5}
$$
具体地对 $t\sum W_i F_i$ 的真实倾斜沿子列令熵密度收敛到 $d$，取上界 $\sup_{d\ge0}(C |t| d^{a'}-d)$，其中 $a'$ 是 (5)。熵密度趋零时先用任意固定的正预算，再送至零。超过一的预算用有界性。因 $d$ 固定后壳数有限，(2) 的余项不要求速率。
## 选取初值

由[共同的弱场上界](../sampling/sparse.md)对 $X$ 可取 $f=3/64$。独立的 $k$ 份 $X$ 的乘积按 (5) 逐次可取 $\min(3k/64,1/2)$，途中没有 $a=1/3$，故十一份即够。每份可独立换轴。

若 $N\ge4$，对 $X^2-Y^2$ 或 $2XY$ 可取 $f=4/21>1/6$，见[四次谐波的输入](../centerstep/repeat.md#四次谐波)。两份这类读数的乘积用 (5) 已得 $a=f+1/6>1/3$。第三份后即有 $1/2$，对三份以上以及再附加一份独立的 $X$ 均然。这里两份时无须取[优化后的指数](../response/entropy.md)。

## 回到同一份

对任意 $l$ 枚带号标签 $Z_b$，每枚是任意点的 $z$ 或 $\bar z$，写 $c_j=\mu_L(\prod_{b=1}^l Z_b^j)$。由[整倍复制 (1)](../centerstep/repeat.md#有限图的标签)，
$$
       c_k\le C_k^l c_1^k,\qquad
       c_{2j+r}\le C_{2j+r}^l c_2^j c_1^r \quad(j\ge1,\ r=0,1).
$$
第二式把 $c_k^{2/k}$ 估计 $j$ 次，余下的 $c_k^{1/k}$ 在 $r=1$ 时估计一次。指数级数逐阶用上式，因而 $\Re z^k$ 的非负场增压至多是相应的独立复读数乘积实部在 $C_k$ 倍场的增压。负场只需转轴。乘积实部展开成有限项，每项均为上节独立读数的乘积，再用 Hölder 即得 (1) 的第一式。第二式用[真键合并 (2)](carry.md)和 (2)。

## 无限格没有余项

以 $\pi$ 表示零场平移不变参考态。由[周期极限及分类](../../input/README.md#哪些温度必须分清)，周期律局部收敛到 $\pi$。对有限支撑的 $v$ 直接使用 (2) 在取余项前的棋盘式
$$
      \log\mu_L e^{v\cdot F}\le\sum_i P_{F,L}(v_i),\qquad
      P_{F,L}(t)=V^{-1}\log\mu_L e^{t\sum_i F_i}.
$$
零位置完全不贡献。先固定表再取极限，用 (1) 及真键合并得
$$
 \boxed{\qquad
     \log\pi\exp\Re\sum_{ij} v_{ij} z_i^{r_{ij}}z_j^{k-r_{ij}}
                       \le C_k\sum_{ij}|v_{ij}|^2 .
       \qquad}                                                       \tag{6}
$$
同理，已得二次增压的独立副本乘积也有 (6) 的单点版。若每点各选方向，可将同阶去迹对称张量用有限个固定方向的同号复张量展开，系数一致有界，分别使用 (6) 再以 Hölder 合并。这里没有将全格参考态的估计预先用于任意 Gibbs 态。
