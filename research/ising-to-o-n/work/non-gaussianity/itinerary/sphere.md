# 同心球面上的时间与一阶条件

**研究推导，待复核。** 采用[平行面的时间](variation.md)的零场 W、牛顿平台和可积纪录。取径向非负光滑紧支 $g$，$\int g=1$，支于开球 $B(0,r_0)$，两端都用 $g$。在任一空间占用聚点 $L$ 上，保留未归一质量 $G(g,g)$。$r>r_0$ 时定义
$$
        X_r=\frac1{4\pi\alpha}\lim_{\epsilon\downarrow0}
                     L\big(\eta_\epsilon(|x|-r)\big),
$$
$\eta_\epsilon$ 为非负光滑紧支近似单位。这里 $X_r$ 是径向时间，并非磁色。

## 多个半径

对 $N\ge3$，上述极限存在于二阶范数。若 $1\le k\le N-1$，任取 $r_i>r_0$，允许相同，则
$$
     \boxed{\quad
      \mathbb E\prod_{i=1}^k X_{r_i}
          =\sum_{\pi\in\mathfrak S_k}\prod_{j=1}^{k-1}
                     \min(r_{\pi_j},r_{\pi_{j+1}}).
       \quad}                                                        \tag{1}
$$
事实上固定有限个半径时，各薄层的球质量仍为 $O(\delta^2)$ 于半径 $\delta\le1$ 的球，故按[固定阶的薄层极限](variation.md#固定次数与参考桥)可将时间链逐项传递到面上，包括最高奇数阶。每个面窗给 $r_i^2$ 乘均匀概率面元，因一次时间系数 $\alpha$ 和分母相消。端势为 $1/r_i$。按球面对称逐个积分，相邻两面之间给 $1/\max(r_i,r_j)$。于是每个次序的乘积恰为 (1) 中一项。

特别地
$$
 \begin{gathered}
       \mathbb E X_r=1,\qquad \mathbb E X_r X_s=2\min(r,s),\\
       \mathbb E\!\left[(X_s-X_r)\prod_{i=1}^k X_{u_i}\right]=0
          \qquad (u_i\le r<s,\ k\le N-2).
 \end{gathered}
$$
第二行因为每个次序中最大的那个半径只和不大于 $r$ 的半径取最小值。故这是连同过去所有低阶多项式的正交性。

## 连续性和二次变差

若 $N\ge5$，可取连续版本。在每个紧区间 $[r,s]\subset(r_0,\infty)$，沿网长趋零的任意确定分割，
$$
   \boxed{\quad
       \sum_{[u,v]} (X_v-X_u)^2
                   \longrightarrow 2\int_r^s X_a\,da
                       \qquad\text{于二阶范数}.
          \quad}                                                     \tag{2}
$$
先由 (1) 对任意 $u<v$ 计算
$$
       \mathbb E(X_v-X_u)^4
                      =24(v-u)^2 v .
$$
具体在有序的四个位置逐个选择半径 $u,v$，给 $u$ 负号。每条相邻边的因子为 $u+(v-u)\mathbf1_{\{\text{两端均选 }v\}}$。交错求和只留覆盖四个位置的边集，故必须选首尾两条，中间可选可不选。用连续性判据即得局部所有低于 $1/4$ 阶的 Hölder 版本。且
$4\pi\alpha X_a\,da$ 就是 $L$ 在半径变量上的边缘，固定紧区间以薄层积分并用二阶界去逼近即可。

对不同格 $J=[u,v]$、$K=[w,z]$ 且 $v\le w$，展开 (1) 还给
$$
     \mathbb E(X_v-X_u)^2(X_z-X_w)^2
                      =8(v-u)(z-w)\left(v+\frac{v-u}{2}\right).
$$
核实系数。在一个次序中，两枚较大半径必须相邻，否则对它们作差分即为零。相邻两枚内部的双差为 $z-w$；与较小半径相接时只看较小半径。余下三种位置依次给较小两点上
$\min(r_1,r_2)r_1,\ r_1r_2,\ \min(r_1,r_2)r_2$
的双差。第一和第三各为 $v(v-u)$，中间为 $(v-u)^2$。每个位置有四种编号，所以合计为
$$
       4(z-w)\big(2v(v-u)+(v-u)^2\big).
$$
因此在网长趋零时主项是 $8u(v-u)(z-w)$，余项为 $O((v-u)^2(z-w))$。

令上面平方和为 $Q$。同格按四阶式之和趋零，不同格用主项求和，得到
$$
        \mathbb E Q^2\longrightarrow
                          8\int_r^s\int_r^s \min(a,b)\,da\,db .
$$
对固定 $b$，在不含 $b$ 的一格上，同样对 (1) 的三个位置求差给
$$
  \mathbb E (X_v-X_u)^2 X_b
       =\begin{cases}
           4 b(v-u),& b\le u,\\
           4v(v-u)+2(v-u)^2,& b\ge v .
          \end{cases}
$$
包含 $b$ 的格用四阶及二阶作 Cauchy，费用 $O(v-u)$。因此 $\mathbb E Q X_b\to4\int_r^s\min(a,b)\,da$，可再积分 $b$。代入平方即得 (2)。

## 仅需检验相邻两面的一阶差

给出一个附加条件，不要求条件化全部过去。设对每一紧半径区间 $[r,s]$，沿某列网长趋零的分割有
$$
       \sum_{[u,v]}\mathbb E
               \left|\mathbb E[X_v-X_u\mid X_u]\right|
                     \longrightarrow0 .                            \tag{3}
$$
则有
$$
       \boxed{\qquad
       \mathbb E[1-e^{-\lambda X_s}]
           =\mathbb E\left[1-\exp\left\{
                    -\frac{\lambda X_r}{1+(s-r)\lambda}\right\}\right]
                      \qquad(\lambda\ge0).
                \qquad}                                             \tag{4}
$$
特别地
$$
          \frac1{s+r}\le\mathbb P(X_s>0)\le\frac1{s-r}.
$$
概率符号仍指未归一质量。这给远球面的非零时间质量首项 $1/s$，并给真实格步离球的相应下界。确实 $X_s>0$ 推出 $s$ 的任意半径邻域都有占用；为读实际离开半径 $s$ 的球，先用稍大的半径再降回。

为证 (4)，令 $\lambda>0$，
$$
       b(u)=\frac{\lambda}{1+(s-u)\lambda},
                     \qquad F(u,x)=1-e^{-b(u)x}.
$$
则 $F_u+x F_{xx}=0$。对每一格作二阶 Taylor。所有所需导数在 $x\ge0$ 一致有界；和式中的三次余项趋零，因为每格三阶绝对差由二、四次矩控制为 $O((v-u)^{3/2})$。混合时间差的余项同样可和。一次空间项用 (3)。二次项使用 (2) 乘以连续读数 $F_{xx}(u,X_u)$。具体先用粗分割上的左端读数代替，固定粗分割时，细分割跨粗分点的少数格用四阶界略去。每个完整粗格用 (2)，再令粗网长趋零，因路径连续、乘子有界及总平方和一致二阶有界。于是两项主值相消，得 (4)。

送 $\lambda\to\infty$，上界由 $1-e^{-y}\le y$ 给出，下界用 $1-e^{-y}\ge y/(1+y)$，在概率测度 $X_r\,d\mathbb P$ 下对 $1/(s-r+X_r)$ 作 Jensen，$\mathbb E X_r^2=2r$。尚未由 (1) 的有限阶正交推出 (3)；(4) 也只关于一份径向时间，没有给一般形状的命中或整条零场轨迹。
