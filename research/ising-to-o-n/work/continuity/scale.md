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

## 无条件的对数平均

记 $u_n=\Pr(W_n\ne0)$，$H_n$ 为周期立方的对数热迹。由[临界电荷能量的和式与压强积分 (8)–(9)](../large-charge/proof.md#临界尺度与压强)可加强 (1)。对每个 $N\ge4$，
$$
 \boxed{\quad
 \sum_{4\le n\le N,\ n=2^k}
 \left\{\frac{(1+\log_+(1/A_n))^{3/2}}{\sqrt{A_n}}+
      \log_+\frac1{H_n}+\log\frac1{u_n}\right\}
 \le C_\beta \log N .\quad}
 \tag{3}
$$
特别是，$A_n<\delta$ 的二进尺度上密度至多 $C_\beta\sqrt\delta/(1+\log(1/\delta))^{3/2}$，$0<\delta<1$。这里没有热迹上界假设。对 $\beta>\beta_\chi$，引用的两个输入仍可在 $\beta_\chi$ 取值，因为增大逆温度 $\beta$ 时化学势增压不减，一荷能量不增。

**压强项。** 只考虑 $A_n\le e^{-2}/8$，令 $L_n=\log(1/(8A_n))\ge2$。由 (1) 可舍去有限项后设 $L_n/(2n)\le1$。对
$$
 I_n=[L_n/(4n), L_n/(2n)],\qquad
 w_n=L_n^{3/2}/\sqrt{A_n},
$$
(2) 给出 $\sqrt{s^3/g_\beta(s)}\gtrsim w_n$，$s\in I_n$。这些区间不必互不相交，但同一点的总权至多常数倍最大权。确实，固定 $s$ 后只计 $s\in I_n$ 的项，每把二进边长乘四，$2ns\le L_n\le4ns$ 迫使 $L_n$ 至少加倍，按奇偶级别各自对 $w_n=\sqrt8 L_n^{3/2}e^{L_n/2}$ 逆向求和即可。于是
$$
 \log 2\sum_n w_n
 =\int_{1/(2N)}^1\sum_n\mathbf1_{I_n}(s)w_n\,\frac{ds}s
 \lesssim\int_{1/(2N)}^1\sqrt{\frac{s^3}{g_\beta(s)}}\,\frac{ds}s
 \lesssim_\beta \log N .
$$
这里求和仅含上述保留的 $n\le N$，最后一步正是所引 (9)。

**热迹与非零绕数。** 取 $8^i\le (n-1)/8<8^{i+1}$，令 $m_i$ 为半径参数 $8^i$ 的自由横截面一荷能隙。周期立方的一荷能量不超过 $m_i$，所以 $H_n\ge\log(1+e^{-nm_i})\ge e^{-nm_i}/2$。又由[双盖恒等式 (2)](winding.md#双盖恒等式)，
$$
 H_n\le2D_n(\pi/2),\qquad
 e^{-D_n(\pi/2)}\ge1-2u_n .
$$
若 $u_n\le1/4$，则 $H_n\le8u_n$。所以后两项各为 $O(1+n m_i)$。每个 $i$ 至多用三次，且 $n\lesssim8^i$，故 (8) 的和式给出 (3)。

这给出小读数的尺度频率。它不能控制 $H_n$ 很大时零绕数的概率，因而尚不解决热迹上界。
