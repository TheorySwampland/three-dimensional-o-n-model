# 由单份闭迹的损耗控制锐性

## 结论

使用[易轴响应](anisotropy.md)的 $Q_R,X_R,B_R,D_R,f,V_R,E_R,H_R$，以及同一对相距 $LR$ 的盒和其间走廊 $P_R$。本页给出单份整数流中的精确局部恒等式，并把 $\beta_\chi=\beta_m$ 归结到一个**平均**损耗上界。这个上界尚待证明。若存在中间相，则在其中几乎每个温度上，沿一列无界尺度，(7) 两边之比趋于无穷，且损耗几乎全由局部时间总量至少为 $c_\beta\log\log R$ 的闭迹产生。

记 $u_y=\langle z_y\bar z_f\rangle$，$C_{yw}=\cos(\theta_y-\theta_w)$，定义

$$
b_y=f_y u_y+\frac12\sum_{w\sim y} J_{yw}
 \operatorname{Cov}(|z_f|^2,C_{yw}),\qquad \sum_y b_y=V_R+\beta E_R          \tag{1}
$$

（最后等号取 $J_{yw}=\beta$）。由同号荷上界
$\operatorname{Cov}(|z_f|^2,C_{yw})\le u_y u_w$，
以及[沿邻边移动单位荷](sharpness/charge.md)，在固定正紧温区有 $b_y\le C u_y^2$。

## 开迹和闭迹的计重

任意有限铁磁图上，按每条有向边 $e$ 的权 $(J_e/2)^{n_e}/n_e!$ 取一份有向流。固定 $a,b$，取净出量 $a-b$，加两个外端后逐点均匀配对进入与离开箭头。所有项除以真空配分函数 $Z$，总质量 $G_{ab}$，再乘 $f_af_b$ 求和。样本中从 $a$ 到 $b$ 的指定开迹可重访原图顶点。即使 $a=b$ 也保留这两个标签。记 $N_y$ 为开迹在 $y$ 使用的接合段数，包括端点。记 $\widetilde H_y$ 为 $N_y$ 的未再归一化积分。

有

$$
\langle z_f^2\bar z_y^2\rangle\le\widetilde H_y.                              \tag{2}
$$

事实上左端恰是开迹访问 $y$ 的质量。固定总重数与 $y$ 外的无向配对，暂不在 $y$ 配对。如果两外端在 $y$ 外已相接，开迹不到 $y$，也不允许两外端同向。其余情形把从 $b$ 到 $y$ 的一段反向，即与净出量 $a+b-2y$ 的定向等权对应。对 $y$ 的配对求和为一，其他点的分母只依赖总度，见[通行点的计数](sharpness/flow.md)。在 $\beta$ 处于正紧区间、格点度有界时，反向后再用[移荷引理](sharpness/charge.md)还能得到 $\widetilde H_y\le C\langle z_f^2\bar z_y^2\rangle$，因为配对数至多为 $1+\sum_{e\ni y}k_e$（$k_e$ 含双方向），逐项消去一份箭头即可。下文只用 (2)。

在无源流上逐点均匀配对。凡以 $y$ 的一个指定接合段为起点的闭迹都可作为一个样本，按真空流的概率对它们**计重求和**。还要给闭迹附加标记。若闭迹在点 $v$ 使用 $k_v\ge1$ 个接合段，则附一参数 $t_v\in[0,1]$，初始积分权为 $(1-t_v)^{k_v-1}dt_v/(k_v-1)!$。无访问时取 $t_v=1$。写 $r_v=\sqrt{t_v}$，弱化边权 $J^t_{uv}=r_ur_vJ_{uv}$，相应真空配分函数为 $Z_t$。更确切地，记 $\Lambda_y$ 为所有非空有向闭游走 $y=x_0,\ldots,x_m=y$ 的求和测度，边权取 $\prod_{i<m} J_{x_i x_{i+1}}/2$，乘上述各点的积分权。$k_v$ 在出发序列 $x_0,\ldots,x_{m-1}$ 中计数。则带标记的闭迹质量为

$$
d\mathcal L_y=\frac{Z_t}Z\,d\Lambda_y.
$$

证明把指定闭迹从配对中取出，沿行走顺序选择有标号箭头恰消阶乘。余图在 $v$ 若有 $m_v$ 对半边，原配对分母给出

$$
\frac1{(m_v+k_v)!}
=\frac1{m_v!}\int_0^1 t_v^{m_v}\frac{(1-t_v)^{k_v-1}}{(k_v-1)!}\,dt_v.
$$

这使余图每个半边（含可能的外腿）带 $r_v$。指定接合段决定起始点，不需除以闭迹长度。所有项均非负，可逐次进行。带 $f$ 的有源样本中同样抽出一个**闭**迹时，剩余两外端还在余图，故与真空的差别恰是乘

$$
V(t)=\langle |z_{rf}|^2\rangle_{J^t}.
$$

有源样本中点 $y$ 的全部配对数等于入出总度的一半加上该点外腿数的一半。对总度用边微分，对外腿直接求和，再减去 $V_R$ 倍真空样本的对应量，刚好是 (1) 的 $b_y$。另一方面，配对数由开迹贡献 $N_y$ 和闭迹贡献组成。据此

$$
\boxed{\quad
\widetilde H_y=b_y+\int (V_R-V(t))\,d\mathcal L_y .
\quad}                                                                       \tag{3}
$$

弱化边和外腿只会降低 $V$，故第二项非负。这个公式区分了开迹上的总访问和两种系综的平均总度差。

## 闭迹的访问代价

在固定正紧温区、三维最近邻自由盒中，

$$
\int (1-t_w)\,d\mathcal L_y\le C G_{yw}^2.                                    \tag{4}
$$

若 $w=y$，直接用闭迹总质量等于无源出度的期望。若 $w\ne y$，$1-t_w$ 不超过访问指标。从 $y$ 到邻点 $x$ 的指定箭头删去后，轨道变成 $x$ 到 $y$ 的开迹，访问 $w$ 的质量为 $(\beta/2)\langle z_x z_y\bar z_w^2\rangle$，见 (2)。这至多 $(\beta/2)G_{xw}G_{yw}$，因为[拆点反向](../switch/identity.md)的条件访问概率介于零和一，二次方的平均至多一次方的平均。再用移荷引理或单步路径比较，得到 (4)。

在 $\beta\le\beta_m$，真空闭迹在自由极限几乎必然有限，见[轨道有限性](sharpness/orbit.md)。固定 $y$ 时，其根化闭迹质量在极限中不逃逸。先限根箭头数及步数，用局部收敛，再用入度指数尾和极限轨道有限性即可。给定原物理配对和所选闭迹，标记参数在各点按 $\mathrm{Beta}(m_v+1,k_v)$ 取值，故同样局部收敛。对固定有限支撑的弱化 $t$，$V(t)$ 沿自由盒趋向无限体积弱化图读数，且 $0\le V(t)\le\|f\|_1^2$。因而 (4) 和下列 (3) 的单侧版本在无限体积成立

$$
\langle z_f^2\bar z_y^2\rangle
\le b_y+\int(V_R-V(t))\,d\mathcal L_y.                                       \tag{5}
$$

这里不用预设有源开迹也有有限长度极限。

## 一个充分的平均损耗估计

设 $\ell_w=1-t_w$。有限图上沿 $r_v$ 逐坐标积分，有一致的粗界

$$
0\le V_R-V(t)\le C\sum_w \ell_w u_w^2.                                        \tag{6}
$$

事实上 $\partial_{r_w}V=2 f_w\langle z_w\bar z_{rf}\rangle_{J^t}
+\sum_{v\sim w}J_{wv}r_v\operatorname{Cov}_{J^t}(|z_{rf}|^2,C_{wv})$，
用同号荷上界、Ginibre 与邻边移荷即可。右侧采用未削弱的 $u$。

**判据。** 若在任一候选开区间 $(\beta_\chi,\beta_m)$ 内某个正 Lebesgue 测度的集合 $S$ 上、每个 $\beta\in S$ 和全部充分大的二进 $R$ 有

$$
\sum_{y\in P_R}\int(V_R-V(t))\,d\mathcal L_y
 \le C_\beta\sqrt{\log(2R)}
       \sum_{y\in P_R}\int\sum_w\ell_w u_w\sqrt{b_w}\,d\mathcal L_y,             \tag{7}
$$

则该区间不可能存在。允许充分大所需的阈值依赖 $\beta$。右端的 $u_w\sqrt{b_w}$ 是 (6) 中的上界与未弱化时局部导数的几何平均，另允许平方根对数损失。以下证明只需在[易轴响应的 (3)](anisotropy.md) 所用的纪录以及后面选出的合适尺度上有 (7)。

先估计右侧。令 $W_w=\sum_{y\in P_R}G_{yw}^2$。有 $\sup_w W_w\le C B_R$，由 Cauchy–Schwarz、分壳和位置比较即得。具体地，在 $O_L(R)$ 内用 $B_{C_L R}\lesssim_L B_R$，远处用[滑动红外界](scale.md) $G_{yw}\le C_L X_R/(R^2 |w|_\infty)$。后者还给 $u_w\le C_L R X_R/|w|_\infty$。因 $B_R\gtrsim X_R^2/R^3$，得到

$$
\begin{aligned}
\sum_w W_w u_w^2
&\le C B_R R^3 X_R^2 + C\sum_{|w|_\infty>C_LR}
            \frac{R X_R^4}{|w|_\infty^4}\\
&\le C' B_R R^3 X_R^2 .
\end{aligned}
$$

由 (1)、(4)、(5)、(7) 和 Cauchy–Schwarz，写 $q_R=1+E_R/V_R$，则

$$
\frac{H_R}{V_R}\le C_\beta\big[q_R+
      \sqrt{\log(2R)}\, B_R\sqrt{X_R q_R}\big].                               \tag{8}
$$

这里只用 $V_R\asymp R^3X_R$。若沿[易轴响应](anisotropy.md)的纪录，$E_R$ 有限且
$H_R E_R\ge c_\beta R D_R V_R^2$，则

$$
R D_R\le C_\beta \left(q_R^2+
              \sqrt{\log(2R)}\, B_R\sqrt{X_R}\,q_R^{3/2}\right).                \tag{9}
$$

## 由纪录到整个温区的矛盾

从 $S$ 中选一个 (7) 与[温度预算](anisotropy.md)同时成立的 $\beta_0$，并选 $\beta_0<\beta_1<\beta_m$，使 $S\cap[\beta_0,\beta_1]$ 仍有正测度。沿 $\beta_0$ 的纪录，$q_R\le C_{\beta_0}(\log R)^3$，$D_R\gtrsim_{\beta_0}1$，$B_R\lesssim_{\beta_0} D_R\log R$，所以 (9) 迫使

$$
X_R(\beta_0)\ge c_{\beta_0} R^2/(\log R)^{12}.
$$

因而一列 $N\to\infty$ 上 $X_{2^N}(\beta_0)/2^{2N}\ge c N^{-12}$。

写 $a_k=X_{2^k}/2^{2k}$。由[滑动红外界](scale.md)，存在统一 $C$ 使 $a_k\le C a_j$ 对 $k\ge j$ 成立；$a_k$ 随温度单调不减且在整个温区一致有界。取 $\eta=1/8$。称 $k$ 为合适尺度，若

$$
2^{\eta k} a_k\ \ge\ (2C)^{-1}\max_{0\le j\le k}2^{\eta j}a_j .
$$

在所选的 $N$ 上，对所有 $\beta\ge\beta_0$，$k\in[N/2,N]$ 中除去 $O(\log N)$ 个以外都合适。为证，置 $m_k=\min_{j\le k}a_j$，故 $m_k\le a_k\le C m_k$。若不合适，某 $j<k$ 有
$\log(m_j/m_k)\ge\log 2+\eta(k-j)\log2$。选择最靠右的坏 $k$ 及一个见证区间 $(j,k]$，去掉整个区间再从剩余者中最靠右者重复，直到穷尽。各区间不交，坏点数至多是区间总长度，而总对数下降量不超过 $\log(m_0/m_N)=O(\log N)$。这证明了断言。

合适尺度上 $X_s/X_R\lesssim(s/R)^{2-\eta}$，故 $B_R\lesssim D_R$，且[易轴响应的乘积下界](anisotropy.md)仍可用（固定的 $L$ 不变）。这里及下文 $R=2^k$。由 $a_k\ge c N^{-12}$，$D_R=a_k^2 R$ 在该段指数级增长。于是对 $\beta\in S\cap[\beta_0,\beta_1]$，(9) 中无论哪项占优都有

$$
q_R\ge c_\beta (k a_k)^{-1/3} .
$$

若第一项占优，$q_R\gtrsim_\beta\sqrt{R D_R}$ 已远大于右边。若第二项占优，代入 $X_R=a_kR^2$ 约分即可。由[全部内壳的温度估计](../os/temperature.md)，$k a_k\to0$，故在合适尺度上 $q_R$ 可换成 $E_R/V_R$，允许改变常数。

置 $A_k=V_R/R^5\asymp a_k$。固定 $k$ 时 $A_k$ 随 $\beta$ 单调，且
$A_k'\ge E_R/R^5$ 几乎处处，由有限盒先积分、留下有限边、热力学极限及 Lebesgue 微分即得。因此在 $S\cap[\beta_0,\beta_1]$ 几乎处处，所选各段的全部合适 $k$（充分大）满足

$$
\frac{d}{d\beta} A_k^{1/3}\ge c_\beta\, k^{-1/3}.                               \tag{10}
$$

取 $k\in[N/2,N]$ 的平均，把 (10) 乘 $N^{1/3}$，下极限在 $S\cap[\beta_0,\beta_1]$ 几乎处处严格正，在其余温度几乎处处非负。由 Fatou，对整个 $[\beta_0,\beta_1]$ 积分后的下极限也严格正。另一方面单调函数的导数积分至多是端点之差，在所取闭区间右端 $\beta_1<\beta_m$，有 $a_k(\beta_1)=o(1/k)$，所以这些积分平均乘 $N^{1/3}$ 后趋于零。矛盾。

## 未解步骤

(6) 到 (7) 的替换仍然没有证明。用 Ginibre 双副本的非负级数，沿弱化 $r$ 可得

$$
\frac12\partial_{r_w}V
\le \min\left\{ C u_w^2,\ b_w\, Z^2/Z_t^2\right\}
\le C^{1/2}u_w\sqrt{b_w}\, Z/Z_t .
$$

这解释了为何尝试几何平均。额外的 $Z/Z_t$ 在闭迹积分中恰消掉 $Z_t/Z$，但单独的未归一化游走积分未由 (4) 控制，不能丢失原有配分比。要完成 (7)，需控制长闭迹造成的放大，或用另一种保留相同热响应量级的上界。

## 中间相要求的长闭迹

记 (7) 的左侧为 $F_R$，右侧去掉 $C_\beta\sqrt{\log(2R)}$ 为 $T_R$。二者有限，且 $T_R>0$，后者只需取 $A\cap P_R$ 中一点上的二步返回。各量随 $\beta$ 可测，由局部读数的极限和单调求和可见。上述判据说明若存在中间相，则在其中几乎处处

$$
\limsup_{R=2^k\to\infty}\frac{F_R}{T_R\sqrt{\log(2R)}}=\infty.                 \tag{11}
$$

在任一对应比值趋于无穷的子列，令 $F_R^{\le h}$ 只计 $\sum_w\ell_w\le h$ 的闭迹。对沿弱化的每个中间图，由单边能量的绝对值至多一，

$$
\log(Z/Z_t)\le \beta\sum_{\{v,w\}}(1-r_v r_w)\le 6\beta\sum_w \ell_w .
$$

对上节的几何平均积分，得到 $F_R^{\le h}\le C e^{6\beta h}T_R$。故取 $h=(12\beta)^{-1}\log\log(2R)$，即有 $F_R^{\le h}/F_R\to0$。每点至多贡献一个单位时间，长闭迹至少访问 $h$ 个不同点。

若某个满足温度预算的 $\beta$ 还满足 $\limsup\log X_R/\log R<2$，则可把上述 $h$ 增至 $c_\beta\log R$。事实上，沿最初的纪录尺度（无需 (7)），(4) 的访问代价及 Cauchy–Schwarz 给 $T_R/V_R\le C B_R\sqrt{X_R q_R}$。另一方面 (5) 及[易轴响应的乘积下界](anisotropy.md)给 $F_R/V_R\ge c R D_R/q_R-Cq_R$。代入 $q_R=O_\beta((\log R)^3)$ 和 $B_R\lesssim_\beta D_R\log R$，在全部充分大的纪录尺度有

$$
\frac{F_R}{T_R}\ge c_\beta\,\frac{R}{\sqrt{X_R}(\log R)^{11/2}} .
$$

若 $X_R\le R^{2-\rho}$ 且 $\rho>0$，则 $h=(\rho/(24\beta))\log R$ 已足够。
