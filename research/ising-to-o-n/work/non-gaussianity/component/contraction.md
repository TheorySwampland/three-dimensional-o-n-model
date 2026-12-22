# 局部磁腿的一次收缩

**研究推导，待复核。** 续[第二次响应](second.md)，沿用该文 $b,b_0,\epsilon=N^{-1/2},\rho=N^{-3/4}\Lambda,\Lambda=\log(2N)$ 等记号。只需 $1\le R\le\sqrt N$。平滑窗 $f,h$ 一律为固定紧支光滑函数按 $R^{-5/2}f(i/R)$ 取样。另允许点窗对 $(x,u)$，代表 $D(x,u)$，其中 $x$ 为格点，$u$ 有限支撑，
$$
                  \sigma(u)\le1,\qquad\|u\|_1\le N^{1/4}.             \tag{1}
$$
记满足 (1) 的实窗为许可窗，$v$ 亦表任一许可窗。下文把条件 (1) 用在热核时只需[保留位置的对角测试](local.md)。

## 读数及主项

取有限表的平滑窗对 $(f_a,h_a)$，$F$ 为这些 $D$ 的有界 $C^1$ 函数，导数有界，或者直接是一份 $D(f,h)$。$H$ 允许是 $F$ 乘最多三份点窗对的读数，也可只取点窗对的乘积。可以在任意位置先减均值，例如
$$
     H=D(i,v)\{D(x,u)F^\circ-\mathbb E[D(x,u)F^\circ]\}.
$$
各乘积都只有至多一份 $F$，$F^\circ=F-\mathbb E F$。记 $\partial_a H$ 为对某份 $D$ 的偏导，窗对分开编号。减去的期望视为常数。

按[单行及双行界 (3)](radial.md#单行的任意固定次矩)，各个 $H$ 的一阶范数及 $\mathbb E|\partial_a H|$ 一致有界。二阶范数 $\|H\|_2\lesssim\Lambda^3$。后一式只在 $F$ 为线性读数时需要解释。其绝对值由自旋有界至多 $C N$，二阶范数一致有界。各点腿在 $C'\Lambda$ 处截断，由该页的单行小指数矩和 Hölder，截掉部分的费用任意小。各个预先减去的期望已有常数界。

记 $A^H_{ij}=\mathbb E D_{ij}H$，$\theta_i^H=\mathbb E Z_i H$，
$Z_i=b\sum_{j\sim i}D_{ij}$。任一窗对 $(a,d)$ 定义
$$
 \begin{aligned}
     L^{ad}_{ij}&=2\langle B_{ij},(1-\mathcal P)B_{ad}\rangle,\\
     c_i^{ad}&=a_i(Kd)_i+d_i(Ka)_i,\quad
      m^{ad}=P*((Ka)(Kd)),\qquad z_i^{ad}=2m_i^{ad}-c_i^{ad}.
 \end{aligned}
$$
如[近邻投影 (2)](second.md#近邻的投影项)，$L^{ad}$ 对角为零，且
$$
      b_0\mathcal L_i L^{ad}_{ij}
             =a_i(Kd)_j+d_i(Ka)_j-2m_i^{ad} K_{ij}.
$$
每种 $L^{ad}$ 在两份 $\sigma$ 范数上有一致双线性界，由正交投影及 $K$ 的上界即得。用上标 $H$ 表以上各项对所有窗对按 $\mathbb E\partial_a H$ 加权相加。平滑窗及点窗给出
$$
         |z_i^{fh}|\lesssim R^{-2},\qquad
         |z_i^{xu}|\lesssim(1+|i-x|)^{-1}.                          \tag{2}
$$
前者见所引页。后者用 $|(K u)_i|\lesssim1$，$|u_i|\le1$ 及
$|P(j)|\lesssim(1+|j|)^{-4}$，其绝对值同 $(1+|\cdot|)^{-1}$ 卷积仍有相同的一次衰减。按 $|i-j-x|\ge|i-x|/2$ 或其反面求和即可。

## 两层估计

有如下误差界。
$$
 \boxed{\begin{aligned}
      \|\theta^H-z^H\|_\infty
       &\lesssim \Lambda^4 N^{-2/5}+N^{-3/8} R^{-2}
                             &&\text{至多三份点窗},\\
      \|\theta^H-z^H\|_\infty
       &\lesssim \Lambda^5 (N^{-1/2}+N^{-3/8}R^{-2})
                             &&\text{至多两份点窗}.
 \end{aligned}}                                                       \tag{3}
$$
特别地，只有一枚位置 $x$ 的点窗时，其主项在离开该位置以后有衰减。两层中均可在格距固定后任意选择这些点及它们的另一端窗。

写 $a=(b_0/b)(\theta^H-z^H)$，$U=A^H-(b_0/b)L^H$。由[精确行方程 (4)–(5)](second.md#精确的行方程)直接得到
$$
     b_0\mathcal L_i U_{ij}=-a_i K_{ij}+E_{ij},\qquad
       |U(w,v)|\lesssim\Lambda^3\sigma(w)\sigma(v),
$$
后者对任意有限实窗。行误差乘 $b/b_0$ 为
$$
   -\theta_i^H (g-K)_{ij}
       +\frac{1-\delta}{N} A^H_{ij}
       -\epsilon\,\mathbb E[Z_i D_{ij}(H-\mathbb EH)]
       +B^H_{ij}.                                                    \tag{4}
$$
这里 $\delta\in[0,2]$ 是端点方程参数。$B^H$ 为梯度项减去确定的 $K$ 主项，具体如下。


每个有序窗对 $(q,d)$ 提供
$$
 q_i\mathbb E\,W
     \{ C(v,d)-C(i,v)C(i,d)-K(v,d)+K(i,v)K(i,d)\},
          \qquad W=\partial_{(q,d)} H .
$$
还须加上交换 $q,d$ 的一份。先把 $C$ 换成 $g$。$\|W\|_2\lesssim\Lambda^3$，故用双行二次矩及单行四次矩，这一步至多付 $C\epsilon\Lambda^3 |q_i|$。再换成 $K$，由 $\mathbb E|W|\lesssim1$ 及[全格二点界 (2)](radial.md#单行的任意固定次矩)，至多付
$$
          C\rho |q_i|(1+\|d\|_1)\|v\|_1 .
$$
下文 $\omega_i$ 是对所有点窗 $(x,u)$ 求和的
$\mathbf1_{i=x}+|u_i|$，$\nu_i$ 是同样求和的 $(1+|i-x|)^{-1}$。从而
$$
     |B^H(i,v)|\lesssim \epsilon \Lambda^3(R^{-5/2}+\omega_i)
                 +\rho(R^{-2}+N^{1/4}\omega_i)\|v\|_1 .             \tag{5}
$$

先对 (4) 中的三项乘积直接取矩。$Z_i,D(i,v)$ 及至多三枚点窗均有任意固定次矩一致界，剩下 $F$ 只用二次矩。由 (2)、(5) 可在[局部热核测试 (1)](local.md)用
$$
 \begin{aligned}
        e_i&=C\epsilon\Lambda^3,\\
        h_i&=C\rho(\|a\|_\infty+R^{-2}+\nu_i+N^{1/4}\omega_i).
 \end{aligned}
$$
用测试半径 $A=N^{1/5}$，吸收 $C\rho A\|a\|_\infty$。$\nu_i$ 在 $h_i$ 表中只付对数，$\omega_i$ 只付常数。得到
$$
     \|a\|_\infty\lesssim \Lambda^3(A^{-2}+\epsilon\sqrt A)
               +\rho A R^{-2}+\rho\Lambda+\rho N^{1/4},
$$
给出 (3) 首行。

若只有至多两份点窗，对每个 $i,v$ 固定后另取
$$
                     H'=D(i,v)(H-\mathbb EH).
$$
(4) 的三项乘积期望就是 $\theta_i^{H'}$。在 $z^{H'}$ 中，新添的窗对系数为零。其余窗对系数仍有一致界，所以 (3) 首行给出
$$
             |\theta_i^{H'}|
       \lesssim\Lambda^4 N^{-2/5}+R^{-2}+\nu_i.
$$
故保持 $h_i$，换用
$$
          e_i=C\epsilon\Lambda^4(N^{-2/5}+R^{-2}+\nu_i+\omega_i).
$$
其中 $N^{-1} A^H$ 也在此界内。再取半径 $N^{1/4}$。此时 $\nu_i,\omega_i$ 在 $e_i$ 表中都只付常数，不随半径增长。代入即得 (3) 第二行。

## 一份点窗乘中心化磁窗

置
$$
          M=\sup_{x,u}|\mathbb E D(x,u) F|,\qquad
                     T=D(x,u) F^\circ ,
$$
上确界中的 $u$ 满足 (1)。已有 $M\lesssim1$。下面证明
$$
 \boxed{\quad
       |\theta_i^T|\lesssim R^{-2}+\Lambda^5 N^{-4/5}+\epsilon M
                  \quad\text{对所有 }i,x,u .
       \quad}                                                       \tag{6}
$$
第一，由于 $\mathbb EF^\circ=0$，$z^T$ 只有平滑窗主项。取 $H'=D(i,v)(T-\mathbb ET)$。与上面一样，新添的点窗系数为零。原点窗的系数为 $\mathbb E D(i,v)F^\circ$，至多 $M$。由 (3) 第二行有
$$
       |\theta_i^{H'}|\lesssim \Lambda^5 N^{-1/2}+R^{-2}+M\nu_i .
$$

第二，(5) 里原点窗微分的部分可以改进。在 $i=x$ 的项把 $C=g+\epsilon D$ 代入，常数项严格消失，一次项为
$$
      \epsilon\left\{ A^F(v,u)-g(i,v)A^F(i,u)-g(i,u)A^F(i,v)\right\},
$$
按 $v$ 逐点求和及 $|g(i,v)|\lesssim\|v\|_1$，至多付 $C\epsilon M\|v\|_1$。二次项至多付 $C\epsilon^2$，用单行四次矩。另一个含 $u_i$ 的项交换两窗，同样成立。因此原点窗的总费用至多
$$
                C(\epsilon M\|v\|_1+\epsilon^2)\omega_i .
$$
代回 (4)，平滑窗微分仍按 (5) 计，局部测试可以用
$$
 \begin{aligned}
     e_i&=C\{\epsilon^2\Lambda^5+
         \epsilon\Lambda^3 R^{-2}+\epsilon M\nu_i\},\\
     h_i&=C\{\rho(\|a\|_\infty+R^{-2})+\epsilon M\omega_i\}.
 \end{aligned}
$$
取半径 $A=N^{2/5}$。上式两项含 $M$ 的费用合计只有 $O(\epsilon M)$，由局部测试末段的求和界。$\Lambda^3/A^2$ 及 $\epsilon^2\Lambda^5\sqrt A$ 均在 (6) 内。吸收含 $\|a\|_\infty$ 的费用，加回 $z^T$ 即证。特别 (6) 的最后一项没有对数损失。
