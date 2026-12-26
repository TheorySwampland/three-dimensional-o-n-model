# 重复一份有限读数消去共同选择的代价

**条件定理，研究推导待复核。** 对三维自由 XY 在 $\beta_\chi$ 的任一方差单位磁聚点及同列超滤，采用[物理矩形](../armmotion/physical.md)、[磁压缩](../armmotion/residual.md)和[全尺度压强](../cofinal/bound.md)。目标是两种长条率相同。以下给出一条只关乎可逆作用的充分条件。它不要求给出有限群、有限指数、标签熵一致有界或群的先验概率律。**尚未证明实际的磁投影满足该条件。**

## 一侧实现

设 $\omega$ 为 $\mathcal K_{\rm loc}$ 上的真空态，$\Omega$ 为真空，$p_{\rm m}$ 为磁投影。取
$$
 F=(0,L)\times(-D,0),\qquad
 \mathcal N_a=\mathcal R(\{y>a\}),\qquad a>0 .
$$
$E_a:\mathcal N_a\to\iota V_a$ 为保真空的磁条件期望。用 $\tau_x$ 表平行于界面的平移。先固定 $a$，假设有一族 $\mathcal N_a$ 上保真空的正规自同构 $\alpha$，满足以下三项。

* 每个 $\alpha$ 与 $\tau_x$ 对易。
* 对任一有界矩形内的 $B\in\mathcal N_a$，向量集 $\{\alpha^{-1}(B)\Omega\}_\alpha$ 预紧。只需对有限读数的各矩阵元成立。
* 对任意有限组下侧有界矩形内的 $A$ 和上侧 $\mathcal N_a$ 内的 $B$，可用**同一份**有限凸组合任意精确逼近
  $$
        \omega(A E_a(B))=\langle A^*\Omega,p_{\rm m}B\Omega\rangle
                \simeq \sum_\alpha p_\alpha\omega(A\alpha(B)).
                                                                    \tag{1}
  $$
  可取的矩形、读数、个数和精度均任意，权重和所用自同构可随整份有限表改变。

则有
$$
                  \boxed{\qquad Z_{\rm p}(a)=Z(a).\qquad}          \tag{2}
$$
第二项可放宽为有限读数逆像在各矩阵元上的真空二阶预紧，不要求在算子范数下逼近。下文还会用到第一项与 $\omega$ 的平移不变性一并给出沿所有平移副本相同的一次逼近误差。

## 有限副本

取保幺完全正映射 $\Phi:M_k\to\mathcal R(F)$ 及 $\Psi:M_l\to\mathcal N_a$，后一份取有界矩形支撑。写 $I_*=I_\omega(\Phi:\Psi)$。对任意 $\epsilon>0$，可预先选出有限个实际读数
$\Psi_j=\alpha_j^{-1}\circ\Psi$，$1\le j\le m$，使每个 $\alpha$ 都有一个编号 $j$，满足
$$
  \left\|\omega\circ(\Phi\otimes\alpha\Psi_j)
                   -\omega\circ(\Phi\otimes\Psi)\right\|_1<\epsilon.
                                                                    \tag{3}
$$
张量积表示两侧在对易代数上的乘积读数。确实对每个矩阵单位比较 $\Psi_j$ 与 $\alpha^{-1}\Psi$ 在真空上的向量，先用预紧性取有限网，再由 $\alpha$ 保真空和 Cauchy 得到 (3)。有限维所付常数只依赖 $k,l$。同时平移两份读数，仍用同一个编号。

取 $\lambda>0$，按间隔 $(1+\lambda)L$ 平移 $\Phi$ 共 $n$ 次，称为 $\Phi_i$，联合读数记 $\Phi^{(n)}$，输出系统记 $A_1,\dots,A_n$。由[物理矩形的复制](../armmotion/physical.md#存在性与连续性)，若 $L\ge1,\ D\le BL$，则其总相关熵满足
$$
 \sum_i S(A_i)-S(A_1\cdots A_n)
       =\sum_i I(A_i:A_{<i})\le n C_{B,\lambda} L^\sigma,\quad \sigma<1 .
                                                                    \tag{4}
$$
对上侧只取一份公共读数 $\Theta:M_q\to\mathcal N_a$，可经后处理任意精确地恢复 $mn$ 份 $\tau_{(i-1)(1+\lambda)L}\Psi_j$。这由[半面内的有限表逼近](../armmotion/physical.md#物理矩形中的有限逼近)给出。只需真空二阶误差足够小以便将 (3) 的误差改成 $2\epsilon$，这个选取同时适用于全部 $\alpha$。不要求上侧各份读数的像对易。记 $\Theta$ 的输出系统为 $B'$。

现在对 $\Phi^{(n)},\Theta$ 的有限个矩阵单位应用 (1)，先考虑右侧的混合态 $\rho$。其 $A_1\cdots A_n$ 边缘保持原样。按 (3) 的编号将其拆成至多 $m$ 个条件态 $\rho_j$。在每个 $\rho_j$ 下，$(A_i,B')$ 经编号 $j$ 对应的第 $i$ 份后处理，与原配对相差至多 $2\epsilon$。由有限维熵的连续性及数据处理，
$$
               I_{\rho_j}(A_i:B')\ge I_*-\eta_{k,l}(\epsilon),
                      \qquad \eta_{k,l}(\epsilon)\to0 .
$$
这里的误差不含 $q,n$。给出经典编号 $J$ 增加的互信息至多为 $H(J)\le\log m$，因为 $S(J\mid A_1\cdots A_n B')\ge0$。在每个条件态下，对 $S(A_1\cdots A_n\mid B')$ 用强次可加，得到
$$
 \begin{aligned}
 I_{\rho}(A_1\cdots A_n:B')
    &\ge \sum_j \Pr(J=j) I_{\rho_j}(A_1\cdots A_n:B')-\log m\\
    &\ge n\big(I_*-\eta_{k,l}(\epsilon)-C_{B,\lambda}L^\sigma\big)
                   -\log m .                                       \tag{5}
 \end{aligned}
$$
在固定 $n,q$ 下把 (1) 的逼近误差送到零，保留 (5)。关键是编号数在复制之前已经选好，凸组合的项数不进入 (5)。

## 极限与充分条件

(1) 左侧正是第一端用 $c\Phi^{(n)}$、第二端用 $c\Theta$ 的磁联合态。于是 (5) 左侧在取极限后至多为 $I(c\Phi^{(n)}:V_a)$。由[单边率的磁上界](../armmotion/residual.md#长矩形上只剩熵率)或其中用三道楔夹住的估计，
$$
       \limsup_{n\to\infty}\frac1n I(c\Phi^{(n)}:V_a)
                       \le (1+\lambda)L Z(a).
$$
这里可将容纳下侧读数的矩形深度一并增至 $D+n^{1/2}$，保证两边长都趋于无穷。先送 $n$ 再送 $\epsilon$，得到
$$
               I_*\le (1+\lambda)L Z(a)+ C_{B,\lambda} L^\sigma .
$$
$\Psi$ 可取与 $F$ 对齐的上矩形内的任意读数。取两份读数的上确界，除以 $L$ 后送 $D=L\to\infty$ 再令 $\lambda\downarrow0$，即得 $Z_{\rm p}(a)\le Z(a)$。另一向由磁提升给出。

特别，若在 $\mathcal K_{\rm loc}$ 上有一族保真空的酉形成群，每一枚与物理时间及水平平移对易，保持上下各有界矩形的物理代数，且**共同不动向量恰为磁空间**，则 (2) 对所有 $a>0$ 成立。事实上在任意有限个向量组成的直和中，群轨道的闭凸包内范数最小向量唯一，因而不动，其正交投影等于原向量的不动投影。这就给 (1)，无须先验紧性。令 $\Pi_b$ 为能量至多 $b$ 的投影，由[矩形能带的核分解](../armmotion/physical.md#物理矩形中的有限逼近)，$\Pi_b\alpha^{-1}(B)\Omega$ 预紧。其余部分的范数就是 $\|(1-\Pi_b)B\Omega\|$，随 $b\to\infty$ 一致趋于零。这给出第二项。

[磁代数的交换子交换](../armmotion/masa.md)使内部酉的候选可从交换代数中寻找。但该代数的酉未必正规化物理局域代数。单有磁投影的中心性也未证明 (1) 中存在上述自同构。
