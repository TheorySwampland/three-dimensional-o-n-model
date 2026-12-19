# 沿一条首达历史同时检验稀疏探针

采用[撤场后补探针](localprobe.md)的三维临界 XY、零场点积 $G_p$、正场 $h$、磁化 $M$、$H=(hM)^{-1/3}$、指数质量 $m$、$v=1/(mH)$。在有限自由盒内，从原点按[吸收过程](absorption.md)首次到达第 $t$ 层，记到达点 $i$ 和当时削弱参数 $p$。$E$ 表示首达事件。对格点集合 $D$ 记
$$
 A_p(i,D)=\frac h{m_{p,h}(i)}\sum_{y\in D}p_y G_p(i,y).
$$
以下的 $D$ 可以根据到达时的全部历史选择，无须位于 $i$ 附近。

## 结论

若 $Q=hM\xi^3$ 在零附近一致有界，且 $v$ 足够大，则对 $b=\lfloor H v^{3/4}\rfloor$，有
$$
 \boxed{\quad
 \limsup_{t\to\infty}\limsup_{\Lambda\uparrow\mathbb Z^3}
 \mathbb E\!\left[
    \sup_{D\subset\{|y_1-t|\le b\}}
    \frac{A_p(i,D)}{1+|D|/H^3}\ \middle|\ E\right]\le C v^{-1/4}.
 \quad}                                                               \tag{1}
$$
特别地在半径 $aH$ 的盒上，原来的 $C_a v^{-1/5}$ 改进为 $C(1+a^3)v^{-1/4}$。同时控制的还有整带中对根响应最大的 $\lfloor H^3\rfloor$ 个格点，其横向分布任意。

## 逐个系数的正性

取任意状态 $p$，记 $m_i=m_{p,h}(i)>0$。取包含 $D$ 的集合 $S$，假设 $D$ 到 $S^c$ 的最大模距离大于 $s$。记 $\epsilon$ 为条件终点落在 $S$ 的概率，$F_s(h)$ 为全格只在半径 $s$ 的盒外有纵场 $h$ 时中心的磁化。无须假设 $Q$ 有界，就有
$$
 \boxed{\quad A_p(i,D)\le 2e\,(1+2|D|/H^3)\,\epsilon
                +2\frac{|D|}{H^3}\frac{F_s(h)}{M} .
 \quad}                                                               \tag{2}
$$
这里 $H\ge1$，空集合显然成立。

撤去 $S$ 内全部场，记剩余模型的期望为 $\langle\cdot\rangle_0$，纵向均值和截断响应记为 $m^0,C^0$。按[撤场比较 (3) 前](localprobe.md)有 $m^0(i)\ge m_i(1-\epsilon)$，且 $m^0(y)\le F_s(h)$ 对 $y\in D$ 成立。令 $D'$ 是 $D$ 的任意子集，$|D'|\le H^3$，写 $X_y=\cos\theta_y$ 和 $U=h\sum_{y\in D'}p_y X_y$。关键是
$$
               \operatorname{Cov}_0(X_i,U^k)\ge0 \qquad(k\ge1).
$$
事实上余场接到同一个幽灵点后，各 $X_y$ 是到该点的余弦，任意有限个的乘积都按非负系数展开成整数荷的余弦。对每一项用 Ginibre 协方差不等式，再把次数相同的项相加。因而可以在 $e^U$ 的展开中只保留线性项，
$$
 \begin{aligned}
 h\sum_{y\in D'}p_y C^0(i,y)
 &\le \operatorname{Cov}_0(X_i,e^U)\\
 &=\langle e^U\rangle_0\left(
     \frac{\langle X_i e^U\rangle_0}{\langle e^U\rangle_0}-m^0(i)\right)
 \le e\,\epsilon m_i .
 \end{aligned}
$$
补回 $D'$ 上的原场后全部磁化不超过原场读数，括号因而至多为 $\epsilon m_i$，且 $\log\langle e^U\rangle_0\le hM |D'|\le1$。将 $D$ 分成至多 $1+2|D|/H^3$ 个这样的集合。每次都在**同一个撤场图**上计算左侧，故可以直接相加。由
$$
 G_p(i,y)\le 2\langle X_i X_y\rangle_0
           \le 2 C^0(i,y)+2m_i F_s(h)
$$
即得 (2)。这消去了用整个补场区间平均时出现的局部磁化项。

## 取层带

取 $S=\{|y_1-t|\le2b\}$，$s=b$。如[首达检测](detector.md)，在 (1) 的顺序下 $\mathbb E[\epsilon\mid E]$ 的上极限至多为 $e^{2mb}-e^{-m(2b+1)}$，故对 $m(b+1)\le1$，(1) 左端无条件至多为 $C[m(b+1)+F_b(h)/M]$。这里的体积归一和求上确界都在条件平均以前完成。

在 $\beta_\chi$ 假设 $Q$ 有界，由[远端磁化比较](localprobe.md)的状态方程及滑动红外估计有 $F_b(h)/M\le C(H/b)^{1/3}$。选取 (1) 的 $b$ 即得结论。于是若真实自由侧壁柱的刚度无界，在[纪录归约](length.md)的 $m=c_*/R$ 上，$v\ge c\mathcal T_R\to\infty$，整条带中任意 $O(H^3)$ 个格点都必须同时有趋零的上述读数。尚未建立与此相反的正下界。
