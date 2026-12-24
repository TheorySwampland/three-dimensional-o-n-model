# 四边圈中的第二次纵横差

**研究推导，待复核。** 三维最近邻任意 $N\ge2$，纵轴 $X$，一根横轴 $Y$，增加单点项 $uX_i^2$。沿用[虚场补偿](slit.md)的记号。取 $0<u\le1/2$。若 $\beta\in\mathcal D_N$，沿任意 $S_L(0)\to\infty$ 的偶环面列，
$$
              \boxed{\qquad
                     \liminf_L S_L(u)\ge c u^{-8/11}.
                       \qquad}                                      \tag{1}
$$
常数在正紧逆温区间一致。对没有证明弱易轴有序的 $N\ge5$，这里改进了[首根补偿给出的 $5/8$ 次幂](slit.md#两端合并)。只在零场计算，不需要假设沿途无序。

## 对应的四腿

记
$$
      G(i-j)=\langle X_i X_j\rangle,\quad T(i-j)=\langle Y_i Y_j\rangle,
      \quad D=G-T,\qquad A=D(0),\qquad S=\sum_jG(j).
$$
$D\ge0$ 逐项成立，因为将两枚 $Y$ 腿之间的路改为 $X$ 后，该路没有经过易轴自环，给出第一色两点的一部分。对 $i,j,k$ 任意，零场旋转恒等式和同样换色给
$$
  D(i-j)=2u\sum_k \langle X_i Y_j X_k Y_k\rangle
                   \le C u\sum_k G(i-k)G(j-k).                      \tag{2}
$$
确实作 $\mathcal R X=Y,\ \mathcal R Y=-X$ 的共同转动，将其作用在 $X_iY_j$ 乘 Gibbs 权上。对右端的每一项，把 $j$ 至 $k$ 的弱色路换色，所得权至多是四枚纵腿中 $ik\mid jk$ 的指定配对权。由[单强轴两对路](slit.md#一根强轴也有切面)即得，允许点位重合。

于是体积 $V=L^3$ 的偶环面上
$$
             \sum D\le C u S^2,\qquad
             A\le C u \big(\sqrt S+S^2/V\big).                      \tag{3}
$$
后一式由 $\sum G^2$ 的上界。非零 Fourier 模按[单点势下的红外界](even.md#保留零频的二点上界)及 $G\ge0$，有
$\widehat G(k)\le\min(S,C|k|^{-2})$，这里 $\widehat G$ 为卷积乘子。以 $S^{-1/2}$ 切开，两段的平方和除以体积均至多 $C\sqrt S$，零模单计。小 $S$ 时用对角项给出的统一正下界。

## 直接在零场求导

对任意 $S\le V^{2/3}$，证明
$$
           \boxed{\qquad
                 |\partial_u S|\le C (S^2+u S^{15/4}).
                 \qquad}                                           \tag{4}
$$
令 $\zeta^\pm=X\pm\mathrm iY$，$\zeta=\zeta^+$。各点的两种插入在实锥坐标中乘 $-\mathrm i$ 即为锥方向导数，允许交换两个号的命名。它们在零场的二阶读数为同号 $D$、异号 $G+T\le2G$。用 $\kappa_4$ 表示四阶累积量，置 $F=\sum_j X_j$。由平移及横向对称，
$$
       \partial_u S=\operatorname{Cov}(F^2,X_0^2)
           =\frac{N-1}{N}\operatorname{Cov}(F^2,\zeta_0^2)
           =\frac{N-1}{N}\big[2 S^2+
                      \sum_{j,k}\kappa_4(\zeta_0,\zeta_0,X_j,X_k)\big].
                                                                    \tag{5}
$$
把每枚 $X$ 换成 $(\zeta^++\zeta^-)/2$。对每一种号表用[稳定多项式四边圈界 (5)](../disorder/stable.md#实稳定多项式的两个局部界)。四枚标号的每个无向圈给出四条边二阶读数的平方根之积。

* 若两枚 $0$ 标号不相邻，逐项上界为 $C G(j)G(k)$。
* 若相邻，这条边给 $\sqrt A$。余下从正号到正号的三步中必再有一条同号边。因此除了 $\sqrt A$ 外，余下三条边还可以保留一个 $\sqrt D$。用 $p=\sqrt G$、$q=\sqrt D$ 表示逐点平方根。对 $j,k$ 求和，不论同号边落在三角形的哪里，都至多是
    $$
              C\sqrt A\,(q*p*p)(0)
                  \le C\sqrt A\,\|q\|_2\|p\|_2\|p\|_1.              \tag{6}
    $$

按 (3)，$\|q\|_2\le C\sqrt u\,S$，$\|p\|_2=\sqrt S$。由[切面的平方根和](slit.md#一根强轴也有切面)，$\|p\|_1\le C S^2$。在 $S\le V^{2/3}$ 上有 $\sqrt A\le C\sqrt u\,S^{1/4}$。代入即得 (4)。

## 从发散点出发

写 $y=S^{-11/4}$，则在 (4) 的范围内
$$
                         y'\le C(y^{7/11}+u).                       \tag{7}
$$
固定 $u>0$，若 $S_L(u)\ge V^{2/3}$ 已无需证明。否则取 $[0,u]$ 上最后一个 $S_L=V^{2/3}$ 的点为 $u_0$，没有则取 $u_0=0$。由假设以及 $V\to\infty$，$y(u_0)\to0$。以 $Y=\max_{[u_0,u]} y$ 记最大值，由 (7) 得
$$
                Y\le y(u_0)+C uY^{7/11}+Cu^2
                        \le y(u_0)+Y/2+C'(u^2+u^{11/4}) .
$$
于是 $\limsup y(u)\le C u^2$，得到 (1)。对给定 $u$，(1) 没有排除沿原列行和有限。
