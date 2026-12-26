# 全图记录下的零场单调传递

**条件推导，待复核。** 取[全图记录](volume.md#贴面反例的贯穿)的 W、单盒 (P) 失败、$X_u=X_{u,a}$、$X=X_s$ 及 $Z=X_{s+h}$。先按该文在固定有限精度的真实逐点报告后作保 $X$ 均值的铁磁降维，再独立取终图的两个样本。本页将[贴面低误传递](relay.md)与[磁体积控制](volume.md)放到同一个实验里。用分歧点上的双倍耦合，外场完全消失，而且可选择单调递增的奇读数。

## 留下分歧号

给定记录、两样本的分歧点集 $I$ 及其余点的共同号，不给 $I$ 上的符号。将这些已知变量合记为 $\mathcal E$。在 $I$ 上保留第一份的号 $\eta$，第二份对应 $-\eta$。按[两样本分歧展开](../../continuity/scalar-phase/transmission.md#共同背景和非负信号)，给定 $\mathcal E$ 的 $\eta$ 正是独立公平符号以
$$
        \exp\!\left(2\sum_{i<j\in I}
                J_{ij}|e_i\cdot e_j|r_i r_j\,\eta_i\eta_j\right)
$$
重权归一。以下称此条件律为 $Q$，记 $g_Q(i,j)=Q(\eta_i\eta_j)$。令
$$
                 D_u=X_u^{(1)}-X_u^{(2)} .
$$
给定 $\mathcal E$，$D_u$ 是只依赖该层分歧号的奇函数。按[贴面界 (2) 的鞅证明](relay.md#两头压缩)及两样本的共同边缘，
$$
       E Q D_s^2\ge c,\qquad
       E Q\sup_{s\le u\le s+h}|D_u-D_s|^2\le Ch .
$$
所以概率至少 $c'>0$ 的 $\mathcal E$ 同时满足
$$
      Q D_s^2\ge c',\qquad
      Q\sup_{s\le u\le s+h}|D_u-D_s|^2\le C' h .                  \tag{1}
$$
概率只按 $\mathcal E$ 计，不须在 FK 连通事件下偏置。

在同一实验下有
$$
 \begin{aligned}
     E\,\mathbf1_{\{i,j\in I\}}r_i r_j g_Q(i,j)
                   &= \tfrac12 E\operatorname{Cov}_\pi(x_i,x_j)
                     \le \tfrac12 E_0(s_i^1s_j^1),\\
     E Q\exp\left(t\sum_{i\in I} f_i r_i\eta_i\right)
                   &\le e^{t^2 V(f)/2}\qquad(f\ge0).
 \end{aligned}                                                    \tag{2}
$$
前式是两样本差及[标记路支配 (1)](turn.md#含代价的正测度)，后式是[活动磁窗 (1)](volume.md#取终图中的两个样本)对两份差除二。正簇质量平方和及有向平方和仍满足同文 (3)–(5)，因为给定 $\mathcal E$ 后再开 FK 边就是那里使用的同一份随机图。

## 递增的共同奇读数

固定满足 (1) 的 $\mathcal E$。令 $\mathscr A,\mathscr B$ 为内外两张格层的符号表。取 $U:L^2(\mathscr B)\to L^2(\mathscr A)$ 为条件期望，$U^*$ 是反向条件期望。记 $\rho$ 为 $U$ 限在中心化子空间的算子范数。则
$$
     \rho\ge1-C h,\quad
     U G=\rho F,\quad U^* F=\rho G,\quad
                 Q F^2=Q G^2=1,                                   \tag{3}
$$
其中 $F,G$ 可以同时取为关于各自符号表**递增且奇**的实函数。对于任取的 $s\le u\le s+h$，令 $F_u=Q[F\mid\text{该层}]$，则 $F_u$ 仍递增且奇，有
$$
      Q|F-F_u|^2\le 1-\rho^2,\qquad
      Q|F_u-G|^2\le 2(1-\rho) .
                                                                  \tag{4}
$$

首先 (1) 中的 $D_s,D_{s+h}$ 已给出 $\rho$ 的下界。二者范数有统一正下界，归一化后的平方距离至多 $Ch$ 即可。条件期望 $U,U^*$ 都保持递增性，因铁磁图边界号从负到正只会增加其余号的实场，用 FKG 即得。零场还使它们保持奇性。$UU^*$ 自伴半正定，在中心化空间中最高特征值为 $\rho^2$。递增中心化函数张成这个空间，事实上每个函数加上足够大倍的全部号之和后都递增。因此有递增中心化函数对该特征空间的投影非零。对它反复作 $\rho^{-2}UU^*$ 取极限就得到递增的非恒定最高特征函数。取奇部仍递增，且因全正、全负两表的值不同而非零。归一得 $F$，取 $G=U^* F/\rho$ 即证 (3)。内外给定中间层条件独立，因此 $Q(F_u G)=\rho$，有 $QF_u^2\ge\rho^2$。代回即得 (4)。

在这张 $Q$ 图上对每道分离带读[极端交比](terminal.md#每份铁磁图上的乘积)，同样有
$$
                   \sum_j e^{-\Delta_j/2}\le C h .                \tag{5}
$$
确实按正核的总变差收缩，在两种方向上 $U$ 和 $U^*$ 都把振幅乘以至多 $\prod_j\tanh(\Delta_j/4)$。把 $UU^*$ 用在非恒定 $F$ 上，得到 $\rho\le\prod_j\tanh(\Delta_j/4)$。这里振幅指最大值与最小值之差。故 (5) 成立。不需要事先把两个大端点都收成号。式 (3) 的函数未必有统一的上确界，在 (1) 中仍保留有界的原始差。

## 单层的一阶接收

令 $m_i=Q[F\eta_i]$，$\widehat m_i=Q[G\eta_i]$，均非负。对任意中间层 $L$，
$$
      \sum_{i\in L\cap I}m_i\ge \frac{\rho}{\|G\|_\infty},\qquad
      \sum_{i\in L\cap I}\widehat m_i\ge\frac{\rho}{\|F\|_\infty}.
                                                                  \tag{6}
$$
事实上 $G_L=Q[G\mid L]$ 是递增函数，沿一个号从负到正，增量至多 $2\|G\|_\infty$。因此 $\|G\|_\infty\sum_{i\in L\cap I}\eta_i-G_L$ 递增。对 $F$ 用 FKG，且 $Q(FG_L)=\rho$，得第一式。反向同理。

对有界的 $D_s,D_{s+h}$，还有无函数高度损失的版本。以 $B$ 表外层点集，则
$$
           \sum_{i\in L\cap I,\ j\in B\cap I}
                          g_Q(i,j)\ge c'' .
$$
确实 (1) 使 $Q[D_s D_{s+h}]\ge c'''>0$，故 $Q|Q[D_{s+h}\mid L]|\ge c'''/2$。若没有任何外层 FK 簇碰到 $L$，给定开闭时，所有外层号同时反向保持概率且不改 $L$ 的角。故 $Q|Q[D_{s+h}\mid L]|$ 至多二乘出现跨簇的概率。用并界及 $g_Q$ 是连接概率即得。

以上在同一份分歧环境中有无场、正号、全部带同时低误差和真实磁规模的矩界。环境的边不再是完整的三维临界耦合，且不能预先指定 $I,e_i,r_i$。仍需将 (6) 一类的单格接收量提高到自然半径上的磁体积。
