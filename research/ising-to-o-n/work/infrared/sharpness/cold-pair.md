# 两个强块之间的边可以完全任意

**定理。** 固定顶点数上界与整数 $N\ge2$。将有限图顶点分为两个非空部分 $A,B$，在每部分内部取非负边强，使各自的最大有效电阻充分小。单点部分的条件为空。跨两部分的所有边强可以是任意非负数，既不要求全小，也不要求相对强度有下界。则对自由零场单位球面自旋及任意两个测量点对 $e,f$，
$$
                              \operatorname{Cov}(C_e,C_f)\ge0 .
$$
严格性恰对应在原正支撑上另加两个读数标签后，有一个简单圈同时经过它们，允许平行二边圈。特别地，在固定点数下，只需有一片至多两个连通分支的生成森林，其边强都足够大。所有其余边强可以独立任意选择。

这里仍未证明任意有限图在所有温度的两键正关联。定理中内部电阻上界可依赖点数。

## 剩下的跨块作用范围

两分量见[和差角](cold-order.md#两分量的严格符号)，下文设 $n=N-1\ge2$。若跨块总强度 $K$ 充分小，使用[强弱边定理](cold-weak.md)。若它充分大，则至少有一条跨块边的强度也充分大，沿此边和两块内的单位流拼接即可使整图最大电阻充分小，使用[单块定理](cold-free.md)。因此只须对
$$
                    0<K_-\le K\le K_+<\infty
$$
证明结论。以下常数可依赖这一区间。写实际跨块边强为 $K p_{ia}$，其中 $i\in A,a\in B$，并记
$$
          \sum_{ia}p_{ia}=1,\qquad p_i=\sum_a p_{ia},\qquad
          q_a=\sum_i p_{ia}.
$$
取 $p_h=\max_i p_i$，$q_b=\max_a q_a$。记两块内部的独立概率为 $\mu_A,\mu_B$，内部最大有效电阻为 $\delta_A^2,\delta_B^2$，$A$ 内自旋写作 $\sigma_i$，$B$ 内写作 $\tau_a$。选任一方向 $\mathbf e_0$，某一块全部同向于 $\mathbf e_0$ 的构形记为 $0$。使用[径向势定理](cold-star.md)及其记号 $m_K,m'_K$。

## 一个块的边缘作用

积分掉 $B$ 后，$A$ 上相对 $\mu_A$ 增加作用
$$
             V_A(\sigma)=\log \mu_B\!
                 \left(\exp K\sum_{ia}p_{ia}\sigma_i\cdot\tau_a\right).
$$
它满足[径向势定理的式 (1)](cold-star.md#陈述)，主部为
$\log A_N(K|\sum_i p_i\sigma_i|)$，误差参数 $\gamma\le C\delta_B^2$。

为证，在 $B$ 条件于 $\tau_b$。由[球面坐标及全域界](cold-free.md#整个球面的坐标)，
$$
    \mathbb E_{\mu_B}(|\tau_a-\tau_b|^2\mid\tau_b)\le C\delta_B^2,
        \qquad
    \mathbb E_{\mu_B}(\tau_a-\tau_b\mid\tau_b)=O(\delta_B^2)\tau_b .
$$
第二式还用绕 $\tau_b$ 的转动不变性及两向量为单位长度。若 $B$ 只有一点，则没有误差。在被积函数中将所有 $\tau_a$ 替换为 $\tau_b$，所得积分的对数正是主部。对 $\sigma$ 在单位球体的乘积上取任意所需固定阶导数，同一误差估计仍成立，并且每个不同的微分点 $i$ 可提取一个 $p_i$。事实上每次对 $\sigma_i$ 求导都带出 $K\sum_a p_{ia}\tau_a$，提出 $p_i$ 后余下因子及它们对 $\tau$ 的前两阶导数一致有界。再用上面两式作一次 Taylor 和二阶余项估计。取对数时分母有一致正下界，沿用乘积法则即可。

以 $h$ 为参照点，在每个 $i\ne h$ 将自旋保留或替换成 $\sigma_h$。对保留的点集作容斥差分，恰好得到[式 (1)](cold-star.md#陈述)的分解，因为支撑中的每个不同点至少微分一次，可用线段积分表示差分。类似结论在交换两块后也成立。

因此若 $e,f$ 都在 $A$ 内，则由[式 (4)–(5)](cold-star.md#陈述)即得非负及所需的严格比较。事实上高斯增边图已把所有 $p_i>0$ 的点连成完全图；其余边强不变。将 $B$ 内的路径压成相应的端口边，只会在这一图中增加可用的简单圈。即若原图有经过两读数的简单圈，则将它在 $B$ 内的各次连续游程连同出入边分别替为一条这样的端口边即可。于是增边图有非零电势传递链，[电势控制量](cold-star.md#陈述)在读数两端非零。对 $B$ 同理。

## 有跨块读数

若两个读数均跨块，则在 $\delta_A,\delta_B\to0$ 时，两者趋于同一个相对方向点积 $T$，其分布为独立均匀方向的点积被 $e^{KT}$ 倾斜。协方差趋于 $m'_K>0$。这一趋近对所有端口权一致，因为跨块权在指定区间内上下有界，块内相对位移的二阶矩均为 $O(\delta_A^2+\delta_B^2)$。所以这里严格正。

若 $e$ 在 $A$ 内，另一读数为 $C_{xy}=\sigma_x\cdot\tau_y$，则给定 $A$ 后其均值为
$$
 F(\sigma)=
  \frac{\mu_B(C_{xy}\exp K\sum p_{ia}\sigma_i\cdot\tau_a)}
       {\mu_B(\exp K\sum p_{ia}\sigma_i\cdot\tau_a)} .
$$
将 $B$ 内自旋全换为 $\tau_b$ 后，此函数为
$$
                F^0(\sigma)=m_{K|s|}
                         \frac{\sigma_x\cdot s}{|s|},
                     \qquad s=\sum_i p_i\sigma_i ,
$$
零点按连续性解释。同向二次亏损为
$$
      Q_{F^0}(v)=m_K\left(v_x-\sum_i p_i v_i\right)^2
                                +K m'_K\operatorname{Var}_p v.
$$
对 $x$ 接地，它控制 $c\sum p_i v_i^2$。由边缘作用同一 Taylor 估计，只对 $i\ne x$ 提取 $p_i$，$F-F^0$ 以 $x$ 为参照的各非空差分项具有 $C^k$ 范数上界
$C\delta_B^2\prod_{i\in D}p_i$。$F^0$ 自身的对应项上界为 $C\prod_{i\in D}p_i$。于是
$$
         Q_F(v)\ge c\sum_i p_i v_i^2\quad(v_x=0)
$$
对 $\delta_B$ 充分小成立。这里用到每项二次型的绝对值不超过该项范数乘 $C\max_{i\in D}v_i^2$。现在对 $V_A$、根 $x$ 与测边 $e$ 使用[正泛函及误差 (4)–(6)](cold-star.md#陈述)，得
$$
                       \operatorname{Cov}(C_e,C_{xy})
                                \asymp\sum_i p_i t_i^2 .             \tag{1}
$$
若有经过两个读数的简单圈，把原圈上含 $C_{xy}$ 那次连续 $B$ 游程和出入边替为读数 $xi$，其中 $i$ 是该次返回 $A$ 的端口，其余 $B$ 游程替为增边图的端口边。这样在 $A$ 中即有经过 $e,xi$ 的简单圈，且 $p_i>0$，所以 (1) 严格正。其余位置互换同理。

## 两个不同块内的读数

以下 $e$ 在 $A$ 内，$f$ 在 $B$ 内。引入相对转动的积分
$$
  \Psi(\sigma,\tau)=
    \int_{O(N)}\exp\left(K\sum_{ia}p_{ia}
                 \sigma_i\cdot R\tau_a\right)dR .
$$
它在两块内分别正交不变。由于 $C_f$ 在 $B$ 内，给定 $A$ 后可将跨块权换成 $\Psi$。定义
$$
 \begin{aligned}
   \nu_B(d\tau)&=\Psi(0,\tau)\,\mu_B(d\tau)/\mu_B(\Psi(0,\cdot)),\\
   H(\sigma,\tau)&=\frac{\Psi(\sigma,\tau)}{\Psi(0,\tau)}
         \left[\nu_B\!\left(\frac{\Psi(\sigma,\cdot)}{\Psi(0,\cdot)}
                        \right)\right]^{-1}.
 \end{aligned}
$$
则 $H(0,\tau)=1$，$\nu_B(H(\sigma,\cdot))=1$。写 $F(\sigma)$ 为给定 $A$ 后 $C_f$ 的均值，则
$$
                 F(\sigma)-F_*=
                   \operatorname{Cov}_{\nu_B}(C_f,H(\sigma,\cdot)).
                                                                    \tag{2}
$$
$\nu_B$ 的附加作用恰为
$\log A_N(K|\sum_a q_a\tau_a|)$。在 $B$ 中对 $\nu_B$ 使用[正泛函](cold-star.md#陈述)，根取 $b$、测边取 $f$，记所得泛函为 $\Lambda_B$，相应的 $t_a^2$ 记作 $W_a$。特别地 $W_b=0$。令
$$
                         w_i=\sum_a(p_iq_a+p_{ia})W_a .              \tag{3}
$$
我们会证明以 $h$ 接地时
$$
             Q_F(v)\asymp\sum_i w_i v_i^2,\qquad v_h=0,             \tag{4}
$$
并且 $F$ 满足[有权误差 (6)](cold-star.md#陈述)所需的差分范数界。

### 差分范数

分别在 $A,B$ 以 $h,b$ 为参照点作容斥差分，写
$$
                         H=\sum_{D,E} H_{D,E}.
$$
$D\subseteq A\setminus\{h\}$，$E\subseteq B\setminus\{b\}$。在两个点集均非空时，有
$$
       \|H_{D,E}\|_{C^{k,k}}\le C(p_i q_a+p_{ia})
                             \qquad(i\in D,\ a\in E).               \tag{5}
$$
这是对每一对指定点分别成立的上界。为证，在单位球体乘积上求导，要求至少对 $\sigma_i,\tau_a$ 各求导一次。两次微分若作用于指数内同一个双线性项，给出因子 $p_{ia}$。若作用于不同的项，求和后受 $p_i q_a$ 控制。其它任意所需固定阶导数只改变常数。分母一致有正下界，且 $\Psi(0,\tau)$ 与后一归一化因子各只读一侧，故取商不影响上界。最后用线段积分表示容斥差分。所有界均允许为求差分而多取固定阶导数。

当 $E$ 为空时，$H_{D,E}$ 与 $\tau$ 无关，在 (2) 没有贡献。对 $D$ 非空，用[式 (4)–(5)](cold-star.md#陈述)在 $B$ 中估计 (2) 及其 $A$ 侧导数。一般二次型通过正泛函时的绝对值也受 $C\|H_{D,E}\|_{C^{k,k}}\max_{a\in E}W_a$ 控制，因为根为 $b$。因此 $F$ 的第 $D$ 项的 $C^k$ 范数至多为
$$
           C\sum_{E\ne\varnothing}
               \|H_{D,E}\|_{C^{k,k}}\max_{a\in E}W_a
                    \le C'\min_{i\in D} w_i .                        \tag{6}
$$
这已给出 (4) 的上界。

### 相对旋转的混合四次项

取两侧自旋分别在固定平面中转角 $t v_i$ 与 $s u_a$。因 $\Psi$ 在两侧分别正交不变，计算其对数时可把 $v,u$ 换成各自减去 $p,q$ 均值后的 $\widetilde v,\widetilde u$。记
$$
 A_0=\operatorname{Var}_p v,\quad B_0=\operatorname{Var}_q u,\quad
 X=\sum_{ia}p_{ia}\widetilde v_i^2\widetilde u_a^2,\quad
 C_0=\sum_{ia}p_{ia}\widetilde v_i\widetilde u_a .
$$
以 $T=R_{00},U=R_{11}$ 表示相对转动矩阵的两个对角元，下标 $K$ 表示 Haar 律被 $e^{KT}$ 倾斜。则
$$
  \boxed{\quad
   [t^2s^2]\log\Psi=
      \frac{K m_K}{4}X+\frac{K^2 m'_K}{4}A_0 B_0
               +\frac{K^2}{2}\mathbb E_K[U^2]\,C_0^2 .
        \quad}                                                       \tag{7}
$$
事实上，指数除以 $K$ 后的常数、二次项和混合四次项分别为
$$
     T,\qquad -T(t^2 A_0+s^2 B_0)/2+Uts C_0,\qquad Tt^2s^2X/4.
$$
一次项均消失，$\mathbb E_K U=0$。取对数时二次项的方差正好给出 (7) 的后两项。其它项不影响此系数。$\log H$ 与 $\log\Psi$ 只差两个单侧函数，而且 $H(0,\tau)=1$，两侧的单独反号消去奇次项。故 $H$ 自身的 $[t^2s^2]$ 也等于 (7)，记这个二次型为 $D_v(u)$。

当 $v_h=u_b=0$ 时，(7) 给出
$$
                 D_v(u)\asymp
               \sum_{ia}(p_i q_a+p_{ia})v_i^2 u_a^2 .              \tag{8}
$$
确实 $p_h,q_b$ 都有正下界，所以 $A_0,B_0$ 分别与未中心化二阶矩同阶。$C_0^2\le A_0B_0$。将 $X$ 去掉中心化，改变至多固定倍数并加 $C A_0B_0$ 即可双向控制。这由 $(x+y)^2\le2(x^2+y^2)$ 及两个均值的平方均受相应方差的固定倍数控制得到。

### 读数二次型

在 (2) 里取 $[t^2]$，令 $H_v(\tau)=[t^2]H(\sigma(tv),\tau)$。这里 $\sigma(tv)$ 仍取上述平面转角。则
$$
           Q_F(v)=-2\operatorname{Cov}_{\nu_B}(C_f,H_v)
                  =4\Lambda_B(D_v)
                        +O\left(\delta_B\sum_i w_i v_i^2\right).
                                                                    \tag{9}
$$
第一式由同向二次亏损的定义。第二式中 $Q_{H_v}(u)=-2D_v(u)$，因为 (7) 是未取亏损号的系数。误差由 (5) 对每个 $D,E$ 的范数界得到，此时取 $[t^2]$ 另乘 $C\max_{i\in D}v_i^2$，再按 (6) 求和。由 (8)、正泛函性与 $\Lambda_B(u_a^2)\asymp W_a$ 得 (4)。

最后在 $A$ 侧对边缘作用 $V_A$ 使用同一定理，根取 $h$，测边取 $e$，记各点控制量为 $t_i^A$。由 (4)、(6) 及 $\gamma\le C\delta_B^2$，
$$
 \boxed{\quad
          \operatorname{Cov}(C_e,C_f)
              \asymp \sum_{ia}(p_iq_a+p_{ia})(t_i^A)^2 W_a .
       \quad}                                                       \tag{10}
$$
小误差均由两块的正下界吸收，包含右边为零时的精确零值。这里 $t_i^A,W_a$ 的点序与接地点均在各自强块内部选取。

## 严格性

在 (10) 中，若有经过两读数的简单圈，考虑其中经过 $e$ 的连续 $A$ 内段和经过 $f$ 的连续 $B$ 内段。两段分别有两个不同端口，权 $p_i$ 与 $q_a$ 分别严格正。用相应的增边图将该段两端连接，就得到一个经过内部读数与端口对标签的简单圈。因此在每块内都有一个正权端口的控制量非零。更详细地，若全部正权端口的 $t$ 均为零，由 (3) 每个此类端口到接地点的电势传递链都不存在，任意两个这样的端口之间也不可能有链。因端口间的电势差是两个对根电势值之差，这与[支撑判据](cold-order.md#支撑和截断阶数)矛盾。故 (10) 的 $p_i q_a$ 项已经严格正。

其余位置的严格性已在各节证明。无简单圈时由[割点独立性](cold-weak.md#求和与严格性)得零。若一块为单点，凡用到它内部非常数读数的情形都不存在，其余各式直接适用。
