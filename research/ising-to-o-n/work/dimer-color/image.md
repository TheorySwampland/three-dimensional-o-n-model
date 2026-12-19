# 磁腿的镜像选择与触面端点

在零场 XY 的有限自由盒上沿格点面 $H$ 折叠，假设几何和耦合关于该面反射对称，且删去镜面后两半互不连接。取一侧 $L$，反射记为 $\vartheta$。本页比较两种离散数据。一种是把每根磁腿分别放在原位或镜像后的关联，另一种是在同一张配对图上哪些外腿直接互连、哪些先到镜面。结论包括一个无需净流方差上界的单流选择规则。

## 同一正测度下的全部镜像

给定 $2n$ 根带标签的外腿，物理电荷 $q_i=\pm1$，$\sum_iq_i=0$。令 $\epsilon_i=\pm1$ 表示外腿位于 $x_i\in L$ 或 $\vartheta x_i$，相应位置写作 $x_i^{\epsilon_i}$。允许每根外腿非负涂抹，先固定坐标。记
$$
 C(\epsilon)=\left\langle\prod_{i=1}^{2n}z_{x_i^{\epsilon_i}}^{q_i}\right\rangle .
$$
令 $S_w$ 为两张紧靠 $H$ 的缝流之和，从 $L$ 指向镜像一侧为正向。每个靠面的边以其镜面端点的函数值 $w$ 加权。用[带源计数](../infrared/source.md)定义
$$
 M_w(\epsilon)=\left[\prod_i z_{x_i^{\epsilon_i}}^{q_i};S_w\right].
$$

有与 $\epsilon$ 无关的正测度 $\nu$，其记录含有部分配对 $\pi$，在每个未配对标签 $i$ 上还记录一个镜面点 $b_i$。令 $V(\pi)$ 为配对覆盖的标签集，置
$$
 R_\pi(\epsilon)=\prod_{\{i,j\}\in\pi}
           \frac{1-q_iq_j\epsilon_i\epsilon_j}{2}.
$$
则
$$
 \boxed{\quad
 C(\epsilon)=\int R_\pi(\epsilon)\,d\nu,\qquad
 M_w(\epsilon)=\int R_\pi(\epsilon)
       \sum_{i\notin V(\pi)}q_i\epsilon_i w(b_i)\,d\nu .
 \quad}                                                            \tag{1}
$$
特别地，$M_1(\epsilon)=(\sum_i q_i\epsilon_i) C(\epsilon)$。

证明采用[镜面两套定向](../sector/fold.md#有限图的折叠参数)。固定折叠后的有标号重数，折叠保向的 $\eta$ 层外荷为 $q_i$，与原磁腿所在一侧无关。反向折叠的 $\alpha$ 层外荷为 $q_i\epsilon_i$，在内部点把所有进入与离开的半边均匀配对，面上不配对。忘掉 $\alpha$ 的方向，保留配对。每个内闭圈或两端均在镜面的开迹有两个方向。外腿互连段的方向在两端 $\alpha$ 荷异号时唯一，否则不可能。外腿到镜面的段则总有唯一方向。所有配对阶乘分母与外腿符号无关。取 $\nu$ 为按这些权、$\eta$ 定向数、重数权与原配分分母计数，并先忽略外腿互连段的方向相容性。$\pi$ 是互连外腿间的配对，其余标签的 $b_i$ 是首个镜面端点。这样方向相容性恰由 $R_\pi$ 给出。两层缝流之和在折叠后是 $\alpha$ 的向面净量，面面段的贡献在方向平均后为零，这证明 (1)。固定磁腿数时 $\nu$ 的总质量至多是 $2^n$ 倍全部 $\epsilon$ 上的 $C$ 平均。

## Walsh 系数的符号

对函数 $P$ 记 $\widehat P(S)=2^{-2n}\sum_\epsilon P(\epsilon)\prod_{i\in S}\epsilon_i$。把 $S$ 恰为 $\pi$ 中若干整对的并记为 $S\triangleleft\pi$，允许空并。由 (1)，偶数集 $S$ 满足
$$
 \widehat C(S)=(-1)^{|S|/2}\left(\prod_{i\in S}q_i\right)
       \int 2^{-|\pi|}\mathbf1_{S\triangleleft\pi}\,d\nu .
 \tag{2}
$$
奇数集 $S$ 满足
$$
 \widehat M_w(S)=(-1)^{(|S|-1)/2}\left(\prod_{i\in S}q_i\right)
       \int 2^{-|\pi|}
       \sum_{i\in S\setminus V(\pi)}
       w(b_i)\mathbf1_{S\setminus\{i\}\triangleleft\pi}\,d\nu .
 \tag{3}
$$
反奇偶的系数为零。因此
$$
 |\widehat M_w(S)|\le\|w\|_\infty
 \left|\sum_i q_i\widehat C(S\mathbin{\triangle}\{i\})\right| .
 \tag{4}
$$
这是按每个确定的反射子集得到的估计，不只控制将所有外腿放在同一侧时的通量。

## 相对 Wick 误差

允许涂抹后，$C_{\rm W}$ 表示按当前二点核作复 Wick 配对的结果。设 $B>0$，取
$$
 \delta=\max_\epsilon |C(\epsilon)-C_{\rm W}(\epsilon)|/B .
$$
Wick 每一对只连接物理异号的标签，因反射对称，其因子为
$$
 \frac{G_{ij}+G_{i,\vartheta j}}{2}
 +\epsilon_i\epsilon_j\frac{G_{ij}-G_{i,\vartheta j}}{2}.
$$
故 $\widehat C_{\rm W}(S)$ 只在 $\sum_{i\in S}q_i=0$ 时可能非零。由 (2) 对每个物理同号的二元集使用，再由 (4)，得到
$$
 \boxed{\begin{aligned}
 \nu\{\pi\text{ 含物理同号的一对}\}
 &\le 2^n\binom{2n}2\,B\delta,\\
 |\widehat M_w(S)|&\le 2n\|w\|_\infty B\delta
          \qquad\left(\left|\sum_{i\in S}q_i\right|\ne1\right).
 \end{aligned}}                                                     \tag{5}
$$
第一条用到正测度，第二条没有给定角流的方差或高阶矩。单流极限若有，只能保留所选镜像子集电荷为 $\pm1$ 的模式。对四根外腿，每个奇数子集都符合这个条件。由六腿开始有真正被排除的奇数子集。

## 同窗磁腿的二项分布

现在全部正腿都用 $f$，全部负腿都用 $g$，且两窗都在 $L$。设
$$
 U=G_{fg}>0,\qquad r=G_{f,\vartheta g},\qquad p=r/U,\qquad B=n! U^n .
$$
由[折叠的二点分解](../sector/fold.md#有限图的折叠参数)，$0\le p\le1$。在全部 $\epsilon_i=+1$ 的原始 $n$ 荷律下，已配对者必为物理异号，故未配对的正、负腿数相同，记为 $H$。设 $\delta\le1/2$，则
$$
 \boxed{\qquad
 d_{\rm TV}\big(\mathcal L(H),\operatorname{Binomial}(n,p)\big)
 \le C_n\delta .
 \qquad}                                                            \tag{6}
$$
确实，选定任意 $k$ 个负腿，只将这 $k$ 个移至镜侧。在所有内部直接配对均连接物理异号标签的记录中，此时方向相容当且仅当这 $k$ 个负腿全部通面。由 (5)，所求事件在原始律的未归一质量与该反射关联相差至多 $C_n B\delta$。反射关联的 Wick 值恰为 $n!r^kU^{n-k}=Bp^k$，原始律的总质量与 $B$ 相差至多 $B\delta$。于是任意 $k$ 个指定负腿都通面的概率为 $p^k+O_n(\delta)$。包含排除即得 (6)。给定 $H$ 后，通面的正标签集、负标签集和其余标签之间的双射在全部相容选择上均匀，来自两类标签分别可交换。

无需 $\delta$ 假设也有
$$
 \frac{|M_w(\mathbf1)|}{C(\mathbf1)}
 \le \operatorname{osc}(w)\,\mathbb E H .
$$
因为每份记录的通面端可以一正一负配成 $H$ 对。再用 (6)，此上界为 $\operatorname{osc}(w)(np+O_n(\delta))$。这些公式适用于先取有限自由盒再取极限的固定标记。涉及 $H$ 的律可先取子列，(6) 不要求路径本身有无限体积极限。二项分布只描述哪些外腿抵达镜面，尚未确定它们在面上的落点是否按单荷规律分布。
