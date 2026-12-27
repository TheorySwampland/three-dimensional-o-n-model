# 被动平面无序温带的五次方场界

研究推导，待复核。沿用[真实平面升温](real.md)，三维最近邻四分量，活动与被动两块强度分别是 $\beta,\beta-q$。写 $M_q(h)=M(\beta,\beta-q,h)$，$p_q(h)$ 为体压强。假设
$$
                      0<q_*<\beta,\qquad M_{q_*}(0)=0 .
$$
这里不要求 $\beta\in\mathcal D_4$。

## 结论

有 $C$ 只读 $\beta,q_*$，对 $0<h\le 1$、$0\le q<q_*$，
$$
                    \boxed{\quad
      M_q(h)\le C\left(\frac h{q_*-q}\right)^{1/5} .
                        \quad}                                      \tag{1}
$$
这包括原各向同性的 $q=0$ 场曲线。若在 $q_*$ 处另有 $G_{q_*}(z)\lesssim(1+|z|)^{-p}$，$1\le p<2$，即任意偶周期聚点的活动平面零场点积满足这个一致上盖，则 (1) 的 $1/5$ 可换为 $p/(p+4)$。证明使用[无序对加权 Gram 矩阵](cross.md#结论)和从一个格点出发的分散路径，不需要三维球面点积的实际温度单调性。

## 在角图的两个场之间移动

先取偶周期 $\Lambda$，高场 $h$ 齐次。用[真场比较](cross.md#结论)的 $F,G,\widetilde F,\widetilde G,D$，此处按位移作变量。写 $M=E_h X_0$ 及 $D=E_h a_0-E_0 a_0$。由该页 (7)，
$$
                  \widetilde F(z)\ge F(z)\ge M^2 .
$$
有 $M\ge c h$，删去全部活动角键后使用单点正场下界并平均 $a_0$ 即可。另有 $G(e_1)\ge c>0$，由角图只留单边及端点密度界。

无场核对 $0\le q\le q_*$ 均由 $q_*$ 处的无场核上估。由此可在每个内闭子区间上得到 $C/(1+|z|)$ 的一致点值界。确实用[无序时的盒和](shelf.md#无场的空间平均)，先有 $O(R^2)$。此处不必先假定整份聚点面对角反射正性。先将区间截在任意 $q'<q_*$，再取 $q'<q''<q_*$ 的[上下半径律一致的参数](interior.md#两端半径律的差)。该处的反射上界只用 $q_*$ 处的盒和上界及 $q''$ 处活动律的反射正性。由[平稳圆周环境](../../../ising-to-o-n/work/continuity/environment.md#结论)和[两端半径极限](interior.md#两端半径律的差)，自由大盒与周期有相同的活动自旋局部极限，这一步不需要 $\beta\in\mathcal D_4$ 或 [interior.md](interior.md) 中的轴向下界。所引平稳环境定理的第一项只用环境平稳，已有中性读数识别，有限大图的其它角矩为零。故先在这些好参数使用[轴向平均](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)及反射 Cauchy 即可。相应常数不读 $q',q''$。有额外 $p$ 次假设时直接用 $q_*$ 上盖。

因此先固定 $h$ 及 $q'<q_*$，在所有充分大周期，对 $0\le q\le q'$ 和 $|z|\le A h^{-2/p}$ 均可用
$$
             G(z)\le C(1+|z|)^{-p},
                      \qquad \widetilde G(z)\le C'(1+|z|)^{-p}.
$$
$A$ 为任一固定常数，周期门槛可读 $A,h,q'$。以下无额外假设取 $p=1$。取比值
$$
                         U(x)=\widetilde G(x)/\widetilde F(x).
$$
则 $U(e_1)\ge c_0>0$。令 $R=\lceil B M^{-2/p}\rceil$，$B$ 固定充分大。由上述上界及 $M\ge ch$ 可保证 $U(x)\le c_0/2$ 当 $x$ 在正卦限且 $|x|_1=R+1$。

## 一束分散的路径

从 $e_1$ 出发，经过 $n$ 步在 $x=e_1+z$，$z\in\mathbb Z_{\ge0}^3$。下一步以 $(z_i+1)/(n+3)$ 的概率走 $e_i$，共走 $R$ 步。每个 $n$ 的 $z$ 在总和为 $n$ 的全部表上均匀。用归纳时，走到给定新点的各个前驱所给分子之和恰为 $n+1$。记 $\tau_i(x)$ 为使用 $x\to x+e_i$ 的概率。沿路相加，
$$
                 \sum_{i,x}\tau_i(x)[U(x)-U(x+e_i)]\ge c_0/2 .
$$
对每个 $i$ 用真边 $0,-e_i$ 的[向量 (1)](cross.md#结论)作一份独立的内积空间，取
$$
                   V_i=\sum_x
               \frac{\tau_i(x)v_x}{\widetilde F(x)\widetilde F(x+e_i)}.
$$
路径位置均不是 $0,-e_i$，故向量均有定义。前式就是 $\sum_i\langle w_i,V_i\rangle\ge c_0/2$。由 Cauchy 及该处的两个范数界，
$$
    1\le C D \sum_i\|V_i\|^2,\qquad
        \|V_i\|^2\le C M^{-4}\sum_{x,y}\tau_i(x)\tau_i(y)G(x-y).
                                                                    \tag{2}
$$
事实上 $\langle v_x,v_y\rangle$ 上界中的两个 $F$ 先用对应 $\widetilde F$ 约去，剩下的两个分母各用 $M^2$。

任意两层 $n,m$ 上的平均核至多 $C_p(1+\max(n,m))^{-p}$。只须在较大的一层平均。该层有可比于层号平方的点数，任意半径 $l\ge1$ 的球至多覆盖 $C l^2$ 个，故按距离二进分层即可，使用 $p<2$。对 $0\le n,m<R$ 求和得到 $C_p R^{2-p}$。于是
$$
                   D\ge c_p M^4 R^{p-2}
                              \ge c_p' M^{2+4/p}.                   \tag{3}
$$
这里保留了另一份真实无场核的空间衰减。只走一条直线时，$p=1$ 会多损失对数。

## 真实参数积分

写 $\Pi_\Lambda(q)=p_{\Lambda,q}(h)-p_{\Lambda,q}(0)$，$p_{\Lambda,q}$ 为每点压强。由[被动边下界 (2)](passive.md#不动活动平面的上尾比较)，
$$
           \partial_q\Pi_\Lambda(q)\ge c D .
$$
具体把 $X_x$ 同 $-Q_i\cdot Q_j$ 及 $a_i$ 的两个协方差比较，再对 $x$ 求和并沿场从零积到 $h$。此处每个场都是真实的抽表场。由 (3) 及 $0<\Pi_\Lambda(q)\le h M$，
$$
      \partial_q\Pi_\Lambda(q)
               \ge c \left(\Pi_\Lambda(q)/h\right)^{2+4/p}
                                           \qquad(0\le q\le q').
$$
对 $-\Pi_\Lambda^{-1-4/p}$ 从 $q$ 积到 $q'$，得到
$$
                \Pi_\Lambda(q)
                      \le C h\, [h/(q'-q)]^{p/(p+4)} .
$$
先送周期趋于无穷，再令 $q'\uparrow q_*$。最后体磁化用 $[h,2h]$ 右割线和增压非负，得 (1) 及其增强。
