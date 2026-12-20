# 整个低能带的磁矩和大荷末段的不同落点

**研究稿，待复核。** 三维零场最近邻铁磁 XY 取 $\beta_\chi$，用[磁二点严格幂 (1)](magneticpower.md)中的 $0<\varepsilon<1/2$。用[主文](proof.md)的自由侧壁 $B_R=[-4R,4R]^2\cap\mathbb Z^2$ 和原格点时间，横边各占半权。记 $P=K_R/\lambda_0$，$\Pi_E=\mathbf1_{[0,E]}(-\log P)$，含所有整数荷。对任意整数 $k\ge1$、任意 $B_R^k$ 上的复张量 $c$，
$$
 Z_{\mathbf x}=\prod_{i=1}^k e^{\mathrm i\omega_{x_i}},
 \qquad A_c=\sum_{\mathbf x} c_{\mathbf x}Z_{\mathbf x}.
$$
点可重合，张量无需对称性。以下常数除注明外只依赖模型。

## 定理

令 $D_b(x,y)=(1+|x-y|_\infty)^{-b}$。任意 $E,F\ge0$，$s=E+F$，有
$$
 \boxed{\begin{aligned}
 \|\Pi_E A_c\Pi_F\|^2
   &\le (C s)^k\langle |c|, D_\varepsilon^{\otimes k}|c|\rangle
          \le (C' s)^k \|c\|_{4/(4-\varepsilon)}^2,\\
 \|\Pi_E Z_{\mathbf x}\Pi_F\|^2
   &\le [C s^{1+\varepsilon} k^{-\varepsilon}]^k .
 \end{aligned}}                                                       \tag{1}
$$
此外，完全放开输出能量仍有
$$
 \boxed{\qquad
  \|A_c\Pi_E\|^2\le C^k
  \langle |c|,(kD_{1+\varepsilon}+E D_{\varepsilon})^{\otimes k}|c|\rangle .
 \qquad}                                                              \tag{2}
$$
例如 $A_f=\sum_x f_x e^{\mathrm i\omega_x}$，$|\operatorname{supp} f|\le d^2$ 时，
$$
 \|A_f^k\Pi_E\|^{2/k}\le C d^{1-\varepsilon}(k+Ed)\|f\|_2^2 .
$$
后一式由 (2) 对乘积张量应用，每行按距离从近到远求和即得。特别在 $E\lesssim k/d$，整个能带里任意单位态的 $2k$ 阶矩均受严格降幂后的 Wick 量级控制。(1) 的第一式对偶给带中任意两单位向量 $\phi,\psi$ 之间张量 $(\langle\phi,Z_{\mathbf x}\psi\rangle)_{\mathbf x}$ 的 $\ell^{4/\varepsilon}$ 范数平方至多 $(C's)^k$，没有截面大小因子。

## 两个时间排列

设 $G_t(x,y)=\langle z_y\psi_0,P^t z_x\psi_0\rangle$ 为无限长自由柱点积，$z_x=e^{\mathrm i\omega_x}$。每个 $G_t$ 都是半正定且逐项非负的矩阵。对正偶数 $L$ 置
$$
 W_L=2\sum_{j\ge0}G_{(2j+1)L},\qquad V_L=G_0+2\sum_{j\ge1}G_{jL}.
$$
有
$$
 \begin{aligned}
 \|P^{L/2}A_cP^{L/2}\|^2
     &\le k^k\langle |c|,W_L^{\otimes k}|c|\rangle,\\
 \|A_cP^{L/2}\|^2
     &\le k^k\langle |c|,V_L^{\otimes k}|c|\rangle .
 \end{aligned}                                                        \tag{3}
$$
第一式为[交替插入 (1)](tensor.md)。第二式将每对正负插入放在同一时刻，给出细节以说明没有额外的阶乘或端荷依赖。

在 Fourier 基中逐项取绝对值，可按 $|c|$ 证明算子范数界。固定输入荷 $a$，以 $e_a=z_o^a$ 为端向量。令 $D=A_{|c|} P^{L/2}$，则 $D^*D$ 在这个扇区有严格正矩阵元（零张量平凡），由紧性与非负首向量，
$$
 \|D|_a\|^2=\lim_{n\to\infty}\langle e_a,(D^*D)^n e_a\rangle^{1/n}.
$$
右边括号内为长 $nL$ 的自由柱积分除以 $\lambda_0^{nL}$，无荷归一化所剩因子 $\langle1,P^{nL}1\rangle\le1$。在 $(j+1/2)L$、$0\le j<n$ 各插 $k$ 根正腿和 $k$ 根负腿，两端另有 $|a|$ 根异侧异号外腿。对标号腿用复 Wick 上界，再增边至无限长柱。

每个双射配对项是两侧位置张量 $|c|^{\otimes n}\otimes\mathbf1_o^{\otimes |a|}$ 之间的收缩，每条配对边为时差对应的 $G_t$。逐边分开正平方根，用 Cauchy–Schwarz，再对双射和作同一不等式，得到两侧平方和的几何平均。去掉平方和中各腿伙伴互异的要求只增加结果，各项都是半正定矩阵张量积的二次型。于是每个内腿的矩阵由全部伙伴矩阵之和控制，其中内伙伴之和按半正定序至多 $k V_L$，含同时刻的 $kG_0$。端伙伴额外贡献至多 $|a|\|G_0\|e^{-mt} I$，$t$ 为到该端的距离，$m=E_1(R)>0$。由 $V_L\ge G_0>0$（真空严格正且各 $z_x$ 线性无关），各腿可多付 $1+C_{R,k,L,a}e^{-mt}$，乘积对 $n$ 有界。端腿本身的矩阵和由几何级数控制。故两边平方和各至多
$$
 C_{R,k,L,a}'\left(k^k\langle |c|,V_L^{\otimes k}|c|\rangle\right)^n .
$$
固定所有参数先取 $n$ 次根极限，然后才对输入荷取上确界，即得 (3)。

## 全能量及任意阶

增边至全格自由态及磁二点严格幂给 $G_t(x,y)\le C(1+t+|x-y|_\infty)^{-1-\varepsilon}$，于是逐项有
$$
 W_L(x,y)\le \frac{C}{L}(L+|x-y|_\infty)^{-\varepsilon},
 \qquad V_L\le C D_{1+\varepsilon}+\frac{C}{L}D_\varepsilon.
$$
若 $0<s\le k$，取 $L$ 为不小于 $k/s$ 的最小正偶数。由 (3) 第一式，在两侧截断能量后移去 $P^{L/2}$，平方范数代价为 $e^{Ls}\le e^{3k}$。代入 $W_L$ 的界，便有 (1) 的两个算子界，第二个只取对角元。$s=0$ 时用整体旋转。

对 (2)，任取整数 $j\ge1$。对带内单位向量 $\psi$ 用概率测度 $|\psi|^2 d\omega$，由矩的单调性有
$$
 \|A_c\psi\|^{2j}\le\|A_c^j\psi\|^2
 \le e^{LE}(jk)^{jk}\left[\langle |c|,V_L^{\otimes k}|c|\rangle\right]^j .
$$
最后一步用 (3) 第二式于 $c^{\otimes j}$。当 $0<E\le k$ 时取 $j=1$，$L$ 为不小于 $k/E$ 的最小正偶数。当 $E=0$ 直接令 $L\to\infty$。当 $E>k$ 时取 $L=2$，$j=\lceil E/k\rceil$，于是 $jk\le2E$ 且 $E/j\le k$。取 $j$ 次根得 (2)。这些矩阵代换只在非负张量上逐项作，不需要新核的半正定性。当 $s>k$ 时，(2) 及 $D_{1+\varepsilon}\le D_\varepsilon$ 又给 (1) 首个算子界，单项式界此时由酉性即得。

为证 (1) 的范数比较，置 $b=\varepsilon$，$p=4/(4-b)$，$p'=4/b$。在平面格点上
$$
 \sum_{x,y}|f_x| D_b(x,y)|h_y|\le C_b\|f\|_p\|h\|_p .
$$
确实，将两函数各按模递减排序，以名次 $[2^i,2^{i+1})$ 分组，不足补零。第 $i$ 组最大值不超过 $2^{-i/p}a_i$，其中 $\sum a_i^p\le C\|f\|_p^p$，由前一组及首项知。另一函数同取 $b_j$。大小至多 $2^i,2^j$ 的两组，$i\le j$ 时核总和至多 $C 2^i2^{j(1-b/2)}$，故各组贡献至多 $C a_i b_j 2^{-b|j-i|/4}$，反序对称。用几何卷积的 $\ell^2$ 界及 $\ell^p\subset\ell^2$ 得证。逐坐标应用 $\ell^p\to\ell^{p'}$ 界，因 $p\le p'$，Minkowski 允许将新产生的 $p'$ 范数移到外层，常数至多 $C_b^k$。这证明 (1)。

## 近线性谱下的落点散布

给定 $A<\infty$，设 $1\le q\le A R$ 且 $E_q\le A q/R$。在[两份流末段 (3)](tensor.md#全部末段同时落在一个集合)取端荷 $q,0$，端点在同一横向点。从长 $2n$ 的右端沿差方向 $q$ 条有标号的末段逆溯至首次到中层，记无序落点重集为 $\mathcal X$。对任一指定重集 $\mathbf x$，有
$$
 \limsup_{n\to\infty}\Pr(\mathcal X=\mathbf x)
 \le|\langle\psi_q,Z_{\mathbf x}\psi_0\rangle|^2
 \le \left(\frac{C_A q}{R^{1+\varepsilon}}\right)^q .                 \tag{4}
$$
第一步是在中层停止配对，反向所有右末段后按时间反射取两份首投影，无额外排列因子。第二步用 (1)。特别，对每个确定集合 $S\subseteq B_R$，全部落在 $S$ 中的概率上极限至多 $[C'_A(|S|+q)/R^{1+\varepsilon}]^q$，用重集数即可。

还有对事后选择区域的结果。将截面固定分成边长 $\lfloor R^{\varepsilon/4}\rfloor$ 的方块，边界块可截短。令 $N(\mathcal X)$ 为有落点的块数。充分大 $R$ 时，
$$
 \boxed{\qquad
 \limsup_{n\to\infty}
 \Pr\{N(\mathcal X)\le\varepsilon q/8\}
 \le R^{-\varepsilon q/8}.
 \qquad}                                                             \tag{5}
$$
若 $d=\lfloor\varepsilon q/8\rfloor=0$ 则事件为空。否则至多 $(CR^2)^d$ 种选择即可覆盖至多 $d$ 个块的所有可能，可重复选块。这些块内至多 $d R^{\varepsilon/2}$ 个点，大小 $q$ 的重集数至多 $(C R^{\varepsilon/2})^q$。乘 (4) 并用 $q\le A R$，上界为 $C_A'{}^q R^{-\varepsilon q/4}$，吸收常数即得 (5)。

在刚度纪录半径，由[原柱近线性谱](../lee/spectrum.md)及均摊角差 $\mathcal T_R\le C R$，可对每个 $1\le q\le\lfloor\mathcal T_R\rfloor$ 使用上述结论。先定 $R,q$ 取长柱极限，常数对全部这些荷一致。(5) 迫使正比例的末段落在不同的增长方块里，仍允许这些方块在整个截面上占很小的面积。尚未给出共处的超线性能量代价。临界性通过普通二点的严格幂进入，只有红外 $1/r$ 时，时间求和不能给出这里的截面一致幂界。
