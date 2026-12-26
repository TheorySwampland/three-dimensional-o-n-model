# 增长剂量的中面真角与自适应读数

三维 $\beta_\chi$ 自由 XY，假定[非零全格距磁极限](../normalization.md)。在标准柱曲率无界的反设下，取[增长纪录](record.md#临界数量与曲率增速的相容性) $R$，$T=\mathcal T_R\to\infty$，$T=R^{\sigma+o(1)}$。仍记 $J$ 为真中面，
$H=T^{-1/2}\mathbb E[F\mid J]$。以下为研究推导，待复核。

## 随机取样

存在固定 $\gamma,\eta>0$。取 $N=n_0^2$，令
$$
                    u=N a_R^2\asymp T^\gamma .
$$
在 $J$ 上分 $n_0\times n_0$ 个格方块，边长同阶于 $l=R/n_0$。预先选一批两两不相邻的格方块，包括角邻接也不允许，选择可用独立随机数。在这些方块各自独立均匀取一个格点，给出方块选择、取点位置和每点完整真角，记报告为 $\mathcal R$。对原柱实际角零和共同转角 $\alpha$ 的真实记录有
$$
 \boxed{\qquad
 \|\mathcal L_\alpha(\mathcal R)-\mathcal L_0(\mathcal R)\|_{\rm TV}
       \le C |\alpha| T^{(1-\eta)/2}+C e^{-R^\eta},
 \qquad
       \|\mathbb E[H\mid\mathcal R]\|_2^2\le C T^{-\eta}.
       \qquad}                                                       \tag{1}
$$
选择的方块数可以达到 $c N$。因此在给出比磁窗取样尺度多一个 $T$ 的正幂的真角后，中面似然整条路径的条件律仍依概率弱收敛至[无条件正态试验](orbit.md)。这里要求随机位置，不要求对任意固定位置都有同样结果。

**证明。** 固定选用的格方块。它们满足[随机平面取点](scattered.md)的计数，允许把全部 $n_0\times n_0$ 中的一部分方块去掉。原证明只用总数至多 $N$、上盖 (2) 以及互异保留点对整面均匀平均的支配；也可以按原编号保留空块位置，邻块项的确定核上界不必实现。取 [小方差输入](harmonic.md#小方差输入)中的
$$
        w=l^{-q/2+\sigma(1-\delta)/2+\epsilon/4},
        \qquad \lambda=l^{-q+\sigma(1-\delta)+\epsilon},
        \quad q=2\Delta .
$$
由[增长纪录的局部上界](record.md#临界数量与曲率增速的相容性)，$\epsilon>0$ 固定充分小即可。后取 $\gamma$ 足够小，使 $u$ 在[重叠估计 (1)](scattered.md#点表与结论)的范围内。下文 $C,A$ 均与取点数及 $T$ 无关，$A$ 可在有限步中增大。

用 $A_0=(\lambda I+W)\otimes I_2$ 为匹配信号矩阵，$W=c_1^2G$，由[式 (3)](harmonic.md#小方差输入)前的讨论 $A_0\succeq0$。取 $3\le t\le4$，在[对角重叠 (4)](harmonic.md#旋转不变的高斯重叠)中用 $b=t/(1+t\lambda)$，先对位置表取平均再用 Jensen，得到
$$
   \mathbb E_S B(t)
      \le b^2 \mathbb E_S\operatorname{Tr}W^2+C u^A T^{1-\delta}.
                                                                    \tag{2}
$$
这里 $B(t)$ 是精度 $t$ 的高斯输出对独立方差 $1+t\lambda$ 的二阶密度矩的对数。以下在实坐标矩阵中出现 $\operatorname{Tr}[(W\otimes I_2)^2]=2\operatorname{Tr}W^2$，与 (2) 的系数一致。

说明[对角扣除](diagonal.md)在此处的使用。其双抽样恒等比较 (2) 不需小范数，该文标量下界
$$
 g_a(x)\ge (x-a)^2/(2(1+a)^2)-C[a^2(x-a)^2+(x-a)^4]
$$
对每个 $x\ge0,0\le a\le1$ 仍成立，因为 $g_a$ 非负，$x$ 大时右端非正。在该比较中先对 $S$ 取平均，式 (2) 给出的首项消去。再估算 $E=\mathbb E UU^{\mathsf T}-A_0$ 的费用。由[协方差误差 (3)](harmonic.md#小方差输入)，
$$
       |E_{ia,jb}|\le C(m_i m_j+e^{-R^{c_2}}),\qquad
        \sum_i m_i^2\le C u T^{1-\delta}.
$$
对角扣除中乘 $E$ 的矩阵是 $W\otimes I_2$ 的函数，零点值为零，且在允许的谱区间上有一致的一二阶导数上界，因分母只含 $I+t A_0$ 和 $I+2t A_0$ 的幂。线性项用 $W$ 行和 $O(u)$；除去线性项以后的 Hilbert–Schmidt 范数至多 $C\sqrt{\operatorname{Tr}W^4}\le C u^2$，后一步来自[四步估计 (2)](scattered.md#点数与核)。故 $H_E\le C u^A T^{1-\delta}$。四阶迹本身至多 $C u^4$。$D(4)$ 在此至多为 $R$ 的固定幂，因输入有多项式半径的截断且 $A_0\succeq0$。得到
$$
       \mathbb E_S D(3)\le C u^A T^{1-\delta}
                                +C\lambda^2\mathbb E_S\operatorname{Tr}G^2 .
$$
这里 $D$ 是相对**全匹配高斯**的熵。最后一项按[增长纪录的余项](record.md#临界数量与曲率增速的相容性)估算。因 $N=R^{q+O(\gamma)+o(1)}$，
$$
     T^{-1}\lambda^2\operatorname{Tr}G^2
       \le R^{q(2q-3)+\sigma(1-q)+O(\epsilon+\gamma)+o(1)} .
$$
常数对 $0<\gamma<\gamma_0$ 一致。选 $\epsilon,\gamma$ 充分小，上界为 $R$ 的固定负幂。

[旋转信息](rotation.md)再付至多 $C(1+u)^2$，故可选固定 $\gamma>0$ 使角近似律的平均 Fisher 信息至多 $C T^{1-\eta_0}$，$\eta_0>0$。由[共同角差商](table.md#中面得分本身)即得 (1)，方块选择和位置都在报告内，导数及总变差按实际选择律积分。路径结论如[增长纪录](record.md#结论)。

## 可自适应选择的任意单点读数

现在不给取样表，考虑另一种试验。每一步 $k$ 可依前面所有报告及独立随机数选任意可测函数
$F_{k,i}:\mathbb S^1\to\mathbb R^{d_k}$，$i\in J$。读出
$$
        Z_k=\frac1{|J|a_R}\sum_{i\in J}F_{k,i}(s_i)+\xi_k,
$$
其中 $\xi_k$ 是新的标准高斯向量。允许任意有限的维数、步数和停时，令 $\mathcal Z$ 包括策略随机数和所有输出。只在实际零角律要求
$$
            \mathbb E\sum_k\frac1{|J|}
                     \sum_{i\in J}|F_{k,i}(s_i)|^2\le L_0.          \tag{3}
$$
不需在所有输入上取上确界。则
$$
 \boxed{\quad
     \mathbb E|\mathbb E[H\mid\mathcal Z]|
            \le C\left(T^{-\eta/2}+(L_0/u)^{1/4}\right).
       \quad}                                                        \tag{4}
$$
特别地，$L_0=o(T^\gamma)$ 时，全部这些联合报告也不能检出中面似然路径，得分的预测二阶矩趋零。可使用高次谐波和与微观位置相关的任意读数。允许依历史选窗，不能在收集这些读数前另行给出依赖中面的一份资料。

为证，给每个格方块 $B$ 独立抽一次公平号，选用恰好本块为正、所有相邻块都为负的方块。选用指示 $I_B$ 的概率 $\pi_B$ 一致有正下界，指示之间只有有限距离依赖。各方块内部预先独立抽一点 $i_B$，只给出选用块的点。给定任意自旋表和确定函数表，用
$$
       \widehat V=\frac1{|J|a_R}
                \sum_B\frac{I_B}{\pi_B}|B| F_{i_B}(s_{i_B})
$$
估计 $V=(|J|a_R)^{-1}\sum_i F_i(s_i)$，则
$$
          \mathbb E_{\rm 表} \widehat V=V,\qquad
          \mathbb E_{\rm 表}|\widehat V-V|^2
             \le \frac C{u|J|}\sum_i |F_i(s_i)|^2 .
$$
确实每个方块只与固定个数的方块可能相关，用二阶矩控制每对协方差，再用 $\max|B|\le C |J|/N$。

在同一张表上定义模拟试验，每步用迄今已模拟的历史选函数，以 $\widehat V$ 作新的高斯均值。比较两种试验的联合律时，保留自旋和抽样表。真实试验的历史与抽样表独立，所以沿真实历史在同一函数上用上式，按序求条件高斯相对熵得
$$
              D(\text{真实联合律}\Vert\text{模拟联合律})
                                  \le C L_0/u.
$$
特别地在有界策略下可以直接加和，(3) 下用非负项或先停下再取极限。给定抽样报告，模拟输出已与其余真实角独立，故在该试验下对 $H$ 的预测一阶绝对矩至多 $C T^{-\eta/2}$。用真实预测的符号作检验，比较两种试验，Cauchy 及 $H$ 在两者下的二阶矩一，使差至多为常数乘总变差平方根。由 Pinsker 得 (4)。一致四阶矩给二阶预测收敛。对任一有界连续路径泛函，只用模拟试验下 (1) 后的条件正态结论及总变差即可。

例如若无界曲率的反设下，能以满足 $L_0\le T^{\gamma/2}$ 的试验在这些增长纪录上与 $H$ 保留固定的二阶预测，则产生矛盾。尚未证明这样的读数存在。试验允许非线性的单点输入，但同一步不对多个真实自旋取任意联合函数。
