# 全部法向分量和近邻三点的两条不等式

研究推导，待复核。三维最近邻 XY，零场，周期偶数边长 $L\ge4$，每条边在指数中的系数为 $\beta$。得到

$$
                     \boxed{\quad \beta_c<0.477 .\quad}               \tag{1}
$$

只在判定 $\beta=0.477$ 已经有序之后引用已知的 $m_*(\beta_c)=0$。没有以两阈值相合为前提。证明还给任意温度上的两种有限图工具。第一种保留两份流合表上三个定向数的相对次序。第二种在[法向导数](../../../ising-to-o-n/work/phase-diagram/normal.md)的反射损失里用整个法向空间。后者得到的常数由一条边的整数净流律确定。

文献对照。式 (7) 的常数也见 [Eriksson 的预印本，定理 1.1 式 (5)](https://airr.science/papers/ARR-2026-48GFRR3CV681G88B/versions/v1/ARR-2026-48GFRR3CV681G88B-v1.pdf#page=4)。取 $K(a,b)=\exp(\beta a\cdot b)$，把该式对两个坐标函数 $f$ 相加，第一项的边核在第 $j$ 个 Fourier 分量为 $q_j I_j$，减去的点积核为 $g_j I_j$，正好得到 $2B$。该文通过旋转边核得到此界，另报告三维 XY 的 $0.481580$。下文用反射损失给出独立推导，改进数值另需 (5)、(6) 和交错频率估计。本目录中更紧的温度界见[挖去一星](star.md)。

## 三个定向数

允许任意有限零场铁磁 XY 图。用 $c(p)$ 记荷表 $p$ 的 Fourier 矩，用顶点名表示该处一单位荷。写 $Z$ 为配分，$G_{xy}=c(x-y)$。对两份 Taylor 流，将每条无向底边上的总重数记为 $m_e$，每条副本编号。$N_p=N_p(m)$ 表示散度为 $p$ 的定向数。用[双角定向](../../../ising-to-o-n/work/switch/identity.md#定向数)，有

$$
 Z^2 c(a)c(b)=\sum_m w_m N_{a+b} N_{a-b},\qquad
      w_m=\prod_e\frac{(J_e/2)^{m_e}}{m_e!}.                         \tag{2}
$$

取三个点 $x,u,y$，$x\ne u$，$y$ 允许与前两者重合。记 $p=x-y,e=x-u$。逐份 $m$ 有

$$
                       N_p\ge N_{p-2e}\ge N_{p+2e}.                  \tag{3}
$$

确实，在 $x,u$ 以外各点把入出半边完全配对，若 $y\notin\{x,u\}$，给 $y$ 处添一枚出向外腿平衡入出。每份定向的配对数只看各点度数，三种散度下相同。忽略方向先定这些配对，连接到 $y$ 外腿的段另一端在 $x$ 或 $u$。若 $y=x,u$，直接视为零长的一段。闭圈以及同点返回段都各有两种方向。剩有 $n$ 条 $x,u$ 间的段。

* 外腿接 $x$ 时，$n$ 偶。三种定向数去掉公因子分别是 $\binom n{n/2},\binom n{n/2-1},\binom n{n/2+1}$。
* 外腿接 $u$ 时，$n$ 奇。相应为 $\binom n{(n+1)/2},\binom n{(n-1)/2},\binom n{(n+3)/2}$。

下标出界取零。比较再求和即得 (3)。因此将 $(N_p-N_{p-2e})(N_{p-2e}-N_{p+2e})\ge0$ 用 (2) 求和，令 $g=c(e),K=c(2e)$，得到

$$
             gG_{uy}+K G_{xy}\ge c(p-2e)+g c(p+e).                  \tag{4}
$$

在周期立方体令 $u\sim x$。对 $y$ 求和时，右边两种三点矩的和因对称相同。角分部积分给

$$
 G_{xy}-\mathbf1_{\{x=y\}}=
       \frac{\beta}2\sum_{v\sim x}
          [G_{vy}-c(2x-v-y)].
$$

于是对周期磁化率 $\chi=\sum_y G_{xy}$，有

$$
         \boxed{\quad
              (1+g)\left(1-\frac{1-1/\chi}{3\beta}\right)
                                     \le g+K .\quad}                \tag{5}
$$

这个式子保留 $1/\chi$，不需要先把远端送到无穷。

还有任意 $x,u$ 上的真空式

$$
                 K\le g^2,\qquad K\le g^2/2+2K^2/3 .                \tag{6}
$$

用 (2) 的 $w_m N_0^2/Z^2$ 作概率，令 $r=N_{2e}/N_0,s=N_{4e}/N_0$。和上面外腿接 $x$ 时一样，固定 $m$，它们是同一混合下

$$
            r_n=\frac n{n+2},\qquad
            s_n=\frac{n(n-2)}{(n+2)(n+4)},\qquad n\text{ 偶}
$$

的平均，混合权取每份未定向配对可选的平衡定向数。若 $N_0=0$，两个分子也为零。逐个 $n$ 有 $r_n^2\le r_n$ 和 $r_n^2\le r_n/2+2s_n/3$，后者对 $n\ge4$ 用 $(n+4)/(2(n+2))\le 2/3$。两次用 Jensen 及 (2) 中的 $\mathbb E r=g^2,\ \mathbb E r^2=K,\ \mathbb E s=K^2$ 即得。

## 全部法向分量

现在只用上述周期立方体。记 $I_j=I_{|j|}(\beta)$ 为修正 Bessel 函数。令 $n$ 是一份无源物理流在一条指定边上的整数净流，在全部边上的权为 $\prod_e I_{n_e}$，仅限零散度。置

$$
 \begin{aligned}
   g_j&=\frac{I_{j-1}+I_{j+1}}{2I_j},&
   k_j&=\frac{I_{j-2}+I_{j+2}}{2I_j},\\
   q_j&=\frac{I_j}2\left(\frac1{I_{j-1}}+\frac1{I_{j+1}}\right),&
   B_j&=\frac{q_j-g_j}2,\qquad B=\mathbb E B_n .
 \end{aligned}
$$

乘一条边的余弦或二次谐波再展开，便有 $g=\mathbb E g_n,K=\mathbb E k_n$。对 $S(k)=L^{-3}\langle|\sum_x e^{\mathrm i kx}s_x|^2\rangle$ 和 $\lambda(k)=2\sum_{j=1}^3(1-\cos k_j)$，有

$$
               \boxed{\qquad \lambda(k) S(k)\le 2B.\qquad}           \tag{7}
$$

使用[反射损失式 (2)](../../../ising-to-o-n/work/phase-diagram/normal.md#二反射损失是一个平方)。具体地，取二维单位向量 $v$ 与实表 $h$，各点位移 $s_i\mapsto s_i+\epsilon h_i v$，配分用每条边 $\exp[-\beta|s_i-s_j|^2/2]$ 计算，零位移配分记 $Z_0$。记 $Q(h)=-Z_0''(h)/Z_0$，$E(h)=\sum_{ij}(h_i-h_j)^2$，$\mathcal L$ 为正格点 Laplace 算子，则

$$
 Q(h)=\beta E(h)-\beta^2
          \left\langle\left(\sum_i(\mathcal L h)_i v\cdot s_i\right)^2\right\rangle .
$$

穿过平行边中点作反射，切边集为 $D$。把两半分别复制到另一侧，得 $h^+,h^-$。令 $b_f$ 为切边 $f$ 上位移系数之差。每条切边引入独立的二维标准高斯变量 $Y$，半边放

$$
 e^{-\beta|a|^2/2}F_a(Y),\qquad
 F_a(Y)=e^{\sqrt\beta Y\cdot a-\beta|a|^2/2},\qquad
        \langle F_a,F_b\rangle=e^{\beta a\cdot b}.
$$

用 $U$ 记两个半盒积分在零位移处的一阶导之差，在这些高斯变量的乘积 $L^2$ 内有

$$
 Q(h)-[Q(h^+)+Q(h^-)]/2=\|U\|^2/Z_0,\qquad
 E(h)-[E(h^+)+E(h^-)]/2=\sum_{f\in D}b_f^2 .                       \tag{8}
$$

对每条切边令 $P$ 是单份高斯 $L^2$ 中 $\{F_a:|a|=1\}$ 的闭线性张成上的正交投影。将 $U$ 在该边投到 $1-P$，内部微分和其它边的微分全部消失，只剩这条切边自身的 $b_f e^{-\beta/2}(1-P)\partial_v F_a$ 插入。各边这样取出的向量正交，因每个在其它边上仍属于 $P$ 的像。

计算一条边。取 $a=(\cos\theta,\sin\theta),b=(\cos\psi,\sin\psi)$，$t=\theta-\psi$。零场旋转对称允许把方向 $v$ 平均，即对两个坐标求和再除以二。未投影时

$$
 \sum_{i=1}^2 \langle\partial_i F_a,\partial_i F_b\rangle
                      =(2\beta+\beta^2\cos t)e^{\beta\cos t}.
$$

$P$ 的正交基可取 $F_{(\cos\theta,\sin\theta)}$ 关于 $\theta$ 的 Fourier 系数，每个范数平方 $I_j$。因 $\langle\partial_i F_a,F_c\rangle=\beta c_i e^{\beta a\cdot c}$，对两个坐标求和后

$$
 \sum_{i=1}^2\langle P\partial_i F_a,P\partial_i F_b\rangle
    =\frac{\beta^2}2\sum_j \frac{I_{j-1}^2 e^{\mathrm i(j-1)t}
                       +I_{j+1}^2 e^{\mathrm i(j+1)t}}{I_j}
    =\beta^2\sum_j q_j I_j e^{\mathrm ijt}.
$$

这些级数有阶乘尾。将两半合回，$1-P$ 项除以 $Z_0$，正是把原切边的 $I_j$ 乘 $\beta+\beta^2(g_j-q_j)/2$ 再平均，另乘 $b_f^2$。故

$$
           \|U\|^2/Z_0\ge (\beta-\beta^2 B)\sum_{f\in D} b_f^2 .
$$

由 (8)，$Q-(\beta-\beta^2 B)E$ 在每次反射后两种复制的平均不增。在 $h$ 的有限值域内选这个量最小的表，再使不等边数最少。若仍有不等边，穿过它反射将使两份表都达最小，且平均不等边数严格减少，矛盾。常值表该量为零。故 $Q\ge(\beta-\beta^2 B)E$，代入正弦与余弦便得 (7)。

## 数值判别

下文固定 $\beta=0.477$。逐项有

$$
                 B_j+0.505 g_j-0.062 k_j<2.155 .                    \tag{9}
$$

这里只需检查 $j\ge0$。写 $r_j=I_{j+1}/I_j$，由级数 $r_j\le\beta/[2(j+1)]$，并有 $r_0<0.231965,r_1<0.118136,r_2<0.079126$。Bessel 递推给

$$
 \begin{aligned}
       g_j&=j/\beta+r_j, &
       k_j&=1+2j(j-1)/\beta^2-2r_j/\beta,\\
       B_0&=1/\beta-(r_0-r_1)/2, &
       B_j&=1/(2\beta)+(r_{j-1}-2r_j+r_{j+1})/4\quad(j\ge1).
 \end{aligned}
$$

$j=0,1$ 代入刚给出的三个上界。$j\ge2$ 时 $0.505j/\beta-0.124j(j-1)/\beta^2$ 递减，其余 $r$ 的系数非负，直接用 $j=2$ 的级数上界。

反设 $m_*=0$。沿 $4\mid L$ 取趋于无穷的子列，使 $g,K,B$ 都有极限，仍用原字母。周期平均自旋二阶矩趋零。确实，先对周期态的局部弱极限读固定盒的平均自旋二阶矩，由 Jensen 它至少是相应子列全盒二阶矩的上极限。局部弱极限是平移不变 Gibbs 态，由遍历分解和 $m_*=0$，固定盒再长大后二阶矩趋零。

记 $x_j=2(1-\cos k_j)$，$\lambda=\sum x_j$，以下积分取概率 Haar 测度。用

$$
 C=2\int\frac1\lambda<0.5055,\qquad
 c_* =\frac{\int x_1x_2x_3/\lambda^2}{\int x_1x_2x_3/\lambda}>0.124 .
$$

把 (7) 代入[交错频率的有限盒估计 (4)](../../../ising-to-o-n/work/phase-diagram/corner.md#二谱缺额不能只堆在最高频)。具体地，$D=2B-\lambda S$ 非负，$\lambda D$ 关于每个 $x_j$ 分别凹，该估计的证明直接给出 $\int_{k\ne0}D/\lambda\ge c_*\int D-o(1)$，这里两边取周期频率的归一化和。利用 $\int \lambda S=6(1-g)$ 及刚证的零频项 $S(0)/L^3\to0$，得到

$$
                    1\le BC-c_*[2B-6(1-g)] .
$$

方括号非负，由 (7) 对全频平均。于是

$$
     g\le F(B):=1-\frac B3+\frac{0.5055 B-1}{0.744},
                  \qquad B\le 2.155-0.505g+0.062K .                 \tag{10}
$$

第二式是 (9)。$F$ 递增，因此 $g\le F(2.155)<0.41$。由 (6) 的小根

$$
      K\le k(g):=\tfrac34(1-\sqrt{1-4g^2/3}).
$$

取 $g_0=0.34314,k_0'=0.061385$。有 $k(g_0)<k_0'$ 和 $(1+g_0)(1-1/(3\beta))>g_0+k_0'$。所以 (5) 强迫 $g>g_0$。而 $-0.505g+0.062 k(g)$ 在 $[0,0.41]$ 递减，(10) 又给

$$
            g\le F(2.155-0.505g_0+0.062 k_0')<0.343107 .
$$

矛盾，得 (1)。

## 两个积分的有理数界

$C$ 的估计沿用[正偶重边](parity.md)里的记号 $p_{2j}=\int(\sum_i\cos k_i/3)^{2j}$。有 $3C=\sum_{j\ge0}p_{2j}$，直到 $j=400$ 的和小于 $1.49308$。用[格林值尾和](../../../ising-to-o-n/work/phase-diagram/direction.md)中 $y=2\sin(k/2)$ 的估计，

$$
  p_{2j}\le 2\left[(1+3/(8j))\sqrt{3/(4\pi j)}+e^{-j/3}\right]^3.
$$

$j\ge401$ 时方括号小于 $1.00094\sqrt{3/(4\pi j)}$，尾和小于 $4(3/(4\cdot3.14))^{3/2}(1.00094)^3/20<0.02342$。

对 $c_*$，将坐标分布各自乘 $x_j/2$ 后仍独立，$y_j=1-x_j/4$ 的 $n$ 阶矩为 $\binom{2n}n/[4^n(n+1)]$。记 $Y=(y_1+y_2+y_3)/3$，则

$$
  144\,\mathbb E\left[\lambda^{-2}-0.124\lambda^{-1}\right]
            =\sum_{n\ge0}(n+1-12\cdot0.124)\mathbb E Y^n .
$$

只有首项为负，取到 $n=14$ 的和已大于 $0.001$。全部标量比较见 [normal.py](normal.py)，运行 `uv run --no-project python -B normal.py`。
