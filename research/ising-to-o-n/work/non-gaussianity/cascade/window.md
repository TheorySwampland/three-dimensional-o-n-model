# 逐面选点在普通磁窗中只留下体积比例

**研究推导，待复核。** 沿用[一根普通腿](../discovery/tilt/leg.md)的 $N=3,4$ 零场偶周期磁化率端点，也适用于该页的自由临界 XY。采用 $1<\rho<6/5$ 的二荷纪录和该页 (1) 的逐面时钟，$\tau\to0$。本页不需要 W。报告只测振幅，可另加独立随机种子。新处在于窗权可以逐点看完本面报告才决定，所用的选点规则可随格距任意改变。

## 结论

取固定尺度一的半开长方盒 $I^*$，边界在二进网格上，在逐面试验的范围内，$I$ 是放大 $R$ 倍的格点。用 $n=R^3$、$g=g_R$、任一实坐标 $Z$ 和带 $\sqrt2$ 的规范。令 $\mathcal F_s$ 为报告历史，$e_j$ 为 $j$ 所在面报告结束的时刻。对权 $a$ 要求
$$
      |a_j|\le1,\qquad a_j\in\mathcal F_{e_j},\qquad
      \Phi_R(a)=\frac{\sqrt2}{n\sqrt g}\sum_{j\in I}a_j Z_j .
$$
令 $P_h a$ 在边长 $hR$ 的每个对齐立方体上取全部格点权的等权平均，$h$ 为小二进数。则对每个固定 $1\le r<\infty$ 有
$$
 \boxed{\displaystyle
   \lim_{h\downarrow0}\ \limsup_{R\to\infty}
     \sup_a\ \|\Phi_R(a)-\Phi_R(P_h a)\|_r=0 .}                       \tag{1}
$$
范数取自自旋与报告的联合律。上确界在范数外。允许多个窗、两块的多个坐标用同一份历史及各自的选点规则。任一固定次乘积也可逐槽这样更换。

若另有 W 和普通核 $G$ 的极限，取有限个这类 $a$ 的格胞常扩张在弱星拓扑下的任一联合律子列极限 $a_\infty$。则与任意固定有限个确定磁窗一起，随机窗的联合极限为
$$
                          X_Z(a_\infty).
$$
这里整个极限权组都独立于整组高斯磁场。条件于权使用原高斯协方差核，与各自权的乘积积分。特别同一个选集对全部颜色的作用由同一个体积比例函数给出。

## 过去的随机磁窗

给定全部振幅及报告，实轴角度的任一偶词均值非负，见[条件角均值](../discovery/table.md#同一个选集)。对任意报告决定的 $|a_j|\le C$，按偶次幂展开、逐项取绝对权，故
$$
        \mathbb E|\Phi_R(a)|^{2m}
                      \le C^{2m}\mathbb E|\Phi_R(\mathbf1_I)|^{2m}
                      \lesssim_m C^{2m}.
                                                                    \tag{2}
$$
末步用普通 Wick 上界及[普通增长](../discovery/tilt/leg.md#普通点的高阶预测和差分)。此处对选点时刻没有要求。

在过去的某个块中取 $B=\Phi_R(b)$，$|b|\le C$，所有权在该块末时刻 $s_0$ 已知。取将来一个点 $j$，与该块法向距离至少 $\delta R$，固定 $\delta>0$。对 $s_0\le s\le e_j$ 写
$$
                    D_j(s)=\mathbb E[B Z_j/\sqrt g\mid\mathcal F_s].
$$
则对每个固定 $r>2$ 有
$$
 \begin{aligned}
     \|\sup_{s_0\le s\le e_j}|D_j(s)-D_j(s_0)|\|_r
                                              &\le C_{\delta,r}\sqrt\tau,\\
     \|D_j(s_0)-D_k(s_0)\|_r&\le C_{\delta,r}|j-k|_1/R
 \end{aligned}                                                       \tag{3}
$$
第二式中 $k$ 与过去块有相同的分离条件。

确实可将 $b$ 分成正负两份。对非负一份，在从 $s_0$ 起的每段报告内，给定 $\mathcal F_{s_0}$ 及截至该段末面被测的全部振幅，取 $B Z_j/\sqrt g$ 的条件期望 $L$。角度正性给 $L\ge0$。对该段内的任一时刻，$\widehat L_s=D_j(s)$，因为该段报告只再看已给定的振幅并使用独立的新噪声。放大到真实自旋过去连同截至 $s_0$ 的报告，$Z_j/\sqrt g$ 可换成[普通预测 (5)](../discovery/tilt/leg.md#普通点的高阶预测和差分)。在距段末面为 $tR$ 量级时，由 (2) 得 $\|L\|_r\lesssim_r t^{-\rho/2}$，同面取 $t=1/R$。在 $s_0$ 作同样的预测及差分即得初值界和 (3) 第二式。

对 $\mathcal F_{s_0}$ 条件化后，窗权已固定，可以从该处起用[一段时钟的高阶估计 (3)](../discovery/tilt/leg.md#一段时钟的高阶估计)。其条件二次变差界仍适用，继而在联合律中用该页的 Hölder 估计。具体地按目标到活跃面的法向距离 $[tR,2tR)$ 分段，每档切成至多两个对齐块的子段，另计同面。令 $K=t^{-\rho/2-\epsilon}$，$0<\epsilon<\gamma-\rho/2$，任意高阶估计给 $\|L\mathbf1_{L>K}\|_r\lesssim_{r,\epsilon}1$。每段增量极大值的 $r$ 阶范数至多
$$
    C_r\sqrt\tau\,t^{(\gamma-\rho/2-\epsilon)/2}
                \left(1+\|\sup_{s_0\le s\le e_j}D_j(s)\|_r\right)^{1/2}.
$$
求和并吸收右侧平方根即得 (3) 第一式。这里并未要求过去窗的权在实验开始前给定。

## 唯一要分开计算的两种时刻

令 $d=a-P_ha$。将 $I$ 按法向分宽 $\delta R$ 的块，先取固定二进 $\delta$，再取 $h\le\delta$。展开 $\mathbb E\Phi_R(d)^2$。同块及相邻块的贡献绝对值之和至多 $C\delta+o(1)$。确实给定振幅与报告后取绝对权，再用普通二点核的上界 $C((1\vee|i-j|)/R)^{-\rho}$，因 $\rho<2$，对每张切向面求和后除以 $n$ 得 $O(1/R)$。

余下的每对块取较早的一块为过去块，$B$ 取该块的 $\Phi_R(d)$，于是 $B$ 的权符合 (3)。较晚的块记为 $J$。对原权 $a_j$，可在 $e_j$ 条件化，得到
$$
        \mathbb E[B\Phi_R(a\mathbf1_J)]
          =\frac{\sqrt2}n\sum_{j\in J}\mathbb E[a_jD_j(s_0)]
                               +O_{\delta}(\sqrt\tau).
$$
对小立方体 $C\subset J$ 的常权 $\bar a_C$，在 $e_j$ 未必已知。将整个磁窗 $\Phi_R(\mathbf1_C)$ 作为一个读数，在该立方体末面条件化。用[整段时钟](../discovery/tilt/clock.md#伴随估计)于从 $s_0$ 起的 $B\Phi_R(\mathbf1_C)$，其二阶范数由 (2) 有界。故
$$
        \mathbb E[B\Phi_R((P_ha)\mathbf1_J)]
          =\frac{\sqrt2}n\sum_{j\in J}\mathbb E[(P_ha)_jD_j(s_0)]
                               +O_{\delta,h}(\sqrt\tau).
$$
此处立方体数对固定 $h$ 有界。两式相减，每个 $C$ 上 $\sum_{j\in C}d_j=0$，用 (3) 第二式得上界 $C_\delta h+O_{\delta,h}(\sqrt\tau)$。先送 $R\to\infty$，再送 $h\downarrow0$，最后送 $\delta\downarrow0$ 即证明二阶情形。由 (2) 和插值得到 (1) 及乘积版本。

## 取极限时保留全部随机权

在每个固定网格上，权的所有小格均值都是报告函数。整段时钟的最大相关平方至多 $\tau$，故与任意有限组确定磁窗的联合极限是乘积律。这也可对所有有限网格同时使用。确定的小格磁窗由光滑逼近和核的一致可积性取极限。固定网格时随机窗的粗化版本是小格均值和小格磁窗的双线性和。最后送网格宽度趋零，用 (1)，在高斯一侧用 $P_h a_\infty\to a_\infty$ 在盒内 $L^2$ 收敛和 $G$ 的局部可积性。所有固定阶矩由 (2) 一起收敛。
