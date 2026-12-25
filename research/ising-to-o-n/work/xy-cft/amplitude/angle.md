# 小端角试验可赠送整柱的纵分量

**研究推导，待复核。** 沿用[两枚端点角](../charge/report.md)的有限柱和记号，改记单点坐标 $X_i=\cos\theta_i$，$Y_i=\sin\theta_i$，端号为 $A,B$。两端场为 $u,v$，$h=u+v$。两端都取零角时记 $m_i=\langle X_i\rangle_h$。取 $0<\alpha<\pi/2$，两端角为 $A\alpha,B\alpha$，端号先验独立等概，与内自旋共同归一。令 $T$ 为固定端角曲率，$D$ 为观测点集。

下述估计对 $\Delta=3/4$ 也可使用。代价是高斯报告要先取一个低秩投影，或对读数窗口加一致上界。可以同时保留包括端部在内的**整柱纵向自旋**，因而也保留了每点的平方振幅。保留这些资料时，端号的后验仍渐近等于两个同号的均匀混合。

## 一个有序耦合

记 $P_+,P_-$ 为两端同号时的两套内自旋律。它们由 $Y\mapsto-Y$ 互换。存在一个耦合满足
$$
       X^+=X^-,\qquad Y^+\ge Y^-\quad\text{逐点},\qquad
       \mathbb E|Y_i^+-Y_i^-|=2\sin\alpha\,m_i .                     \tag{1}
$$
确实，先抽同律的全部 $X$。置 $w_i=\sqrt{1-X_i^2}$。给定 $X$，剩余 $Y_i=w_i\sigma_i$，两份符号分别为边强 $J_{ij}w_iw_j$、外场 $\pm\sin\alpha\, h_i w_i$ 的铁磁 Ising。故可单调耦合。最后一个等式来自共同转角。也可给端部加权后的整份试验直接构造。给定 $X$，端号本身是这张 Ising 图内两枚额外的自由符号，分别以耦合 $\sin\alpha\,u_i w_i$ 和 $\sin\alpha\,v_i w_i$ 接到 $i$。纵场因子 $\exp(\cos\alpha\sum h_iX_i)$ 与端号无关。

## 低秩报告与自适应读数

设 $\mathcal R$ 中首先给出全部 $X$，再给出
$$
             Z=\sqrt{t/X_R}\,P Y_D+\xi ,
$$
其中 $\xi$ 为独立标准高斯，$P$ 为确定矩阵。纵分量的任意带噪读数都可由 $\mathcal R$ 模拟。设 $\pi_*=(\delta_{++}+\delta_{--})/2$。则
$$
 \boxed{\quad
 \mathbb E\|\mathcal L(A,B\mid\mathcal R)-\pi_*\|_{\rm TV}
      \le e^{-(1-\cos(2\alpha))T}
         +C\sin\alpha\sqrt{t/X_R}\sum_{i\in D}m_i\|P e_i\|_2 .
       \quad}                                                       \tag{2}
$$
事实上，异号事件由[全角代价](../../walsh/finite/opposite.md#两端全角范围)控制。给定同号后两号等概，平均后验总变差等于两套报告律之间总变差的一半。用 (1) 耦合，再对高斯平移用总变差不超过均值差二范数的一半，得 (2)。去掉异号条件时按其后验概率作凸组合，平均恰付先验异号概率。

允许根据全部 $X$ 和此前读数依次决定 $P$ 的各行。若每份历史中第 $i$ 列二范数至多为确定数 $l_i$，则 (2) 中换成 $l_i$ 仍成立。确实先固定耦合的两套真输入，用相同历史计算两份下一步均值的差。相对熵链式法则给两套观测律的相对熵至多
$$
           \frac t{2X_R}\left(\sum_i l_i |Y_i^+-Y_i^-|\right)^2 .
$$
先用 Pinsker 再平均，用 (1) 即得。允许在有限步中停下，其余行补零。固定 $X$ 给定时使用的是同一个策略，并不要求两套试验在实际历史上选出相同系数。

设[一臂幂次增益](../charge/soft.md)及 $X_R\asymp R^3 a_R^2$ 成立，固定比例下 $a_r\asymp a_R$。沿无界曲率纪录，$D$ 离两端至少 $cR$，则 $m_i\le C_c a_R T^\theta$。取
$$
   0<\rho<\delta/2,\qquad \delta=1-2\theta,\qquad
   \alpha=T^{-1/2+\rho}.
$$
对任意确定的 $P$，用 $|D|\le CR^3$ 及 Cauchy–Schwarz，(2) 给出
$$
 \mathbb E\|\mathcal L(A,B\mid\mathcal R)-\pi_*\|_{\rm TV}
       \le C\sqrt t\,\|P\|_{\rm HS}T^{\rho-\delta/2}
                      +e^{-c' T^{2\rho}} .                          \tag{3}
$$
因此任意 $k$ 维正交投影，只须 $tk=o(T^{\delta-2\rho})$。自适应时换成 $\|l\|_2$。例如每次可观察由先前资料选择、每项绝对值至多 $C R^{-3/2}$ 的任意有号磁窗，$k$ 次的 $\|l\|_2$ 至多 $C'\sqrt k$。允许把全部观测集中于任一预定 $s$ 点子集，用 $s$ 代替 $|D|$ 后，右侧第一项还可多乘 $(s/R^3)^{1/2}$。

## 带有完整纵向资料的分隔

若 $D$ 包含一张完整截面，给出 $Y_D$ 真值和 $X$ 后端号条件独立。但在 (3) 右侧趋零时，
$$
         \mathbb E\operatorname{Cov}(A,B\mid\mathcal R)\to1 .
$$
因此排除无界曲率纪录只需如下类型的反向结论。在上述有完整纵向资料的条件 Ising 试验中，若某个允许的窗口族能使端号平均条件协方差和一保持固定间隙，就得到矛盾。这里无需从任意两色符号记录去掉振幅。对比[全秩报告](../charge/report.md)，(3) 未给出附带 $X$ 的全秩结论。

还可取一份具有真实几何意义的 (1)。给定 $X$，在两端同号模型中将两端接为一个固定号，抽通常的 Ising 随机簇，内部簇共同取公平均匀号，接端簇在两份中分别取正、负号。于是 $Y_i^+-Y_i^-=2w_i\mathbf1_{i\leftrightarrow\partial}$。在端号未固定的模型中，两端相连的概率即 $\mathbb E AB\ge1-2e^{-(1-\cos(2\alpha))T}$。给定相等端号时，端号不相连的概率只能更小，因为相连时两个号必相同，不连时独立公平。这里检验相连须在额外接线之前。由此在同号试验中以趋一的概率存在端到端的横向开路，且
$$
 \mathbb E\frac{\sum_{i\in D} w_i\mathbf1_{i\leftrightarrow\partial}}
                     {R^3 a_R}
              \le C T^{\rho-\delta/2}\longrightarrow0.               \tag{4}
$$
与[双柱的合成特征标](crossing.md)不同，(4) 中的开路有每层的单点代表。还缺从有开路到中段足量加权体积的估计。
