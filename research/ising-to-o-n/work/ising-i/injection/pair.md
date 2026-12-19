# 只数同动量的奇荷对即可控制完整热迹

取有限连通铁磁 XY 横截面，沿时间逐层重复，令 $P=K/\lambda_0$ 为[归一化转移](../../large-charge/gap.md)。设有限交换群 $\Gamma$ 通过保持截面和耦合的置换作用，层空间上的表示为 $U_g$。包括平凡群，也包括两横向周期时的平移群。整体角荷和横向动量分别记为 $q\in\mathbb Z$ 和 $\xi\in\widehat\Gamma$，后者的特征标写作 $\xi(g)$，对偶群用加法。令
$$
 b_{q,\xi}(n)=\operatorname{Tr}_{q,\xi}P^n,
 \quad T_q(n,g)=\operatorname{Tr}_q(U_g P^n),
 \quad B_n=\sum_{\substack{q>0\\q\ \text{奇}}}\sum_\xi b_{q,\xi}(n)^2,
 \quad r=|\{\xi:2\xi=0\}|.
$$
所有迹绝对收敛。$P$ 在整数 Fourier 基中实且矩阵元非负，$U_g$ 为该基的置换，故 $T_q(n,g)$ 非负实，$b_{q,-\xi}=b_{q,\xi}$。角反号又给 $b_{-q,\xi}=b_{q,\xi}$。首向量唯一且动量为零。

## 结论

下述估计对所有 $n\ge2$ 成立。
$$
 \boxed{\quad
 \operatorname{Tr}P^{2n}-1\le (2r+2) B_n,
 \qquad \operatorname{Tr}_0 P^{2n}-1\le 2r B_n.
 \quad}                                                               \tag{1}
$$
对于两横向周期平移，$r\le4$。这里 $B_n$ 只计奇数正荷中**同荷、同动量**的有序态对，允许相同本征态。也有
$$
 B_n=\frac18\,\mathbb E_{g\in\Gamma}\int_0^{2\pi}
 |F_n(g,a)-F_n(g,a+\pi)|^2\frac{da}{2\pi},\qquad
 F_n(g,a)=\operatorname{Tr}(U_g e^{\mathrm i aQ}P^n),                  \tag{2}
$$
其中 $Q$ 为整体旋转荷，期望为均匀平均。式 (2) 由 Parseval 直接得到。空间横移在实角积分中是时间闭合处的平移接线。

三维最近邻等耦合 XY 的[立方热迹条件](../../ising-ii/winding.md)因而等价于
$$
 \sup_{j\ge2} B_{2^{j-1}}<\infty,
 \qquad \Gamma=(\mathbb Z/2^j\mathbb Z)^2.
$$
充分性由 (1) 在立方体上直接给出。必要性用该页长方体结论，因 $B_n\le(\operatorname{Tr}P^n)^2$，此处时间长为截面边长的一半。结合[同号双盖](../../embedding/cover.md)及[平板判据](../../large-charge/slab.md)，在 $\rho=0$ 时亦等价于 $\Pi_n=O(n^{-3})$。本页没有证明临界时 $B_n$ 有界。

## 固定总荷的双盖

任取 $p\in\mathbb Z$ 和 $g\in\Gamma$。有
$$
 h_p(g):=T_p(2n,2g)-
 \sum_{k\in\mathbb Z}(-1)^k T_{p+k}(n,g)T_{p-k}(n,g)\ge0.            \tag{3}
$$
沿用[双盖角展开](../../ising-ii/winding.md)但保留总荷。把两个同样闭合于 $g$ 的长度 $n$ 周期图叠合，闭合时各加同一整体角 $a$。在接缝上交换两份的目标，得到单一长度 $2n$ 的闭合图，横移为 $2g$，角为 $2a$。半层边权在接缝处恢复，因为 $g$ 保持耦合。归一化分母均为 $\lambda_0^{2n}$。

把两份角写为 $u+v,u-v$。交换目标只让 $v$ 的接缝反号。若不交换而给两份额外角 $\pi/2,-\pi/2$，则 $v$ 的接缝改为旋转 $\pi/2$。逐边展开两份余弦和后，对每一重数图，$u$ 层仍为普通余弦幂并带接缝角 $a$。其 $e^{2\mathrm i p a}$ 系数非负，因为余弦幂的指数展开只保留各点平衡、接缝净量 $2p$ 的定向。$v$ 层用球面偶矩配对。每条圈绕接缝 $w$ 次时，反号的归一化迹为 $\mathbf1_{2\mid w}$，旋转的为 $\cos(\pi w/2)$。逐配对比较乘积，前者不小于后者。因此两种图之差在 $e^{2\mathrm i p a}$ 的系数非负。交换图该系数为 $T_p(2n,2g)$，旋转图该系数是
$$
 \sum_{q+q'=2p}\mathrm i^{q-q'} T_q(n,g)T_{q'}(n,g).
$$
即得 (3)。这一步只在 $u$ 层取系数后作逐图比较，不需要在每个 $a$ 上保证余弦幂积分非负。

## 不同本征态的二重计数

取同时对角化 $P$、$Q$ 和 $U_g$ 的单位本征基，记第 $i$ 态的 $P$ 本征值为 $s_i$、动量为 $\xi_i$。在荷 $p$ 中定义
$$
 A_p(\xi)=\sum_{\substack{i<j\\\xi_i+\xi_j=\xi}}(s_i s_j)^n .
$$
这是不同本征态的无序对质量，重本征值的不同基向量分别计数。写 $b_q=b_{q,\cdot}(n)$，卷积用计数测度。式 (3) 的 Fourier 系数满足
$$
 \tfrac12\widehat h_p(\xi)
 =-A_p(\xi)+
 \sum_{k\ge1}(-1)^{k+1}(b_{p+k}*b_{p-k})(\xi),\qquad
 |\widehat h_p(\xi)|\le\widehat h_p(0).                                \tag{4}
$$
事实上 $T_p(n,g)^2-T_p(2n,2g)$ 正好扣掉所有同一本征态对。第二个不等式只用 $h_p(g)\ge0$。

取 $p=0$。由荷与动量反号对称性，
$$
 A_0(0)+\sum_{q>0,\ q\ \mathrm{偶}}\|b_q\|_2^2\le B_n,
 \quad A_0(\xi)\le 2 B_n.                                             \tag{5}
$$
后一式用了 $|(b_q*b_q)(\xi)|\le\|b_q\|_2^2$ 及 $\widehat h_0(0)\le2B_n$。另一直接结论是
$$
 \sum_{q\ne0,\xi} b_{q,\xi}(n)^2+2A_0(0)\le4B_n .                     \tag{6}
$$
这一步保留了 (3) 中的偶荷减项。

记 $N(\xi)=b_{0,\xi}(n)-\mathbf1_{\xi=0}$。用真空态与每个其余态作对，得 $N(\xi)\le A_0(\xi)$。非自反动量的态可与反动量态配成一对，故
$$
 2 A_0(0)\ge 2N(0)+\sum_{2\xi\ne0} N(\xi)^2 .
$$
由于 $0\le s_i\le1$，非自反动量的 $2n$ 次迹至多为相应 $n$ 次迹的平方，自反动量的余迹则至多为 $N(\xi)$。综上，
$$
 \operatorname{Tr}_0 P^{2n}-1\le 2 A_0(0)+2(r-1) B_n .
$$
再用 (5) 得 (1) 的中性估计。对所有非零荷分别使用 $b_{q,\xi}(2n)\le b_{q,\xi}(n)^2$，代入 (6) 即得完整估计。

与[相邻配置的行列式](../../large-charge/gap.md)比较，(4) 是已经对不同本征态求和的二重交替式，无需给 Fourier 配置空间上的相邻路径选取权。代价是右侧出现所有奇荷热迹。不能把该处的热迹替换成每个电荷的单个首本征值。
