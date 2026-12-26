# 插入与完整白噪声共用一部分高精度噪声

**研究推导，待复核。** 在[两端二阶的白噪声响应](dual.md)中允许局部插入与测试共用高斯噪声。这对应精细表降幅成粗表时的[一次共同噪声](../exit/joint.md)。这里仅用一份共形基场，先把微分算子自配对中移去，再处理插入位置的空间积分。对共用的标签数没有上界。

## 实验

固定 $1<2\Delta<3/2$ 的非高斯 XY 共形候选以及标准柱曲率的一致上界，$\alpha=3/2-\Delta$。记 $\mathcal U=L^2(\mathbb R^3;\mathbb R^2)$，$Z$ 为其上的实等距高斯过程，独立于真磁场。在半径 $m\ge1$ 的盒内读 $W(g)=\Phi(g)+Z(g)$。令 $\mathcal K$ 为可分实 Hilbert 空间，取
$$
      D:\mathcal K\longrightarrow L^2(B_1;\mathbb R^2),\qquad
       (U_{s,x}g)(z)=s^{-3/2}g((z-x)/s),\qquad
            D_{s,x}=s^\alpha U_{s,x} D .
$$
设 $\|D\|\le C$、$\|D_{s,x}\|\le1$。给每个 $x$ 一份 $\mathcal K$ 上的等距高斯噪声 $\zeta_x$，独立于真场，满足
$$
            \mathbb E[ Z(g)\zeta_x(u)]=\langle g,D_{s,x}u\rangle .
$$
可由共用的 $Z$ 和一份另外的高斯噪声通过 $(I-D_{s,x}^*D_{s,x})^{1/2}$ 实现，不对不同 $x$ 之间另作要求。

令 $H=H(\Phi|_{B_1},\zeta)$ 为二阶测试，$H_{s,x}=H(\mathscr D_{s,x}\Phi,\zeta_x)$。$\mathscr D_{s,x}$ 表真磁场作支撑半径 $s$、中心 $x$ 的归一采样。以 $\bar H$ 表先平均私有噪声的函数。要求内部 $O(2)$ 在 $\mathcal K$ 上正交作用，$D$ 交错该作用与两色普通作用，$H$ 为同时不变的读数。写 $\Pi$ 为给定全部指定 $W$ 的预测。

对 $\chi$ 支于任一半径 $1/32$ 球，且 $C^1$ 有界，存在只依赖 $H,D$ 的 $c_D(H)$，使
$$
 \boxed{\quad
    \left\|s^{-3}\Pi\int\chi(x)(H_{s,x}-\bar H_{s,x})\,dx
                       -c_D(H)\,\Pi N_\chi\right\|_2
                        \le C s^\eta\|H\|_2,
          \qquad 0<s\le1/64 .
     \quad}                                                        \tag{1}
$$
这里 $\Pi N_\chi$ 是[局部振幅导数的二阶密度](divergence.md#格胞结论)，可先在有限格胞上定义，再投影极限。其在完整白噪声上的意义是给任意有限光滑柱函数变化 $\Phi(g)\mapsto\Phi(g)+u\Phi(\chi g)$ 的一阶响应。特别，先令 $F$ 为任意完整报告测试，则
$$
 \left| s^{-3}\int\mathbb E[(H_{s,x}-\bar H_{s,x})F]\,dx
                             -c_D(H)N(F)\right|
                 \le C m^3 s^\eta\|H\|_2\|F\|_2 .                   \tag{2}
$$
事实上仅 $B_s(x)$ 遇到测试盒才有共用噪声，用 $O(m^3)$ 片分割加起来即得。

## 只保留有限次噪声

先取有界 $H$ 且 $\|H\|_2=1$，$\chi$ 位于球心零附近。只观测格宽 $d\le s$ 的格胞方向，取[共同外侧细分](dual.md#平方权的使用)，仍以 $b$ 为分片宽度。将 $H$ 按 $\zeta$ 的 Hermite 次数分成系数 $H_k(\Phi)\in\operatorname{Sym}^k\mathcal K$，采用
$\operatorname{He}_k/\sqrt{k!}$ 的正交归一。给定真场和全部格胞噪声 $\xi$，每一项换成
$$
         \frac1{\sqrt{k!}} F_{k,x}:\operatorname{He}_k(\xi_I),
       \qquad F_{k,x}=(P_dD_{s,x})^{\otimes k}
                                  H_k(\mathscr D_{s,x}\Phi),
$$
$P_d$ 为内侧格胞方向的正交读数。确实 $(\chi,x)$ 的支撑使全部共用分量落在内侧，条件高斯平均在 $k$ 次上取相关矩阵的 $k$ 次对称幂。这也适用于无限 $\mathcal K$，先在有限个方向上验证，再二阶逼近。各 $H_k$ 的逐真场范数至多为 $\|H\|_\infty$。

$k=0$ 给出 $\bar H$。取 $J$ 固定且 $\alpha J>3$，$k\ge J$ 的全部余项在普通二阶中至多为 $C_J s^{\alpha J}$。对每个 $1\le k<J$，按[插入噪声张量 (2)–(3)](polish.md#高斯次数与放大精度)，给出 $\mathscr V,W_I$ 后的分子为
$$
    \frac1{\sqrt{k!}}\delta_\gamma^k T_{1/\rho} L(F_{k,x}),
                   \qquad \rho=4 .
$$
该式除以 $h$ 后的真实二阶范数至多为 $C_k\|L(F_{k,x})\|_*$，并可先在 $x$ 积分。

由[平方权 (2)](dual.md#平方权的使用)及条件两副本界有
$$
             \limsup_{b\downarrow0}\|L(F_{k,x})\|_*
                    \le C_k\|F_{k,x}\|_2\le C'_k s^{k\alpha}.
$$
$\|\cdot\|_*$ 中取撤回时所需固定密度权。$F_{k,x}$ 的每一输出标签只能在 $B_{Cs}(x)$ 中出现，因此[散度前的积分 (3)](divergence.md#从最近坐标取一枚散度)对第一槽即可再得 $s^{3/2}$。故 $k\ge2$ 时积分后二阶至多 $C s^{2\alpha+3/2}$，指数严格大于三。以上各上极限可在固定 $s,d$ 时先对 $x$ 积分，原始 $H$ 有界时存在一致大界。

## 一次噪声及其磁投影

$D H_1$ 是以 $L^2(B_1;\mathbb R^2)$ 为值的真场函数。将其第 $a$ 色在最低磁层第 $j$ 个方向作投影。内部不变性给出
$$
               p_j((D H_1)^a)=\delta_{aj}\,g,\quad
                 \|g\|_{L^2(B_1)}\le C\|H\|_2,\qquad
                          c_D(H)=\int g(z)\,dz.
$$
以 $\gamma_{i,x}=\langle h_i,U_{s,x}g\rangle_{L^2}$ 表空间系数。$F_{1,x}$ 是奇测试向量，将 $B_s(x)$ 恢复单位球后，其第 $i$ 坐标的最低磁分量等于 $s^\alpha\gamma_{i,x}e_{j(i)}$。因此由[清零 (2) 与磁点 (3)](numerator.md#扣掉最低奇层)得到
$$
  \limsup_{b\downarrow0}
      \left\| L(F_{1,x})-
                 s^{\alpha+\Delta}
                       \big(\gamma_{i,x} B_{j(i)}(x)\big)_{i\in I}
                  \right\|_*\le C s^{\alpha+\Delta+\eta_0}.
$$
此处先减去最低磁分量的固定光滑准备，再用[平方权](dual.md#平方权的使用)在整个向量范数上取代略高于二阶的矩，$\eta_0>0$。被减项的支撑也要求 $C_i$ 遇到 $B_s(x)$，故积分前后的误差同样有额外的 $s^{3/2}$ 因子。主项中
$$
       s^{\alpha+\Delta}\gamma_{i,x}
                      =\int h_i(z)g((z-x)/s)\,dz .
$$
于是[接触核的卷积 (5)](divergence.md#积去接触核)完全适用。这里 $g$ 紧支且二阶有界，故有该步所用的任意正阶加权一阶矩。$\chi$ 加权积分所得主项是 $s^3 c_D(H) B^\chi$，误差 $O(s^{3+\eta_1})$。撤回时 $\delta_\gamma T_{1/\rho}$ 将 $B^\chi$ 恰送到 $N_\chi$ 的分子。合并各项得到 (1)。

先投影回有限格胞表并送 $b$ 趋零。再以有界测试逼近二阶测试，左端在固定 $s$ 连续，$c_D$ 也连续。最后令有限格胞递增到全部白噪声，左侧取条件期望的鞅极限即得。
