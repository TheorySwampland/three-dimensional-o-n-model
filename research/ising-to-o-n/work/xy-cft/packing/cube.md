# 二元非零立方的下一阶限制

**实变量定理，研究推导待复核。** 取[受控方程](scale.md)、同样的 $1<p<1+\theta$ 及[三槽误差 (1)](fourth.md)。设 $\dim E=2$，$B$ 的三次式为非零的一次式立方。写 $e$ 为 $B$ 的矩阵根空间的单位向量。另假设三点系数有一次展开
$$
       B_t'=\mathcal T_t(v)+O(g),\qquad
       \sup\|\mathcal T_t-\mathcal T\|\to0,\qquad
             [\mathcal T_\cdot]_{p,I}\le C[Z]_{p,I} .                \tag{1}
$$
$\mathcal T$ 是四线性型，暂时不要求完全对称。条件 (1) 自动在 $B_t$ 是表的全纯函数时成立，只须能在固定空间余量中再作一次沿 $U$ 的微分。实际只须 (1) 右侧的积分在下列最小尺度上是一阶展开，见 (2)。

若 $\gamma=\mathcal T(e,e,e,e)\ne0$，则和[光滑三元情形 (1)](count.md)一样有
$$
                 [Z]_{p,I}\le C_*\operatorname{diam} Z(I)
$$
对所有小量足够小且直径足够小的区间成立。

## 只留完全平坦线

沿用[最小尺度](scale.md#选取的段)、[快方向剥离](fast.md)和[梯度极限](gradient.md)。如果只剩至多一个有界方向，按[慢线](line.md#一般临界线的运动)的证明，临界运动已有共同长度上盖。在两方向都留下时，极限势的最高项就是题设的立方除以六。仍按[临界集的分类](line.md#临界集)，只须处理极限势除常数外为 $c u^3/3$ 的一段，$u$ 按单位法线取，方向使 $c>0$。在该临界段的任意紧内段，极限 $W=0$ 及 $S/h=0$，这里及下文指各自极限为零。

从任一固定内部时刻 $t_*$ 重新计位移 $q=X_1-X_1(t_*)$。取 $p<r_1<r_2<2$。在本段 $W=o_{r_1}(1)$，因为[内段估计 (2)](fast.md#剥去两个快端)给有界 $p$ 变差。由 $\int w^2dt=h^3\int W\cdot dX_1$ 得 $\int g=o(h^3)$。用 (1) 得
$$
                   B_t=B_{t_*}+h\,\mathcal T(q)+o_p(h).            \tag{2}
$$
若由 $B_t$ 对实际表作一次 Taylor 得到 (2)，可不用 (1)。取 $t_*$ 使三槽估计适用。此处 $B_{t_*}$ 与其对称化 $T_*$ 之差是 $o(h)$，因为 $S(t_*)=o(h)$。此外在坐标中写 $q=(q_u,q_y)$，第二轴为 $e$，则 $q_u=o_{r_1}(1)$。

## 只在位移沿线时多读一阶

沿 $q$ 连续用两次[积分估计](young.md#使用的积分估计)。令 $D_*=S(t_*)/h$，记 $\mathcal T(e,e)$ 为把前两槽取 $e$ 后的矩阵，$\gamma_\perp$ 是 $\mathcal T(e,e)e$ 的第一分量。则
$$
 \begin{aligned}
   S/h &=D_*-T_*(q)-\tfrac h2 q_y^2\mathcal T(e,e)+o_{r_1}(h),\\
   W &=W(t_*)-D_* q+\tfrac12 T_*(q)q+
                       \tfrac h6 q_y^3(\gamma_\perp,\gamma)
                                                +o_{r_2}(h).
 \end{aligned}                                                       \tag{3}
$$
确实当 $\mathcal T$ 已乘一次 $h$ 时，可将所有位移与其微分换成第二分量，含 $q_u$ 的项由 $r_1$ 变差小而消失。$O(g)$ 积分除以 $h^2$ 后也是 $o(h)$。于是 (3) 后一式是下列多项式的梯度加 $o_{r_2}(h)$，
$$
       P_3(q)+h\left(\tfrac{\gamma}{24}q_y^4+
                            \tfrac{\gamma_\perp}{6}q_u q_y^3\right),
   \qquad P_3(q)=W(t_*)\cdot q-\tfrac12\langle D_*q,q\rangle+
                                     \tfrac16 T_*(q,q,q).
$$
补写到第二分量的 $h\gamma_\perp q_u q_y^2/2$ 同样是 $o_{r_2}(h)$。还有 $S/h=-\nabla^2P_3+O(h)$。

这恰为[两移位坐标 (4)](fourth.md#两个移位坐标)用 $\varepsilon=h,\ b=\gamma/24$ 的估计。此处 $b$ 允许为负，只用它非零，亦可把符号计入 $\varepsilon$。按[两个分支](branch.md)的证明，少了快轴 $n$，不需要对 $W_n$ 及快块作检查，其余仍在原速度矩阵上使用尺度 $h\delta$。以[各分支的穿行次数](count.md#两条分支值的穿行)上盖该段极限长度，再由同页末节回到比例检验。这里未将 $\mathcal T$ 的全部分量都换成对称的四点积分。
