# 同一份全自旋耦合计任意点权

**研究推导，待复核。** 延伸[任意点集的全自旋输运](../sampling/sparse.md)。三维最近邻、固定 $N\ge2$、$m_*(\beta)=0$，参考平移不变态为 $\pi$。沿用该页的齐场增压假设 $H(h)\le C h^{1+\alpha}$，其中 $0<\alpha\le1$。令
$$
       \theta=\frac{\alpha}{1+\alpha},\qquad a=\frac{2\theta}{5},
            \qquad c=\frac{a\theta}{3+\theta}.
$$

## 结论

给非空有限集 $S$ 上的任意正权 $w_i$，记 $w_*=\max_i w_i$，$W=\sum_i w_i$。设 $D=D(\nu\Vert\pi_S)$。有 $\nu,\pi_S$ 的耦合满足
$$
 \boxed{\qquad
       E\sum_{i\in S} w_i\mathbf1_{\{\omega_i\ne\omega_i'\}}
               \le C W\,\min\{1,(w_* D/W)^c\}.
       \qquad}                                                      \tag{1}
$$
$\omega_i$ 是完整自旋。结论需要同一份耦合同时承担全部点权，直接对各二进层分别取最优耦合不能给出它。即使权相同，指数 $c$ 也略有提高，因符号图中改振幅的代价只在最后用到的小盒内支付。

## 加权的投影

先归一为 $w_*=1$，在 $S$ 外补零。令 $d=D/W$，只需处理 $0<d\ll1$。将 $\nu$ 按原密度比延拓成全格 $\Lambda$，相对 $\pi$ 的熵仍为 $D$。给定待选整数 $\ell\ge2$，置
$$
    P=|Q_{\ell+3}|,\qquad
    v_j=P^{-1}\sum_{i\in j+Q_{\ell+3}} w_i,\qquad
          b_j=\sum_{i\in j+Q_1} w_i .
$$
$v_j\le1,\ \sum v_j=W,\ b_j\le27$。$U$ 是 $v$ 的支撑。

写 $\omega_i=(z_i,T_i)$，$r_i=|T_i|$。一根隐轴即可。取 $h=d^{1/(1+\alpha)}$，由[逐点棋盘](../anisotropy/range.md#增压与一个行列式)
$$
       \log\pi e^{\pm h\sum_j v_j T_j}
             \le \sum_j H(h v_j)\le C W h^{1+\alpha}.
$$
以加场后的律作共同中间律，用[单符号的点权二次输运](../../../ising-to-o-n/work/uniform-phase-diagram/center/transport.md#结论)，按[原输运的倾斜和截断](../sampling/sparse.md#在指定位置加场)同一证明，有 $\Lambda,\pi$ 的 $z_U$ 耦合使
$$
 E\sum_j v_j |z_j-z'_j|^2\le C W d^\theta,\qquad
 E\sum_j v_j |r_j-r'_j|\le C W d^a .                              \tag{2}
$$
具体第二式在 $r'_j>d^{\theta/5}$ 用 $2d^{-\theta/5}|z_j-z'_j|$，在另一部分用 $\sqrt{2|z_j-z'_j|}$ 及 $\Pr_\pi(r'_j\le s)\le C s$，按 $v_j/W$ 加权的联合概率作 Hölder 即得。按各自条件律补齐外部。

## 先用同一份振幅付熵

给出两份投影和外部，令 $\eta,\sigma'$ 为 $U$ 内两份符号条件律。$\sigma'$ 为第二份振幅及外部下的真实 Ising 核。$\sigma$ 取第一份振幅及第一份外部下的真实 Ising 核，则
$$
                           E D(\eta\Vert\sigma)\le D .
$$
这里没有改振幅。取任意符号测试 $F$ 满足
$$
      |F(\epsilon)-F(\epsilon')|
                    \le\sum_j b_j r'_j |\epsilon_j-\epsilon'_j|,
       \qquad A(\epsilon)=\sum_j b_j r'_j\epsilon_j .
$$
令 $\sigma^u$ 为 $\sigma$ 乘 $e^{uF}$ 后的归一律。对 $0\le u\le h$，$\sigma^u,\sigma'$ 同被上下两个铁磁 Ising 核夹住。上核用第二份振幅，直接外邻振幅提到一、外号全正，内部另加逐点场
$$
        h b_j r'_j+D_j,\qquad
        D_j=\beta\sum_{k\sim j,\ k\in U}|r_jr_k-r'_j r'_k|
                 +\beta\sum_{k\sim j,\ k\notin U}|r_j-r'_j| .
$$
下核同时反转场和外号。确实改单个符号时，所有边强之差以 $D_j$ 在该位置支付。$A\pm F$ 均递增，故相对上核密度递减，相对下核密度递增。对上下核用正关联即可。记上核为 $\sigma^+$，由上述夹逼
$$
          |\sigma^u F-\sigma'F|\le4\sigma^+ A,\qquad
          \eta F-\sigma' F\le h^{-1}D(\eta\Vert\sigma)+4\sigma^+ A .
$$
第二式沿 $u$ 积分再用熵，正如[符号输运对偶](../sampling/sparse.md#只在内区比较符号)。

## 只在目标附近付振幅差

当 $b_j>0$ 时 $j+Q_\ell$ 连同直接外邻都在 $U$ 内。把上核缩到这一盒，改用实际第二振幅、直接外号全正、内部普通场 $27 h r'_k$ 再加 $D_k$，中心均值不减。撤去该盒内的全部 $D_k$ 所改的中心均值至多 $2\sum_{k\in j+Q_\ell}D_k$，逐场积分即可。由[同一原表的正边界平均 (5)](../sampling/sparse.md#正边界符号的平均)，
$$
 \begin{aligned}
 E \sigma^+ A
    &\le C W(\ell^{-\theta}+h^\alpha)
           +C E\sum_j b_j\sum_{k\in j+Q_{\ell+1}}|r_k-r'_k|\\
    &\le C W(\ell^{-\theta}+h^\alpha+P d^a).
 \end{aligned}
$$
第二步因 $b_j$ 是近邻和，每个 $|r_k-r'_k|$ 的系数至多 $C P v_k$。取 $d$ 充分小使 $27h\le1/2$。由上一节及条件输运对偶，有一份符号耦合使
$$
       E\sum_j b_j r'_j|\epsilon_j-\epsilon'_j|
              \le C W(d/h+\ell^{-\theta}+h^\alpha+P d^a).
$$
按 (2) 加上投影及长度差，得到全自旋弦长的同一加权估计。

最后在 $S$ 上先更新偶点再更新奇点，按[两次独立集更新](../sampling/sparse.md#使自旋完全相等)。每次用条件熵链式、Pinsker 和加权 Cauchy，点权 $b_j\le27$ 或 $w_j\le1$，故额外费用至多 $C\sqrt{W D}$。外部不同时的逐点条件核之差由邻居弦长和控制，第一轮更新后的额外邻居费用由第一轮的 $b$ 权覆盖。于是取 $\ell=\lceil d^{-a/(3+\theta)}\rceil$ 得 (1)。

## 对任意独立于自旋的抽样设计

令 $\mathcal R$ 先按任意分布取一份子集 $A\subset S$，再报告 $A$ 及 $A$ 上的完整自旋。选择只须独立于自旋，集合内部可有任意依赖。写 $w_i=\Pr(i\in A)$。由 (1) 在同一份耦合上取共同的 $A$，有
$$
      \boxed{\quad
      \|\nu\mathcal R-\pi_S\mathcal R\|_{\rm TV}
                    \le C W^{1-c}(w_*D)^c .
          \quad}                                                   \tag{3}
$$
若完全不抽样则左侧为零。右侧不读最小抽样概率或集合大小。
