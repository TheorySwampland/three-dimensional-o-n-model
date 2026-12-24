# 球面 Poisson 方程及两点共同垂直方向的梯度

**研究推导，待复核。** 对[实能量方差](tree.md#任意有限分量)，若只求一个依赖 $N$ 的常数，可将问题转给乘积球面上的 Poisson 方程。余项只看相邻两点的梯度在共同垂直方向上的内积，另有一项可扣的 Hessian 平方。弱耦合下可以闭合，还没有控制临界点的余项。

## 能量与无迹张量

取有限零场单位球面铁磁图，$N\ge3$，$J$ 实对称、对角零、非对角非负。自旋记为 $x_i$，是 $X$ 第 $i$ 行的转置。任取格点上的实对称矩阵 $H$，写
$$
         C=X^{\mathsf T}H X,\quad A=\operatorname{tr}C,\quad
         V=\operatorname{Var} A,\quad C_0=C-\frac A N I .
$$
在乘积球面上用乘积度量和 Gibbs 概率 $d\mu\propto e^{-U}$，$U=-\sum_{i<j}J_{ij}x_i\cdot x_j$。$\nabla^*$ 为梯度关于 $\mu$ 的伴随，即负散度加 $\nabla U$ 内积。取
$$
          \nabla^*\nabla u=A-\mathbb E A,\qquad
          \mathbb E u=0,\qquad W_i=\nabla_i u,\quad
          B_{ij}=\nabla_j W_i .
$$
用的是当前整张有限图。紧连通乘积球面上该光滑一致椭圆方程有唯一光滑中心化解，见[单轴方程的构造](../replica/hessian.md)。这里 $B_{ij}$ 是从 $T_{x_j}$ 到 $T_{x_i}$ 的协变 Hessian 块，$B_{ji}=B_{ij}^{\mathsf T}$。

令 $\Pi_i=I-x_i x_i^{\mathsf T}$，$\Pi_{ij}$ 为投影到 $\{x_i,x_j\}^\perp$ 的矩阵，$c_{ij}=x_i\cdot x_j$。对颜色空间全体实对称矩阵取 Frobenius 正交归一基 $\mathcal B$，定义切空间上的对称算子及一份颜色矩阵
$$
 \begin{aligned}
      R_i(Q)&=\Pi_i Q\Pi_i+(x_i^{\mathsf T}Qx_i)\Pi_i,\\
      D&=\sum_{Q\in\mathcal B} Q\,\nabla^*(R_i(Q)W_i)_i,\qquad
                       D_0=D-\frac{\operatorname{tr}D}{N}I .
 \end{aligned}
$$
则
$$
 \begin{aligned}
        \operatorname{tr} D &=2(A-\mathbb EA),\\
        \mathbb E\langle D_0,C_0\rangle_{\rm F}
                     &=\left(\frac N2-\frac2N\right)V,\\
        \mathbb E\|D_0\|_{\rm F}^2
                     &=\left(\frac N2+1-\frac4N\right)V
                                   +\frac32\,\mathcal E-\mathcal K ,
 \end{aligned}                                                       \tag{1}
$$
其中
$$
 \begin{aligned}
      \mathcal E&=\mathbb E\left[
             \sum_{i,j}J_{ij}(1-c_{ij}^2)
                                \langle\Pi_{ij} W_i,\Pi_{ij} W_j\rangle
                               -(N-2)\sum_i |W_i|^2\right],\\
      \mathcal K&=\frac12\mathbb E\sum_{i,j}\sum_{Q\in\mathcal B}
                       \|R_i(Q)B_{ij}-B_{ij}R_j(Q)\|_{\rm F}^2 .
 \end{aligned}                                                       \tag{2}
$$
两点和都按有序对计算，$\mathcal K$ 包括同点。

因此只需 $\frac32\mathcal E-\mathcal K\le C_N V$，其中 $C_N$ 任意有限，就有
$$
    \boxed{\qquad V\le
       \frac{N/2+1-4/N+C_N}{(N/2-2/N)^2}
                          \mathbb E\|C_0\|_{\rm F}^2 .\qquad}         \tag{3}
$$
这是 (1) 的 Cauchy 不等式。特别当 $\max_i\sum_j J_{ij}\le N-2$ 时，逐边用 $2ab\le a^2+b^2$ 就可取 $C_N=0$。在[磁极点检验](polemode.md)的图列上，取 $H=\operatorname{diag}h-ff^{\mathsf T}$，其中 $h,f$ 分别为该页的 $H,F$。此时 $V\to2N$，$\mathbb E\|C_0\|_{\rm F}^2\to0$。故 W 要求 $\frac32\mathcal E-\mathcal K\to+\infty$，这里没有假定临界图满足上述弱耦合条件。

## 两次对称矩阵求和

对任意实方阵 $M$，
$$
             \sum_{Q\in\mathcal B}Q M Q=
                              (M^{\mathsf T}+\operatorname{tr}(M)I)/2 .
$$
这由对称矩阵空间的正交投影公式得到。$R_i(I)=2\Pi_i$ 给出 (1) 第一式。对 $D:C$ 分部积分，令 $a_i=\sum_j H_{ij} x_j$，则
$$
     \mathbb E[D:C]=2\mathbb E\sum_i\sum_Q
                                 (Q a_i)\cdot R_i(Q) W_i
                          =N\mathbb E\sum_i a_i\cdot W_i=\frac N2 V .
$$
确实 $\sum_Q Q\Pi_i Q W_i=N W_i/2$，而
$\sum_Q(x_i^{\mathsf T}Qx_i)Q W_i=x_ix_i^{\mathsf T} W_i=0$，最后用 $\nabla_i A=2\Pi_i a_i$。扣去迹即为 (1) 第二式。

置 $c_*=N/2+1$。同样求和，有
$$
  \begin{aligned}
     \sum_Q R_i(Q)^2&=c_* I_{T_{x_i}},\\
     \sum_Q \langle R_i(Q) W_i, R_j(Q) W_j\rangle
         &=c_*\langle W_i,W_j\rangle
                     -\frac32(1-c_{ij}^2)
                                 \langle\Pi_{ij} W_i,\Pi_{ij} W_j\rangle .
  \end{aligned}                                                      \tag{4}
$$
第二式可先写 $c=c_{ij},\,p=x_j\cdot W_i,\,q=x_i\cdot W_j$。两边都只用 $\Pi Q\Pi$ 的项为
$(N-1+c^2)\langle W_i,W_j\rangle/2+c p q/2$。两个交叉项各为 $-c p q$，两边都用 $x^{\mathsf T}Qx$ 的项为 $c^2\langle W_i,W_j\rangle$。因此须减去的内积因子是 $(1-c^2)\langle W_i,W_j\rangle+c p q$，正好为 $(1-c^2)\langle\Pi_{ij} W_i,\Pi_{ij} W_j\rangle$。平行时也成立。第一式可在 $j=i$ 的等式极化。

## 散度平方

对任意光滑切场 $Y$，有
$$
 \begin{aligned}
     \mathbb E(\nabla^*Y)^2
        =\mathbb E\bigg[
            &\sum_{i,j}\operatorname{tr}\big((\nabla_jY_i)
                                               (\nabla_iY_j)\big)\\
            &+\sum_i\left(N-2+\sum_j J_{ij}c_{ij}\right)|Y_i|^2
                          -\sum_{i,j}J_{ij}\langle Y_i,Y_j\rangle\bigg] .
 \end{aligned}                                                       \tag{5}
$$
说明其符号。在一点用正交正规标架，写 $\nabla^*Y=-\nabla_a Y^a+U_aY^a$，重复的标架指标求和。将平方分部成 $Y^b\nabla_b(\nabla^*Y)$。交换 $\nabla_b\nabla_a Y^a$ 的次序得到正的 Ricci 项，另外把 $-\nabla_a+U_a$ 移回第一因子，给出导数乘积 $(\nabla_a Y^b)(\nabla_b Y^a)$。剩下 $\operatorname{Hess} U(Y,Y)$。单位球面的截面曲率为一，乘积中每块的 Ricci 系数是 $N-2$，而 $U$ 的逐块二次导数给出 (5) 中两处带 $J$ 的项。

在 (5) 分别代入 $Y_i=R_i(Q)W_i$ 并求和，减去代入 $Y=W$ 的 $c_*$ 倍。第二行的差由 (4) 已给出。处理第一行，省略 $Q$ 参数，记 $r_i=\Pi_i Qx_i$，则
$$
      \nabla_j Y_i=R_i B_{ij}+\mathbf1_{i=j}L_i,\qquad
      L_i=-(r_i\cdot W_i)I-r_iW_i^{\mathsf T}+2 W_i r_i^{\mathsf T}.
$$
前两项来自 $\Pi_i Q\Pi_i$ 的两个投影求导，末项来自 $x_i^{\mathsf T}Q x_i$。固定 $i$ 时，可在末轴为 $x_i$ 的标架计算。$R_i$ 只用 $Q$ 的两个对角块，$r_i$ 只用非对角块，故 $L_i$ 与 $R_i B_{ii}$ 的交叉项求和为零。又 $\sum_Q r_i r_i^{\mathsf T}=\Pi_i/2$，所以
$$
    \sum_Q\operatorname{tr} L_i^2
       =\sum_Q\left[(N+2)(r_i\cdot W_i)^2-4|W_i|^2|r_i|^2\right]
       =-\frac32(N-2)|W_i|^2 .
$$
其余的两枚 Hessian 项用 (4) 的第一式，恰为
$$
     \sum_Q\operatorname{tr}(R_i B_{ij}R_j B_{ij}^{\mathsf T})
                   -c_*\|B_{ij}\|_{\rm F}^2
        =-\tfrac12\sum_Q\|R_i B_{ij}-B_{ij}R_j\|_{\rm F}^2 .
$$
由此得到 $\mathbb E\|D\|_{\rm F}^2=c_* V+\frac32\mathcal E-\mathcal K$，扣去迹给出 (1) 末式。
