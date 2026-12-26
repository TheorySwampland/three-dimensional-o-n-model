# 二荷三点的任意阶边响应

**研究推导，待复核。** 在有限铁磁 XY 图上用 $C(P)=\langle z^P\rangle$，$z_a=\exp(\mathrm i\theta_a)$，点名表示正的一单位荷。取
$$
        H=\cos(2\theta_x-\theta_y-\theta_z),\qquad
        E_i=\cos(\theta_{a_i}-\theta_{b_i}).
$$
允许位置和边重合。对任意整数 $k\ge0$、$e_i=a_i b_i$，有
$$
 \boxed{\quad
  |\partial_{J_{e_1}}\cdots\partial_{J_{e_k}}\langle H\rangle|
  \le [C(k+1)]^{C(k+1)}
       \sum_{\tau,\rho,\sigma_i=\pm1}
       C\left(2x+\tau y+\rho z+\sum_i\sigma_i(a_i+b_i)\right).
      \quad}                                                        \tag{1}
$$
每个出现的 $e_i$ 即使重合也单独取号。$k$ 偶时只有 $\tau=\rho$ 的项能非零，奇时只有 $\tau=-\rho$ 能非零。这里 $C$ 不依赖图和边强。与[整条桥的响应](../arm/perturb.md)相比，本式只针对一枚二荷三点读数，给出随阶数的显式上界，且保留 $x$ 的二荷。

## 在两条开路上指定首端

取独立副本，记 $D_i=E_i-E_i'$，$U=H+(-1)^k H'$。以 $\kappa$ 为联合累积量，
$$
     \kappa(U,D_1,\ldots,D_k)
               =2\kappa(H,E_1,\ldots,E_k)
               =2\partial_{J_{e_1}}\cdots\partial_{J_{e_k}}\langle H\rangle .
$$
用分拆展成矩，各块不含 $U$ 时其 $D$ 数必须偶，含 $U$ 块则与 $k$ 同奇偶。前者按[偶数个能量 (3)](../arm/even.md#有限图的偶次不等式)。后者写 $B$ 为其中的能量指标集。

按同一折角法，将角对写作 $\alpha+\delta,\alpha-\delta$。固定普通边重数 $n$，每个能量差给两个正弦，$U$ 给两个余弦或两个正弦。单层积分展开成 $x$ 处同号两枚、$y,z$ 各一枚反号的开腿，以及各 $i\in B$ 一条正弦键。用[球面配对展开](../../continuity/real-wick.md#被标记的一条路)，令
$$
        v_\sigma=(1,\sigma\mathrm i),\qquad
        J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$
沿任一路，正弦键使收缩乘 $J$ 或 $J^\mathsf T$，普通键乘单位阵。因 $v_\sigma$ 是两者的本征向量，开路要非零，两端的符号必须相反，收缩的模为二。所以两枚 $x$ 不会接在一起，两条开路各从 $x$ 到 $y,z$ 之一。闭圈则只允许偶数条正弦键。

给每条开路把 $x$ 处指定为正号，依次将正弦键改为两头同号的两枚外腿，首键两头皆负，此后交替。最后在 $y$ 或 $z$ 择号，使每一段的端向量异号。闭圈有正弦键时沿圈交替。这样原配对的绝对值不增于新配对，因为含 $j$ 条正弦键的开路由二变成 $2^{j+1}$，闭圈在 $j>0$ 时由二变成 $2^j$，局部分母不变。外腿位置相同也按标签计数。新积分非负且其它配对也逐项非负。于是单层积分的模至多为对应的 $2^{|B|+2}$ 种新积分之和。

平方用 Cauchy，再按普通重数求和。两层使用相同的荷表，还原后只在第一副本插入荷表。因此含 $U$ 的块至多付
$$
     C^{|B|+1}\!
        \sum_{\tau,\rho,\sigma_i=\pm1}
            C\left(2x+\tau y+\rho z+\sum_{i\in B}\sigma_i(a_i+b_i)\right).
$$
将各块用余弦 Ginibre 的 $2C(P)C(Q)\le C(P+Q)+C(P-Q)$ 合并，始终把含 $U$ 的块放在第一项，$2x$ 就一直保留。分拆数、累积量的系数及所有赋号的费用都在 (1) 的上界内。

## 三维的显式损失

取三维最近邻 $\beta_\chi$ 自由 XY，允许任一有限子图及 $0\le J_e\le\beta_\chi$，或全格中有限处的此类改变。设所有涉及位置在 $Q_{R^M}$，$M$ 固定，令 $E=2+Y_{\lceil R^{M+2}\rceil}$。置 $a_0=x$，令
$$
          d_i=\max\big(1,\min\{|a_i-y|_\infty,\ |a_i-z|_\infty,\
                    \min_{0\le j\le k,\ j\ne i}|a_i-a_j|_\infty\}\big).
$$
有
$$
       |\partial_{J_{e_1}}\cdots\partial_{J_{e_k}}\langle H\rangle|
          \le [C(k+1)]^{C(k+1)}
                         \prod_{i=0}^k\left(\sqrt E\,d_i^{-3/2}\right).
                                                                    \tag{2}
$$
事实上把 (1) 的各矩以 Ginibre 恢复到全格，将每一 $b_i$ 移到 $a_i$，至多付 $[C(k+1)]^{C(k+1)}$，见[接合次数及一步移动](../virial/variable.md#接合次数与端点移位)。余下两条普通腿及 $k+1$ 个双荷应用[有限桥的荷表界 (4)](../../large-charge/finitebridge.md#在最长边断开欧拉路)，普通二点至多一，每个双荷的平滑权至多 $C\sqrt E\,d_i^{-3/2}$。无限格上有限处改变时，各响应为有限个通常磁矩之和，按自由极限得到。

特别地，$y=z,\ k$ 偶时，可将 (2) 加强为
$$
       |\partial_{J_{e_1}}\cdots\partial_{J_{e_k}} K^J(x-y)|
          \le [C(k+1)]^{C(k+1)}
                     \prod_{i=0}^{k+1}\left(\sqrt E\,\tilde d_i^{-3/2}\right),
                                                                    \tag{3}
$$
其中 $K^J(x-y)=C_J(2x-2y)$ 是在实际位置的读数，$a_{k+1}=y$，$\tilde d_i=1\vee\min_{j\ne i}|a_i-a_j|_\infty$。因为 $y$ 的两条腿在 (1) 中仍同号，可另加同位的一对抵消普通腿，放到距全部位置至少 $4R^M$ 的点，再用上述荷表界。这里只利用标记位置的最大距离控制 $E$。
