# 由远方副本均值恢复全部伸缩律

**条件定理，研究推导待复核。** 对[几何伸缩的一阶下界](derivative.md)给出一条更短的途径。它不需要预先选择振幅匹配的返回时刻，甚至无需两端有共同指数。在**每个固定词长**上给任意有限下界，就足够推出所有磁词的尺度律。进一步用于共形性的下界仍须控制词长增长。

## 结论

取三维自由 XY 在 $\beta_\chi$ 的非高斯磁场极限，假设二点无接触。用正能量、真空唯一和 Poincaré 协变的 Wightman 重构。先任取一个实数 $d_0$，对开未来锥 $V$ 内两分量的光滑紧支形式自伴多项式 $P$，定义
$$
    P_s:\ \phi^i(f)\mapsto e^{s d_0}\phi^i(B_s f),\qquad
    \dot P=\partial_s P_s|_{s=0},\qquad
    I(P)=\Im\langle P\Omega,\dot P\Omega\rangle .
$$
内积第二槽线性。坐标换元逐项作用在测试上，不预设任何伸缩算子的存在。设对每个正整数 $d$ 都有有限常数 $C_d$ 使
$$
       I(P)\ge -C_d\|P\Omega\|^2
               \qquad(\deg P\le d).                                 \tag{1}
$$
则全部磁词按每腿 $d_0$ 精确伸缩协变。若只对一个给定 $d$ 成立，结论达到 $d-1$ 阶。若 $C_d=o(d)$，且 $1/2<d_0<1$，同一份磁场的全部分离核共形。后两项应用于[非高斯严格指数子列](../../non-gaussianity/recurrence/strict.md)时，$d_0$ 必须等于 $(3-p)/2$。在这里 $\beta_\chi$ 没有与有序起点作识别。

## 真空均值的导数

记 $\omega(A)=\langle\Omega,A\Omega\rangle$。固定任意形式自伴磁词 $A$，取 $\deg A\le d-1$，令
$$
       A^0=A-\omega(A)\mathbf1,\qquad m=\omega(\dot A)\in\mathbb R .
$$
关键是对 $A^0$ 的**固定**常数部分不作重新中心化，因此 $\dot A^0=\dot A$。另固定两枚实一次窗 $B,C$ 支在 $V$ 内，满足
$$
                     \Im\langle C\Omega,B\Omega\rangle\ne0 .           \tag{2}
$$
例如取 $B\Omega\ne0$，$C$ 为 $B$ 的时间平移导数，则左端为 $-\langle B\Omega,HB\Omega\rangle$。由真空唯一且一次窗居中，能量严格正。$B$ 可先取任意非零一次窗再平移入锥内。

令 $L_l$ 为固定方向的 Lorentz 推进，快度 $l$。取
$$
      S_{n,l}=\frac1n\sum_{j=1}^n L_{jl}A^0L_{jl}^*,\qquad
      P_{n,l}=C+\frac{\lambda}2(BS_{n,l}+S_{n,l}B),
                                \qquad\lambda\in\mathbb R .         \tag{3}
$$
各项仍在 $V$ 内，最大词长始终至多 $d$。当 $l$ 足够大时，所有不同推进的支撑之间和它们与 $B,C$ 之间都是类空的。在零坐标中，每个原支撑上的 $t\pm y_1$ 有严格正的上下界，推进乘以 $e^{\pm l}$，可先将其中一团的推进撤销。带点的表达式也具有这些支撑性质。于是 (3) 中两项可交换。几何伸缩与推进对易。

固定 $n$ 先送 $l\to\infty$。推进算子在此极限弱趋于真空线投影，证明见[远推进弱极限](../modular/dilation.md#把有限下界提高到零)，只用谱锥、旋转和真空唯一。因而
$$
 \begin{aligned}
     \lim_{l\to\infty}\|S_{n,l}\Omega\|^2
                        &=\|A^0\Omega\|^2/n,\\
     \lim_{l\to\infty}\|(\dot S_{n,l}-m)\Omega\|^2
                        &=\|(\dot A-m)\Omega\|^2/n .                 \tag{4}
 \end{aligned}
$$
为了将同样的极限用于 $B S_{n,l}\Omega$，可以不用任何无界算子的范数估计。把这些表达式展开为有限个真空磁矩，对每个固定的 $n$，改用逐次选取趋于无穷的快度 $l_1,\ldots,l_n$，代替 $jl$。从最后一团开始取迭代极限，其余各团都固定。用类空局域性将最后一团内各因子放在一起，再用同一个推进弱极限。这使所有混合矩在不同团间分解。只须处理 (3) 的范数及一次导数内积中出现的有限个词，若需普通序列可对角选取。以下用 $\lim_{\rm sep}$ 表示这一逐团极限，(4) 在其中同样成立。

故
$$
 \begin{aligned}
 \lim_{n\to\infty}\lim_{\rm sep}\|P_{n,l}\Omega\|^2
                            &=\|C\Omega\|^2,\\
 \lim_{n\to\infty}\lim_{\rm sep} I(P_{n,l})
                  &= I(C)+\lambda m\Im\langle C\Omega,B\Omega\rangle .
                                                                    \tag{5}
 \end{aligned}
$$
确实在分解的矩中，$B S_{n,l}$ 和 $\dot B S_{n,l}$ 的向量范数为 $O(n^{-1/2})$，$B\dot S_{n,l}$ 的向量趋近 $m B\Omega$，误差范数也是 $O(n^{-1/2})$。对每个固定 $\lambda$ 将 (1) 传入 (5)，下界为 $-C_d\|C\Omega\|^2$，与 $\lambda$ 无关。由 (2) 及正负任意的 $\lambda$ 必有 $m=0$。

## 从均值到全律

用 $A_s$ 替代 $A$，因为 $V$ 在伸缩下不变，得到 $\partial_s\omega(A_s)=0$ 于所有 $s$。任意词可拆为两个形式自伴词。对不在锥内的紧支测试，先作共同时间平移，使它们都进入 $V$。伸缩后该平移被乘 $e^s$，仍可由真空平移不变性去掉。由此得全部实时间磁矩的尺度律至第 $d-1$ 阶。正时间解析延拓及分离片唯一性把它传至欧氏分离核。原磁场二点无接触，磁矩按[配对上界](../../os/cluster.md)在全部对角线上也无质量，故是完整的欧氏磁矩等式。若所有 $d$ 成立，矩确定性即给场律协变。

若 $C_d=o(d)$，按[推开乘积消常数](derivative.md#消去常数)另得 $I(P)\ge0$。已证尺度律使几何伸缩在真空重构上酉实现，$I(P)$ 是其生成元的向量期望。于是由[未来锥的伸缩下界](../modular/dilation.md)得全部磁矩共形。这条推导不用先取得任何圆盘模群。

## 实际需检验的族

对恢复尺度律，(1) 只须用于 (3) 及其逐团变体。$B,C$ 可全程固定。对每枚给定 $A$，常数可依赖 $A$，乃至用
$$
      \liminf_{n\to\infty}\liminf_{\rm sep} I(P_{n,l})
                                         \ge -o(|\lambda|)
                                      \quad(|\lambda|\to\infty)
$$
替换。还可把下界替换为对 $\dot P$ 的闭性要求。如果任何这类支在 $V$ 内的固定词长表达式列 $Q_j$ 满足
$$
       Q_j\Omega\to0,\qquad \dot Q_j\Omega\to v
                        \quad\Longrightarrow\quad v=0 ,
$$
则直接将 (4) 用于 $Q_j=S_{n,l}$ 的对角选取，得 $m=0$。甚至只要求 $v$ 的真空分量为零即可。这里的尺度律前提仍需由格点给出。任意多个远推进的复合观测的支撑并不位于同一固定有界区域。
