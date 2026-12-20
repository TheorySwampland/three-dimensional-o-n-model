# 首达割面的正测度与自由子图容量

**研究稿，待复核。** 本文证明无条件的正源删点上界。删去任意 $S$ 时，上界中只需考察支于首达面的正测度，能量核取整个 $S$ 的自由二点。与[所需的正源比较](criticalcapacity.md)相比，尚需把这个核换成全图二点在 $S$ 上的限制。末节给出换核所需的一个精确误差式。

## 首达测度

有限自由图，零场，单位圆自旋 $z_i$，先验为独立 Haar 概率，边权 $\exp(J_{ij}\operatorname{Re} z_i\bar z_j)$，$0\le J_{ij}<\infty$。任取保留集 $D$，记 $S=V\setminus D$，
$$
 G_{ij}=\mathbb E z_i\bar z_j,\qquad
 G=\begin{pmatrix}F&C\\C^{\mathsf T}&H\end{pmatrix},
 \qquad B=G^D,\qquad A=G^S,
$$
后两者均取诱导子图的自由二点。对 $D$ 上非负源 $w$ 写 $c=C^{\mathsf T}w$。令 $I\subseteq S$ 为与 $D$ 中承载 $w$ 的连通分量有正耦合边相接的点集。下列向量大小均逐项理解。

存在支于 $I$ 的非负向量 $k$ 和 $L\ge0$，满足
$$
 \boxed{\qquad A k\le c\le H k,\qquad
          w^{\mathsf T}(F-B)w+L\le k^{\mathsf T} c .\qquad}              \tag{1}
$$
因此有以下两个容量上界，常数均为一。
$$
 \begin{aligned}
 w^{\mathsf T}(F-B)w+L
 &\le \inf_{h\ge0:\ (Ah)|_I\ge c|_I} h^{\mathsf T}c,\\
 w^{\mathsf T}(F-B)w+L
 &\le \sup_{\mu\ge0:\ \operatorname{supp}\mu\subseteq I}
            (2\mu^{\mathsf T}c-\mu^{\mathsf T}A\mu)
 \le c^{\mathsf T}A^{-1}c .
 \end{aligned}                                                          \tag{2}
$$
第一行因 $k^{\mathsf T}c\le k^{\mathsf T}Ah\le c^{\mathsf T}h$，可在整个 $S$ 上放置试探源 $h$。第二行在上确界中取 $k$ 即得，最后配方并用正密度给出的正定性。若 $I$ 为空则取 $k=0$。特别地，
$$
 w^{\mathsf T}(F-B)w+L
 \le (\max_I c)^2
 \left(\min_{\nu\ \text{为 } I\ \text{上概率}}\nu^{\mathsf T}A\nu\right)^{-1}
                                                                            \tag{3}
$$
在 $I$ 非空时成立，直接按 $\mu$ 的总质量优化即可。

## 证明与精确余项

记 $T_{ia}=J_{ia}/2$，$i\in D,a\in S$。从 $w$ 发出指定正标签，在 $D$ 的自由图按[指定端头的配对](feedback.md#一个指定端头的配对)走到同侧指定负标签 $i$。连同起点权和所有积分标记记路径测度为 $d\omega_i(p)$，总质量 $(Bw)_i$。路径可以反复访问同一点、也可零步。每次从点 $x$ 离开或在 $x$ 终止，都按配对递推在 $x$ 留下一个因子 $\sqrt s$。令 $r_x=r_x(p)$ 为这些因子的乘积，未走到的点以及 $S$ 中各点取一。用上标 $p$ 表示每条边改为 $r_xJ_{xy}r_y$ 后的量。定义
$$
 \rho_p=\frac{Z_V^p/Z_D^p}{Z_V/Z_D},
$$
其中 $Z$ 是相应自由配分函数。它在 $(0,1]$。事实上把全部跨割耦合乘 $t$，在 $t=0$ 时该比为一，$\log\rho_p$ 的导数为
$$
 \sum_{i\in D,a\in S}J_{ia}\big(r_i C^p_{ia}(t)- C_{ia}(t)\big)\le0
$$
，由 Ginibre 单调性得到。令
$$
 d\kappa_a(p)=\sum_{i\in D}T_{ia}\rho_p\,d\omega_i(p),\qquad
 k_a=\int d\kappa_a(p),\qquad
 L=\sum_{i\in D} w_i\int(1-\rho_p)\,d\omega_i(p).
$$
路径只能从带源的分量出发，故 $k$ 支于 $I$。

令 $r w$ 表示逐点乘积。在全图中从 $w$ 出发，走到与目标配对或首次跨入 $S$，以先发生者为准。则
$$
 \begin{aligned}
 c_b&=\sum_{a\in I}\int H^p_{ab}\,d\kappa_a(p) \qquad(b\in S),\\
 w^{\mathsf T}(F-B)w+L
    &=\sum_{a\in I}\int [(C^p)^{\mathsf T}(r w)]_a\,d\kappa_a(p).
 \end{aligned}                                                           \tag{4}
$$

为核对第一次越边的常数，沿用[首次跨层路径式 (5)–(7)](../ising-iii/tilt.md)。在全图配对递推中，把首次越边 $i\to a$ 暂换成配到 $D$ 中额外的目标 $i$。此前每次经过 $i$，这个额外标签产生的 $\sqrt s$ 恰是该次经过对边 $ia$ 的削弱。最后一次在 $i$ 的动作由移动改成终止，因多一个外部标签，标记 $s$ 的幂不变。由此提出未削弱边权 $T_{ia}$，其余路径边权及标记与 $d\omega_i$ 相同。路径留下的配分比则由 $Z_D^p/Z_D$ 改成 $Z_V^p/Z_V$，故另乘 $\rho_p$。原来的真实目标若在 $D$，每次在其位置取标记还会多乘 $\sqrt s$，给出 $r w$。首次越边后剩下的两标签在削弱后的全图中配对，正给 (4) 的积分。若真实目标在 $D$ 还可不越边便结束，贡献为 $\sum_i w_i\int\rho_p\,d\omega_i=w^{\mathsf T}Bw-L$。各展开非负，可按箭头总数求和，毋须假设无限游走的收敛速度。

由 $A\le H^p\le H$ 和 $(C^p)^{\mathsf T}(r w)\le c$，式 (4) 证明 (1)。第二式中的终点源还可换为任意 $g\ge0$，同时左端换为
$$
 w^{\mathsf T}(F-B)g+\sum_i g_i\int(1-\rho_p)\,d\omega_i(p).
$$
这时右端至多为 $k^{\mathsf T}C^{\mathsf T}g$，同一个首达测度可用于所有终点源。

## 嵌套与换核

若 $S_0\subseteq S$，$D_0=V\setminus S_0$，可将 $w$ 在 $D_0\setminus D$ 延零。由单调性，
$$
 w^{\mathsf T}(G-G^{D_0})w\le w^{\mathsf T}(F-B)w
$$
（左端各核按源支撑取值），故可先扩大删除集，再在 (2)–(3) 中只计算面 $I$ 的容量。反之，允许把 $D$ 中不承载 $w$ 的全部连通分量并入 $S$，左端的自由二次型完全不变。该操作允许面测度用更大自由图计算能量。

若把 (2) 第二行最后的 $A^{-1}$ 换成 $H^{-1}$，并舍去 $L$，就得到所需的正源删点比较。为保留这一步的补偿，取非负预测 $h$ 使 $\mathbb E|w^{\mathsf T}z_D-h^{\mathsf T}z_S|^2$ 在 $h\ge0$ 上最小，故 $Hh\ge c$ 且 $h^{\mathsf T}(Hh-c)=0$。对允许有符号预测的最优值 $V_G(w)=w^{\mathsf T}Fw-c^{\mathsf T}H^{-1}c$，由 (4) 得
$$
 \begin{aligned}
 V_G(w)-w^{\mathsf T}B w
 &\le -L-k^{\mathsf T}(Hh-c)\\
 &\quad+\sum_{a\in I}\int
 \left[(H-H^p)h-\big(c-(C^p)^{\mathsf T}(r w)\big)\right]_a
                 d\kappa_a(p).
 \end{aligned}                                                          \tag{5}
$$
实际上把 $V_G$ 换成该非负预测的残差就是等式。证明只需将第二行积分展开，利用 (4) 得两行合计为 $w^{\mathsf T}(F-B)w-h^{\mathsf T}c$。式 (5) 只有 $(H-H^p)h$ 是正误差，保留了同一路径上跨侧响应的损失及未越边路径的配分损失 $L$。本文没有证明这些损失能吸收该正误差。有限图推导均未用临界性，不能直接排除三维临界坏尺度。
