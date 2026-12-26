# 一张长方环面的一次普通矩、尾事件或实相位

**原格定理，研究推导待复核。** 用[单个尖峰判据](peak.md)的周期 $m$，或用相同记号换回[单个正弦判据](wave.md)。以下在固定上端逆温做比较，常数只需逆温上界和波形的统一上确界。允许 $m$ 任意稀疏。判据不涉及加场后的测度。

令 $l=l(m)\ge1$ 为整数，取
$$
    N=m^3 l,\qquad k=\lceil\sqrt{m l}\rceil,\qquad
    B=(N/m)^3,\qquad P=k^2 B .
$$
在零场的 $N\times kN\times kN$ 周期 XY 模型上，取**一个**原始线性净流量
$$
         Y=\frac1m \sum_{t,x,y} b_m(x)b_m(y) I_0(t,x,y).
$$
波形仅在两横向重复，$P$ 是该环面中 $m^3$ 周期胞的数目。它是偶数。以下写 $\Gamma_m$ 代表所选波形的单位体积压强。

## 等价式

在任意上述 $l$ 的选择下，两项等价，
$$
 \begin{aligned}
 &\text{某个固定 }s_0>0,\qquad
                  \limsup_m m^3\Gamma_m(s_0)<\infty,                 \tag{1}\\
 &\hspace{30mm}\limsup_m \frac{(\mathbb E |Y|^{P})^{1/P}}{P}<\infty.
                                                                         \tag{2}
 \end{aligned}
$$
特别 (2) 可直接取 $l=1$，此时 $P\asymp m^7$。这是**一阶数随尺寸增长的普通偶矩**，不声称固定二阶矩足够。

若 $l(m)\to\infty$，例如 $\lceil\log(2+m)\rceil$，则下列各项也与 (1) 等价，
$$
 \begin{aligned}
 &\text{某个固定 }C>0,\quad
                    \limsup_m\Pr(Y\ge CP)^{1/P}<1,                    \tag{3}\\
 &\text{某个固定 }\theta>0,\quad
                    \limsup_m\left(\mathbb E
                          \sin^{P}(\theta Y/P)\right)^{1/P}<1 .       \tag{4}
 \end{aligned}
$$
(4) 只用实相位特征函数。由二项式展开，它是 $0,2\theta/P,\ldots,\theta$ 这些剂量的固定线性组合，系数绝对和为一。所需的是指数级小量，有限频率的个数及所需精度均随周期变化。

三者任选一项对尖峰波形成立，即可在**原来这列**用[完整重叠结论](union.md)，不需要从信号中先抽出一段好尺度。下文未证明临界模型满足该信号。

## 两种有限柱的边界代价

对横截面边长 $M$ 为 $m$ 的倍数、时间长 $T$ 的柱，时间周期，横向取自由或周期。以 $X$ 记该柱中同一波形的净流。对每个实 $s$，
$$
     \left|\frac1{TM^2}\log\mathbb E e^{sX}-\Gamma_m(s)\right|
                        \le C_s(T^{-1}+M^{-1}).                      \tag{5}
$$
常数可在固定 $s$ 紧区间一致取。确实，沿时间使用[静态正自伴转移](wave.md#首值在中性扇区) $T_s$，不要求主值先在特定荷扇区。层内半权及其逆的范数至多 $e^{CM^2}$，时间卷积的 Fourier 权为逐点 Bessel 系数乘 $e^{s A_m(x,y)n}$。其总和作为一步迹至多 $e^{C_s M^2}$，零模给出一步范数的指数下界。因此
$$
     0\le\log\operatorname{Tr}T_s^T-T\log\|T_s\|
                    \le\log\operatorname{Tr}T_s-\log\|T_s\|
                    \le C_s M^2.
$$
再把 $qM$ 的大周期截面切成 $q^2$ 个边长 $M$ 的自由截面。两转移的关系是张量积的两端各乘一份漏掉的层内半权，乘子及其逆的范数至多 $e^{C q^2 M}$。于是每单位面积的对数首值之差至多 $C/M$，对 $s=0$ 也如此。送 $q\to\infty$ 得 (5) 的自由版，补本柱的横向周期边亦只付同阶。这里先在每个固定 $m$ 比较，误差系数与 $m$ 无关。

取 $T=M=N$ 且横向自由，记这个小柱的量为 $X$。令 $X_1,\ldots,X_{k^2}$ 为其独立副本。给任意实 Borel 集 $E$，
$$
          \Pr(Y\in E)\ge e^{-C_* k^2 N^2}
                       \Pr\Big(\sum_{j=1}^{k^2}X_j\in E\Big)
                  = e^{-C_*P/l}\Pr\Big(\sum_j X_j\in E\Big).          \tag{6}
$$
在大环面的箭头展开中，要求全部横向切缝上没有箭头，两时间端始终接回自身。保留下来的非负总权正是小柱配分的乘积，原角权按漏边数给出配分比下界。切口相位形状一致，因为 $m\mid N$。$X$ 的反号对称性和原角积分取模给
$$
              \log\mathbb E e^{s X}\le C_1 mB s^2\quad (|s|\le1),
                   \qquad \operatorname{Var}X\le 2 C_1 mB.            \tag{7}
$$

## 从一个大矩或一个尾事件回到小柱

由 (5)，(1) 给 $\log\mathbb E e^{s_0Y}\le C P$。反号对称及阶乘上界立即给 (2)。反过来，若 $\|Y\|_P\le L P$，任给 $d>0$，选择 $C>L e^d$ 即有 $\Pr(Y\ge C P)\le e^{-dP}$。在 $l=1$ 或有界 $l$ 时取 $d>C_*+1$。若 $l\to\infty$，只须 (3) 给某个 $d>0$。两种情形下 (6) 都给某个固定 $d'>0$ 使
$$
                    \Pr\Big(\sum_j X_j\ge C P\Big)\le e^{-d'P}.
$$
对 $2C B\le x\le C_2 mB$，取 $r=\lceil CP/x\rceil$，则 $1\le r\le k^2$ 且 $r\le(C+C_2)P/x$。若前 $r$ 份都至少 $x$，其余之和非负便可。故
$$
                    \tfrac12 \Pr(X\ge x)^r\le e^{-d'P},\qquad
                    \Pr(X\ge x)\le e^{-c x}.                         \tag{8}
$$
这里 $C_2$ 为任意固定常数。取 $C_2\ge2C_1+1$，更大的 $x$ 直接由 (7) 在 $s=1$ 给 $e^{-x/2}$。低于 $2CB$ 的区间即使全部保留，也得到某个 $s_*>0$ 上
$\log\mathbb E e^{s_* X}\le C' B$。用 $T=M=N$ 的 (5) 得 (1)。这说明大矩只需测试一次，指数矩中的不同大小由能同时出现的大偏移副本数来区分。

## 实相位的回收

由 (3) 及对称性，取 $\theta$ 小使 $\theta C<1/2$，在 $|Y|<CP$ 上直接用 $|\sin(\theta Y/P)|\le1/2$，得到 (4)。

反之，(4) 给某个 $d>0$ 使期望至多 $e^{-dP}$。令 $D=\pi/(2\theta)$。取小固定 $\epsilon>0$，使 $|u-D|\le4\epsilon D$ 时 $|\sin(\theta u)|\ge e^{-d/2}$，故
$$
                    \Pr(|Y-DP|\le4\epsilon DP)\le e^{-dP/2}.
$$
由 (6) 及 $l\to\infty$，独立和的同一概率至多 $e^{-dP/3}$。给 $2D B\le x\le C_2 mB$，取 $r=\lfloor DP/x\rfloor$。因 $mB/P=m/k^2\to0$，一致有 $1\le r\le k^2$，且 $0\le DP-rx<\epsilon DP$。若前 $r$ 份均在 $[x,(1+\epsilon)x]$，它们之和已在中心的 $\epsilon DP$ 内。剩余之和方差 $\le C mP=o(P^2)$，故绝对值小于 $\epsilon DP$ 的概率至少一半。于是
$$
       \tfrac12\Pr(X\in[x,(1+\epsilon)x])^r\le e^{-dP/3},
       \qquad \Pr(X\in[x,(1+\epsilon)x])\le e^{-c x}.
$$
按 $1+\epsilon$ 倍递增求和，再用 (7) 接上 $C_2 mB$ 以上的尾部，得到 (8) 型估计。因此 (1) 也由 (4) 推出。这里仅在大环面上查看单个周期函数，通过改变副本数避免了测试在正弦其它零点失去控制。
