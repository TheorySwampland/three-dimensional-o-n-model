# 自由态上一次波形的单位体积增压

**原格推导，待复核。** 三维最近邻铁磁 XY，固定 $0<\beta<\infty$。下文的静态横向波形长 $m$，测量它的体积另取大。记
$$
 b_m(x)=\sin\frac{2\pi(x+1/2)}m,\qquad
 A_m(t,x,y)=\frac1m b_m(x)b_m(y)
$$
只在时间正向边取此权，$m\ge8$ 为四的倍数。令 $N$ 为 $m$ 的倍数，$\mathbb E_N$ 表示边长 $N$ 的立方环面真空整数流。定义
$$
      \Gamma_{m,N}(s)=N^{-3}\log\mathbb E_N e^{s A_m\cdot I},\qquad
      \Gamma_m(s)=\lim_{N\to\infty,\ m\mid N}\Gamma_{m,N}(s).
$$

**结论。** 这个极限存在，也完全由**全格自由态**决定。取一列任意稀疏的 $m\to\infty$，只要在上端的某个固定 $s_0>0$ 有
$$
                  \boxed{\qquad \sup_m m^3\Gamma_m(s_0)<\infty ,\qquad}  \tag{1}
$$
则[单周期的无源与有序板估计](single.md)、[任意重叠的带源指数矩](interpolation.md)、[磁空间的局域流](single-field.md)及[一次投影取等判据](saturation.md)都可使用该列。磁单位、同列磁矩、非零分离磁二点等输入与各页相同。若上端是 $\beta_\chi$，实际温度参数可任意 $0\le\beta_a\le\beta_\chi$。未证明临界点满足 (1)。

该读数满足
$$
    \boxed{\quad
       g_\beta(s/4m)\le\Gamma_m(s)
          \le m^{-3}\left[ F_j+\log\mathbb E_m e^{sJ_m}\right]
          \quad(m=2^j).
         \quad}                                                       \tag{2}
$$
左式适用于所有这里的 $m$。$g_\beta$ 是[恒定化学势增压](../../../ising-to-o-n/work/lee/potential.md)，$F_j$ 和 $J_m$ 见[一次周期条件](single.md)。所以原条件足以给 (1)。若取全部二进 $m$，由 (2) 和[全尺度柱曲率等价式](period.md)，(1) 也等价于一致柱曲率。只在孤立尺度上使用时，(1) 不要求预先控制 $F_j$。

## 横向分片始终留在大环面

设 $\ell=m/2$，$h(d)=b_m(d)$，$0\le d<\ell$。将两个横向圆各分成长 $\ell$ 的段，起始切口任意。在每对段 $(i,j)$ 内，用局部坐标 $x',y'$ 指定时间边权
$m^{-1} c_{ij} h(x')h(y')$，所有时间层相同，记这组权为 $A$。以 $P_N$ 表[有限环面对数矩](interpolation.md#有限环面)。有
$$
              P_N(A)\le (\ell/N)^2\sum_{i,j}
                                   N^3\Gamma_{m,N}(c_{ij}).           \tag{3}
$$
沿第一横向读自旋传递，半波一整段的核为 $B_i$。按[半波的镜像比较](../../../ising-to-o-n/work/infrared/sharpness/amplification.md#尺度比较)，$B_i^*$ 是反向且偏移反号的段，因此 $B_iB_i^*$ 产生一整个正弦周期。此处保留 Schatten 指数 $N/\ell$，用
$$
       \left|\operatorname{Tr}\prod_i B_i\right|
                  \le\prod_i\big(\operatorname{Tr}
                         (B_iB_i^*)^{N/(2\ell)}\big)^{\ell/N}.
$$
不将右侧放大到 Hilbert–Schmidt 范数。这样每个因子仍在原来的 $N$ 周期。再沿另一轴使用同样的式子，得到 (3)。所有零偏移配分精确抵消。若各时层用不同的 $A_t$，先沿时间用正卷积的 Schatten 比较，给上界 $N^{-1}\sum_t P_N(A_t^{\rm rep})$。

特别取同一正半波幅度，两个横向分别对平移作平均，所得常数为 $s (m^{-1}\sum|b_m|)^2/m$，且 $m^{-1}\sum|b_m|\ge1/2$。凸性给 $\log\mathbb E_N e^{(s/4m)\sum I_0}\le N^3\Gamma_{m,N}(s)$。在左侧沿时间取幂迹下界，未偏移的幂迹与首值之比的对数仅 $O_\beta(N^2)$，直接用一步迹与一步范数即可。将任意固定横截面的自由柱平铺后补边，[自由柱体压强的上确界](../../../ising-to-o-n/work/lee/potential.md#无限柱和横向平铺)即为 (2) 左界。对 (2) 右界，改用原来的 Hilbert–Schmidt 比较把两个横向缩到 $m$，时间幂迹也缩到 $m$。正弦本身就是所需贴片，得到 $N^{-3}\log Z_N(0;s A_m)\le m^{-3}\log Z_m(0;s A_m)$。减去 $p_N\ge p_\infty$ 即可。

## 首值在中性扇区

证明压强极限并说明为何可以用自由态。取横截面为边长 $M$ 的自由正方形，$m\mid M$，仍在每层使用同一 $s A_m$。令 $T_s$ 为时间转移，包含两边各一份层内半权，在角 Fourier 基上跨层卷积的特征值乘以 $e^{s A_m\cdot q}$，$q$ 为该层指标向量。$T_s$ 正自伴，保持整体内部角荷，记各扇区首值为 $\lambda_p(s)$。其块内矩阵元严格正，因横截面连通，任意同总荷的两个指标可通过层内箭头相连。特别地任一首值有 Fourier 系数全正的对应本征函数。

将长 $n$ 的柱两端分别锁定为常数角 $0,\varphi$，配分对相对角的第 $p$ 个 Fourier 系数记 $b_{p,n}(s)$。它是相应扇区的幂次配对，$b_{p,n}(s)^{1/n}\to\lambda_p(s)$，整体符号按 Fourier 约定选择。与[固定端谱](../../../ising-to-o-n/work/lee/spectrum.md#传递算子)相同，可先在两端各保留一步，使测试向量有界，且与首向量严格正配对。虚偏移不破坏 Fourier 正性。

对两个相同偏移的柱，固定合并的无向带号重图。按[差方向的中央二项式计数](../../../ising-to-o-n/work/embedding/charge.md#双流的折返阻断)，
$$
                  b_{p,n}(s)b_{-p,n}(s)\le b_{0,n}(s)^2 .
$$
具体地将两个端平面各缩成一个点。和方向在两边均零散度，全部偏移的额外因子只读和方向。差方向在两端以外配对。若跨端线有 $2r$ 条，两边的可用方向数分别是 $\binom{2r}{r+p}$ 与 $\binom{2r}r$，同端回线和圈相同。逐图比较后求和。横向反射 $x\mapsto M-1-x$ 将 $A_m$ 反号，再把所有角取反，就恢复原权并交换两荷扇区。因此 $\lambda_p(s)=\lambda_{-p}(s)\le\lambda_0(s)$，即
$$
                              \|T_s\|=\lambda_0(s).
$$
两时间端都自由时的层内半权向量与中性首向量有正配对。因此固定自由横截面后，先用时间自由的长柱或时间周期的长柱，所测单位体积增压都趋于
$$
                   \gamma_M=M^{-2}\log(\|T_s\|/\|T_0\|).
$$
这里用到了波形反号的空间对称性。对非零恒定化学势，时间自由时可完全规约为零，不能作同样的替换。

## 自由态的精确读法

令 $B_{n,M}$ 是 $t=0,\ldots,n-1$，$0\le x,y<M$ 的全部正时间边，$m\mid M$。则
$$
 \boxed{\quad
       \Gamma_m(s)=\sup_{m\mid M}\gamma_M
        =\sup_{n\ge1,\ m\mid M}
             \frac1{nM^2}\log\mathbb E_{\rm free}
                         e^{s\sum_{b\in B_{n,M}} A_m(b) I_b}.
       \quad}                                                         \tag{4}
$$
第一步，将周期 $N$ 的横截面改为自由截面，传递核两侧各少乘一份边界半权，乘子和逆乘子的范数均至多 $e^{C_\beta N}$。所以首值对数之差为 $O_\beta(N)$。在两种截面上
$$
    0\le \log\operatorname{Tr}T_s^N-N\log\|T_s\|
                        \le\log\operatorname{Tr}T_s-\log\|T_s\|
                        \le C_{\beta,s,m} N^2 .
$$
最后一项由跨层卷积一步迹和层内半权的范数、逆范数给出。因此 $\Gamma_{m,N}(s)=\gamma_N+O_{\beta,s,m}(1/N)$。把边长 $M$ 的横截面尽量铺满边长 $N$ 的自由截面，由[纯虚偏移的增边性](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)，在任何时间长度加回所缺边只会增加对数增压。$M$ 是 $m$ 的倍数，波形准确接上。先送时间长度再送 $N$，得 $\liminf_N\gamma_N\ge\gamma_M$。这就证明第一等号及极限存在。

对第二等号，右侧每一项都不小于删边至同横截面、时间长度 $n$ 的自由柱的读数，故取 $n\to\infty$ 后至少给 $\gamma_M$。反过来，把该局部测试放入任意大的 $N$ 周期立方体。先沿时间对 $n$ 个非空层和其余空层用 Schatten Hölder，再在非空层用 (3)，只有 $(M/\ell)^2$ 个非零横向贴片。得到对数矩至多
$n M^2\Gamma_{m,N}(s)$。固定 $m,M,n$ 后送 $N\to\infty$，用[全格自由态与周期极限一致](../../../ising-to-o-n/work/continuity/sphere.md#定理)即得上界。由此 (4) 不涉及改变边界条件后的未指定极限。

## 传回单尺度结论

在 (1) 下，对每个固定 $m$，沿足够大的 $m$ 的倍数 $N$ 都有 $N^3\Gamma_{m,N}(s_0)\le C(N/m)^3$。对小于 $s_0$ 的实参数由[二次比较](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)可乘 $4s^2/s_0^2$。在[错开周期的半波反演](single.md#反演半波)中，原来的低频比较改成 (3) 即得相同的[大环面式 (5)](single.md#同一环面上的指数估计)。高频尾、镜像复制和分胞求和均不变。取 $N$ 同时为 $m$ 和 $17m/2$ 的倍数即可。故[重叠插值](interpolation.md)需要的静态上界仍成立。

最后说明[磁空间构造](single-field.md)用到的低频方差。给 $N$ 周期各横向上次数至多 $k$ 的波形，$N/m\ge128(1+k)$，可用[带限半波贴片 (4)](../../../ising-to-o-n/work/infrared/sharpness/amplification.md#半波贴片)，其构造只用 $m$ 偶及 $N/m$ 的下界。每层上确界至多一、剂量 $c/m$ 的对数矩因而至多 $C(N/m)^3$，由 (3) 即可。取实、虚平面波得 $|p|_\infty\le c'/m$ 上 $K_{ii}^{[N]}(p)\le C/m$。据[同一删边极限和轴向凹性](single.md#互离的任意多流与磁词)，自由态 $Y_m\le C$。其余磁能量输入已有[三线和磁压强](interpolation.md#磁能量及强局域性)，也可从 (2) 与[单半径磁压强](pressure.md#一个半径的磁压强)得到。
