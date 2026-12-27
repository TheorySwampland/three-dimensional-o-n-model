# 用无横轴的辅助点检验磁极点

**研究推导，待复核。** 三维零场最近邻单位球面，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)取原温度的周期热力学极限，设 W 并有一列 $1<\rho<3/2$ 的可积二荷纪录。对[正秩一增边](../arrival/polemode.md)只放大 $k=N-1$ 根轴，用额外的 $k$ 分量球面自旋承载放大后的磁窗。这样[指数边消去](factor.md#后验)以后，整份磁窗都在没有横轴的一侧。另一侧却须知道它的长度。

## 有限图上的必要条件

有一列[平移平方后验 (2)](factor.md#后验)，记为 $\pi$，$k=N-1\ge2$。格点分为原点集和新增的辅助点集 $A$，$m=|A|\to\infty$。允许的边只有原周期最近邻边与从 $A$ 到原点集的边。仍有横轴的点集 $D$ 在原点集内。写 $B=D^c$，故 $A\subset B$。每点的 $k$ 维向量为 $X_i$，$i\in D$ 时另有实横轴 $z_i$，总平方长度为一。存在 $\delta\downarrow0$、非负权 $H_i$ 及实常数 $b$，使
$$
  Z=\sqrt{k\delta/m}\sum_{a\in A} X_a,\qquad
  S=\sum_{i\in D} H_i z_i^2,\qquad \sum_i H_i^2\to0
$$
满足所有固定阶的矩收敛及
$$
    \boxed{\qquad
       Z\Longrightarrow\mathcal N(0,I_k),\qquad
           \|N S+|Z|^2-b\|_{L^p(\pi)}\longrightarrow0
                           \quad(1\le p<\infty).
           \qquad}                                                  \tag{1}
$$
可同时保留有限组非负空间轮廓给出的 $H$，各用自己的常数 $b$。在每份 $\pi$ 上 (3) 的[严格符号](factor.md#后验)可取 $\chi=|Z|^2$。

所有跨过 $D,B$ 的边只剩有限个
$$
   1+\ell_e z_i+\lambda_e X_i\cdot X_j,\qquad
   \ell_e^2+\lambda_e^2=1,\quad \lambda_e>0
                  \quad(i\in D,\ j\in B).
$$
下文用 $e$ 枚举这些因子，允许同一对点重复。置
$$
   \omega_i=X_i/|X_i|,\qquad
   r_e=\frac{\lambda_e\sqrt{1-z_i^2}}{1+\ell_e z_i},\qquad
   c_{ij}(z)=\mathbb E_\pi[\omega_i\cdot\omega_j\mid z].
$$
有 $0\le r_e\le1$，由 $(1+\ell_e z_i)^2-\lambda_e^2(1-z_i^2)=(z_i+\ell_e)^2$。记 $I_\pi(D;B)$ 为两侧全体变量间的互信息。则
$$
  \boxed{\qquad
       \infty\ \longleftarrow\ I_\pi(D;B)
          \ \le\ \sum_{e=ij}\mathbb E_\pi[r_e\,c_{ij}(z)] .
       \qquad}                                                      \tag{2}
$$
也有 $I_\pi(D;B)\le M\log(k+1)$，$M$ 是跨边因子的总个数。特别不能只用有限个因子连接两侧。这里求和的是按报告选出的实际边，不按给定半径后的均值替代 $r_e$。

## 只放大未测块

先用原 $N$ 分量图，写单位自旋为 $(X_i,z_i)$。沿[磁极点的选窗](../arrival/polemode.md#固定增边参数)取 $\sum l_i s_i$ 使单轴方差为一，$l_i\ge0$。先固定 $\tau=1-\delta\in(0,1)$，只给前 $k$ 轴加
$$
                         \exp\{\tau |X(l)|^2/2\}.
$$
在每份有限图上可用一张二部图逼近。加 $m$ 个独立均匀 $k$ 分量球面点，令 $P=\sqrt{k/m}\sum_{a\in A}X_a$，加作用 $\sqrt\tau P\cdot X(l)$。固定原图，先送 $m\to\infty$。中心极限定理给标准高斯辅助向量，指数及多项式积分也收敛，因为各点有界，$P$ 有一致的各方向高斯矩母函数上界，且此时原图的 $X(l)$ 有界。于是原图上的极限正是所写倾斜，给定原图，$P$ 的条件律为 $\sqrt\tau X(l)+\xi$，$\xi$ 独立标准高斯。这只用于构造足够大的有限 $m$。本页没有假设每点新增总边强有界，原格点接到全部辅助点的强度和可能随 $m$ 增长。

固定 $\tau$ 后按原模型的体积、格距取限。指数矩的支配用[固定增边参数的高斯界](../arrival/polemode.md#固定增边参数)，因只取前 $k$ 轴，沿用全 $N$ 轴的上界即可。取非负非零光滑紧支轮廓 $h$，用该页的 $c_h>0$ 和
$$
                     H_i=\frac{\delta h(i/R)}{c_h R^3 b_R}.
$$
可积纪录使 $\sum H_i^2\to0$。普通磁场的投影中只有前 $k$ 轴的主模被放大 $\delta^{-1/2}$，余下各项仍有全部固定阶矩界。按[逼近磁极点](../arrival/polemode.md#逼近磁极点)取 $T=e_N e_N^\top-I_N/N$，再送 $\delta\downarrow0$，有
$$
     \sqrt\delta P\Longrightarrow \mathcal N(0,I_k),\qquad
     N\sum_i H_i(z_i^2-1/N)+|\sqrt\delta P|^2\longrightarrow0
                                                        \quad(L^p).
                                                                    \tag{3}
$$
确实 $\sqrt\delta P$ 与 $\sqrt\delta X(l)$ 之差趋零，$T$ 限制在前 $k$ 轴是 $-I_k/N$。取对角列，得到有限二部增边图上的 (3)。

## 逐份保持磁方差

对每张增边图作[平移平方报告](factor.md#后验)，取 $\chi=|Z|^2$。每份后验仍有 $O(k)$ 对称性，因而 $\pi Z_1^2$ 固定在先验值。由[实锥下的混合矩](../skew/mixed.md#给定报告后的结论)，
$$
          0\le\Delta_\pi=(\pi Z_1^2)^2-\pi Z_1^4/3,\qquad
                      \mathbb E\Delta_\pi\longrightarrow0 .
$$
后式直接用 (3) 的二阶、四阶矩。由实根分解，取 $\pi Z_1^2\to1,\ \Delta_\pi\to0$ 的确定后验列，$Z_1$ 的所有固定阶矩均收敛到标准正态的矩。对称性给出 $Z$ 的相应结论。按 (3) 的 $L^p$ 误差条件期望再同时选择，可保留其全部固定阶收敛。$B$ 内已知的 $z_i^2$ 贡献常数，移入 $b$。辅助点从初图起就没有横轴，故其 $X_a$ 没有重取单位的变化，得 (1)。这里无需把未测块的条件核当成原图条件核。

## 跨边的信息

按 (1)，只用 $B$ 内的 $|Z|^2$ 和只用 $D$ 内的 $b-N S$，两者在概率上之差趋零，且有共同的非原子极限。对任意整数 $l$，用该极限的 $l$ 等概率分割同时量化两份变量。所得标签趋于同一个均匀标号，有限表的互信息趋于 $\log l$，故数据处理给 (2) 的发散部分。

另一方向是有限图恒等比较。把每个跨边因子拆成
$$
            (1+\ell_e z_i)(1+r_e\,\omega_i\cdot\omega_j).
$$
只删去第二括号，设归一后的律为 $\rho_D\otimes\rho_B$。给定横色后，两侧的角互作用都是方向内积的非负系数函数。由球矩配对，每个跨边内积的乘积都有非负积分。故补回全部第二括号时的配分比至少一，且 $c_{ij}(z)\ge0$。于是
$$
   I_\pi(D;B)
       \le \operatorname{Ent}(\pi\mid\rho_D\otimes\rho_B)
       \le \mathbb E_\pi\sum_e\log(1+r_e\,\omega_i\cdot\omega_j)
       \le \sum_e\mathbb E_\pi[r_e c_{ij}(z)].
$$
另一个界来自第二括号作为两侧函数和的秩至多 $k+1$。总密度相对两侧自身边缘的乘积仍有秩至多 $(k+1)^M$，因为换分母只乘两份单侧函数。具体地，对任意有限分割，联合概率矩阵的秩也至多此数。按两侧边缘概率的平方根归一后是条件期望矩阵，算子范数至多一，故平方和至多 $(k+1)^M$。对联合密度用对数凹性给互信息至多 $M\log(k+1)$，再取有限分割上确界即可。

(2) 给出的必要发散尚未与[单条边的指数矩](incidence.md#一条边上的总强度)冲突。即使原图总强度有界，跨边数仍可能随图列增长。
