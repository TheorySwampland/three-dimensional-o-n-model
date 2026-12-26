# 原格点对的距离、荷量和格距同时取限

**研究定理，推导待复核。** 在[原 GG 逐点定标](../determinant/absolute.md#结论)的参数上取 $t_N\to t$。每层先取无偏正方偶周期热力学聚点。记
$$
        h_N=h_{*,N}(t_N)/\epsilon,\qquad h=h_*(t).
$$
前者按物理单位，后者为连续恒源平台半宽。两端点荷取 $k,-k$，在同一真空中比较物理时间 $D=n\epsilon$ 的定标二点 $S_{k,N}(D)=\widehat z_N(q_D)$。以下每个 $N,k,D$ 可以重新选择真空，涉及多个距离时固定这一份用到底。

## 一点向量与固定倍率

由[原格点谱](../lattice/spectrum.md#点源看见整扇区的底)有
$$
     S_{k,N}(D)=\int e^{-DE}\,d\tau_{k,N}(E),\qquad
        E=-\epsilon^{-1}\log\lambda ,
$$
其中 $\tau_{k,N}$ 为格点单极点向量的正谱乘两份定标常数，舍去 $\lambda=0$ 的部分。此式将 $D$ 延拓到任意正数。在物理时间 $D$ 归一的谱律记为 $\Pr_{k,N,D}$，即用 $e^{-DE}$ 倾斜并除以 $S_{k,N}(D)$。由[两热端点间的一切真空](../current/chemical.md#两个热端点和全部中间态)，这份谱下端为 $M_{k,N}/\epsilon\ge kh_N$，且固定 $N$ 时 $M_{k,N}/(k\epsilon)\to h_N$。

记 $M$ 为[距离费用](smooth.md)，$\Theta$ 为单位对的两个绝对点常数之和，与[绝对能带](spectral.md#不除以二点的能带)相同。对 $N,k\to\infty$ 任意相对速度、$T>0$ 固定，
$$
     \lim -k^{-3/2}\log S_{k,N}(T\sqrt k)=M(T)+\Theta              \tag{1}
$$
由[绝对点费用 (2)](../determinant/absolute.md#结论)。沿格取整或按谱延拓均可，由非增性和两种相邻取整的同一极限。当 $D/\sqrt k\to T>0$，
$$
  \lim \frac{\log[S_{k,N}(D)/S_{k,N}(D+\epsilon)]}{k\epsilon}
            =\lim -\partial_D\log S_{k,N}(D)/k=M'(T).
$$
用正谱的凹性两端取弦及[可微性](smooth.md#结论)即得。由 (1) 和[质量带的倾斜](spectral.md#任意质量带的下界)，在 $D=T\sqrt k$ 时 $E/k$ 的好率仍为 $I_T$，速度 $k^{3/2}$。[绝对能带式 (9)](spectral.md#不除以二点的能带)在 $\tau_{k,N}$ 按 $E/k$ 的推前上同样成立。再送 $T$ 得到[所有曲线聚点](power.md#所有曲线聚点)的能量部分。原格上这里仅用时间正谱，不作相对论动量分解。

## 任意快速的稀释

现在 $N,k\to\infty$ 且 $D/\sqrt k\to\infty$。每个给定序列有
$$
 \boxed{\quad
     \liminf h_N\ \le\ \liminf A_N\ \le\ \limsup A_N\ \le h,\qquad
            A_N=-\frac{\log S_{k,N}(D)}{kD} .
 \quad}                                                            \tag{2}
$$
斜率 $-\partial_D\log S_{k,N}(D)/k$、上节的单步斜率及任一固定比例 $[D,\ell D]$ 上的同单位弦斜率，$\ell>1$，均满足同样的夹界。确实正谱给全部斜率下界。对固定 $T$，在 $T\sqrt k$ 以后由凹性给斜率上界，取上极限至多 $M'(T)$，再送 $T\to\infty$ 得 $h$。由 (1) 起始项除以 $kD$ 消失，故 (2) 也成立。$h_N$ 有界直接由较短距离的斜率上界即得。

取任意有 $h_N\to h_0$ 的层列。则 **$A_N$ 的全部可实现极限恰为 $[h_0,h]$**，允许在这列上选择 $k,D$，每层真空可事先指定。事实上逐层取 $k_N\ge N$ 足够大，使
$$
                      M_{k_N,N}/(k_N\epsilon)\le h_N+1/N.
$$
沿该荷列可选足够慢的 $T_N\to\infty$，使在最接近 $T_N\sqrt{k_N}$ 的格距倍数，$A_N\to h$。用 (1) 逐个整数 $T$ 对角选择及 $M(T)/T\to h$ 即可。在同层将距离取得足够大，由固定层点谱率又使 $A_N\to h_0$。两距离之间，(2) 及其斜率证明给 $|A_N|$ 和 $|D\partial_D A_N|$ 共同有界，从而每一格的跳动至多 $C\epsilon/D=o(1)$。离散中间值即得区间内部。

## 能带读法

对给定稀释列 $A_N\to a$，所有 $x>h$ 的能带局部指数都确定，
$$
 \lim_{\delta\downarrow0}\limsup_{N}
      \frac1{kD}\log\Pr_{k,N,D}(|E/k-x|<\delta)
   =\lim_{\delta\downarrow0}\liminf_{N}
      \frac1{kD}\log\Pr_{k,N,D}(|E/k-x|<\delta)
   =a-x.                                                          \tag{3}
$$
事实上在该带上以绝对能带下界及最小热权估计，因 $k^{3/2}=o(kD)$，得到下指数至少 $a-x-\delta$。上界对整个 $E/k\ge x-\delta$，用
$$
   \Pr_{k,N,D}(E/k\ge x-\delta)
     \le e^{-k(D-\sqrt k)(x-\delta)}
                   S_{k,N}(\sqrt k)/S_{k,N}(D)
$$
及 (1)。由此得到上指数至多 $a-x+\delta$。无需知道位于 $h$ 下方的谱量。

特别地，在一条给定的层列上，以下两条等价。

* $h_N\to h$。
* 对全部 $k\to\infty,D/\sqrt k\to\infty$，归一能量 $E/k$ 有速度 $kD$、率为 $x-h$ 于 $x\ge h$、其余无穷的好大偏差。

正向由 (2)、(3) 的整个上尾界和支撑下界，端点由右侧逼近。反向若有更低的半宽聚点，取该聚点实现列 $a<h$，则 (3) 违反开集下界。故 $h=0$ 时无需另加半宽收敛条件，$h>0$ 时半宽的反向不等式仍是实际缺口。
