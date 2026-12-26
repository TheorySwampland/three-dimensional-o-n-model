# 全尺度柱曲率、周期压强及前缀费用

**原格推论，研究推导待复核。** 取三维最近邻铁磁 XY 在 $\beta_\chi$，零场全格态取自由穷竭。记 $p$ 为体压强，$p_n$ 为边长 $n$ 三维周期立方体每点压强。对任一整数 $n\ge4$、标准柱半径 $R\ge1$，有
$$
 \boxed{\qquad
       \mathcal T_R\lesssim1,\qquad
       0\le \Pi_n=n^3(p_n-p)\lesssim1 .
       \qquad}                                                      \tag{1}
$$
故[二进真压强前缀](../entropy/mean.md#共同的误差)与[同阶双侧费用](../modular/mean.md#共同的尺度代价)满足
$$
 \boxed{\qquad
      \sum_{i=2}^N 2^{3i}(p_{2^i}-p)\le C(N+1),\qquad
      \sup_{j\ge0}\left(1+\sum_{i\ge2}
                  2^{-\sigma|i-j|}\Pi_{2^i}\right)<\infty
                   \quad\text{对每个 }\sigma>0 .
       \qquad}                                                      \tag{2}
$$
其中 $\mathcal T_R$ 是两个端面全正向对齐、自由侧壁的标准柱相对角曲率。结论不要求先有磁场全格距收敛、共形、精确临界指数或正场检验。以下明确使用近期的单根增长及两头首入推导。它们仍属待复核的研究结果。

## 从命中纪录到相邻的全部半径

取零场普通点积的盒和 $X_s$、真二荷点积的盒和 $Y_s$，$u_s=X_s/s^3$。两条已写出的道路都给这里所需的一枚单根常数。

* [首越增量](../aperture/height.md)与[近纪录的超三半增长 (2)](../aperture/record.md#结论)，经[用四阶亏损修正纪录 (1)](../aperture/drift.md#结论)同时得到单根常数一致有界、方差归一磁场无高斯弱聚点和某个 $\epsilon>0$ 下的
  $$
                     X_t/X_s\lesssim (t/s)^{3/2+\epsilon}
                                \qquad(1\le t\le s).
  $$
* 也可由[三尺度命中](../twoleg/time.md)、[普通增长的判断](../column/ordinary.md)和[首越增量](../aperture/height.md#有实际见证时)先取到[任意半径的单根比较 (1)](../twoleg/complete.md#结论)。再用同一[近纪录 (1)–(2)](../aperture/record.md#结论)。确实单根最小常数的对数在 $[0,C]$ 内时，任意 $n$ 及足够大的后缀长度 $N\le n$ 都满足该处 (1)，其容差只须 $\epsilon_0 N\ge C$。于是有上面的全部超三半增长。小的后缀由单调性补齐，任意整数由相邻二进半径补齐。

由[两头首入的区间增长](../aperture/interval.md#只给普通盒和)得到某个 $\tau>0$ 使
$$
                        Y_t/Y_s\lesssim(t/s)^\tau
                                    \qquad(1\le t\le s).           \tag{3}
$$
这里用的是**任意区间**的指数界；只从单位尺度开始的 $Y_s\gtrsim s^\tau$ 尚不足以代入。

## 压强和热迹

按[全尺度二荷增长的齐次场 (2)–(3)](../aperture/history.md)，轴值 $g_s\asymp u_s$，$M(1/(s^3\sqrt{g_s}))\lesssim\sqrt{g_s}$。由磁化随场不减、$M(h)/h$ 不增，故 $M(1/(s^3\sqrt{u_s}))\lesssim\sqrt{u_s}$。用[真前缀估计 (4)](prefix.md#把短柱费用的系数压小)，全部二进指标可选，$d(j)=0$。得标准柱及立方压强的统一上界 (1)。也可从 (3) 直接用[只检验真二荷磁化率 (9)](../column/history.md#只检验真二荷磁化率)得柱曲率，或在[全部二荷纪录 (1)](../operator/uniform.md#结论)取 $\sigma_0<\min(1,\tau)$；此时 (3) 使所有 $D_j^{\sigma_0}$ 有统一上界。两条读法都只须用[单柱的压强比较](trace.md#只要求一只柱)补上立方体结论。非负性由逐轴正转移，几何级数给 (2)。

任意周期长方体三边 $a,b,c\ge4$ 还有
$$
           0\le H(a;b,c)
                   \le abc\,(p_{\min(a,b,c)}-p)
                   \lesssim \frac{abc}{\min(a,b,c)^3}.
$$
这是[热迹和压强 (4)](../../continuity/winding.md#热迹和压强)。故所有固定形状的长方体及[面对角周期热迹](../../uniform-phase-diagram/cylinder/heat.md#四面对角周期)均有统一上界。取 $\sigma$ 处于[同阶费用](../modular/mean.md#共同的尺度代价)允许的范围时，那里无需调快过去权或删掉任何半径。

## 对圆盘选择的影响

由[相切盘](board.md)及[单一压强的圆盘上界](scale.md)，所有充分大的实半径都有 $D_*(R)\le J(R)\le C$。对[快速缩角](../selection/disk.md#一张表)的任一固定表有
$$
               \limsup_{t\to\infty} M^0(t)<\infty .
$$
因此该表的共终上界不只沿子列成立。这并未给出固定臂割线相对完整条带的下界，也未给出圆盘势的下界。
