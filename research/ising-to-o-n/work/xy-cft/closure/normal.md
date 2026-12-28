# 全部有限能层的原基异荷矩阵

**原格研究推导，待复核。** C168 使用 [C164](sum.md#同一套移动中心) 的窗口，取任意一份有限高截止。$\mathfrak B_q$ 为[原格连续归一](../extended/moving.md#结论)的真实伸缩矩阵，在 $t$ 时刻读作 $M_q(t)$，不改基。$S$ 上的版本亦可用真实对称矩阵 $D_*$。$\perp$ 指**逐个物理荷**的非对角块。沿一列 $a=d^{\gamma+o(1)}$，$e_i/a\to y$。在 $|j-i|\le C\log(1/d)$ 内有 $e_j/a\to y$，$w_j=O(d^{\gamma+\eta})$，本步每个固定的 $C$ 均可。此处 $y$ 为非磁三次正底。

## 结论

在任一固定能层 $V_q$，令 $B_q(y)$ 为在零处放本层标签，单位球面放一枚 $y$，原点径向展开取回**本层**后对球面积分，球面面积按 $4\pi$ 算。则
$$
 \boxed{\begin{aligned}
     M_q(t_i)^\perp&=-a B_q(y)+o(a),\\
      P_\psi T_q(t_i,s)P_\chi
                 &=s a P_\psi B_q(y)P_\chi+o(a)
                     \qquad(\psi\ne\chi,\ s\ \text{固定}).
 \end{aligned}}                                                     \tag{1}
$$
$B_q(y)$ 逐荷对角自动为零，因 $y$ 的每个分量均带非零荷。特别对 $S$ 上的两条不同轨道 $O,O'$，有
$$
                 P_{O'}D_*(t_i)P_O
                  =-a P_{O'} B(y)P_O+o(a),\qquad B=4\pi\mathcal C.   \tag{2}
$$
这里无需 [C163 (3)](discrete.md#结论) 的额外正交换基。(1) 在完整层上还区分同一轨道内不同的物理荷。不能把 (1) 的对角为零说成 $S$ 的同轨道块为零。

在同一窗口的任意固定分离紧集上，若一张有限能量实际点词 $Y$ 的总荷为 $\theta$，则
$$
 \boxed{\qquad
    |P Y|=O(a)\quad(\theta\ne0),\qquad
          \|(1-P_\theta)\lambda_{q,t_i}(Y)\|=O(a).
        \qquad}                                                     \tag{3}
$$
各腿按给定纯荷标签，$P$ 为全格期望。对模界和位置的共同常数只问固定几何。此式尚未给增长复杂度表上的共同权。

## 原基上的交换子

把 [C162](defect.md#准确行固定后的差) 逐字用于 $V_q$。列与行的准确倍率变为 $b^{q},b^{-q}$，故仍精确抵消。两点到一条输出线的能量差是 $q+3-q=3$，方向积分仍乘 $\ell=\log b$。由 [C167](gauge.md#结论) 有
$$
 \begin{aligned}
    Q_{q,j}(\chi)&=P_\chi+O(a),\\
    Q_{q,j+1}(\chi)T_{q,j}-T_{q,j} Q_{q,j}(\chi)
                    &=a\ell[P_\chi,B_q(y)]+o(a).
 \end{aligned}                                                       \tag{4}
$$
全层的壳取在同一网同一中心。可在 $N=\lfloor\log(1/d)\rfloor$ 步上求平均。矩阵 $T_{q,j}$ 一致等于
$$
                 T=e^{-\ell M_q(t_i)}
$$
加 $o(a)$，因为 [实际定标 (2)](../extended/moving.md#结论) 在固定步只付 $O(d^{\gamma+\eta})$，乘 $N$ 后仍为 $o(a)$。端点差除以 $N$ 为 $O(a/N)$，平均 $Q$ 与 $P_\chi$ 只差 $O(a)$，取与 $T-1=o(1)$ 的交换子只多 $o(a)$。故
$$
         [P_\chi,T]=a\ell[P_\chi,B_q(y)]+o(a).
$$
$T$ 在单位阵附近，按矩阵对数的幂级数，有
$$
 [P_\chi,\log T]=[P_\chi,T]+O(\|T-1\|\|[P_\chi,T]\|).
$$
这一步不需要 $M_q$ 对称。得 (1) 首式。用实际换算和矩阵指数的同一交换子公式，得次式。将 $\chi,\psi$ 取两个完整轨道后压到 $S$，用 $D_*-M_3|_S=O(w_i)$ 及[三次标量](../extended/alphabet.md#真格与球图)的方向积分得 (2)。

## 任意有限点词

在各点附近取互离小壳，外面取大壳。由 [C164 (1)](sum.md#结论) 和 [C167 (1)](gauge.md#结论)，对 $\sigma\in\widehat\Gamma$ 有
$$
                       F^\sigma_{\rm out} Y
                          =\sigma(\theta)Y+O_m(a).
$$
每次先在一个点的小壁外替换其壳乘积，再处理另一点。其它点只需固定壁费用。大壳可留足余量，按 [C166 (1)](outside.md#真空的外测) 在真空退出，故 $\theta\ne0$ 时选 $\sigma(\theta)\ne1$ 得 (3) 首式。对准确行还需控制整份外端。

对任意支撑在大壳严格内侧的 $X$，在 $t_j$ 处有如下对偶版，$F$ 为任意一份群函数，
$$
 \boxed{\quad
         \lambda_{q,j}(F_j X)=P_F\lambda_{q,j}(X)+
                              O(a)m_{c h_j}(X),
     \qquad P_F=\sum_\chi F(\chi)P_\chi .
       \quad}                                                       \tag{5}
$$
确实先从 $X$ 中减去全部 $W_{p,j}\lambda_{p,j}(X)$，留下高带 $X'$。所减各项按 [C165](band.md#结论) 及 C167 均已有 (5)，所留项则向未来逐壳求差。更远的第 $j+n$ 壳处，$X'$ 的内壁费用至多 $C b^{-(D+\delta)n}m(X)$，$D$ 是高截止。由 [C164 (1)](sum.md#结论)，相邻两壳的差配 $X'$ 再读回 $\lambda_{q,j}$，至多付
$$
                C a b^{-(D+\delta)n} b^{(q+\delta/2)n}m(X).
$$
最后的放大来自准确行的逆换算。到足够大固定倍 $\log(1/d)$ 步时，剩余单壳即使不付 $a$ 也足够。求几何和得 (5)。求和中须在同一组层上使用同一份高带投影，正如 C165 (3) 以后。若大壳先改到第 $j+u$ 层以覆盖全词，(4) 或 (1) 给任意固定倍数时间的换算与 $P_F$ 对易至 $O(a)$，故 (5) 仍可在最初的单位读取。对 $X=Y$ 取 $\Gamma$ 的各个特征标，即得 (3) 末式。
