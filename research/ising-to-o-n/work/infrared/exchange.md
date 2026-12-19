# 两个源的首次命中交换

采用[局部时间表示](occupation.md)的有限图、$r_x=\sqrt{t_x}$、$F_q$、$\mathcal D$、$P$、$T$、$\rho_{ix}$、$\mu_{ij}$ 与 $J(ia;jb)$ 的记号。引入另一种两源初值便可直接进行首次命中交换，无须在反向带电余图中假设交换对称性。

## 不等式

给定 $i,j,a,g$ 四个有标签格点，允许重合。定义

$$
\widetilde K(ia;jg)=
\int t_a r_j r_g F_{q+a-j}F_{q-a+g}\,d\rho_{ia}.
$$

有

$$
0\le \widetilde K(ia;jg)\le 2J(ig;ja).                                      \tag{1}
$$

在 $\mu_{ij}$ 的每个访问时刻，取弱化后的**零电荷**图，边权为 $r_u r_v J_{uv}$，记其点积二点函数为 $G^t$。用 $d\tau_a=\mathbf1_{\{x(\tau)=a\}}d\tau$。则

$$
\boxed{\quad
2\int d\mu_{ij}\int r_a r_g G^t_{ag}\,d\tau_a
\le J(ia;jg)+2J(ig;ja).
\quad}                                                                      \tag{2}
$$

因此对 $f\ge0$，写 $u_a(t)=\sum_g f_g r_a r_g G^t_{ag}$，$\mu_{ff}=\sum_{i,j}f_i f_j\mu_{ij}$，有

$$
\int d\mu_{ff}\int u_a(t)\,d\tau_a
\le \tfrac12J(fa;ff)+J(ff;fa)=\tfrac32 J(ff;fa).                             \tag{3}
$$

最后一步用了正负荷互换和同号腿的交换。不要求 $f$ 在 $a$ 为零。

## 微分与首次命中

对移动点 $s$ 和当前电荷 $q$ 置

$$
L(s,q;t)=r_s r_a r_j r_g F_{q+s-j} F_{q-a+g}.
$$

对两个因子分别用[局部时间微分式 (1)](occupation.md)，得

$$
\mathcal D L(s,q;t)=
  \mathbf1_{\{s=j\}} r_a r_g F_q F_{q-a+g}
 +\mathbf1_{\{s=g\}} r_a r_j F_{q+g-j} F_{q+g-a}.                            \tag{4}
$$

幂次项中 $\delta_{sa}$ 被第二个因子的 $-a$ 所消。两项都非负，把它们分别记为在 $j$、$g$ 的两种停止，即使 $j=g$ 也按标签区别。初始 $Z^{-2}L(i,0;\mathbf1)=G_{ij}G_{ag}$。式 (4) 的路径展开给总质量为此乘积的测度 $\nu$。递推每次保留与原单源相同的两个跳步。因 $L$ 含因子 $r_s$，在 $t_s=0$ 消失。

任意状态出发的剩余 $g$ 停止质量恰是 $T_{g;aj}(s,q;t)$。事实上 $\mathcal D T_{g;aj}$ 由[局部时间微分式 (2)](occupation.md)恰好给 (4) 第二项，且同样具有零边界值，积分迭代的唯一性给出结论。在 $s=a$ 时，

$$
T_{g;aj}(a,q;t)=\tfrac12 L(a,q;t),
$$

因为 $T$ 的三项中第一项与第三项恰好抵消。这是对所有当前电荷、已耗局部时间都成立的等式。把 $\nu$ 中访问 $a$ 的路径按**第一次到达** $a$ 的前缀分组，在开始耗用 $a$ 的局部时间之前用上式，得到

$$
\nu(\text{访问 }a)=2\nu(\text{访问 }a\text{ 且以 }g\text{ 停止})
\le 2J(ig;aj).
$$

即使 $i=a$ 也适用，首次前缀为空。按任一访问时刻切开并对后缀求和，有

$$
\int d\nu\int d\tau_a=\int L(a,q;t)\,d\rho_{ia}=\widetilde K(ia;jg).
$$

左边逐路径至多是访问指标的积分，故得 (1)。若去掉定义中的 $t_a$，对应的时间积分将改成 $\int d\tau_a/t_a$，此时这个证明不保证上界。

## 余图的零荷比较

由[同号荷的 Gram 公式 (3)](occupation.md)及 $t_a\le1$，

$$
\begin{aligned}
J(ia;jg)+\widetilde K(ia;jg)
&\ge\int t_a r_j r_g F_{q+a-j}
        \big(F_{q+a-g}+F_{q-a+g}\big)\,d\rho_{ia}\\
&\ge 2\int t_a r_j r_g F_{q+a-j}F_q G^t_{ag}\,d\rho_{ia}.
\end{aligned}
$$

第二行用弱化图上两个余弦的 Ginibre 正相关，适用于任意整数荷 $q$。把 $\mu_{ij}$ 在访问 $a$ 的时刻切开，后缀质量为 $P_j(a,q;t)=r_a r_j F_q F_{q+a-j}$。上式右端恰是 (2) 的左端。结合 (1) 即证。

## 反向估计所需的二访量

从任意状态 $(y,q;t)$ 出发，$P_j$ 的后缀中，未来在 $x$ 消耗的局部时间总质量为

$$
T_{x;jx}(y,q;t)=\frac{r_y r_x^2 r_j}{2}F_{q+y-x} F_{q+x-j}.                  \tag{5}
$$

这是因为其 $\mathcal D$ 等于 $\mathbf1_{\{y=x\}}P_j(y,q;t)$，也可直接把 $T$ 三项中的相消写出。因此

$$
\int d\mu_{ij}\int u_y(t)\,d\tau_y
       \int_{\tau'>\tau} d\tau'_x
=\int u_y(t) T_{x;jx}(y,q;t)\,d\rho_{iy}.                                     \tag{6}
$$

式 (3) 已对削弱后的测试响应给出四点上界。若进一步需要控制 (6)，不能把 (5) 中带电的两个因子擅自拆为 $G_{xy}$ 与此前的响应。它们同时依赖当前局部时间和前缀电荷。
