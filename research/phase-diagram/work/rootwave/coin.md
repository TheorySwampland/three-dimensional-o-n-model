# 真实同场下一类荷的计数谱与体根的逐点上界

研究推导，待复核。三维最近邻单位球面，任意固定 $N\ge2$、正逆温度 $\beta$。在齐次实场 $hX$ 取横轴二点 $T_h$、纵轴协方差 $H_h$，记
$$
     D_h(x)=T_h(x)-H_h(x),\qquad
     J_D(h)=\frac{h^2}2\sum_x |x_1| D_h(x),
           \qquad J(h)=\frac{h^2}2\sum_x |x_1|T_h(x).
$$
有 $0\le D_h\le2T_h$，故 $0\le J_D\le2J$。用 $\sigma$ 记齐次实场体压强的每体积 Lee–Yang 正根测度，按[体根的变换](rank.md)归一。

## 结论

有绝对常数 $c,C>0$，对全部 $0<h\le c$ 有
$$
 \boxed{\qquad
             \sigma([0,h])\le C J_D(h)^{3/2}
                                  \le C' J(h)^{3/2}.
        \qquad}                                                      \tag{1}
$$
与[实窗分割 (2)](cut.md#结论)及[用互补荷源的分割 (1)](../response/count.md#结论)相比，此处不需要小场积分，也不需要表面压强。改变的是**已有齐次实场中一类荷的计数**，所得局部谱与零场单独给一窗加实场的谱不同。指数 $3/2$ 来自在三维按面积切分时保留整数谱数。

更精确地，取 $h\le\epsilon\le1/2$，可得
$$
      \sigma([0,h\sqrt{\epsilon^{-1}-1}])
                                  \le C\epsilon^{-3} J_D(h)^{3/2}.
                                                                    \tag{2}
$$

## 有限周期上的一类荷

在边长 $n$ 为二次幂的周期盒中令 $\zeta=X+\mathrm iY$，非负两类荷表取 $p=q=h\mathbf1/2$。写
$$
       Z(p,q)=\left\langle
              e^{\sum_i(p_i\zeta_i+q_i\bar\zeta_i)}
                          \right\rangle_0 .
$$
对点集 $A$，记 $p_A=p\mathbf1_A$，定义
$$
     G_A(x)=\frac{Z(p+x p_A,q)}{Z(p,q)},\qquad
     G_A(x)= e^{a_A x}\prod_j(1+x\lambda_{A,j}),
      \quad 0<\lambda_{A,j}\le1,\quad a_A\ge0.
$$
此分解允许留一个 Poisson 项。事实上在[非负系数稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)中，固定第二表，沿此方向只有实根，$x\ge-1$ 时配分严格正。故每个逼近是有限个上述因子的积。一次系数收敛使参数和有界。在零处以参数本身为权取测度极限即可，落在零的权给 $a_A$，其余按 Hurwitz 取根。这个分解也说明在实场的两荷源展开中，$A$ 上第一类腿数等分布于独立 Bernoulli 量之和再加独立 Poisson 量。

两端特例为
$$
 \begin{aligned}
       a_A+\sum_j\lambda_{A,j}
                   &=\tfrac12 h M_n(h)|A|,\\
       \lambda_{\Lambda,j}&=\frac{h^2}{h^2+r_{j,n}^2},
                     \qquad a_\Lambda=0 .
 \end{aligned}                                                       \tag{3}
$$
首式在 $x=0$ 微分，用实场下 $\langle\zeta_i\rangle=M_n(h)$。次式因 $G_\Lambda(x)$ 等于齐次实场由 $h$ 换为 $\sqrt{1+x}\,h$ 的配分比，$r_{j,n}$ 为整周期盒的正虚根模长。全图场的偶整函数为指数型，故有直接根乘积。单点的全部参数则至多为 $h/2$。

## 分割一类腿

给定 $u\in C^2([0,1])$，在零的一个邻域为零，记 $S_u(A)=\sum_j u(\lambda_{A,j})$。对不交 $A,B$，
$$
 \boxed{\quad
     |S_u(A\cup B)-S_u(A)-S_u(B)|
             \le \frac{h^2}4 \|u''\|_\infty
                           \sum_{i\in A,j\in B} D_{h,n}(j-i).
      \quad}                                                         \tag{4}
$$

确实按[单表的二元行列式](../response/thinning.md#单表比较)，对每个稳定多项式逼近，在 $p$ 为基点有
$$
   \frac{Z(p+x p_A+y p_B,q)}{Z(p,q)}
                        =\det(I+x U+y V),
        \qquad U,V\succeq0,\quad U+V\preceq I ,
$$
此行临时以 $Z$ 表示逼近。可先在 $p-p_A-p_B$ 为基点用行列式，然后以 $I+U_0+V_0$ 作合同归一化，便得到所写约束。三组 Bernoulli 参数恰为 $U,V,U+V$ 的非零本征值。对凸函数 $f(0)=0$ 有
$$
    \operatorname{Tr}f(U+V)\ge\operatorname{Tr} f(U)+\operatorname{Tr} f(V).
$$
对列 $(U^{1/2},V^{1/2})^{\mathsf T}$ 作两种 Gram 阵，在分块本征基用 Jensen 即得，见[同号分割的迹比较](../response/stripe.md#任意图上的复参数)。取 $f(x)=\|u''\|_\infty x^2/2\pm u(x)$，差的模至多为 $\|u''\|_\infty\operatorname{Tr}(UV)$。而
$$
      \operatorname{Tr}(UV)
       =-\partial_x\partial_y\log Z(p+x p_A+y p_B,q)|_{x=y=0}
         \longrightarrow \frac{h^2}4
                           \sum_{i\in A,j\in B}D_{h,n}(j-i).
$$
这是同号两腿的实场协方差，交叉坐标由反号对称消去。送逼近极限时 $u$ 在零附近为零，故只需取有限段根，即得 (4)。各次平分不要求共用一对矩阵。

## 二进切面与整数计数

令 $J_{D,n}(h)$ 为相同定义的周期和，第一坐标取周期最短距离。在边长 $l$ 的立方体沿坐标各切一刀，分成八个小立方体。由于 $D_{h,n}\ge0$ 及坐标置换对称性，(4) 的全部误差至多为
$$
                  C\|u''\|_\infty l^2 J_{D,n}(h).                   \tag{5}
$$
确实给定周期位移 $x$ 和一刀的法向坐标 $i$，使两点分处切面两侧的起点在法向至多有 $2|x_i|$ 种，包含可能跨越周期绕回的位置。横向至多有 $l^2$ 种。$\operatorname{Tr}(UV)$ 在这里已按同号的实际差核逐项求和，不需用 $T$ 替代它。

若 $l$ 是二次幂且 $l^2 J_{D,n}(h)\le c_0\epsilon^2$，则该盒中没有 $\lambda_{A,j}\ge\epsilon$。为此取 $\epsilon_0=\epsilon$，第 $k$ 刀组前的阈值为 $\epsilon_k$，置
$$
       \epsilon_{k+1}=\epsilon_k-c_1\epsilon\,2^{-k/2},
                  \qquad \epsilon_k\ge 3\epsilon/4
$$
其中 $c_1>0$ 足够小。取截断 $u$ 在 $\lambda\ge\epsilon_k$ 为一，在 $\lambda\le\epsilon_{k+1}$ 为零，全程在零一间，$\|u''\|_\infty\le C\epsilon^{-2}2^k$。因盒边长缩到 $l2^{-k}$，(5) 至多为 $C c_0 2^{-k}$，取 $c_0$ 充分小即严格小于一。若父盒中有至少一参数不小于 $\epsilon_k$，则至少一子盒有参数大于 $\epsilon_{k+1}$。逐层取该子盒，到单点与 (3) 的 $h/2\le\epsilon/2$ 矛盾。

最后取 $l$ 为二次幂，满足 $l\le n$ 及 $l^2 J_{D,n}(h)\le c_0(\epsilon/2)^2$。从边长 $n$ 的全图反复等分至边长 $l$，每刀均取同一截断，在 $\lambda\ge\epsilon$ 为一，$\lambda\le3\epsilon/4$ 为零。上一段从 $3\epsilon/4$ 起步，最终阈值仍不小于 $9\epsilon/16>h/2$，故末代子盒的计数均为零。按 (5) 除以 $n^3$ 逐层求和，
$$
       \frac1{n^3}\#\{j:\lambda_{\Lambda,j}\ge\epsilon\}
                         \le C\epsilon^{-2}J_{D,n}(h)/l .
$$
固定 $h$ 有 $J_{D,n}(h)\to J_D(h)$，因为 $D\le2T$ 以及[实场局部极限与指数尾](../../../ising-to-o-n/work/ising-ii/positive.md#加权旋转)。先在 $\epsilon/\sqrt{J_D(h)}$ 足够大时取 $l$ 为其小固定倍数附近的二次幂，再送 $n\to\infty$。若 $J_D(h)=0$ 则先取任意固定 $l$。在极限中用略小于 $\epsilon$ 的起始阈值，可按 (3) 覆盖闭区间端点。取小于 $\epsilon$ 的偏差充分小，单点排除所用的严格余量仍成立。若 $\epsilon/\sqrt{J_D(h)}$ 有界，直接用 $\sigma([0,a])\le a$ 及 $a=h\sqrt{\epsilon^{-1}-1}\le1$ 即得同一估计。这就证明 (2)，取 $\epsilon=1/2$ 即 (1)。
