# 若整个外域仍有额外信息，任意固定强度的真钉扎后仍有慢模

**研究推导，待复核。** 用[稀疏真自旋](screen.md)的 W 和牛顿平台。设 $B$ 为固定开直角盒，$F_R=X_R(-\Delta u)$，$u\in C_c^\infty(B)$。在 $u$ 的支撑之外、$B$ 内取两个同心相似的开盒
$$
           \operatorname{supp}u\Subset B_0\Subset B_1\Subset B .
$$
取定容纳 $B_1\setminus B_0$ 的略厚闭环带 $K$，仍离 $u$ 正距。记
$$
  V_R(D)=\|\mathbb E[F_R\mid s_{(RD)^c}]\|_2^2,\qquad
  \mathcal E_K(Z)=\sum_{i\in RK}
             \mathbb E\operatorname{Var}(Z\mid s_{RK\setminus\{i\}}).
$$
所有格点读数及各集合都按定标格求和。这里热浴只用环带边缘律。

若 $\liminf V_R(B)>0$，存在确定的、只读环带真实自旋的实函数 $Z_R$，与观测率无关，并有
$$
 \boxed{\begin{aligned}
      \pi Z_R&=0,\qquad
      \pi(F_R Z_R)\ge V_R(B_1),\quad
           \|Z_R\|_p\le\|F_R\|_p\quad(1\le p<\infty),\\
      R^2\mathcal E_K(Z_R)&\le C[V_R(B_0)-V_R(B_1)],\\
      \liminf_R\mathbb E\operatorname{Var}(Z_R\mid\mathcal O_R)
                &\ge\liminf_R\frac{V_R(B_1)^2}{\|F_R\|_2^2}.
 \end{aligned}}                                                      \tag{1}
$$
最后一式允许[全部稀疏报告及一份共同真过去](screen.md#结论)，只要每次资料都在势 $u$ 支撑外正距。特别可在环带的每一点以概率 $t/(R^3g_R)$ 读真自旋，$t$ 为任意大固定数。$Z_R$ 可取与磁腿同样的颜色协变性。

## 外域的逐点退让

用[侵蚀平均](../../../continuity/erosion.md#记录判别)的热浴论证，这里从盒外给定集合开始向更远处退让。初始所给集合 $S_0=(RB_0)^c$，给定集合中具有未给邻点的位置按速率一删除，独立于自旋。从首次删除接近 $RB_1$ 外缘的点起停止，例如令 $\tau$ 为首次删到 $RB_1$ 内侧边界层的时刻。这样仍保留 $(RB_1)^c$。再用 $T=cR$ 截断，$c$ 足够小。沿首次到达的有序格路作并集界，$\sigma=\tau\wedge T$ 的均值 $M\ge cR/2$。

写 $h_S=\mathbb E[F_R\mid s_S]$，令 $Z_R=M^{-1}\mathbb E_{\rm clock}\int_0^\sigma h_{S_a}\,da$。因 $F_R$ 支于未给区，每个 $h_S$ 只读未给区的外邻界。上述时段内这些点全在 $RK$。由包含关系和投影，得第一行。对每个活跃位置 $i$，
$$
       \mathbb E\operatorname{Var}(h_S\mid s_{RK\setminus\{i\}})
                       \le\|h_S-h_{S-i}\|_2^2
                       =\|h_S\|_2^2-\|h_{S-i}\|_2^2 ,
$$
因为 $h_{S-i}$ 也只读环带，吸收一格余量即可。其余位置的热浴费用为零。每点处于活跃状态的平均总时间至多一，故逐点对时钟和时间作 Cauchy，再求和用跳跃生成元，即得第二行。同一推导只涉及动态变化的有限多个位置，外部可完全保留。

最后 $P_{\mathcal O_R}F_R\to0$ 于二阶范数。将 $\pi(F_R Z_R)$ 的投影部分去掉，对余下部分用 Cauchy 即得第三行。尽管 $Z_R$ 自身可能含有稀疏报告可读的部分，它未被恢复的方差仍有固定正下界。

## 在随机边缘上的一个充分条件

只保留 $K$ 上抽中的位置和对应真实自旋。给定这些资料后，用 $\gamma_R$ 表其余位置在条件环带边缘的逐点热浴谱隙，每点更新速率一。若对每个 $M_0<\infty$ 有
$$
       \lim_{t\to\infty}\limsup_R
                \Pr\{R^2\gamma_R\le M_0\}=0 ,
                                                                    \tag{2}
$$
则 $V_R(B)\to0$。实际上只需在每个违例子列上能取进一步子列满足 (2)。因为这些随机热浴能量取平均恰为
$\sum_{i\in RK}(1-p_i)\mathbb E\operatorname{Var}(Z_R\mid s_{RK\setminus\{i\}})$，在 $R^2\gamma_R>M_0$ 上故只付 $C/M_0$ 的方差。在例外事件上用 $Z_R$ 的四阶矩及 Cauchy。先定充分大的 $M_0$，再取充分大的固定 $t$，即与 (1) 矛盾。

本页未证明 (2)。也可以仅对上面特定的外预测及其时钟平均验证相同的方差控制，不需要所有函数的谱隙。
