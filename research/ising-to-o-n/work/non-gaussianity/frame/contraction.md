# 把棋盘矩用在一次报告上

**研究推导，待复核。** 延续[逐盒的零场判据](board.md)。假定该页 (2)，已由其 (7) 得到次数至 $K$ 的全部上界。以下证明该页 (3)。用 $B_C$ 表该页从两份独立原图得到的张量半范数。推导的要点是低阶预测和余项都在同一个半范数里计费，无需给定自旋外圈。

## 带空间变量的密度

对格盒 $C$ 上的有号核 $F(q,dy)$，允许分解为
$$
       F(q,dy)=\sum_{\ell} (S_\ell V_\ell(q))(dy),\qquad
       S_\ell:\mathcal H_\ell\longrightarrow
                         \{\text{有限有号测度}\}.
$$
$\mathcal H_\ell$ 为实 Hilbert 空间，$V_\ell$ 为连续有界的局部函数。每一项选一份概率 $\pi_\ell$，使 $S_\ell$ 的像有关于 $\pi_\ell$ 的平方可积密度。记 $c_\ell$ 为映入 $L^2(\pi_\ell)$ 的算子范数，定义
$$
        \mathfrak b_C(F)=\inf\sum_\ell c_\ell B_C(V_\ell).
$$
只用有限和。对单个确定测度 $P$ 可用 $V=1$，取归一的绝对值测度为参考，付 $\|P\|_1$ 即可，这里用全变差质量。以下三条均直接来自分解。

* $\mathfrak b_C$ 次可加。若 $H$ 是[分离测试 (6)](board.md#张量的棋盘估计)，则 $\|\mu[H F]\|_1\le\|H\|_2\mathfrak b_C(F)$。任一盒有 $\|\mu F\|_1\le\mathfrak b_C(F)$。
* 父盒内不同子盒核的乘积，费用至多为各项费用的乘积。由张量棋盘不等式 (5)，同时对各 $S_\ell$ 用 Hilbert 张量积和乘积参考概率。直接取到全变差空间的算子范数，未必有这一步。
* 令 $\phi_v$ 为协方差 $vI$ 的高斯密度，$\mathcal D=-\nabla$。对任一定值有号测度 $P$，
$$
       \mathfrak b_C\big(
           \langle V,\mathcal D^k(\phi_v*P)\rangle\big)
             \le \sqrt{k!}\,v^{-k/2}\|P\|_1 B_C(V).                \tag{1}
$$
在 (1) 中用 $\phi_v*|P|/\|P\|_1$ 作参考。密度是相应 Hermite 多项式乘移位处的符号再按和取条件平均。由二阶等距与条件收缩即得。张量可先作确定收缩或对称化，按相应算子范数计。多个独立高斯因子可在乘积空间上使用同一估计。

## 多个子盒同时合并

取 $s=\tau/Y$，$\epsilon_j=\sqrt s W_j=\sqrt\tau\,a^{-j\xi}$。用[原图的低次核](../flux/tree.md#低次核)，对 $v\in[1/2,1]$ 定义
$$
 \begin{aligned}
    T_C(v)&=\phi_v(y-\sqrt s\,q_C),\qquad P_C(v)=\mu T_C(v),\\
    \mathcal P_C[P]&=\sum_{k=0}^K
             \frac{s^{k/2}}{k!}\langle A_k^C,\mathcal D^k P\rangle,
             \qquad L_C(v)=\mathcal P_C[P_C(v)],\\
    E_C(v)&=\mathfrak b_C(T_C(v)-L_C(v)).
 \end{aligned}
$$
由 (1)，$\mathfrak b_C(L_C(v)-P_C(v))\le C\epsilon_j$。父盒为 $C$，子盒记 $D'$，令
$$
             G_C=\prod_{D'} L_{D'},\qquad \bar P_C=\mu G_C,\qquad
             d_C(v)=\mathfrak b_C(T_C(v)-G_C(v)).
$$
逐个相减，用乘积估计，得
$$
     d_C(v)\le M(1+C\epsilon_{j+1}+E_*)^{M-1} E_*,
           \qquad E_*=\max_{D'} E_{D'}(v).                        \tag{2}
$$
只要 $\tau$ 和 $E_*$ 足够小，右侧不超过 $2M E_*$。阈值可依赖固定的 $M$。

另有
$$
         \mathfrak b_C\big(G_C-\mathcal P_C[\bar P_C]\big)
                             \le C\epsilon_j^{K+1}.                 \tag{3}
$$
以每个 $A_k$ 的次数计阶，忽略 $P_{D'}$ 对 $s$ 的依赖。各子盒未截断的 Appell 生成函数的乘积，等于父盒的 Appell 生成函数乘前述乘积的期望。代入 $\sqrt s\,\mathcal D$ 并作用于 $\prod_{D'}P_{D'}$，故总次数至 $K$ 的各项相消。

在 $G_C$ 中，任一未消项的张量是 $\bigotimes_{D'} A_{k_{D'}}^{D'}$，各自次数至多 $K$。令 $l=\sum k_{D'}$，其棋盘半范数至多 $C W_{j+1}^l$。在 $\mathcal P_C[\bar P_C]$ 中是 $A_h^C$ 乘上述子张量的期望，费用至多 $C W_j^h W_{j+1}^l$，$h\le K$。全部导数仍作用在高斯卷积上，由 (1) 加上 $\sqrt{s}$ 的相应次数，即为 (3)。这里总次数可到 $(M+1)K$，不需对这个次数另设条件。

## 噪声与回传

令 $\eta_j=c a^{-j\xi}$，取 $c>0$ 使 $\sum_{j\ge0}\eta_j\le1/2$。取 $v_0=1,\ v_{j+1}=v_j-\eta_j$。对 $v\in[v_j,1]$ 有
$$
    (P_C-\bar P_C)(v)
          =\phi_{\eta_j}*(P_C-\bar P_C)(v-\eta_j).
$$
卷积以前的全变差质量至多 $d_C(v-\eta_j)$。取零次项只付 $d_C(v)$，正次项按 (1) 得
$$
   \mathfrak b_C\big(\mathcal P_C[P_C(v)-\bar P_C(v)]\big)
       \le d_C(v)+C\sum_{k=1}^K
                (\epsilon_j/\sqrt{\eta_j})^k d_C(v-\eta_j).
$$
选 $\tau$ 充分小使求和的系数总量不超过一。记 $e_j$ 为该层全部盒及 $v\in[v_j,1]$ 上 $E_C(v)$ 的上确界，由 (2)、(3) 得
$$
           e_j\le 6M e_{j+1}+C\epsilon_j^{K+1}                    \tag{4}
$$
只要下一层的 $e_{j+1}$ 不超过前述阈值。

末层只有一个格点。将 $P_C(v)$ 写成以独立副本 $q'$ 平移的高斯密度的均值。在给定 $q,q'$ 时对平移作展开至总次数 $K$，由生成函数等式，取 $q'$ 的均值后低次项同样相消。余项的 $\mathfrak b_C$ 为 $O_K(s^{(K+1)/2})$。具体可用密度 $\phi_{2v}$ 作参考，所有不超过 $K+1$ 阶的导数在有界移位下关于此参考的密度二范数一致有界。于是余项密度本身为取值于这个二阶空间的连续函数，用恒等映射作 $S$，棋盘半范数由一致范数控制即可。故 $e_J\le C\epsilon_J^{K+1}$。

由 $6M a^{-(K+1)\xi}<1$，(4) 向上给 $e_j\le C'\epsilon_j^{K+1}$。常数从几何级数预先选定，再缩小固定 $\tau$ 保证每一步的阈值成立。故
$$
             \mathfrak b_I(T_I(1)-P_I(1))\le C\sqrt\tau .
$$
在 $H=(s_f^1)^2-(s_f^{d+1})^2$ 上，轴按两块排列。$H$ 的二阶范数有界，均值为零。给定 $q$ 取报告 $O=\sqrt{s}\,q_I+Z$，由分离测试得
$$
            \mathbb E|\mathbb E[H\mid O]|
                      =\|\mu[H(T_I(1)-P_I(1))]\|_1\le C\sqrt\tau .
                                                                    \tag{5}
$$

若磁亏损沿子列趋零，按[确定剂量的一次投影](../symmetric/projection.md#单次报告)，(5) 左端在先固定 $\tau>0$ 再取子列时却有独立于 $\tau$ 的正下界。具体地，$\sigma^2=\operatorname{Var}\sum_{i\in I}q_i\asymp n_0^2 b^2$，上界由行平方和，下界用与磁平方的共同协方差。取 $w_i=1/\sigma,\ r_i=n_0/\sigma^2$，原式中 $t\asymp\tau$，投影二阶范数有正下界。用磁窗八阶矩及条件收缩即可传到一次范数。选充分小的固定 $\tau$ 得到矛盾，完成[零场棋盘判据](board.md#只问零场的矩)。

## 尚缺的界

根盒处的最后测试只需要对一张面反射。两子核同时相乘时才用到任意多盒的 (4)。单盒的[真面预测](../cascade/appell.md)对任意固定阶已有平方和上界，不能据此给格盒数增长时的 (2)。下一步要控制若干相隔格胞上每盒固定次数的原图关联，或进一步缩短同时使用的格盒表。
