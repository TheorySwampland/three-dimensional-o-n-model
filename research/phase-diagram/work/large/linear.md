# 边长乘对数幂的分量数已足以控制过渡水平

研究推导，待复核。三维最近邻零场铁磁球面，边长 $L$ 为偶数。以 $n=L^3$ 记体积，
$$
 \chi=\frac1n\mathbb E\left|\sum_i s_i\right|^2,\qquad
                 \ell=\log(2L).
$$
$\partial_{ij}$ 是只在指数内增加一项 $t s_i\cdot s_j$ 后于 $t=0$ 求导。允许已有的最近邻键。

## 结论

任给 $A\ge1$，有常数 $C,p,L_0<\infty$，当 $L\ge L_0$ 时，
$$
 \boxed{\qquad
    \frac{L^2}{A}\le\chi\le A L^2,\quad N\ge C L\ell^p
       \quad\Longrightarrow\quad
     \partial_{ij}\chi\asymp_A \frac{1+|i-j|_\infty}{N}>0
                   \quad (i\ne j).
       \qquad}                                                       \tag{1}
$$
距离为周期距离。特别每个这样的水平只由 $\beta\mapsto\chi_L(\beta)$ 从下向上穿过一次，且在该处 $\chi_L'(\beta)\asymp_A L^3/N$。因为两端极限为 $1,n$，所有命中处的导数均严格正，见[边长平方阶版本](level.md#结论)。此处不要求整条有限体积曲线单调。仍不能固定 $N$ 后放大 $L$。

更精确地，在 $N\ge L$ 时取
$$
      b=\beta/N,\qquad G=(bW+(1-1/N)\chi^{-1}I)^{-1},\qquad
        B(x)=(G*G)(x),\quad \rho=\widehat G(0)^2/(n B(0)).
$$
$W$ 是单位正 Laplace，$G$ 由真实磁化率校准。则
$$
 \boxed{\qquad
   \frac N2\partial_{ij}\chi
      =\rho\,[B(0)-B(i-j)]
             +O_A\left(\frac{L\ell^p}N (1+|i-j|_\infty)\right).
          \qquad}                                                    \tag{2}
$$
这里 $\rho\asymp_A1$，$B(0)\asymp_A L$，$B(0)-B(x)\asymp_A 1+|x|_\infty$ 对 $x\ne0$ 成立。第一、二项由 $\widehat G(0)\asymp L^2$、$\widehat G(k)\asymp L^2/(1+|k|^2)$ 直接求和。末项用[两个平移的差 (4)](periodic.md#取两个平移的差)相同的频率求和，无需该文分量数条件。具体地，$r=1+|x|_\infty$，对 $|k|\lesssim L/r$ 用 $1-\cos$ 的二次项、对其外用常数得上界。下界在 $|k|\le cL/r$ 用二次项和坐标反射，$r\asymp L$ 时只取沿最大距离的一个最小非零频率。

## 附加参数下的光滑性

取[常数模加权](torus.md)，记 $t=L^2h$，$X(t)=\chi(h)/L^2$，以下依参数变动的量在 $t=0$ 与前述无附加耦合量相同。由[点积的全阶累积量](cumulant.md#结论)，
$$
      0\le X'(t)=\frac{N}{2L^4}\operatorname{Var}F_0
                                               \le C X(t)^2 .
$$
故 $0\le t\le c_A$ 时 $X$ 仍在固定正紧区间，所有键非负。这个区间内可用[周期二点修正 (1)](calibrate.md#周期盒二点的第一项修正与两位置的差)，其中 $G$ 改取
$$
 q(h)=h+(1-1/N)/\chi(h),\qquad G(h)=(bW+q(h)I-hP_0)^{-1}.
$$
为简便省略变量，格点修正 $J$ 及 $b$ 在本页微分时固定。

任意整数 $k\ge1$ 有
$$
 \sup_{[0,c_A]}\left(|\partial_t^k X|+
       \max_x|\partial_t^k g(x)|+\max_x|\partial_t^k G(x)|\right)
                                         \le (C_A k)^{C_A k}.        \tag{3}
$$
先说明常数。所引[单腿极化](cumulant.md#极化时的归一化)对含 $2l$ 条腿的块，至多给常数 $(C l)^{C l}$，由子集数、至多 $3^{2l}$ 项及范数和至多 $2l$ 得到。对合计 $2m$ 条腿的所有块相乘仍至多 $(C m)^{C m}$，各块大小之和恰等于 $2m$。分划和块内配对各至多 $(2m)^{2m}$ 种。[颜色求和](cumulant.md#收缩成点积)已在每项中给出所需的 $N^{1-m}$。故只用各腿范数的积时，常数可取 $(C m)^{C m}$。对 $X,g$ 的 $k$ 次微分只加 $k$ 次 $F_0/L^2$ 及 $(N/2)^k$，新加的窗口范数为 $\sqrt X$，所以 (3) 前两项成立。对 $G$ 用频率式。$L^2q$ 及 $L^2(q-h)$ 有正下界，均由 $X$ 作有界次乘除及加法得到。逐次对倒数求导的分组项数及系数和至多 $(C k)^{C k}$，每组因子导数总阶不超过 $k$。故每个频率乘子有同样的相对导数上界，且乘子平均一致有界，给出 (3)。

## 小误差只损失对数幂

对 $Y(t)$ 取
$$
       V(0),\quad\text{或}\quad V(x)-V(0),\qquad
                V(x)=g(x)-G(x)+J(x)/(b N).
$$
[周期二点修正](calibrate.md)分别给出上界
$$
            M_1=C\ell^C L\zeta/N,\qquad
    M_2=C\ell^C (L^{-1}+\zeta\langle x\rangle)/N,\qquad
                         \zeta=1/N+1/L^2 .
$$
有
$$
               |\partial_t Y(0)|\le C\ell^C M_i .                   \tag{4}
$$
为使此处对数只用 $L$，先对 $N Y$ 取粗导数界。由[未校正的精确恒等式 (2)](torus.md#选取质量的恒等式)，
$$
      N V=-G+G*(\bar K g-K)+J/b .
$$
对 $K$，已有的一次 $N$ 配一次协方差，再加 $k$ 次 $F_0/L^2$，故按 (3) 证明，每个位置的 $k$ 次导至多 $(C_A k)^{C_A k}$。显含 $h$ 的系数一阶导数也有界。对 $\bar K$ 粗用位置总数和 $\chi\asymp L^2$ 后，代入上式取卷积，得到 $\sup|\partial_t^k (N Y)|\le L^6(C_A k)^{C_A k}$。

取 $k=\lceil\ell\rceil+2$，在 $[0,k^{-C'}]$ 用 $N Y$ 在零点的 $k-1$ 阶 Taylor 多项式。$C'$ 充分大时余项小于 $L^{-20}$，两种 $N M_i$ 都大于这个数。区间上多项式的上确界至多 $2N M_i$，Markov 不等式给其端点导数至多 $4 k^{2+C'} N M_i$。除以 $N$ 即得 (4)。

## 真正的逐键导数

在 $h=0$ 处，$g(0)=1$ 没有导数，$G$ 的导数为
$$
     \partial_h G(x)=-q'(0) B(x)+\widehat G(0)^2/n .
$$
因而
$$
 \begin{aligned}
       q'(0)&=\rho+\frac{\partial_h V(0)}{B(0)},\\
       \frac N2\partial_{ij}\chi
        &=\partial_h g(i-j)
         =q'(0)[B(0)-B(i-j)]+\partial_h(V(i-j)-V(0)).
 \end{aligned}                                                       \tag{5}
$$
第二行第一步由普通协方差交换两次插入得到。由 $\partial_h=L^2\partial_t$，(4) 给 $q'(0)-\rho=O_*(L^2\zeta/N)$，第二行末项至多 $C\ell^C (L/N)\langle i-j\rangle$，利用 $N\ge L$ 即得 (2)。
