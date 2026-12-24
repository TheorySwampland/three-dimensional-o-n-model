# 加两维的真空图与实能量方差

**研究推导，待复核。** [树上的方差比较](tree.md#任意有限分量)在一般图上等价于一份平均行列式的对数在零点的二阶导数非正。这个行列式只要把分量数加二，在真空图上读各点度数。它无须引入有源路径或求任何逆矩阵。这里没有证明所需的符号。末节说明较强的实根性和负协方差两种猜想在两点图上都失败。

## 全阶的恒等式

取有限图，点数 $n$，对称矩阵 $J$ 的对角为零且非对角非负。$N\ge2$ 为整数，$Z_N$ 为单位球面铁磁配分，边作用 $J_{ij}s_i\cdot s_j$，无向边一次。写 $X$ 为以 $s_i^{\mathsf T}$ 为第 $i$ 行的 $n\times N$ 矩阵。另取分量数 $N+2$ 的真空边重数表。即将 $Z_{N+2}$ 按各边的非负幂级数展开，取各项除以总和作为概率。每个总度数为偶数，记为 $2d_i$。置
$$
       L=\operatorname{diag}(N+2d_i)-J,\qquad
       \mathcal P(A)=\frac{Z_{N+2}}{N^n Z_N}
                       \mathbb E_{N+2}\det(L+A).
$$
对实对称 $A$，记 $e_k$ 为矩阵特征值的 $k$ 次初等对称式，则
$$
       \boxed{\qquad
          [t^k]\mathcal P(tA)
                   =\frac{\mathbb E_N e_k(X^{\mathsf T}A X)}
                                {N(N-1)\cdots(N-k+1)}
                  \qquad(0\le k\le \min(n,N)).
                       \qquad}                                     \tag{1}
$$
特别 $\mathcal P(0)=1$。$L$ 本身未必正定，不能在每张边重数表中单独取对数。

为证，给各点平方长度 $r_i>0$，在 $D$ 维取
$$
       F_D(r)= Z_D((J_{ij}\sqrt{r_i r_j})_{ij})
                      \prod_i\frac{r_i^{D/2-1}}{2^{D/2}\Gamma(D/2)}.
$$
对各 $m_i$ 充分大作 Laplace 变换，核取 $e^{-m\cdot r/2}$。按极坐标与高斯积分，
$$
       \mathscr L F_D=\det(B)^{-D/2},\qquad B=\operatorname{diag}(m_i)-J.
$$
用 $\mathcal L=\operatorname{diag}(2\partial_{r_i})-J$。因 $\det(\mathcal L+tA)$ 对每个微分至多一次，且 $F_{N+2}$ 在任一 $r_i=0$ 消失，
$$
       \mathscr L[\det(\mathcal L+tA)F_{N+2}]
               = \det(B)^{-N/2}\det(I+t B^{-1}A).
$$
这里逐个变量分部，已用过的其它变量的一次导数不影响剩余变量的零边界。指数有足够余量时，可在边重数级数上逐项操作，多出的度数多项式由稍放大的边权吸收。

设 $Y$ 为 $n\times N$ 实随机矩阵，列独立且各为协方差 $B^{-1}$ 的中心高斯。将 $B^{-1/2}A B^{-1/2}$ 正交对角化，用 Cauchy–Binet 及标准独立高斯 $k$ 阶方阵的行列式平方均值 $k!$ 得
$$
              \mathbb E e_k(Y^{\mathsf T}A Y)
                     =\binom Nk k!\,e_k(B^{-1}A).
$$
将这份高斯积分按各行的平方长度分解，故上面 Laplace 变换的第 $k$ 项等于 $F_N$ 乘按给定 $r$ 的球面矩，再除以该下降阶乘的变换。由 Laplace 唯一性及正正交域内部的连续性，原函数相等。取 $r_i=1$ 时，$F_{N+2}$ 每张图的 $r$ 因子为 $\prod r_i^{N/2+d_i}$。因每个变量至多一次微分，$\det(\mathcal L+tA)$ 作用于该图后正好乘 $\det(L+tA)$。又 $F_{N+2}(1)/F_N(1)=Z_{N+2}/(N^n Z_N)$，得 (1)。

## 对数二次型

记 $H=X^{\mathsf T}A X$，$H_0=H-I\operatorname{tr}(H)/N$。由 (1)，
$$
 \boxed{\quad
 -N^2\frac{d^2}{dt^2}\log\mathcal P(tA)\bigg|_{t=0}
       = \frac N{N-1}\mathbb E_N\|H_0\|_{\rm F}^2
                                      -\operatorname{Var}_N\operatorname{tr} H .
       \quad}                                                       \tag{2}
$$
确实 $2e_2(H)=(\operatorname{tr}H)^2-\operatorname{tr}(H^2)$，代回整理即可。由共同旋转不变性，把 $X$ 的前两列记为 $U,V$，则 (2) 的右边还等于
$$
         N^2\left\{\mathbb E_N(U^{\mathsf T} A V)^2
                 -\operatorname{Cov}_N(U^{\mathsf T} A U,V^{\mathsf T} A V)
             \right\} .
$$
这可直接在 $e_2(H)$ 中对颜色主子式求和。

只用秩一矩阵和对角矩阵时，令 $A=t f f^{\mathsf T}+\operatorname{diag}(u)$。采用[真二荷矩阵](compound.md)的 $G_{ff},K_{ij},A_{i,ff}$ 记号，零点处 $-N^2\nabla^2\log\mathcal P$ 恰为
$$
                 \begin{pmatrix}
                       G_{ff}^2 & A_{\cdot,ff}^{\mathsf T}\\
                       A_{\cdot,ff}&K
                 \end{pmatrix}.                                    \tag{3}
$$
由 (2) 极化，因每个对角位置对 $\operatorname{tr} H$ 只给常数，交叉项直接是两个无迹张量的内积。左上项由 $\mathcal P$ 对任一秩一方向是一次式得到。故 (3) 半正定恰是[秩一式 (6)](tree.md#任意有限分量)对任意有号真二荷窗的版本。若只在 $u$ 的非负方向与 $t$ 上有二维半正定，便得到该式的非负窗版本。

在[磁极点检验](polemode.md)中，为排除 W，只需把 (3) 左上项乘一个严格小于 $(N+2)/N$ 的固定数后取得所用二维半正定。单个 $A$ 的 (2) 并未得到这个放宽。尤其不能只用 $\mathcal P(tA)$ 在 $A\succeq0$ 时各低次系数非负。

## 两种更强说法的障碍

取只有一条边的两个点，写 $g=\mathbb E_N(s_1\cdot s_2)$，$k=(N\mathbb E_N(s_1\cdot s_2)^2-1)/(N-1)$。当边强 $J_{12}\downarrow0$，
$$
               g=J_{12}/N+O(J_{12}^3),\qquad
               k/g^2\longrightarrow N/(N+2) .
$$
这是在独立球面上作二阶展开。记 $G$ 为对角一、非对角 $g$ 的二阶矩阵，则
$$
            \mathcal P(tA)=
              1+t\operatorname{tr}(G A)/N+
                                t^2 (1-k)\det(A)/N^2.
$$
在 $A=G^{-1}$ 上判别式为 $4(1-(1-k)/(1-g^2))/N^2<0$。故即使 (2) 确实成立的图，这份多项式沿正定方向也可以没有实根。

另一种加强是把高斯变换中的 $B^{-1}$ 当作形式协方差 $C$，在固定长度以后要求各条目之间的形式协方差矩阵半负定。为使检验明确，取形式期望 $\mathbb E_* C_{ij}=\mathbb E_N[U_i U_j]$，
$\mathbb E_* C_{ij} C_{kl}=\mathbb E_N[U_i U_j V_k V_l]$。在固定 $r$ 以前，这正是用两根独立高斯列表示两个协方差条目的乘积。只计 $C_{11},C_{22},C_{12}$，由两点球面矩，
$$
     -N^2(N+2)\operatorname{Cov}_*(C,C)
            =\begin{pmatrix}
                2&2k&2g\\
                2k&2&2g\\
                2g&2g&(N+2)g^2-Nk
              \end{pmatrix}.
$$
例如同点四次混合矩为 $1/[N(N+2)]$，$\mathbb E_N U_1 V_1 U_2 V_2$ 是它的 $k$ 倍，而给定 $s_1$ 时第二点的条件均值为 $g s_1$。对前两行列取 Schur 补，要求
$(N+2)g^2-Nk\ge4g^2/(1+k)$。两边除以 $g^2$ 再送弱边极限，左边趋于 $4(N+1)/(N+2)<4$，所以这个加强也不成立。
