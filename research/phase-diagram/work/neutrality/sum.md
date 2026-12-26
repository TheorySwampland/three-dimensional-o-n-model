# 化学势增压下界和定荷能上界的可和性

**研究推导，待复核。** 三维最近邻 $O(N)$，固定有限整数 $N\ge2$。沿用[增压与磁化率](plateau.md)的 $g,e=g^*,C(r)$。对于所有 $\beta\in\mathcal D_N$ 有
$$
 \boxed{\qquad
     \sum_{j\ge1}
       [2^{34j/9}g(2^{-j})]^{-9/8}
       +\sum_{j\ge1}
       [2^{34j/25}e(2^{-j})]^{25/8}\ \le C .
 \qquad}                                                           \tag{1}
$$
$C$ 可在正紧温区间上一致选取。特别对每个这样的固定 $\beta$，
$$
           g(\mu)/|\mu|^{34/9}\to\infty,\qquad
           e(v)/|v|^{34/25}\to0
$$
均在自变量趋零时成立，用偶凸性填充二进尺度即可。这两个极限本身不声称在变温时一致。上式 (1) 的两组和亦可换为关于正自变量的对数积分，仍用单调性和固定倍数比较。

## 有序时也可读横向方和

令 $T_0(x)$ 为沿第一内轴撤去正场后的**单个横向**二点，$S_R=\sum_{Q_{\lfloor R\rfloor}}T_0(x)$。它非负，无论有序与否均趋于零，且
$$
        S_R\lesssim R^2,\qquad S_s/s^2\lesssim S_R/R^2
                              \quad(s\ge R\ge1).
$$
使用[遍历态的高斯支配](../../../ising-to-o-n/work/continuity/ergodic.md#结论)、[撤场选态](../../../ising-to-o-n/work/continuity/face.md)及[滑动红外比较](../disorder/overlap.md#取零场和正场的几何平均)。实场极限保留格子的反射正性，横向均值为零。

在 $m_*=0$ 时 $N S_R=X_R$。一般地，横向方和有 $S_r\lesssim C(r)$。为直接看到撤场次序，给正背景 $\epsilon X$ 中的一个 $Q_{\lfloor r\rfloor}$ 加场 $bY$，取 $b=(r^3 S_r)^{-1/2}$。按[反射铺满 (9)](../../../ising-to-o-n/work/continuity/massless-square.md#四每点压强与大盒)，局部增压至多是体积乘齐次增压，后者为 $P(\sqrt{\epsilon^2+b^2})-P(\epsilon)$，$P$ 表示沿一根轴的增压。先送热力学极限，再送 $\epsilon\downarrow0$，局部增压由二次项和反号对称性至少为常数。故 $\chi(b)\gtrsim S_r$，再用[比较 $b$ 和 $h(r)$](plateau.md#回到严格零场的方和)即得。

写 $a=R^3g(1/R)$。存在小常数 $c_0>0$，使充分大 $R$ 上
$$
 \boxed{\quad
      a^2\log R\le c_0\quad\Longrightarrow\quad
                S_{R/a}\lesssim C(R)\lesssim S_R .
 \quad}                                                            \tag{2}
$$
左半已由 $S_r\lesssim C(r)$ 和[实场平台 (2)](plateau.md#增压与定荷能)得到。证明右半。对 $N\le4$，$T_{h(R)}\le T_0$ 由横向核比较直接给出。对 $N\ge5$，原来的几何平均估计以两个正场 $h(R),\epsilon$ 为背景，再送 $\epsilon\downarrow0$，得到
$$
           \frac{M(h(R))-m_*}{h(R)}
                  \le\sum_x \sqrt{T_0(x) T_{h(R)}(x)} .
$$
固定正场核的指数尾与另一核的有界性允许取此极限。由 (2) 左半所用的实场平台，
$$
          m_*^2\le M(h(R/a))^2=(a/R)^3 C(R/a)
                     \lesssim a^3 M(h(R))^2 .
$$
所以左端至少为 $C(R)/2$。后续完全按[重叠和的三段估计 (7)](plateau.md#回到严格零场的方和)，用 $T_0,S_R$ 代替 $G,X_R$，即得右半。这一步只利用同一 $\beta$，并未把有序与无序两种背景的场核直接比较。

## 在小增压处支付一次下降

取 $R=2^j$，$a_j=R^3 g(1/R)$，记
$$
           A_j=\sup_{l\ge j}2^{-2l}S_{2^l}.
$$
它不增且与 $S_R/R^2$ 可比。对满足 (2) 前提的指标，
$$
           [2^{34j/9}g(2^{-j})]^{-9/8}
                        = (R/a_j)^{9/8}/R^2
                        \lesssim C(R)/R^2 \lesssim A_j,
$$
第一步用[实场弱幂的装入](plateau.md#两个场端的估计)。又可选固定充分大的 $k$，使所有充分晚的这些指标均满足
$$
            A_{j+k}\lesssim (2^k R)^{-2}S_{2^k R}
                      \lesssim 2^{-2k} A_j \le A_j/2 .
$$
最后的不等号表示取 $k$ 使总系数至多 $1/2$。事实上 $a_j^2\log R\le c_0$ 保证最终 $2^k\le1/a_j$，用 (2) 即可。故在这些指标上用 $2(A_j-A_{j+k})$ 支付，求和有界。其余充分晚的指标直接有 $a_j\gtrsim j^{-1/2}$，故原被加项至多 $C j^{9/16}2^{-7j/8}$。有界多个早期尺度用全尺度下界与单调性。这证明 (1) 第一项。

## 对偶化

取二进 $v=2^{-l}$。充分小的 $v$ 时，取到 $e(v)$ 的某个正化学势 $\mu$ 落在 $(0,1)$，由[小参数幂界](plateau.md#增压与定荷能)与凸性可一致选择该门槛。$e(v)>0$ 来自 $g(\mu)\le\beta(\cosh\mu-1)$。把这个 $l$ 分给满足 $u=2^{-j}\le\mu<2u$ 的 $j$，则
$$
            v\ge g(u)/(2u),\qquad e(v)\le 2uv .
$$
对固定 $j$，全部分给它的项之和至多
$$
          C u^{25/8}\sum_{v\ge g(u)/(2u)} v^{-9/8}
                 \le C u^{34/8}g(u)^{-9/8},
$$
仍只对二进数求和。由第一项即得所需结论。余下有界多个 $l$ 用[定荷能的有限密度上界](../../../ising-to-o-n/work/continuity/density-energy.md#一扇区和横截面的拼接)。这些估计不产生正的极限刚度。
