# 指定终点的谐波删根律和有向树的活动率

有限铁磁单位球面图，$N\ge3$，各点沿 $T$ 有非负场 $h_i$，$Y,Z$ 为空轴。记 $\zeta=T+\mathrm i Z$、$\eta=Y+\mathrm i Z$，非负表 $f,g$ 的线性组合以下标表示。写
$$
        M=\mu T_f,\qquad K=\mu(Y_fY_g)>0,\qquad
        A_p=\mu\zeta_f^p,\quad
        B_p=\frac{\mu(Y_fY_g\,\zeta_f^p)}{K},\qquad L=B_1 .
$$
先在任意非负表上比较 $B_p$ 和 $A_p$，再回到两处自旋和[有向树](forest.md)的指定终点。研究推导，待复核。

## 有一处指定终点的交错

对任意 $p\ge0$ 有
$$
 \boxed{\qquad
      \frac{A_{p+1}}{(p+1)M}\le B_p\le A_p,\qquad
      B_{p+2}B_p\le B_{p+1}^2,\qquad B_p\le L^p .
 \qquad}                                                            \tag{1}
$$
左端只在 $M>0$ 取。特别
$$
        \frac{A_2}{2M}\le
        \frac{\mu(T_fY_fY_g)}{\mu(Y_f Y_g)}\le M .
$$
下界保留 $A_2$ 本身，对所有终点表 $g$ 一致。

记 $F(t)=\mu e^{t\zeta_f}$，$H(t)=\mu(Y_fY_g e^{t\zeta_f})/K$。有
$$
 \begin{aligned}
       P(t,u)&=\mu\exp\big(\eta_f+t\bar\eta_h/2+u\bar\eta_g/2\big),\\
       P(t,0)&=F(t),\qquad \partial_u P(t,0)=K H(t).
 \end{aligned}                                                      \tag{2}
$$
确实沿[同号开链 (3)](../../../ising-to-o-n/work/phase-diagram/slot.md#三不同开链的全阶比较)的配对，在 $B_p$ 中，两枚 $Y$ 腿必须相连，$p$ 枚 $\zeta$ 各连一枚场腿。把这 $p$ 枚终端场腿提出，重新编号并改色，便有
$$
       \mu[\eta_f^{p+1}\bar\eta_g \bar\eta_h^p]
                   =2^{p+1}(p+1)!\,\mu[Y_fY_g\,\zeta_f^p].
$$
这里在 $f$ 的 $p+1$ 支标签中任选一支接 $g$，其余任意编号接到提出的 $h$。端点表可重叠。$P(t,0)$ 的等式同理。

以 $Y,Z$ 为两荷平面，真实场沿保留坐标 $T$。由[两荷源逼近](../../../ising-to-o-n/work/continuity/cone-source.md#平面荷的逼近系数)，$P$ 是非负系数实稳定多项式的紧一致极限。此处可交换正、反向荷后固定 $f$ 侧。将逼近多项式的 $P(t,0)$ 在零处归一为一，$\partial_u P(t,0)$ 也单独如此归一，分别记为 $F_n,H_n$。由[实分式分解](density.md#同号荷的二点差)，
$$
       F_n(t)=\prod_l(1+\lambda_l t),\qquad
       H_n(t)=\sum_l\omega_l\,\frac{F_n(t)}{1+\lambda_l t},
       \quad \lambda_l,\omega_l\ge0,\quad \sum_l\omega_l=1 .           \tag{3}
$$
可另添 $\lambda=0$ 的一项承载商的常数部分。商的线性项为零，因为非负实轴上非负且上半平面中虚部非正。于是 $H_n$ 是每次去掉一个因子的凸组合，而且 $H_n$ 自身也有全负实根，由实稳定偏导和特化即得。

$H_n$ 的高阶导数在零处对数凹，这由其负实根乘积或逐阶实根交错得到。另一方面，对每一处 $l$ 及初等对称函数 $e_p$ 有
$$
 e_{p+1}(\lambda)\le\left(\sum_j\lambda_j\right)e_p(\lambda_{\ne l}),
               \qquad e_p(\lambda_{\ne l})\le e_p(\lambda).
$$
第一式把含 $l$ 的项由 $\lambda_l$ 提出，不含 $l$ 的项可提出其中任何一项。用 (3) 加权并取极限即证 (1)。

## 读取起点处的全部坐标

现在取 $f=\delta_i,g=\delta_j$，写 $K=K_{ij},M=M_i,L=L_{ij}$，允许 $i=j$。记 $d\nu(s)=N Y(s)^2 d\sigma(s)$，$\sigma$ 是球面概率。按 $Y_iY_j/K$ 重权后只在 $i$ 读 $Y$ 符号以外的坐标，所得律相对 $\nu$ 的密度记为 $R_{ij}$。定义 $P_{p,n}$ 和 $d_{p,n}$ 为 $n$ 维的归一化带状谐波和对应球谐空间维数。则
$$
 \boxed{\begin{aligned}
    R_{ij}(s_i)&=\sum_{p\ge0} d_{p,N+2} B_p P_{p,N+2}(T_i)\\
               &=1+(N+2)L\,T_i+O_{C^k}(L^2).
 \end{aligned}}                                                     \tag{4}
$$
第二行的常数可在 $M_i\le1-\epsilon$ 时只依赖 $N,k,\epsilon$。

事实上，给定 $s_i$ 后，$Y_j$ 的条件均值为 $Y_i$ 乘 $T_i$ 的函数，由绕场轴的正交不变性即可。该函数非负，也可在 $i$ 未积分时做配对，$Y_j$ 的外腿必达 $i$，故它与本点边缘密度的乘积是 $T_i$ 的非负系数级数。$i=j$ 时直接用边缘密度。于是 $R_{ij}$ 只依赖 $T_i$，并具有同样的非负系数。按 $\nu$ 读取除 $Y$ 以外的全部坐标，等价于将 $Y$ 扩为三个分量再把这三个分量全部投影掉，这是球面坐标平方的 Dirichlet 律。因此在维数 $N+2$ 的展开中，各阶矩正是 $B_p$。由 (1)，$0\le B_p\le L^p$ 且 $L\le M_i<1$，故级数及任意固定阶导数一致收敛。得到 (4)。

## 有向树的根与两点时间

在[三轴有向树](forest.md)中取场处处严格正，记 $z_i$ 为 $T,Y,Z$ 外的坐标，$r_i=\sqrt{1-|z_i|^2}$，$\tau_i=r_i t_i$，$r(i)$ 是 $i$ 沿树所达的根，活动集记为 $S$。对任意 $i,j$，置 $X_i=(1+T_i/r_i)/2$，有
$$
 \mathbb E[\tau_i\mathbf1_{r(i)=j} H(t_i,t_j,z)]
              = h_j\mu[Y_iY_j H(X_i,X_j,z)]                          \tag{5}
$$
对所有有界 Borel 测试 $H$ 成立。给定 $z$ 后用[三分量终点公式 (1)](target.md#精确的指定终点公式)，条件图的场为 $h_j r_j$，两处横向分量为 $Y_i/r_i,Y_j/r_j$，故有 (5)。

定义
$$
    \gamma_N=3\frac{\Gamma((N+2)/2)}
                      {\Gamma(5/2)\Gamma((N+1)/2)}.
$$
在每点的场强与接触边强之和一致有界时，有
$$
 \boxed{\begin{aligned}
   \frac{\Pr(r(i)=j)}{h_j K_{ij}}
            &=\gamma_N-(N+2)L_{ij}+O(L_{ij}^2),\\
   2L_{ij}&\le\gamma_N-\frac{\Pr(r(i)=j)}{h_j K_{ij}}
                                                    \le C L_{ij},\\
   \Pr(i\in S)&=\gamma_N M_i-(N+2)\mu\zeta_i^2
                                  + O(M_i\mu\zeta_i^2).
 \end{aligned}}                                                     \tag{6}
$$
只在 $K_{ij}>0$ 的项中取比值。$N=3$ 时 $\gamma_3=3$。这些式子不要求 $K_{ij}$ 小。

在 (5) 除以 $r_i t_i$，由 (4)，首项是 $\nu$ 下 $1/(r_i X_i)$ 的均值。此时 $r_i^2$ 服从 $\operatorname{Beta}(5/2,(N-3)/2)$，$X_i$ 独立且为 $\operatorname{Beta}(2,2)$，$N=3$ 时半径恒一。故均值为 $\gamma_N$，而 $T_i/(r_i X_i)$ 的均值为 $-1$，得到第一行及第二行右界。对 $j$ 求和，用
$$
       \sum_j h_jK_{ij}=M_i,\qquad
       \sum_j h_j K_{ij} L_{ij}=\mu\zeta_i^2
$$
即得第三行。第二个等式由同时转动 $T,Y$ 对 $T_iY_i$ 分部，或在 (2) 取 $g=h$。

为证第二行左界，用 $\mathbb E^\circ$ 表示按 $Y_iY_j/K$ 读出的正期望，给定 $z$ 后 [三分量的边缘律](target.md#两处时间的条件极限)说明 $X_i$ 为 $\operatorname{Beta}(n+2,2)$ 的混合，$n\ge0$。$i=j$ 时也如此，因为条件单点密度按自旋量展开为 $(1+T_i/r_i)/2$ 的非负系数级数，另乘 $Y_i^2$ 并平均方位角即得。对每个分量，
$$
       3-\mathbb E(1/X_i)=2n/(n+1)
                   \ge 2n/(n+4)=2\mathbb E(2X_i-1).
$$
乘 $1/r_i$ 后平均，右边至少是 $2L_{ij}$，因为各条件均值非负且 $r_i\le1$。又 $\mathbb E^\circ(1/r_i)\le\gamma_N/3$，由 (4) 前所证 $R_{ij}$ 关于 $T_i$ 的非负系数可见，平均 $X_i$ 只保留使半径增大的偶次幂。于是 (6) 全部成立。

最后取 $i\ne j$，沿用[完整密度 (2)](density.md#结论)的有界度假设，$d=M_i+M_j+K_{ij}$。在 $r(i)=j$ 条件下，$(r_i^2,t_i,r_j^2,t_j)$ 的分布相对下列独立分布之积的密度为 $1+O(d)$，误差逐点一致，
$$
 \operatorname{Beta}(2,(N-3)/2),\qquad \operatorname{Beta}(1,2),
 \qquad\operatorname{Beta}(5/2,(N-3)/2),\qquad\operatorname{Beta}(2,2).
$$
这是将 (5) 中的两点重权自旋律同时乘 $1/(r_i X_i)$ 后归一。归一常数离零由 $1/(r_i X_i)\ge1$ 保证。$N=3$ 时两个半径都退化在一。
