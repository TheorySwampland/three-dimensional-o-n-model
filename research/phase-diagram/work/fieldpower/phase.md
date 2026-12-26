# 两组场的高阶角响应和热核边端点

研究推导，待复核。任意有限铁磁单位球面图，$d\ge2$，场 $h_j X_j$，$h_j\ge0$，$Y$ 是单根横轴。设
$$
   m_y=\langle X_y\rangle,\qquad
   K_{ij}=\langle Y_iY_j\rangle,\qquad
   D_y=-\partial_{h_y}K,\qquad h=a+b,\quad a,b\ge0 .
$$
场可以拆得有重叠。由[任意分场 (1)–(2)](../anisotropy/split-field.md#任意分场)已有
$$
     \boxed{\qquad
         0\le a^\mathsf T D_y b
                \le\frac{2(Ka)_y(Kb)_y}{m_y}.
         \qquad}                                                     \tag{1}
$$
下面保留这些界中的余项，并将正测度表示扩展到任意固定同号荷数。在 $m_y=0$ 时右端取零。特别，若原场只在两个点 $i,j$ 非零，任一点 $y$ 的同向场初始增量都使 $K_{ij}$ 的导数非正。对原场任意的情形，未证明每个矩阵元的符号。矩阵的一项推论是
$$
    |c_j|\le h_j\ (\forall j)
          \quad\Longrightarrow\quad
          c^\mathsf T D_y c\le h^\mathsf T D_y h
                                   =m_y-\sum_j h_j\partial_{h_j}m_y.
                                                                    \tag{2}
$$
第一步取 $a,b=(h\pm c)/2$，第二步用转动式 $Kh=m$ 及纵向导数对称。给定非负 $u$，在 $0\le t\le\min_{u_j>0}h_j/u_j$ 上另有
$$
       t u^\mathsf T D_y u\le
               \sum_j u_j(K_{yj}-\operatorname{Cov}(X_y,X_j)).
$$
这里用 $b=t u$，在 $t=0$ 处用[实场协方差比较](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)。

## 一次谐波

让 $a,b$ 两组场分别在 $XY$ 平面转角 $\alpha,\beta$，写 $z_j=X_j+\mathrm i Y_j$，$G_k(\alpha,\beta)=\langle z_y^k\rangle_{\alpha,\beta}$，其中 $k$ 为正整数。存在 $[0,1]$ 上的正测度 $\mu$，质量为 $m_y$，使
$$
      G_1(\alpha,\beta)=
        \int_0^1\frac{d\mu(t)}
                {(1-t)e^{-\mathrm i\alpha}+t e^{-\mathrm i\beta}} .
                                                                    \tag{3}
$$
只需 $|\alpha-\beta|<\pi$。把两组场接到两个端点，各取指定方向，先按共同转动令 $\alpha=0$。对端角变量 $r=e^{-\mathrm i\beta}$，按[条件均值的正极点分解](../inequality/ratio.md#条件均值的正极点分解)，$G_1$ 是 $1,1/r,1/(r+s)$（$s>0$）的非负线性组合的极限。将每一项除以在一的值归一，第三种成为 $1/(1-t+tr)$，$t=1/(1+s)$。逼近测度的总质量收敛，按紧性即可得 (3)。

在零角处求导，有
$$
    \partial_\alpha G_1=\mathrm i(Ka)_y,\qquad
    \partial_\beta G_1=\mathrm i(Kb)_y,\qquad
    \partial_\alpha\partial_\beta G_1
      =\operatorname{Cov}(X_y,Y(a)Y(b))=-a^\mathsf T D_y b .
$$
指数内的两组场没有混合二阶项，单次插入的横轴读数均值为零。代入 (3) 给
$$
     (Ka)_y=\int(1-t)\,d\mu,\qquad (Kb)_y=\int t\,d\mu,\qquad
         a^\mathsf T D_y b=2\int t(1-t)\,d\mu .
                                                                    \tag{4}
$$
由 Jensen 得 (1)。对有场点在 $y$ 所在分量以外的情形，$m_y=0$，(4) 同时为零。整个证明还适用于[两独立荷源](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)的实对称平面模型，允许在平面外有固定实背景，前提是平面作用仍为零场且反射对称，再施加上述两组场。

## 两次及更高谐波

每个固定 $k$ 还有对称正测度 $\mu_k$ 在 $[0,1]^k$ 上，质量为 $G_k(0,0)$，使
$$
  \boxed{\qquad
   G_k(\alpha,\beta)=
       \int \prod_{j=1}^k
                \frac1{(1-t_j)e^{-\mathrm i\alpha}+t_j e^{-\mathrm i\beta}}
                            \,d\mu_k(t).
           \qquad}                                                  \tag{5}
$$
并且在 $k=2$ 时，归一后对任一连续实函数 $f$ 有
$$
        \operatorname{Cov}_{\mu_2}(f(t_1),f(t_2))\le0 .             \tag{6}
$$

为证此，仍先令 $\alpha=0$。正、负荷源分别取
$$
     p_j=(a_j+b_j r)/2+u\mathbf1_{j=y},\qquad
       q_j=(a_j+b_j/r)/2.
$$
按[两荷的平衡逼近](../../../ising-to-o-n/work/continuity/cone-source.md#平面荷的逼近系数)得到 Laurent 多项式逼近，乘足够高的 $r$ 幂后为非负系数二元实稳定多项式 $P(r,u)$。确实 $\Im r,\Im u>0$ 时 $\Im p_j\ge0$，$\Im q_j\le0$，可先把边界向内部平移再用 Hurwitz。$G_k$ 由 $\partial_u^k P(r,0)/P(r,0)$ 取极限，乘的幂已消去。

按[二元行列式表示](../center/product.md#二元行列式)，将 $P(1+x,u)/P(1,0)$ 写为 $\det(I+x A+u B)$，$A,B\succeq0$。确实若初始表示的常数阵不定，在 $x=u$ 的直线上用无正根，压缩到两个方向矩阵的公共支撑后即可开方，见[物理场零点](../anisotropy/activated.md#同一个行列式)。又 $0\preceq A\preceq I$，因为 $P(r,0)$ 对 $r>0$ 严格正。在 $A$ 的实标准正交本征基 $e_j$ 上写本征值 $t_j$，令 $v_j=B^{1/2}e_j$。于是
$$
      \frac{P(r,u)}{P(r,0)}
           =\det\!\left(I+u\sum_j
                  \frac{v_jv_j^\mathsf T}{1-t_j+t_j r}\right).
$$
按 $u$ 取 $k$ 次导数，得到所有有序互异的 $k$ 元组上以 $\det[(v_i,v_j)]$ 为权的 (5)。总质量有界，取弱极限即得原模型公式。

对 $k=2$，令 $U=\sum v_jv_j^\mathsf T$，$V=\sum f(t_j)v_jv_j^\mathsf T$。二元组测度下，$f(t_1) f(t_2)$ 的未归一均值是
$$
           B_2(V,V),\qquad
          B_2(A,B)=\operatorname{tr}A\operatorname{tr}B-
                                               \operatorname{tr}(AB).
$$
$f(t_1)$ 的未归一均值为 $B_2(V,U)$。在 $B_2(U,U)>0$ 时，$B_2$ 在实对称阵空间上只有一个正方向，用迹与去迹正交分解即知。故 $B_2(V,V) B_2(U,U)\le B_2(V,U)^2$。传极限即得 (6)。

## 热核边上的混合导数

回到[端点移动](cable.md#边内二阶式)的两臂。将 $s_x$ 钉住，单独转动两条边与 $s_x$ 相接的端角。每条边可以先换成指数链，端角转动正是 (3)、(5) 中的两组场转动。转后配分、谐波及所需导数由链的光滑收敛给出，且极限分母在实角上严格正。故 (3)–(6) 的表示仍成立。保留 $r=2d/l$ 为球面热核指数，角变量不再写 $r$。在驻点 (4) 处按总质量归一，记 $z=z_B$，$V_1$ 为 $\mu$ 下 $t$ 的方差，$V_2$ 是 $\mu_2$ 下 $t_1$ 的方差，$C_2$ 是 $t_1,t_2$ 的协方差。则
$$
 \begin{gathered}
       \mathbb E_\mu t=\mathbb E_{\mu_2}t_1=z,\qquad
                   0\le V_1,V_2\le z(1-z),\quad C_2\le0,\\
      \frac{\operatorname{Cov}(T,R)}g=-2l[z(1-z)-V_1]\le0,\\
  \boxed{\qquad
    \frac{F''}{4r}+\frac12\mathcal T F
         = (l+2)[2V_1-z(1-z)]-\frac{l-1}{l q} E_{AB}.
          \qquad}                                                    \tag{7}
 \end{gathered}
$$
确实在一根指定横轴 $Y$ 上，单次转动的分数为 $M_B/(l g)$ 与 $Q_B/(l q)$，由 $l$ 个横向分量的对称性得到。再对 $G_1$ 作混合二次导数即为 $\operatorname{Cov}(T,R)/l$。代入[边内二阶式 (8)](cable.md#边内二阶式)给出 (7)。

还可把同时改臂长的项消去，得到
$$
 \boxed{\qquad
     \frac{F''}{4r l}
       =4V_2+2C_2-2V_1-z(1-z)
                     -\frac{l-1}{l(l+2) q} E_{AB}.
         \qquad}                                                     \tag{8}
$$
先在两横轴上的四阶球面矩中取同一根 $Y$ 的四次，按切空间旋转平均，
$$
   \partial_{\alpha\beta}G_2(0,0)
    =\frac{\operatorname{Cov}(P(T),R)}{l}
       -\frac{2(l-1)}{l^2(l+2)}D_{AB}.
$$
实际上第一次场转动插入一臂的 $Y$ 分量，第二次插入另一臂的 $Y$ 分量，两条不同的臂没有额外项。用
$\mathbb E[(v\cdot U)^2(v\cdot L_A)(v\cdot L_B)]
       =[(1-T^2)R+2(U\cdot L_A)(U\cdot L_B)]/[l(l+2)]$
即可，其中 $v$ 是切空间均匀单位向量。另一方面，由 (5) 直接求导得
$$
       \partial_{\alpha\beta}G_2(0,0)/q
                      =-6z(1-z)+4V_2+2 C_2 .
$$
代回[二阶长度微分](cable.md#边内二阶式)中 $g'',q''$ 的两个表示，再用 $D_{AB}=l(l+2)q z(1-z)+E_{AB}$ 即得 (8)。目前仍缺一个同时约束两种方差与跨臂二荷余项的不等式。
