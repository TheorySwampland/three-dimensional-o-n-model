# XY 的稀荷能量与绕数尾部出现频率

固定三维零场最近邻 XY，$0<\beta<\infty$。记号同[慢增长荷判据](charge-slow.md)。取 $L=2^k$，$q=q_L$ 为正整数，假设
$$
 q_L\to\infty,\qquad z_k=\log_2(L/\sqrt{q_L})\to\infty,\qquad
                   z_{k+1}-z_k\to a>0 .
$$
包括 $q_L=\lceil L^\alpha\rceil$、$0<\alpha<2$，以及 $q_L=\lceil\log\log L\rceil$。下面为研究证明，待复核。

## 结论

令 $\underline d$ 表示指标下密度，置 $U_i=2^{3i}g(2^{-i})$，其中 $g$ 是单位体积化学势增压。以下三种 $X_k$ 均有同一等式，
$$
 \begin{gathered}
 X_k=\frac{L\Delta E_L(q)}{\sqrt q},\qquad
 X_k=\frac{L E_L(q)}{q^{3/2}},\qquad
 X_k=\frac{-\log\Pr(|W|\ge q)}{q^{3/2}},\\[2mm]
 \boxed{\qquad
     \inf_{\epsilon>0}\underline d\,\{k:X_k<\epsilon\}
          =\inf_{B>0}\underline d\,\{i:U_i>B\}=:\sigma .
       \qquad}                                                       \tag{1}
 \end{gathered}
$$
横截面可取自由或周期侧壁，也可将三个读数和两种侧壁共六项取最大或最小。时间在前两项取无穷长，在第三项取周期 $L$。此外，在 $\beta\ge\beta_\chi$，不预设标度行为，有
$$
                     \limsup_{n\to\infty}
                  \frac1n\sum_{k=1}^n\log(1+X_k)<\infty .           \tag{2}
$$
忽略无定义的有限个初始项。

在 $\beta_\chi\le\beta\le\beta_{\rm ord}$，即使取 $q_L=\lceil\log\log L\rceil$，只要在上密度严格大于 $1/3$ 或下密度严格大于 $1/4$ 的指标上有某一读数一致远离零，便有非接触非高斯重构子列，见 (8)。这个条件尚未证明。对 $\beta\le\beta_{\rm ord}$、$\liminf q_L/L^{2/3}>0$，(1)、(2) 也容许第三项改成单原子 $W=q$。

## 曲率的下跌

置 $R=2^i$，$T_i=\mathcal T_R$ 为[标准柱](../lee/spectrum.md)固定端曲率，
$$
 D_i=\max\{1,(1+T_{i-3})/(1+T_i)\}.
$$
有
$$
     U_i\le C T_i,\qquad T_i\le C T_{i-3},\qquad
                    \sum_{i=4}^n\log D_i\le Cn.                    \tag{3}
$$
第一式在[接线增压 (5)](../lee/potential.md#切成接线层)取长度 $8R$。第二式把柱的第一端分成有界多个半径 $R/8$ 的贴片，逐片补全环带，与[较短柱体的拆分](../lee/spectrum.md#较短柱体与纪录半径)相同。沿模三的三个子列求 $\log(1+T_i)$ 的差，正增量有界，且读数非负，故负增量绝对值之和至多线性。

写 $S=8R+1$，取自由侧壁。若 $T_i\ge8$，则
$$
              R E_S(j)\le C D_i j\qquad(1\le j\le T_i/2).
                                                                     \tag{4}
$$
确实[固定端谱估计 (5)、(6)](../lee/spectrum.md#傅里叶系数与凸性)给某个 $j_*\ge T_i/2$ 使 $R E_S(j_*)\le C(T_i+T_{i-3})$，再用荷凸性。若 $\beta\ge\beta_\chi$ 且 $T_i<8$，则仍有 $R E_S(1)\le C D_i$。这是因为[串联下界 (4)](../lee/series.md#有限尺度判据)给 $T_i\ge c_*$，在[接线一荷证明](../lee/series.md#化学势压强与横向质量)中保留短柱端点费用 $C T_{i-3}$ 即可。

反过来，固定 $A\ge1$，在 $D_i\le A,\ T_i\ge8$ 的指标上有
$$
                          U_{i-h_A}\ge c_A T_i                       \tag{5}
$$
其中 $h_A$ 是固定正整数。取 $2^{h_A}\ge 2CA$，在化学势 $2^{h_A}/R$ 下用自由截面 $S$ 与 $j=\lfloor T_i/2\rfloor$ 试探，按 (4) 留下至少一半的线性项，再除以 $S^2$，用[体增压上确界](../lee/potential.md#无限柱和横向平铺)。

对每个固定整数 $h$，$i(k)=\lfloor z_k\rfloor+h$ 满足
$$
   \inf_{B>0}\underline d\,\{k:T_{i(k)}>B\}
   =\inf_{B>0}\underline d\,\{k:U_{i(k)}>B\}=\sigma.                 \tag{6}
$$
第二个等号用[能量带 (7)](charge-band.md#二边长和荷数的同时取整)的区间计数。此处改用 $[z_k+h,z_{k+1}+h)$，长度趋于 $a$，前 $n$ 段中任取子集的总长度与段数乘 $a$ 相差 $o(n)$，端点比较仍由 $g$ 单调性给出。第一式的一向由 (3)，另一向由 (5) 及平移 $h\mapsto h-h_A$。由于指标重数最终有界，(3) 给 $D_{i(k)}>A$ 的上密度至多 $C_a/\log A$，常数与固定平移无关。最后送 $A\to\infty$。

## 从大曲率到小代价

固定 $A>1$，在 (6) 取充分大的正整数 $h$。此时 $R=2^{i(k)}$ 介于 $2^{h-1}L/\sqrt q$ 与 $2^h L/\sqrt q$ 之间。因 $q\to\infty$，可铺 $m=\lfloor L/S\rfloor^2$ 个截面，$2q/m\le C4^h$。在 $D_{i(k)}\le A$、$T_{i(k)}\ge C'4^h$ 的指标上，按[横向拼接 (2)](charge-slow.md#二横向拼接和纪录半径)把 $2q$ 分配给各小截面，每个都适用 (4)。故
$$
        \frac{L E_L(q)}{q^{3/2}}
        \le\frac{L\Delta E_L(q)}{\sqrt q}
        \le\frac{L E_L(2q)}{q^{3/2}}\le C A 2^{-h}.
$$
由[尾部与真空热迹 (3)](charge-slow.md#三用尾部本身支付真空热迹)，尾部读数至多为 $LE_L(q)/q^{3/2}$ 加 $C/\sqrt q$。固定 $\epsilon$，先取 $h$ 使上述界充分小，再用 (6)，所得下密度至少 $\sigma-C_a/\log A$。让 $A$ 任意大即得 (1) 的下界。

对 (2)，改取固定负整数 $h$ 使 $m\ge2q$。每个截面至多分配一荷，因此 $\beta\ge\beta_\chi$ 时同一估计直接给 $X_k\le C D_{i(k)}+C/\sqrt q$。取对数再用 (3)。对所述单原子，按[慢增长荷判据末段](charge-slow.md#三用尾部本身支付真空热迹)，第三项改用原子时只需在能量读数上加 $o(1)$。

## 从小代价到大曲率

只须给尾部读数在 (1) 左侧的下密度下确界作上界。能量两项小也会使尾部读数小，单原子概率不超过尾概率。

取 $i=\lfloor z_k\rfloor+h$，$h$ 为任意固定正整数，设 $n=8R$。最终 $n$ 整除 $L$ 且 $L/n\to\infty$。令 $s=L/n$。在时间周期 $L$ 上有
$$
                 \log\mathbb E e^{sW}\le C s^3 T_i.                 \tag{7}
$$
事实上每步取偏移 $1/n$，按[接线层比较](../lee/potential.md#切成接线层)每隔 $n$ 层锁为共同角。记经 $n$ 步的固定端配分 Fourier 系数为 $b_j$，曲率为 $t$。接线后配分比为
$$
       \frac{\sum_j(b_j e^j)^s}{\sum_j b_j^s}
          \le\left(\frac{\sum_j b_j e^j}{b_0}\right)^s
          \le e^{Cst}.
$$
末步用[两端角分解](../lee/phase/angle.md)控制虚角一的增压，并由实角 $\pi/2$ 与零角的代价至多 $2\log(2)t$ 控制零次系数。具体地在 $[-\pi/2,\pi/2]$ 积分有 $b_0/\sum b_j\ge e^{-2\log(2)t}/2$。对 $t\le1/2$ 改用 $b_0/\sum b_j\ge1-t$。再把底面拆成 $O((L/R)^2)$ 个半径 $R$ 的贴片，第二端距离 $8R$，按[周期贴片比较](winding.md#全部指数矩与固定端曲率)，$t\le C s^2 T_i$。这证明 (7)。

若尾部读数小于 $\epsilon$，对称性给
$$
          C s^3 T_i\ge sq-\epsilon q^{3/2}-\log2 .
$$
这里 $2^{-h-3}\sqrt q\le s\le2^{-h-2}\sqrt q$。取 $\epsilon=2^{-h-5}$ 即得最终 $T_i\ge c4^h$。为避免 (6) 中阈值与平移同时变化，注意 (3) 中 $T_i\le C T_{i-3}$ 并不直接保证一致性。改在 $D_i\le A$ 的部分直接用 (5)，得到 $U_{\lfloor z_k\rfloor+h-h_A}\ge c_A4^h$。对 $U$，区间计数只改变阈值一个与平移无关的常数倍，固定平移不改变渐近长度比例。因此先令 $h\to\infty$，所得下密度下确界至多 $\sigma+C_a/\log A$。再令 $A\to\infty$ 得上界。

## 临界区间上的密度加强

对任意 $\beta_\chi\le\beta\le\beta_{\rm ord}$ 的零场自由 XY 态，写
$$
    b_i=\log_2\sum_{|x|_\infty\le 2^i}\langle s_0\cdot s_x\rangle,\qquad
       p_-=\liminf_i b_i/i,\qquad p_+=\limsup_i b_i/i .
$$
在所有方差规范极限均满足四点 Wick 等式的假设下，任取 (1) 中的 $X_k$，每个固定 $\epsilon>0$ 都有
$$
 \boxed{\quad
      \liminf_{n\to\infty}\left[
           \frac1n\#\{k\le n:X_k<\epsilon\}
                    -\frac{b_{\lfloor z_n\rfloor}}{2 z_n}
                           \right]\ge0 .
       \quad}                                                        \tag{8}
$$
特别是 $\sigma\ge p_-/2\ge 2/3$，在 $\beta>\beta_\chi$ 时还有 $\sigma\ge3/4$。所以在整个闭区间，只要在**上密度严格大于 $1/3$** 的指标上有 $X_k\ge\epsilon$，或在**下密度严格大于 $1/4$** 的指标上有 $X_k\ge\epsilon$，就存在非接触的非高斯重构子列。若 $\beta>\beta_\chi$，上密度阈值也可取 $1/4$。这里不要求两个温度端点相等。

证明用[稀疏尺度的非退化论证](../infrared/sharpness/sparse.md#同时保证非退化)。固定 $B$ 和正整数 $l$。所有充分大的 $i$ 一旦 $b_i-b_{i-l}\ge1$，就有 $T_i>B$，否则沿反例列可同时保证非接触和严格四阶亏损。将 $0\le b_i-b_{i-l}\le2l+C$ 求和，给出
$$
        l b_m\le m+(2l+C)\#\{i\le m:T_i>B\}+O_{B,l}(1).
$$
这项估计保留每个前缀。由 (5) 取 $B$ 足够大，除去 $D_i>A$ 的部分，右侧计数可换成 $U_{i-h_A}>B'$，其中 $B'$ 为任意给定阈值。固定平移只改变有界项。先送 $m\to\infty$，再让 $A,l$ 任意大，得到
$$
       \liminf_{m\to\infty}
       \frac{\#\{i\le m:U_i>B'\}-b_m/2}{m}\ge0 .
$$
由 (6) 中区间计数，$m=\lfloor z_n\rfloor$ 时，左侧的频率可换成 $k\le n$ 上 $U_{\lfloor z_k\rfloor+h}$ 超过任意固定阈值的频率。只须预先将 $B'$ 放大一个常数倍。按 (3) 传到 $T$，再用从大曲率到小代价的论证，令被删指标上密度任意小，得 (8)。若排除的仅是非接触非高斯子列，同一证明仍适用，因为反例列产生的正是这种子列。由[反射指数 (7)](../os/reflection.md#指数和纪录的二分)，$p_+\ge3/2,\ p_-\ge4/3$。在 $\beta>\beta_\chi$，用[净流倒数和](../infrared/inverse.md)得 $p_-\ge3/2$。整数列 $\lfloor z_n\rfloor$ 最终间隙有界，故读到同一对上下指数，得证。

### 固定荷的版本

仍在上述 Wick 假设下。对任意 $\eta>0$，有有限 $C_\eta$，使对每个**固定**正整数 $J$，在下密度至少 $p_-/2-\eta$、上密度至少 $p_+/2-\eta$ 的同一组 $k$ 上，两种侧壁同时满足
$$
   L\Delta E_L(J)\le C_\eta,\qquad
   -\log\Pr(|W|\ge J)\le C_\eta J .                                  \tag{9}
$$
常数与 $J$ 无关，指标集可以依赖 $J$。直接取 $i=k-4$，此时 $S\le L$。由上述前缀不等式取 $B\ge4J+8$，舍去 $D_i>A$ 的上密度至多 $\eta$，在余下的大曲率指标用 (4)、[拼接 (2)](charge-slow.md#二横向拼接和纪录半径) 得 $L E_L(2J)\le C A J$。再用凸性和[尾部估计 (3)](charge-slow.md#三用尾部本身支付真空热迹)即得。还可在这些指标同时保留 $1\le j\le J$ 的相同结论。
