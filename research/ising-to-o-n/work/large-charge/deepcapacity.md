# 深部触面点集的无偏容量上界

**研究稿，待复核。** 三维最近邻零场 XY，取磁化率阈值 $\beta_\chi$ 的自由态。设 W 为按方差定标的磁场每个标度子列极限四点都满足 Wick 分解。用最大范数与记号
$$
 G(x)=\langle s_0\cdot s_x\rangle,\quad g(r)=G(re_1),\quad
 X_r=\sum_{|x|\le r}G(x),\quad A_r=X_r/r^3,\quad D_r=X_r^2/r^3 .
$$
在关于格点镜面 $x_1=0$ 的有限对称自由盒中，按[单份折叠](../sector/fold.md)与[单纯形份额](../sector/residue/fold-moment.md)抽取一份真空。令 $F$ 为被任一触面迹访问的点集，即 $\Lambda_x>0$ 的点。先固定全部位置与尺度，取自由盒穷竭。下文的事件只在有限盒上定义，对非局部量取上极限。给定非空有限集 $A$，写
$$
 C_+(A)=\left(\min_{\mu\text{ 是 }A\text{ 上概率}}
        \sum_{x,y}\mu_xG(x-y)\mu_y\right)^{-1},\qquad C_+(\varnothing)=0 .
$$

## 结论

固定闭长方体 $K\Subset\{x_1>0\}$，各边长为正，$K_R=RK\cap\mathbb Z^3$。在 W 下，沿**全部半径**有
$$
 \boxed{\quad
 \limsup_{\rm box}\mathbb E C_+(F\cap K_R)
       =o\left(\sum_{x\in K_R}g(2x_1)\right)=o(X_R).
 \quad}                                                            \tag{1}
$$
各点的命中概率与 $g(2x_1)$ 可比，故 (1) 比按点支付严格小阶。按[坏尺度二分](criticalcapacity.md)的记号，若其中的坏列上 $D_R$ 有界，则 $A_R C_+(F\cap K_R)\to0$ 依概率成立，只余该文 (4)–(5) 的确定性删点反例。这个推论排除的是非消失容量，不主张单独的占盒数下界也不可能。

定量地，用[条件命中](rootprefix.md)的固定磁窗四阶亏损 $\Delta_r$，置
$$
 d(R)=\sup\{\sqrt{\Delta_r}:r\text{ 二进},\
               \exp((\log R)^{1/3})\le r\le R^{1/30}\}.
$$
存在 $c>0$，令 $a(R)=(\log R)^{-c}+d(R)$，则对充分大 $R$，
$$
 \boxed{\quad
 \limsup_{\rm box}\mathbb E C_+(F\cap K_R)
       \le C_K a(R)\log(e/a(R))\sum_{x\in K_R}g(2x_1).
 \quad}                                                            \tag{2}
$$
这还适用于 $D_R$ 无界但 $D_R a(R)\log(e/a(R))\to0$ 的坏列。常数可依赖模型和固定磁窗，$C_K$ 另依赖 $K$。不要求这些距离上的二点值与 $A_R$ 可比。

## 均衡测度只在自身支撑上测试

给定有限非空 $A$，取极小概率乘上 $C_+(A)$ 得 $\lambda$。在其正支撑 $S$ 内两点间移动质量可得 $G\lambda=1$ 于 $S$。因 $G(0)=1$，有 $0\le\lambda_x\le1$。定义
$$
 U_A(x)=\sum_{y\in A}g(6|x-y|).
$$
对每个 $y\in A$，取离它最近的 $z_y\in S$。所有 $x\in S$ 满足 $|x-z_y|_1\le6|x-y|$。由[二点位置比较](../infrared/scale.md)，$g(6|x-y|)\le G(x-z_y)$。因此
$$
 \sum_x\lambda_x U_A(x)\le\sum_{y\in A}(G\lambda)(z_y)=|A|,
 \qquad
 C_+(A)\le |A|/T+\#\{x\in A:U_A(x)<T\}                              \tag{3}
$$
对任意 $T>0$ 成立。此处没有假定 $G\lambda\le1$ 在支撑外成立。

## 条件命中给出的加权下尾

在深度 $n=x_1$ 的 $x$ 按 $\Lambda_x$ 偏置，并按接合份额选出通过 $x$ 的一条触面迹。记此根律为 $\mathbb P_{*,x}$，分母是有限盒 $b_x=G^{\rm box}(x,x')$，$x'$ 是镜像。切开标记后从两枚根腿各追到首次距根 $r^8$ 处，令 $Y_i$ 为两条前缀在 $r/2\le|y-x|\le3r$ 内的份额和达到 $\theta X_r$ 的指标，$r=2^i$。取充分大的下降纪录指标
$$
 \mathcal R=\{i:r^{5/2}g(r)=\max_{0\le k\le i}2^{5k/2}g(2^k),\
                  g(2r)\le 2^{-13/10}g(r)\}.
$$
由[条件命中 (1)](rootprefix.md)和[任意端距的版本](enddirection.md)，若 $r^{30}\le n$，则在局部极限根律下
$$
 \mathbb E_{*,x}(fY_i)\ge c_0\mathbb E_{*,x}f-C\epsilon_i,
 \qquad\epsilon_i=\sqrt{\Delta_r}+(\log r)^{-1/2},                   \tag{4}
$$
其中 $0\le f\le1$ 可读半径 $r^{1/64}$ 内的无向接合、根标签和份额。此前缀实验只用半径 $r^8+2$ 的局部资料，有全变差收敛。实际前缀所过点均在 $F$。在纪录上 $g(18r)\gtrsim A_r$，因为 $g(r/2)\le 2^{5/2}g(r)$，轴向对数凸性允许向外推固定倍数，按纪录向内求壳和给 $A_r\lesssim g(r)$。

取任意有限指标集 $I\subset\mathcal R$，对应 $r^{30}\le n$。按指标分块，$I_j=I\cap[1024^j,1024^{j+1})$。任取权 $0\le w_i\le D_{2^i}$，写
$$
 \tau_j=\sum_{i\in I_j}w_i,\qquad W_0=\sum_{i\in I}w_i>0,\qquad
 b=\max_j\tau_j.
$$
设 $x+Q_{3r_+}\subset K_R$，其中 $r_+=\max_{i\in I}2^i$。在原有限盒根实验上，由每点总份额至多一及二进环带至多四重覆盖，有
$$
              U_{F\cap K_R}(x)\ge c_1\sum_{i\in I} w_i Y_i .
$$
事实上每个成功的环带的势贡献至少 $\theta X_r g(18r)\gtrsim D_r$。于是
$$
 \limsup_{\rm box}\mathbb P_{*,x}\{U_{F\cap K_R}(x)<c_2 W_0\}
 \le C e^{-c W_0/b}+\frac{C}{W_0}\sum_{i\in I}w_i\epsilon_i .        \tag{5}
$$
证明只保留奇块和偶块中总权较大的一类。以保留块依次生成的成功指标为过滤，令 $Z_j=\sum_{i\in I_j}w_iY_i$，$m_j$ 是给定此前指标的条件均值。在局部极限根律上，前面块的前缀读数半径至多当前任一 $r$ 的 $r^{1/64}$，因为指标比至少 $1024$。将 (4) 加权，并取 $f=\mathbf1_{\{m_j<c_0\tau_j\}}$，得
$$
 \mathbb E(c_0\tau_j-m_j)_+\le C\sum_{i\in I_j} w_i\epsilon_i .
$$
Markov 不等式使 $\sum_j m_j<c_0W_0/4$ 的概率至多 (5) 第二项。鞅差 $Z_j-m_j$ 的绝对值至多 $\tau_j$，而 $\sum\tau_j^2\le b W_0$。Azuma 不等式给出 (5) 第一项，取 $c_2=c_1c_0/8$ 即可。此处先对有限多个指标的下尾取极限，未对整个 $F$ 取局部极限。

## 选择有足够总权的块

对每个充分大的整数 $m$，有
$$
                  \sum_{i\in\mathcal R\cap[m/16,32m]}D_{2^i}\ge c m .
                                                                        \tag{6}
$$
为证此式，令 $h_l=2^{-3l/2}X_{2^l}$，$d_l=2^{3l}g(2^l)^2$。由[临界折叠下界 (12)](../sector/fold.md)，
$$
              1\le C h_l\sum_{k\le l}2^{-(l-k)/2}h_k .
$$
对 $m\le l\le 2m$，卷积中 $k<m/4$ 的部分由红外界 $h_k\lesssim2^{k/2}$ 至多 $C2^{-m/4}$。若 $h_l$ 已大于 $\sqrt m$，则 $\sum_{m/4\le k\le2m}h_k^2\ge m$。否则略去这个小尾并对 $l$ 求和，用可和卷积也得该平方和至少 $c m$。

又 $h_k\lesssim\sum_{0\le t\le k}2^{-3(k-t)/2}\sqrt{d_t}$，来自按壳求和，原点由 $g(1)>0$ 吸收。若 $k\ge m/4$，则 $t<m/8$ 的和至多 $C2^{-m/8}$，用了 $\sqrt{d_t}\lesssim2^{t/2}$。故 $\sum_{m/8\le t\le 2m}d_t\gtrsim m$。把各项归给不晚于 $t$ 的最近一个 $r^{5/2}g(r)$ 历史纪录指标 $k$，有 $d_t\le2^{-2(t-k)}d_k$。若 $k<m/16$，则 $d_t\lesssim2^{3m/16-2t}$，对 $t\ge m/8$ 总贡献为 $O(2^{-m/16})$。其余每个纪录只需支付 $d_k$ 的常数倍。

从每个剩余纪录向右走到第一个下降纪录，此前每步仍为纪录且 $d$ 至少放大 $2^{2/5}$ 倍。故代价仍是几何和。若在 $32m$ 前都不停，则 $d_{32m}\gtrsim 2^{(2/5)30m}d_k$，而[四点行列式](conedrop.md)在 W 下给 $g(r)\lesssim r^{-1.32}$，故 $d_{32m}\lesssim 2^{0.36\cdot32m}$。这类 $k$ 的总贡献为 $o(1)$。其余项由 $d_i\lesssim D_{2^i}$ 收尾，证明 (6)。

取 $m$ 从 $\lceil\sqrt{\log R}\rceil$ 开始反复乘 $2^{20}$，直至 $2^{32m}\le R^{1/31}$ 的最后一次。每个区间 $[m/16,32m]$ 由 (6) 分配总权 $\sqrt{\log R}$ 乘一个固定小常数，权不超过相应 $D_{2^i}$。相邻区间最近两端的比超过 $1024$。故 $W_0\gtrsim \sqrt{\log R}\log\log R$，$W_0/b\gtrsim\log\log R$，全部 $\epsilon_i\le d(R)+C(\log R)^{-1/4}$。对 $x\in K_R$，有 $n\asymp_K R$，故 $r_+^{30}\le n$ 对充分大 $R$ 成立。代入 (5)，其右端至多 $C a(R)$，其中 $c$ 取充分小且不超过 $1/4$。

## 去掉根处的份额

在有限盒中设 $k$ 为 $x$ 处的接合数，$h$ 为其中属于触面迹的个数。给定几何，均匀单纯形给 $\mathbb E[\Lambda_x\mid\text{几何}]=h/(k+1)$。因此对任意只由几何决定的事件 $B$，
$$
 \Pr(x\in F,B)\le b_x\mathbb E_{*,x}[(k+1)\mathbf1_B].
$$
根律中 $k$ 具有一致指数矩。正如[根处去偏 (2)](rootisolation.md)的计数，切开标记和反向后是物理源 $x-x'$ 的有向流，关联边副本总数不变，用[有源指数矩 (3)](shellpower.md)即可。若根律下 $B$ 的概率为 $p$，在 $B$ 上条件化再用 Jensen 得右端至多 $C b_x p\log(e/p)$，零概率时取零。特别有 $b_x\le\Pr(x\in F)\le C b_x$。

取 $A=F\cap K_R$，$T=c_2 W_0$。对内区取 $B=\{U_A(x)<T\}$，它不依赖单纯形份额。由 (5) 去偏得到 (2) 所需的逐点界。边界带厚度取 $3R^{1/31}+2$，仅用 $C b_x$。送自由盒极限后，横向边带所占加权比例为 $O_K(R^{1/31-1})$。轴向边带用[相对差分 (1)](relativegradient.md)，从最靠面的一层向内长 $c_K R/\log^2 R$ 的二点均不小于最大值的固定倍，故加权比例至多 $C_K R^{1/31-1}\log^2 R$。代入 (3)，$T^{-1}$ 以及边带误差均可吸收，证明 (2)。由 $g(2x_1)\lesssim_K A_R$ 及 W 给 $d(R)\to0$，得到 (1)。

临界性用在 (4) 的输入、(6) 的折叠下界、红外估计和相对差分中。若 $D_R$ 很大，此论证仍可能在少数低势点付出过高代价。即便容量已趋零，[正源删点不等式](criticalcapacity.md)的另一支仍需独立处理。
