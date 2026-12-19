# 周期压强偏差的临界下界

三维最近邻铁磁 XY，$\beta\ge\beta_\chi$。用[环绕与热迹](winding.md)的记号，$p_n$ 是零场周期立方体每点对数配分函数，令
$$
 A_n=n^3(p_n-p_\infty).
$$
下述结论对所有充分大的整数 $n$ 成立。
$$
 \boxed{
 A_n\gtrsim_\beta \frac{(\log\log n)^3}{(\log n)^2},
 \qquad \limsup_{n\to\infty} A_n>0.}
\tag{1}
$$
若[热迹等价条件](../embedding/cover.md)成立，则更有 $A_n\asymp1$，而且沿每个充分大偶数边长，立方环面单一方向的零绕数概率一致离开零和一。以上没有证明临界点的上界。

## 从小压强误差反推小化学势

只需处理 $A_n$ 小于固定小常数的情况。取横向 $B$ 为边长 $2n$ 的周期方格。由[压强单调性](winding.md#热迹和压强)知
$$
 H_B(n)\le 4A_n.
$$
记 $E_q$ 为此横截面传递能量，$E_q\ge |q| E_1$。只留中性基态和一荷首态，得 $1+e^{-nE_1}\le e^{4A_n}$，故当 $A_n$ 很小时
$$
 nE_1\ge L_n=\log(1/(8A_n)).
$$
同文的电荷求和给对 $0\le s\le L_n$，
$$
 \log\mathbb E e^{sW_{2n}}\le H_B(n)\le4A_n .
$$
用[同号双盖](../embedding/cover.md#从小指数矩到三次增压)在两个横向任意加倍，沿时间以最大本征值界幂迹，再由自由柱平铺得
$$
 g_\beta(s/(2n))\le p_{2n}-p_\infty+(2n)^{-3}\log\mathbb E e^{sW_{2n}}
 \le 2A_n/n^3 .
\tag{2}
$$
这里只用了偏移不变的双盖不等式，没有使用热迹的一致上界。

令 $s=\min(L_n,\log n)$，小常数选到使 $s\ge1$。由[化学势增压下界](../lee/series.md#化学势压强与横向质量)有
$$
 A_n\gtrsim_\beta s^3/(\log n)^2.
$$
若 $A_n<1/\log n$，则 $s\gtrsim\log\log n$。否则 (1) 首项直接成立。若 $\limsup A_n=0$，则立方压强上界成立，从而[标准柱曲率](../embedding/cover.md)一致有界。这时同一化学势增压下界中可去掉对数，故 (2) 取 $s=1$ 已给 $A_n\gtrsim1$，矛盾。这也证明有上界时的双边阶。

## 热迹有界时的非平凡绕数

设热迹条件成立。由[自由柱的串联](../lee/series.md)知自由横截面 $[-4R,4R]^2$ 的一荷能量至多 $C/R$。横向补边或扩大到周期方格时，该能量不增。事实上无限时间轴向二点的负对数率即是一荷能隙，由 Ginibre 先在有限柱加回任意缺边即可比较。取 $R=\lfloor n/10\rfloor$ 得边长 $n$ 的周期横截面上 $nE_1\le C'$。因此
$$
 \Pr(W_n=1)\ge \exp(-n E_1-H_B(n))\gtrsim1,
 \qquad
 \Pr(W_n=0)\ge \exp(-H_B(n))\gtrsim1
$$
（本节 $B$ 为边长 $n$ 的周期方格）。两项分别使用对应电荷块的首态。结合[零绕数判据](../ising-ii/winding.md)，可见任一端点若有热迹上界，则该尺度的电荷波动也不能退化为恒零。
