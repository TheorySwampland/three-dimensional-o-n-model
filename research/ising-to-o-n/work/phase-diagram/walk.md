# Q1　删点递推与另一侧的高温界

在有限零场铁磁球面图 $G$ 上记 $g_G(x,y)=\langle s_x\cdot s_y\rangle$。对 $x\ne y$，有
$$
  g_G(x,y)\le\sum_{z\sim x} w_N(J_{xz})g_{G-x}(z,y),                 \tag{1}
$$
其中 $J$ 是任意非负强度，$G-x$ 直接删点及入射边，不补场。以下两种权可分别使用。

* 对 $N=3,4$ 可取单条边的精确相关 $w_N(b)=f_N(b)=(\log\Phi_N)'(b)$，其中 $\Phi_N(b)=\int e^{b s^1}d\sigma(s)$。
* 对所有 $N\ge4$ 可取下文给出的严格小于 $b/N$（$b>0$）的权。对所有 $N\ge3$ 都可直接用 $b/N$。

## 删点

固定 $s_x=e_X$，在 $G-x$ 上写 $h_z=J_{xz}$（非邻点取零），取轴场 $t h$，$0\le t\le1$。用 $m_y(t),H_{yz}(t),K_{yz}(t)$ 记纵向均值、纵向协方差和横向二点。与[固定原点](window.md)相同，
$$
 m_y(1)=g_G(x,y),\quad m_y(t)=t\sum_z h_z K_{yz}(t),\qquad
 m_y'(t)=\sum_z h_z H_{yz}(t)\le m_y(t)/t .
$$
用到[余维二支配](../ising-ii/lorentz.md)。让 $t\downarrow0$，得 $m_y(1)\le m_y'(0)=\sum_z h_z g_{G-x}(y,z)/N$。

### 三、四分量

用[分块半径的正关联](../continuity/permanent.md#对较高维度的推论)，按 $1+2$ 或 $2+2$ 分块，$X,Y$ 分属两块。给定第一块各点半径平方后，第二块的 $Y_yY_z$ 均值是该半径向量的递减函数。因为给定半径后第二块保持内部对称，该均值等于半径乘积乘以第二块点积均值再除以二。第一块的 $X_i$ 均值递增。两者条件独立，故
$$
                  \partial_{h_i} K_{yz}=\operatorname{Cov}(Y_yY_z,X_i)\le0
                  \qquad (h\ge0).
$$
因此 $h_z K_{yz}(h)$（此处自变量直接记全场向量）至多为只保留 $h_z$ 的值。后者是单源产生的纵轴均值，恰等于 $f_N(h_z)g_{G-x}(y,z)$，因为零场下给定 $s_z$ 有 $\mathbb E(s_y\mid s_z)=g_{G-x}(y,z)s_z$。代回得到 (1)。由[单点公式](../ising-ii/annulus/transverse.md)的正级数，$f_N(b)/b<1/N$ 对 $b>0$ 成立。

### 至少四分量

这里给出适用于任意非负边强的权。对 $b>0$ 令 $r_N(b)$ 是 $r=b(1-r^2)/N$ 在 $(0,1)$ 的根。由 $H_{zz}\le K_{zz}$ 和 $H_{zz}+(N-1)K_{zz}=1-m_z^2$，
$$
            m_z(t)\ge t h_z K_{zz}(t)\ge t h_z(1-m_z(t)^2)/N .
$$
故 $m_z(t)\ge r_N(th_z)$。由[严格纵横差](../embedding/association/gap.md)，
$H_{yz}(t)\le(1-r_N(th_z)^2/N)K_{yz}(t)$。
对非孤立 $x$，令 $b_0=\min_{z:h_z>0}h_z$，则
$$
 m_y'(t)\le\left(1-r_N(tb_0)^2/N\right)m_y(t)/t.
$$
乘积分因子，由 $r_N(s)\le s/N$ 可在零端取极限，得到
$$
 g_G(x,y)\le
 \exp\left(-\frac1N\int_0^{b_0}r_N(s)^2\,\frac{ds}s\right)
 \sum_z\frac{h_z}{N}g_{G-x}(y,z).                                    \tag{2}
$$
所以 (1) 中本项的权是 $b/N$ 乘以 (2) 的公共因子，非齐次时因子还依赖该星形的最小正强度。孤立点分开处理，相关为零。

## 立方格

所有正边强度取 $\beta$ 时，反复删去当前起点，到达 $y$ 就用对角值一。因此
$$
 g_G(x,y)\le\sum_{\gamma:x\to y\ {\rm 自避}}w_N(\beta)^{|\gamma|}.
$$
记 $c_k$ 为无限立方格从原点出发的 $k$ 步自避路数，$\mu_3=\lim c_k^{1/k}$（由 $c_{k+l}\le c_k c_l$）。偶周期立方体上的自避路可单射提升为无限格自避路。因此 $\mu_3 w_N(\beta)<1$ 时，周期磁化率一致有界，且二点按图距离一致指数衰减。[可和二点的压强比较](../os/vector/fixed.md)给 $m_*(\beta)=0$。权函数均连续递增，(2) 中齐次权的对数导数乘 $\beta$ 为 $1-r_N(\beta)^2/N>0$。

特别地，若 $a<b$ 是重入对，则必须同时满足[窗口限制](window.md)和 $\mu_3 w_N(a)\ge1$，从而 $a>N/\mu_3$。无需外部自避路数表也有 $\mu_3\le121^{1/3}<5$。首步以后每三步至多有 $5^3$ 种非回头续接，其中至少四种沿正方形走回上一条边的起点。以三步为组即得。

此处的删点式只给上界。它不说明降低温度时真实二点与自避路和保持同一比例。
