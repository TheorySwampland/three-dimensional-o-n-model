# 从反向角零点的供给量中扣掉单点自身磁化

**研究推导，待复核。** 采用[每枚角零点的场响应](../centerstep/residue.md)。有限铁磁球面图，$N\ge2$，所有场沿 $Y$ 轴，$0\le h_j\le1$。$X$ 为一根空轴，$z_j=Y_j+\mathrm iX_j$。根 $x$ 的入射边强之和有固定上界，暂设 $h_x=0$。记
$$
   m_j=\langle Y_j\rangle,\qquad T_{ij}=\langle X_iX_j\rangle,
          \qquad m_j^-=\langle Y_j\rangle_{\text{只撤去 }j\text{ 的场}} .
$$
用 $b_\ell\in(0,1)$ 及 $\pi_\ell^\pm(j)$ 表示[角零点及其两份响应](../centerstep/residue.md#质量和速度)，允许供给点场不等。在可导场上使用固定顺位的权，重根处按所引页等分。$\pi^-_\ell$ 是使 $\log b_\ell$ 随全场放大而**下降**的部分。

给定 $r\ge2$，将根固定为复自旋 $z_x=1/r,\ \bar z_x=r$，其它坐标零。这里横杠是相反荷的记号，表示解析延拓。令 $u_j(r)$ 是此条件配分中的 $z_j$ 均值，置
$$
       \Delta_j(r)=u_j(1/r)-u_j(r),\qquad w_r(b)=\frac{rb}{1+rb}.
$$
则对任意供给点 $j$，
$$
 \boxed{\quad
     \sum_\ell w_r(b_\ell)\pi_\ell^-(j)
       \le C h_j\left(m_j^-+\frac{T_{xj}}r+h_j^2\Delta_j(r)\right).
       \quad}                                                        \tag{1}
$$
旧的逐点界以 $h_jm_j$ 计费，含 $h_j^2$ 量级的同点项。在非对角行和很小的稀疏场上，(1) 的第一项还能变成 $C h_j\sum_{i\ne j}h_iT_{ji}$。下文第三项按根的总净流控制，避免逐点放大 $r$。

## 固定根虚角时的单球比较

令 $f(t)$ 是单个单位球在真实场 $tY$ 下的第一坐标均值。则
$$
 \boxed{\qquad
        f(h_j)-u_j(r)
              \le \tfrac12 h_j f(h_j)\Delta_j(r),\qquad
        0\le m_j-f(h_j)\le m_j^- .
       \qquad}                                                       \tag{2}
$$

为证第一式，固定 $s_j$，将自身的 $e^{h_jY_j}$ 提出。余图积分是 $z_j^n\bar z_j^m$ 的非负系数级数。确实固定根后，在其它点只出现沿两条复零向量 $e_Y\pm\mathrm i e_X$ 的非负荷源，系数包括点场及邻根作用。普通边逐项展开，在 $j$ 以外各点按球面偶矩配对。一条开路若两端在 $j$，给 $s_j\cdot s_j=1$；若只一端在 $j$，给 $z_j$ 或 $\bar z_j$；若都在源上，则给两个零向量的双线性内积，取值零或二。闭圈只给维数。每个有限的 $r$ 上可由原来各指数取绝对系数并用有界自旋支配。

单看一项 $z^n\bar z^m$，以 $D,U,V$ 表示它乘 $e^{hY}$ 后的球面积分以及另乘 $z,\bar z$ 后的两种积分，$h=h_j>0$。写 $z=q e^{\mathrm i\varphi}$。在 $n>m$ 时按圆周积分或修正 Bessel 递推，
$$
             U,V\ge0,\qquad V-U=2(n-m)D/h .
$$
在 $n<m$ 时交换 $U,V$。在 $n=m$ 时 $U=V\ge f(h)D$，因为给定 $q$ 的均值 $q I_1(hq)/I_0(hq)$ 随 $q$ 不减，额外权为 $q^{2n}$。故取 $\alpha=h f(h)/2\le1/2$，三种情形都满足
$$
                       (1-\alpha) U+\alpha V\ge f(h)D .
$$
相加并归一。由于交换两荷等于 $r\mapsto1/r$，得到第一式。$h=0$ 由连续性。

对第二式，沿只增大 $j$ 的场，记均值为 $v(t)$。由[单端比值 (3)](../inequality/ratio.md#单球面)，$v(t)\ge f(t)$，且 $v'(t)\le f'(f^{-1}(v(t)))$。所以 $f^{-1}(v(h))\le f^{-1}(v(0))+h$。又 $f(t)/t$ 不增，因同一处的 $t f'(t)/f(t)\le1$，故 $f(a+b)\le f(a)+f(b)$。取 $v(0)=m_j^-$ 即得。

## 一次实轴差分

按[条件均值的正极点分解](../inequality/ratio.md#条件均值的正极点分解)，在有限逼近上 $u_j(r)$ 为非负常数项与若干 $a/(r+t)$ 的和，$a\ge0,\ t\ge0$。特别 $\Delta_j(r)\ge0$。正极点参数 $t>0$ 对应已知的边缘因子 $1+t^2+2t c$，$c=Y_x$；$t=0$ 表示 $z_x$ 项。在根的边缘中去掉该因子，记剩余的第一坐标均值为 $c_0\in[0,1]$。该项对 $m_j$ 与 $T_{xj}$ 的贡献分别为
$$
       a\,\frac{c_0+t}{1+t^2+2t c_0},\qquad
       \frac a{N-1}\mathbb E\frac{1-c^2}{1+t^2+2t c}.
$$
第二式中的期望使用完整根边缘。对 $t\ge1$，第一项至少 $a/(1+t)$，故它对 $m_j-u_j(r)$ 的贡献至少
$$
          \frac{a(r-1)}{(1+t)(r+t)}
                   \ge \frac a{4t} w_r(1/t).
$$
对 $0\le t<1$，第一项非负，差至少 $-a/r$，而对 $T_{xj}$ 的贡献至少 $c_N a$，因为分母至多四，固定根的有限能量给 $\mathbb E(1-c^2)$ 一致正下界。常数项在差中抵消。

将任意有限多组 $t>1$ 的极点留数传极限，再扩大所取的组，见[按组读留数](../centerstep/residue.md#读角极点)。由 $\pi^-_\ell(j)=h_j b_\ell a_{j,1/b_\ell}/(2l)$，其中 $l$ 是该组的重数，得到
$$
       \sum_\ell w_r(b_\ell)\pi^-_\ell(j)
               \le C h_j\big(m_j-u_j(r)+C' T_{xj}/r\big).
$$
用 (2) 及 $f(h)\le h$ 即得 (1)。最后 Ward 给
$m_j^-=\sum_{i\ne j}h_i T_{ji}^{-j}$，撤去该点场只使横核改变至多 $e^{2h_j}$ 倍。

## 近对角场上的总量

回到三维普通格点。场支撑为 $S$，令 $s=\max_j h_j$，假设
$$
           \max_{j\in S}\sum_{i\in S\setminus\{j\}}T_{ji}\le\eta .
$$
设 $r\ge e$，满足 $s r^2\le1$，或根处半径 $2\log r$ 的格球内无场。则对任意 $A\subseteq S$，
$$
 \boxed{\quad
    \sum_{j\in A}\sum_{\ell:\, b_\ell\ge1/r}\pi_\ell^-(j)
       \le C\big[|A|s^2\eta+r^{-1}+s^2(\log r)^2\big].
       \quad}                                                        \tag{3}
$$
确实 $w_r(b)\ge1/2$ 在所取区间成立。对 (1) 的第二项在全图求和，用 $\sum h_j T_{xj}=m_x\le1$。令 $v=\log r$，根条件角配分为 $F$，置 $W(v)=\log F(\cosh v)-\log F(1)$。按[根转动的恒等式](../centerstep/residue.md#读角极点)，
$$
                      \sum_j h_j\Delta_j(r)=2 W'(v).
$$
$W$ 凸，因为系数非负的 Laurent 展开在 $r=e^v$ 上给出对数矩母函数；它是偶函数。按[根周围虚旋转 (3)](../centerstep/pole.md#根周围的虚旋转)的真实格点估计，$W(2v)\le C v^3$。该步只用距离根至多 $2v$ 的点场代价，故任一所列假设都足够。于是 $W'(v)\le W(2v)/v\le C v^2$，这就控制了第三项。

特别令 $s=L^{-a}$，$r=L^d$，$0<2d<a$。若 $k$ 个顺位满足 $b_\ell\ge L^{-d}$ 且每份反向质量 $\sum_j\pi_\ell^-(j)$ 至少为固定正数，则任何合计提供其中固定正比例的点集至少有
$$
                             c\, k/(s^2\eta)
$$
个点。相同推论适用于 $s\log r=o(1)$、$r\to\infty$ 且根附近留有所述空区的场。此结论是对近对角场本身的必要条件。将某个场强的表换到另一个场强时，须另证相同的非对角预算。即使有 (3)，仍可能由大量互相作用很弱的远点共同提供反向质量。
