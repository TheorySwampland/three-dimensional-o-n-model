# 近邻温度上界的反对称积和式检验

研究推导，待复核。任意固定整数 $N\ge2$，$\alpha=N/2$。用[外积 (1)](area.md#面积和真实响应)的 $h_{ij;aa}$ 及[普通配分](row.md)的 $\Gamma,G^\star_{ij},G_{ij}$。以下需要一张矩阵在两根非负列之间的读数，不要求它在任意有符号方向的二次型非负。

## 积和式

对 $n$ 阶矩阵 $A$ 令
$$
      p(A)=\operatorname{per}_\alpha A
            =\sum_{\sigma\in S_n}\alpha^{\#\mathrm{cyc}(\sigma)}
                                  \prod_{b=1}^n A_{b,\sigma(b)},
      \qquad P_{bc}=\partial_{A_{bc}}p .
$$
一律按有向元独立取导数，最后才代入对称 $A$。$D_B$ 表示沿固定矩阵 $B$ 作加法方向导数，方向中出现的所有向量在取导数时固定。给 $n$ 维列 $U$，取
$$
      s=D_{UU^{\mathsf T}}p=U^{\mathsf T} P U,\qquad
      W_b=U e_b^{\mathsf T}-e_b U^{\mathsf T},\qquad
      Q(A,U)_{bc}=s P_{bc}
             +\frac{\alpha}2\,p\,D_{W_b}D_{W_c}p .                   \tag{1}
$$
因此 $Q(A,\lambda U)=\lambda^2 Q(A,U)$。此处的 $Q$ 不同于[径向锐上界](../../../ising-to-o-n/work/dimer-hit/cubic/minor.md)中的对称方向二次式。

## 实际周期只需要哪些矩阵

取三维最近邻偶周期，固定体积 $V$，$J$ 是对称邻接阵乘 $\beta$。引入整数 $l>3\beta$，它是**每个格点的重复次数**。置
$$
     A_0=(2l I-J)^{-1},\qquad
     I_l=\{(x,b):x\text{ 为格点},\ 1\le b\le l\},\quad n=lV .
$$
令 $T$ 把原图实列逐点重复 $l$ 次，即 $(Tv)_{(x,b)}=v_x$。检验中使用
$$
 \boxed{\quad
     A=T A_0 T^{\mathsf T},\qquad
     U=T A_0\mathbf1=\frac{\mathbf1_{I_l}}{2l-6\beta},\qquad
     V_i=T A_0 e_i .
      \quad}                                                        \tag{2}
$$
$A$ 允许奇异，$p(A)>0$。这里的 $U$ 不再多乘 $l$。真实两端标记 $i,j$ 仍在原格上，不是积和式的某个副本。

有精确等式
$$
  \boxed{\quad
      \Gamma(G^\star_{ij}-G_{ij})-h_{ij;\mathbf1\mathbf1}
           =-4\lim_{l\to\infty}
                  \frac{V_i^{\mathsf T}Q(A,U)V_j}{p(A)^2} .
       \quad}                                                       \tag{3}
$$
取 $i\sim j$，左边第一项是 $\chi_L'/3$，其中 $L$ 是周期边长，和 $l$ 无关。由[同号的两枚均匀标签](../doubling/charge.md#均匀两枚端点标签)，
$0\le h_{ij;\mathbf1\mathbf1}\le (N+2)\chi_L^2/N$。故对正紧逆温区间，一次倒数的正向粗界只需
$$
        \liminf_{l\to\infty}
                    \frac{V_i^{\mathsf T}Q(A,U)V_j}{p(A)^2}
                            \ge -C\chi_L^2                           \tag{4}
$$
且 $C$ 与边长无关。对 (2) 的实际矩阵，$Q$ 逐项非负即为更强的充分条件，因为 $V_i,V_j$ 都非负。也可以给 (4) 右边加一个对每个固定周期随 $l$ 消失的误差，再取下极限。这里不交换两种极限。

## 有根林参数

把一个接地点 $o$ 加到原来的格上。原边权为 $J_{xy}$，每个 $x$ 到 $o$ 的边权为 $2l-6\beta$。令 $Z_{\rm tree}$ 是全图生成树总权。对原顶点的非空子集 $S$，令 $x_S$ 为恰有两个分量、其中不含 $o$ 的分量点集恰为 $S$ 的生成林总权，除以 $Z_{\rm tree}$。于是
$$
       A=\sum_S x_S (T\mathbf1_S)(T\mathbf1_S)^{\mathsf T}.
                                                                    \tag{5}
$$
确实 $2l I-J$ 是删去接地点的 Laplace 阵。为证明公式，先在 $x,o$ 之间临时加权 $u$，对树配分取一次导数除以原配分，得 $(A_0)_{xx}$，同时也给将 $x$ 与 $o$ 分离的两分量林的权比。在 $x,y$ 之间做同样操作，得 $(A_0)_{xx}+(A_0)_{yy}-2(A_0)_{xy}$ 和将 $x,y$ 分离的两分量林权比。相减给 (5)。这里的树公式也可由去掉根行的加权关联矩阵与 Cauchy–Binet 直接得到。

还可将 $x_S$ 的分子写成原图 $S$ 内的生成树总权，乘补图 $V\setminus S$ 加接地点后的生成树总权。空余图时后一项取一。特别按 (5) 取系数时，每枚指标列同时包含一个格点的全部 $l$ 个副本。若允许任意标记集合 $I_l$ 的子集独立赋值，得到的是比格点目标更强的检验。

## 式 (3) 的证明

先设有限个物理点上有 $N$ 根独立的高斯列，协方差 $A_0=D^{-1}$，物理点上的向量记为 $X_i$。按 $\prod_{b=1}^n|X_{\xi(b)}|^2$ 重权，允许标记函数 $\xi$ 取重复值，现在用 $T$ 代表相应的抽取及重复矩阵。用 $\mathbb E_*$ 表示归一期望，置
$$
       K_{fg}=\frac1N\mathbb E_* X_f\cdot X_g,\qquad
       \mathcal W_{fg}=\frac{1}{N(N-1)}
                 \mathbb E_*[(X_f\wedge X_a)\cdot(X_g\wedge X_a)] .
$$
$a,f,g$ 是任意原图实表，$X_f=\sum f_i X_i$。本节 $U=T A_0 a,\ V_f=T A_0 f,\ A=T A_0T^{\mathsf T}$。用 $M=P/p$。由[标记高斯配分](../../../ising-to-o-n/work/dimer-hit/cubic/minor.md#抵消自由高斯项)，
$$
          Z(D)=\det D^{-\alpha}\,p(A),\qquad
          K_{fg}=f^{\mathsf T} A_0g+
                             V_f^{\mathsf T} M V_g/\alpha .
$$
常数因子已省去。为避免把非对称阵作为真实高斯精度，直接用
$$
    Z(D)=\left[\prod_{b=1}^n t_b\right]\!
              \det(D-T^{\mathsf T}\operatorname{diag}(t)T)^{-\alpha}.
$$
在对称阵时这由给标记放 $\exp(t_b |X_{\xi(b)}|^2/2)$ 得到，推广到非对称扰动用行列式引理及
$\det(I-\operatorname{diag}(t) A)^{-\alpha}$ 的闭圈展开。特别标记重合时仍须取不同变量的平方自由单项式。

令 $B=af^{\mathsf T}-fa^{\mathsf T}$。有
$$
            [z^2]\frac{Z(D+z B)}{Z(D)}=-\alpha\mathcal W_{ff}.
                                                                    \tag{6}
$$
事实上先不取 $t$ 系数，用 $R=(D-T^{\mathsf T}\operatorname{diag}(t)T)^{-1}$，相应行列式的比为
$1+z^2(R_{aa}R_{ff}-R_{af}^2)$，下标按双线性取值。两列独立实高斯的四次配对恰把 $R_{aa}R_{ff}-R_{af}^2$ 化成 $\mathcal W_{ff}$ 的无标记版本，故取系数给出 (6)。

另一方面记 $b=a^{\mathsf T}A_0a,\ d=f^{\mathsf T}A_0f,\ c=f^{\mathsf T}A_0a$，则
$$
 \begin{aligned}
      T(D+zB)^{-1}T^{\mathsf T}
       ={}& A-z(U V_f^{\mathsf T}-V_f U^{\mathsf T})\\
         &-z^2\big[d U U^{\mathsf T}+b V_f V_f^{\mathsf T}
                 -c(U V_f^{\mathsf T}+V_f U^{\mathsf T})\big]
                    +O(z^3).
 \end{aligned}
$$
在 (6) 代入这一展开与外部行列式，消去 $bd-c^2$ 及两个对称二次项，再用极化，得到
$$
   K_{fg}K_{aa}-\mathcal W_{fg}
        = c_f c_g+
          \frac{c_f V_g^{\mathsf T} M U+c_g V_f^{\mathsf T} M U}{\alpha}
          +\frac{V_f^{\mathsf T}Q(A,U)V_g}{\alpha^2 p^2},
             \qquad c_f=f^{\mathsf T}A_0 a.                         \tag{7}
$$
这里只在最后一项对反对称方向作二阶导数。

回到 (2)，取 $a=\mathbf1,\ f=e_i,\ g=e_j$。固定原周期让 $l\to\infty$，按[固定半径极限](../../../ising-to-o-n/work/dimer-hit/cubic/minor.md#固定半径极限)，每处半径平方在加原相互作用前为形状 $l+\alpha$、率 $l$ 的 Gamma 变量。有限图上普通边作用的指数被平方半径和的固定倍数的指数控制，故全部所用矩收敛到真实球面矩。因 $c_f,c_g\to0$ 且 $V_f^{\mathsf T}MU=\alpha(K_{fa}-c_f)$ 等有界，(7) 右边前两项消失。左边乘 $N^2$ 的极限由 (1) 的外积式极化为 $h_{ij;aa}-\Gamma(G^\star_{ij}-G_{ij})$，所以得到 (3)。
