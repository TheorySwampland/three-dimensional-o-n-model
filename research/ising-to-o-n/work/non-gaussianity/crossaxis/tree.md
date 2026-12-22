# 六邻接树上原边权的统一方差比较

**研究推导，待复核。** 以下直接使用 $e^{J s_i\cdot s_j}$，不把[热边树](heat.md)的结论倒过来用。对 $N\ge3$，[纵场的方差判据 (4)](../longitudinal/variance.md#一个有限图判据)在三维格子的任意有限森林子图上成立，允许每条边强在 $[0,4N/15]$，包括[周期磁化率端点](../../continuity/endpoint.md)的强度。常数只依赖 $N$，不依赖点数、树深、纵场或权表。这里移去非树边是对图本身的限制，没有从森林比较回传到整格。

## 范围

令 $m=N-1$，取最大度至多 $b+1$ 的有限树，各点为单位球面自旋，$0\le J_e\le J_*$，$h_i\ge0$。取纵轴 $X$ 和横轴 $Y,Z$，三个方向两两正交。允许在树的任意顶点再接任意有限铁磁球面图，只要每块外图只通过一个顶点接到树上，各外图的场仍为非负同轴场。测试限于树上的实表 $v$，不限制符号。写
$$
 \begin{aligned}
     A&=\sum_i v_i Y_i^2,\qquad B=\sum_i v_i Z_i^2,\\
     \lambda&=\frac{J_*}{\sqrt{m(m+1)}}\sqrt{1+4 J_*^2/m^2},\\
     d&=e^{2J_*}(2J_*/m+3J_*^2/m^2).
 \end{aligned}
$$
若 $\sqrt b\,\lambda<1$，则有
$$
 \boxed{\quad
      \operatorname{Var}(A+B)\le C\operatorname{Var}(A-B),\qquad
      C=1-\frac2m+
       \frac{(m+2)e^{2J_*}}{m}
         \left(2+\frac{2mb d^2}{(1-\sqrt b\,\lambda)^2}\right).
       \quad}                                                       \tag{1}
$$
孤立点可用 $b=0$，不相交分量的方差相加。六邻接时取 $b=5$，$J_*\le4N/15$ 给
$5\lambda^2\le 5(4/15)^2(3/2)(1+4(2/5)^2)<1$。

## 一维条件律

记 $q_y=1-y^2$。若区间 $(-1,1)$ 的概率密度为
$\rho\propto q_y^{(m-2)/2}e^{H(y)}$，$H$ 光滑至闭区间且凹，则
$$
       \operatorname{Var}_\rho F\le\frac1m E_\rho[q_y(F')^2],
       \qquad
       \operatorname{Var}_\rho y\le\frac1{m+1}.                      \tag{2}
$$
为证此式，写 $L u=(q_y\rho u')'/\rho$。用分部积分并置 $a=2/(m+2)$，有
$$
 \begin{aligned}
 E_\rho (Lu)^2
   &= E_\rho\big[q_y^2(u'')^2+q_y(m+2y H'-q_y H'')(u')^2\big]\\
   &= m E_\rho q_y (u')^2+
               E_\rho q_y^2 (u''+a H' u')^2\\
   &\hspace{1cm}+(1-a)E_\rho q_y^2\big(a(H')^2-H''\big)(u')^2 .
 \end{aligned}
$$
对光滑 $F$ 取 $Lu=F-E_\rho F$。从左端积分一次即可，右端用中心化，故 $u'$ 及 $u''$ 在端点有界。再分部积分一次，Cauchy 给 (2) 首式。取 $F(y)=y$ 并用 $E q_y\le1-\operatorname{Var}y$ 即得第二式。

把树在一枚叶子定根，各点子数至多 $b$。将每个子树的单点角配分写成 $w_i(y)$，条件是该点自旋的纵向坐标等于 $y$，含该点自身的场及所接外图。它的对数关于 $y$ 凹，由[两源角配分的实根逼近](heat.md#一条边的消息)即得。这里先对整块实际有限图用角定理，无须对未知一维权的球面卷积声称保持对数凹。

给定父自旋 $(x,p)$，其中 $x$ 是纵向坐标，$p$ 是 $m$ 个横向坐标。子点 $i$ 的纵坐标 $y$ 的条件密度为
$$
    \mu_x(dy)\ \propto\
      q_y^{(m-2)/2}w_i(y)e^{K(x,y)}dy,\qquad
    K=Jxy+\log z_m(s),\qquad s=J^2 q_x q_y .
$$
$J$ 是这条边的强度，$z_m$ 用[单点规范](rank.md#一点的两种横向读数)。$\log z_m$ 凹且递增，故 $\mu_x$ 满足 (2)。写 $k=2 z_m'/z_m$，则
$$
 \begin{aligned}
 K_x&=Jy-J^2 x q_y k(s),\\
 K_{xy}&=J+2J^2 xy (k(s)+s k'(s)),\qquad
          0\le k(s)+s k'(s)\le 1/m .
 \end{aligned}
$$
最后一式由[连分式](trace.md#单点系数的表示)的 $m$ 维版本，$s\,k(s)$ 是凹增函数，原点导数 $1/m$。因此
$$
   q_y K_{xy}^2\le J^2(1-y^2)(1+2J|y|/m)^2
                               \le J^2(1+4J^2/m^2).
$$
以独立副本之差估 $\operatorname{Var}_{\mu_x}F\le
\|F'\|_\infty^2\operatorname{Var}_{\mu_x}y$，再用 (2) 给 $K_x$ 的方差，得到沿一条边的收缩
$$
 \left|\partial_x E_{\mu_x}F(y)\right|
   =|\operatorname{Cov}_{\mu_x}(F,K_x)|
   \le\lambda\|F'\|_\infty .                                      \tag{3}
$$

## 条件均值的两个系数

对以 $i$ 为根的下方子树写
$M_i=\sum_{j\text{ 在该子树}} v_j p_jp_j^{\mathsf T}$，
$p_j$ 为该点的横向向量。给定该点自旋 $(y,p_i)$ 时，
$$
    E[M_i\mid y,p_i]=f_i(y) I_m+C_i(y) p_i p_i^{\mathsf T}.
$$
这是绕纵轴转动的协变性。系数光滑至两端，也可由下述单边积分自叶端 $f_i=0,\ C_i=v_i$ 递推。给定 $x,p,y$ 后，$p_i/\sqrt{q_y}$ 的方向在 $S^{m-1}$ 上受场 $J\sqrt{q_y}\,p$。用[单点二阶矩](rank.md#一点的两种横向读数)，子树给父点 $f$ 的贡献为
$$
               E_{\mu_x}\big[f_i(y)+ q_y k(s) C_i(y)\big].         \tag{4}
$$
给父点 $C$ 的贡献相应为 $E_{\mu_x}[J^2 q_y^2 c_m(s) C_i(y)]$，其中 $c_m=4z_m''/z_m$。父点自身只给 $C$ 加本点权。

置 $L_i=\|f_i'\|_\infty$ 和
$D_i^2=E[q_{X_i}^2 C_i(X_i)^2]$，期望在整树真实边缘上。对 (4) 第一项用 (3)。第二项的导数绝对值至多
$$
       (2J/m+3J^2/m^2)\, E_{\mu_x}|q_y C_i(y)|\le d D_i .
$$
确实 $|K_x|\le J+J^2/m,\ k\le1/m,\ |k'|\le1/(2m^2)$。密度变化给协方差，显式变化给 $k'$ 项。又 $|K|\le J$，因为它是固定 $x,y$ 后对一条边权的角平均再取对数。任意两个父坐标的 $\mu_x$ 密度比至多 $e^{4J}$，所以 $\mu_x$ 下的二阶矩至多为整树边缘二阶矩的 $e^{4J}$ 倍。

由此父点的 $L$ 至多为各子点 $\lambda L_i+d D_i$ 之和。把子项在父点相加的算子在计数 $\ell^2$ 下范数至多 $\sqrt b$，因为每个子点只出现一次。故
$$
               \sum L_i^2\le\frac{b d^2}{(1-\sqrt b\,\lambda)^2}
                                                   \sum D_i^2 .    \tag{5}
$$

## 方差分拆

记整树的矩阵为 $M$，其横向无迹部分为 $M^\circ$。由根向下依次揭示自旋，每次揭示子点的增量是该子树的条件均值减去只给定父点时的均值。因为给定父点后各支独立，已揭示的其余自旋不改变这个条件律。对根取原均值。迹的条件均值是 $m f_i(y)+q_y C_i(y)$，所以
$$
              \operatorname{Var}\operatorname{tr}M\le
                            2m\sum L_i^2+2\sum D_i^2,              \tag{6}
$$
其中第一项用了 (2)，根本身的边缘同样适用 (2)。

无迹项只计在 $y$ 已知以后方向的方差。给定父点及 $y$，其方向 $n$ 的密度相对均匀球面至少 $e^{-2J_*}$。对 $nn^{\mathsf T}-I_m/m$，取相对常矩阵的均方误差下确界，故条件方差至少为均匀分布的 $e^{-2J_*}$ 倍。于是
$$
             E\|M^\circ\|_{\rm HS}^2
                    \ge e^{-2J_*}\frac{m-1}{m}\sum D_i^2 .         \tag{7}
$$
根方向本来均匀。结合 (5)–(7) 并用[共同横向转动](rank.md#只余一个秩亏的横向矩阵)即得 (1)。

## 三维端点的常数

由[周期盒的高斯支配](../../continuity/endpoint.md#周期盒的穿越)有
$\beta_*/N\le \int_{[-\pi,\pi]^3} [6(1-\phi(k))]^{-1}dk/(2\pi)^3$，
$\phi(k)=\sum_{i=1}^3\cos k_i/3$。这只用了周期和的极限，原点奇性可积且半径 $\epsilon$ 的去零离散和为 $O(\epsilon)$。积分是 $\sum_{n\ge0}p_{2n}/6$，其中 $p_{2n}$ 是简单随机游走回返概率。正负两个半区对称，用
$\phi\le1-2|k|^2/(3\pi^2)$ 在正半区作高斯积分得到
$p_{2n}\le2(\sqrt{3\pi}/4)^3 n^{-3/2}<n^{-3/2}$。
前 $626$ 项的和小于 $151/100$，可用如下整数比较重现。公式来自按三个坐标方向分配往返步对，再用 Vandermonde 恒等式。

```python
from math import comb
K = 625
C = [comb(2*j, j) for j in range(K + 1)]
P = 0
for n in range(K + 1):
    z, S = 1, 0
    for j in range(n + 1):
        S += z*z*C[j]
        z = z*(n-j)//(j+1)
    P = 36*P + C[n]*S
assert 100*P < 151*36**K
```

余下各项和至多 $2/\sqrt{625}=2/25$，所以积分严格小于 $4/15$。
