# 填满观测的球内，低能量层的二阶算子展开

**研究推导，待复核。** 固定三维自由 XY 在 $\beta_\chi$ 的一个非高斯共形候选，$1<2\Delta<3/2$，假设[标准柱曲率](../../os/vector/twist.md)一致有界及有界径向谱带有限维。记
$$
          \beta=3-2\Delta,\qquad \alpha=\beta/2>\Delta .
$$
以下在任意二阶测试的算子范数中给出预测的首项。报告可以填满两个端点间的全部区域。与[空环的估计](lift.md)相比，这里还允许真实外端紧贴弱报告。

## 结论

在[内外报告表](rim.md#设置)中，
$$
         \mathscr W=\sigma\left(\Phi|_{B_1^c},W\right),\qquad
           W_i=\Phi(h_i)+\xi_i .
$$
$\xi$ 为独立标准高斯，$h_i$ 支在半径 $d$ 球内，上界 $C d^{-3/2}$，半径 $d$ 球的交叠数一致有界，$0<d\le1/100$。定义 $\Pi F=\mathbb E[F\mid\mathscr W]$。令 $F$ 为单位球内真磁场的二阶读数，允许另有私有噪声，$F_s=\mathscr D_s F$ 是其支在 $B_s$ 的归一伸缩，$0<s<1/8$。按反射将 $F$ 送至径向空间时先平均私有噪声。对正能量 $\lambda\le\alpha$ 的本征正交基 $e_{\lambda,j}$，记
$$
           p_{\lambda,j}(F)=\langle e_{\lambda,j}, [F]\rangle .
$$
则存在只依赖该表的 $B_{\lambda,j}\in L^2(\mathscr W)$，$\lambda<\alpha$，范数有与 $d$ 无关的共同上界，使
$$
 \boxed{\quad
     \left\|\Pi F_s-\mathbb EF-
       \sum_{0<\lambda<\alpha,j}s^\lambda p_{\lambda,j}(F) B_{\lambda,j}
           \right\|_2
       \le C s^\alpha \left(1+\mathbf1_{\{\alpha\in\mathrm{Spec}\}}
                                 |\log s|\right)\|F\|_2 .
        \quad}                                                     \tag{1}
$$
若 $\alpha$ 层的投影为零，可删去对数。特别地由[磁层单纯性](../stress/fusion.md#只假定共形子列时)，$\lambda=\Delta$ 恰有两枚实坐标。因此中心化后 $\|\Pi F_s\|_2\le C s^\Delta\|F\|_2$，再扣掉这两项有严格幂次改善。这个界允许测试极稀有，但要在看到 $\mathscr W$ 的赋值前指定。

## 先消去整个低带

设 $[F]$ 投影到 $[0,\alpha]$ 为零，以下证
$$
                     \|\Pi F_s\|_2\le C s^\alpha\|F\|_2 .          \tag{2}
$$

先取有界 $F$。有界且低带投影为零的测试在相应二阶空间中稠密，只须对普通截断的有限个投影误差，用固定的一组有界测试作线性修正。这组测试存在，因为低带有限维且有界读数的径向像稠密。可假设 $d\le s$，否则按[高斯分片](gap.md#可以在外侧报告上继续细分)将整表换为更细的表，原报告是其投影。此步暂令 $F$ 的私有噪声独立于报告。

按[外侧细分](rim.md#设置)只将中心半径至少 $1/2$ 的报告再细分到 $b\downarrow0$。记 $\mathscr V$ 为真外部连同细分的外侧，$I$ 为剩余的内侧。给定 $\mathscr V$，内侧报告相对标准高斯 $\gamma$ 的密度及带测试分子是
$$
    h(y)=\mathbb E[k_m(y)\mid\mathscr V],\qquad
    N(y)=\mathbb E[F_s k_m(y)\mid\mathscr V],\qquad
    k_m(y)=e^{y\cdot m-|m|^2/2},\qquad m_i=\Phi(h_i)\quad(i\in I).
$$
预测值为 $N/h$。对任一分子 $Q$，
$$
  \left\| Q/h\right\|_{L^2(h\,d\gamma)}
      \le \left(\int h^{-2}d\gamma\right)^{1/4}\|Q\|_{4,\gamma}
      \le K_0^{1/2}\|Q\|_{4,\gamma} .                              \tag{3}
$$
$K_0$ 是内侧全部精度放大八倍的条件密度二阶矩。末步由[反超收缩](channel.md#从一份表再加噪)得 $\|h\|_{-2,\gamma}\ge K_0^{-1}$。

将 $N$ 按出现的最近标签分组。记 $N_{\ge r}$ 为只用 $I$ 中中心半径至少 $r$ 的坐标写成的分子，其它坐标在 $\gamma$ 下积分掉。取二进 $r$，从 $1/4$ 降至 $r_*\in[Ls,2Ls)$，$L$ 为足够大的固定常数。$s$ 较大而无法作此选择时，(2) 用普通投影即足够。分解为
$$
       N=\mathbb E[F_s\mid\mathscr V]
            +\sum_{r_*\le r\le1/4}(N_{\ge r}-N_{\ge 2r})
            +(N-N_{\ge r_*}) .
$$
每一差在相应壳 $[r,2r)$ 上无常数项，最内差所用壳为 $[0,r_*)$。

## 每一壳上的两个因子

对 $Q_r=N_{\ge r}-N_{\ge 2r}$，在两个分子中均可把 $F_s$ 换作
$$
           G_r=\mathbb E[F_s\mid\Phi|_{B_{r/2}^c}] .
$$
因全部保留的报告和 $\mathscr V$ 只读这个外部和独立噪声。取 $\sigma>\alpha$ 使 $[F]$ 在 $[0,\sigma)$ 上仍为零。按[球间径向配对](../stress/radial.md)，测试外部全部二阶函数，得到
$$
              \|G_r\|_2\le (2s/r)^\sigma\|F\|_2 .                 \tag{4}
$$
最内差改取 $G=F_s$，以下相应取 $r=r_*$，(4) 允许乘依赖 $L$ 的常数。常数项 $\mathbb E[F_s\mid\mathscr V]$ 用 $r=1/2$ 的 $G_r$ 条件平均。

另一方面，把本壳信号振幅乘 $\sqrt{3}\,r^{-\alpha}$，其余保留坐标的振幅乘 $\sqrt3$，以 $m'$ 表示放大信号。记
$$
              N'=\mathbb E[G_r k_{m'}\mid\mathscr V] .
$$
相应原差 $Q_r$ 可从 $N'$ 先扣去本壳常数项，再仅对本壳作相关系数 $r^\alpha$ 的高斯平均，最后对所有保留坐标作相关系数 $1/\sqrt3$ 的高斯平均。这由 $T_\rho k_m=k_{\rho m}$ 逐坐标成立。前一步对 Hermite 展开至少有一次非零次数，后一步用高斯超收缩，故
$$
          \|Q_r\|_{4,\gamma}
             \le r^\alpha \|N'\|_{2,\gamma}
             \le r^\alpha K_r^{1/4}
                               \mathbb E[|G_r|^2\mid\mathscr V]^{1/2}.
                                                                    \tag{5}
$$
末步将分子平方，对两份条件独立样本的因子 $G_r\widetilde G_r$ 与 $\exp\langle m',\widetilde m'\rangle$ 用 Cauchy。$K_r$ 是本壳精度乘 $6r^{-\beta}$、其余保留坐标乘 $6$ 的条件密度二阶矩。最内差完全相同。

令 $H_r=K_0^{1/2}K_r^{1/4}$。由[内端平方倾斜 (1)](rim.md#设置)，每个固定 $p\ge1$ 都有
$$
    \limsup_{b\downarrow0}\mathbb E[|G_r|^2 H_r^p]
       \le\limsup_{b\downarrow0}\mathbb E[|F_s|^2 H_r^p]
       \le C_p\|F\|_2^2 .
$$
首步是条件 Jensen，给定 $B_{r/2}$ 外的真磁场再给 $\mathscr V$ 中的私有噪声不改变 $G_r$。取 $\theta>0$ 使 $\tau=\sigma(1-\theta)>\alpha$。合并 (3)–(5)，在最后一步以 $p=2/\theta$ 与 (4) 插值，得
$$
         \limsup_{b\downarrow0}\|(Q_r/h)(W_I)\|_2
              \le C r^\alpha (s/r)^\tau\|F\|_2 .
$$
常数项用 (3)、(4) 及同一加权估计有 $C s^\tau\|F\|_2$。先固定 $s$，壳数有限。因 $\tau>\alpha$，求和至 $r_*$ 得 (2)，投影回原表不增范数。

## 恢复有限带

对每个 $0<\lambda\le\alpha$ 的基向量取有界 $P_{\lambda,j}$，使其 $[0,\alpha]$ 带投影恰为该向量。记 $P=P_{\lambda,j}$，
$$
              B(a)=a^{-\lambda}\Pi\mathscr D_a P .
$$
对 $1/2\le u\le1$，$u^{-\lambda}\mathscr D_u P-P$ 的低带投影全零，普通二阶范数一致有界。由 (2)
$$
                 \|B(ua)-B(a)\|_2\le C a^{\alpha-\lambda}.
$$
若 $\lambda<\alpha$，按相邻二进尺度求和得到 $B_{\lambda,j}=\lim_{a\downarrow0}B(a)$，误差至多 $C a^{\alpha-\lambda}$。改变准备 $P$ 时用 (2) 同样说明极限不变。若 $\lambda=\alpha$，求和给 $C(1+|\log a|)$。从 $F$ 中扣去常数和各准备后用 (2)，即得 (1)。对可数增加的报告表，若同一个常数组适用于各有限投影，则以投影收敛及上述统一逼近误差即可恢复完整表。例如对有界振幅的空间白噪声报告，先取嵌套的二进格胞常数投影即可。

## 高低表可以共用噪声

最后允许 $F_s$ 还读一份高精度噪声 $\zeta$。设 $(\xi,\zeta)$ 联合高斯，各自标准，独立于整个真场，相关矩阵的算子范数
$$
                  \|\mathbb E\,\xi\zeta^*\|_{\rm op}\le C s^\alpha .
$$
例如 $d\le s$ 时，高表按精度 $O(d^\beta)$ 降幅即满足。径向系数仍按先平均 $\zeta$ 计算。(1) 保持原样，不需要额外的窗数上界。

事实上 $F_s^0=\mathbb E[F_s\mid\Phi]$ 已可用 (1)。对 $F_s-F_s^0$，将预测端暂时扩大到**全部真磁场**和报告噪声 $\xi$。给定真磁场时，剩下的测试在 $\zeta$ 中中心化。将相关矩阵作奇异值分解后，每个非零 Hermite 次数至少付一次相关系数。因此
$$
 \|\Pi(F_s-F_s^0)\|_2
      \le \|\mathbb E[F_s-F_s^0\mid\Phi,\xi]\|_2
      \le C s^\alpha\|F_s-F_s^0\|_2 .
$$
该论证只用于未扣除任何近报告的整体投影。若需在已经给定高精度历史后再传递，这个噪声独立性一般不再成立。本页也没有给出隔开许多自然胞后预测差的额外衰减。
