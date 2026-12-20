# 任意有限分量的独立相遇二阶矩只付一个普通泡图

取有限无自环图，零场自由铁磁球面模型，$2\le N<\infty$，$0\le J_e\le J_*$，顶点度至多 $\Delta$。允许周期图。所有常数只依赖 $N,\Delta,J_*$，不要求正边权有一致下界。采用[三色六点比较](universalwire.md)的记号，
$$
 G_{ij}=\langle s_i^1s_j^1\rangle,\quad q_i=s_i^1s_i^2,\quad
 H_{ab}(x)=\langle s_a^1s_b^2 q_x\rangle,\quad
 M_f^\alpha=\sum_i f_i s_i^\alpha,\qquad S_f=\langle (M_f^1)^2\rangle.
$$
两枚第一色外腿 $a,b$ 的球面配对展开，除以真空配分，给带一条开放链的正测度 $\mu_{ab}$，质量 $G_{ab}$。用任意非负权 $f$ 对两端求和，除以 $S_f>0$ 得概率 $\mathbb P_f$。沿开放链数顶点出现次数 $L_x$，首尾均计，零长链只计一次。令
$$
 p_x=\mathbb P_f(L_x>0)=\frac{N+2}{S_f}\sum_{a,b} f_a f_b H_{ab}(x).
$$
后一等式见[拆开一点](universalwire.md#拆点的积分规则)，适用于 $N=2$。独立按 $\mathbb P_{f'}$ 抽第二条链，用撇号表示各量。给定非空有限集 $D$，写
$$
 I=\sum_{x\in D}L_xL'_x,\qquad
 P=\sum_{x\in D}p_xp'_x,\qquad
 B_D=\|(G_{ij}^2)_{i,j\in D}\|_{\ell^2\to\ell^2}
 \le\max_{i\in D}\sum_{j\in D} G_{ij}^2 .
$$
$P$ 是共同访问的不同点数的期望。

**定理。** 有
$$
 \boxed{\quad
 P\le\mathbb EI\le C P,\qquad
 \mathbb EI^2\le C B_D\,P\,\log^2(e |D|/P) .\quad}                     \tag{1}
$$
$P=0$ 时右端为零。因而当 $P>0$，
$$
 \mathbb P(I>0)\ge c\,P/[B_D\log^2(e |D|/P)] .
$$
还将证明对任意 $h_x\ge0$ 及 $p\ge1$ 的单链占用界
$$
 \boxed{\quad
 \left\|\sum_x h_x L_x\right\|_{L^p(\mathbb P_f)}
 \le Cp\left(\sum_{x,y} h_x h_y G_{xy}^2\right)^{1/2} .\quad}           \tag{2}
$$
(1) 的关键是保住 $P$，避免在短距离求和时出现整个 $|D|$ 或单链的一访和。下文还给出 XY 普通链上以荷二泡图替代 $B_D$ 的版本。

## 有源边重数的联合控制

每条边的指数按幂展开，保留副本编号、阶乘分母及颜色。每点的球面矩给所有配对相同系数
$c_N(r)=1/[N(N+2)\cdots(N+2r-2)]$，$2r$ 是包含标签的总度数。配对只连接同色，$c_N(0)=1$。固定任意有限列坐标外腿，按相应源积分归一时，令 $n_e$ 是边的总副本数。对固定 $u\ge0$ 和任意边集 $F$，
$$
 \mathbb E_{\rm src}\exp\left(u\sum_{e\in F} n_e\right)
 \le C_{u,N,J_*}^{\,|F|}.                                           \tag{3}
$$
若源积分为零，按未归一不等式理解。先给定各坐标绝对值，对符号求和后各颜色在每点有指定的奇偶约束。再给定每边每色的奇偶性，允许的取值上各边各色的重数权独立，参数 $\lambda=J_{ij}|s_i^\alpha s_j^\alpha|\le J_*$，权为 $\lambda^m/m!$。将 $\lambda$ 换成 $e^u\lambda$，偶类与奇类的质量比各为双曲余弦比和双曲正弦比，两者一致有界，奇类在零处按连续延拓。对每个奇偶配置相乘并求和即得 (3)。这同时适用于球面配对展开，因为固定边重数后把配对求和恰为原球面矩。

## 每个活跃点只插一对标签

令 $A$ 是非空顶点集，$m=|A|$。存在常数 $C$ 使
$$
 \mathbb E_f\prod_{x\in A}(L_x e^{L_x})
 \le \frac{C^m}{S_f}
 \left\langle M_f^1 M_f^{\alpha(m)}\prod_{x\in A}q_x\right\rangle ,
 \qquad
 \alpha(m)=\begin{cases}1,&m\ \text{偶},\\2,&m\ \text{奇}.\end{cases} \tag{4}
$$
先固定两端和图，在每个 $x\in A$ 选一次开放链的访问，即选一对接合。以 $a$ 为起点沿链走，每过所选接合就换一次颜色一、二，把选中的接合拆为两对，分别接到该处新增的一条第一色和一条第二色标签。原链上所有中间段按此规则重着色，闭圈保持原色。允许某段长度为零。外端 $a$ 不变，$b$ 变为 $\alpha(m)$。在输出上把每个标记处两枚新增标签的配偶接回，再从 $a$ 追踪，即可识别所有选中的接合并恢复原链的第一色。两个新增标签在像中不会相互配对。保留边副本编号和标签，故无需记录标记的排列，也没有 $m!$ 费用。

原来 $x$ 处若有 $r_x$ 对，则输入配对权相对输出多 $N+2r_x$。又 $L_x\le r_x\le 1+\frac12\sum_{e\ni x} n_e$。全部倍率连同 $\prod_{x\in A}e^{L_x}$ 至多为 $C^m\exp(C\sum_{e\in F} n_e)$，其中 $F$ 为所有接触 $A$ 的边，$|F|\le\Delta m$。对输出放宽连接条件后使用 (3)，再对两端求和得到 (4)。$m=1$ 结合一访式特别给出 $\mathbb E_f L_x\le C p_x$ 和
$$
 \mathbb E_f(e^{L_x}1_{\{L_x>0\}})\le C p_x .                        \tag{5}
$$

## 对任意占用权求指数矩

记 $b^2=\sum h_x h_y G_{xy}^2$，$Q=\sum h_x q_x$，$b>0$。因 $G_{xx}=1/N$，有 $\max h_x\le Nb$。取 $0\le t\le c/b$，$c$ 足够小。在
$$
 e^{t\sum h_xL_x}=\prod_x[1+(e^{th_xL_x}-1)]
$$
中逐个使用 $e^{th_xL_x}-1\le t h_x L_x e^{L_x}$。用 (4) 后，同一集合的无序标签恰好由 $Q^m/m!$ 展开中的互异项计一次。重复项的坐标矩非负，加入后得到
$$
 \mathbb E_f e^{t\sum h_x L_x}
 \le S_f^{-1}\left\langle
 (M_f^1)^2\cosh(CtQ)+M_f^1 M_f^2\sinh(CtQ)
 \right\rangle .
$$
由[四腿矩阵](../continuity/cut.md)对同窗测试，$\langle(M_f^1)^4\rangle\le3 S_f^2$，第二色同理。故右端至多 $C'\langle e^{2Ct|Q|}\rangle^{1/2}$。由[无迹二次场指数矩](tensorpressure.md)在上述范围内一致有界，积分尾概率即得 (2)。$b=0$ 平凡。

## 用二访核的一行作测试权

写 $R_{xy}=\mathbb E_f L_x L_y$。从 (5) 对 $1\le u\le2$ 有
$\|L_x\|_u\le C p_x^{1/u}$。固定 $x\in D$，取 $h_y=1_D(y) R_{xy}$，对 $p\ge2$ 用 Hölder 和 (2)，得
$$
 \sum_{y\in D}R_{xy}^2
 =\mathbb E_f L_x\sum_y h_y L_y
 \le Cp_x^{1-1/p} p\sqrt{B_D}
       \left(\sum_{y\in D}R_{xy}^2\right)^{1/2}.
$$
这一步把对访问事件作条件化的损失压到 $p_x^{-1/p}$。对另一条链同理。由独立性和逐行 Cauchy–Schwarz，
$$
 \mathbb E I^2=\sum_{x,y\in D}R_{xy}R'_{xy}
 \le Cp^2 B_D\sum_{x\in D}(p_xp'_x)^{1-1/p}
 \le Cp^2 B_D |D|^{1/p} P^{1-1/p}.                                  \tag{8}
$$
取 $p=\max(2,\log(|D|/P))$ 即证 (1)。一阶式直接来自 (5) 和独立性。若 $P=0$，每点的乘积几乎处处为零。

## 三维 XY 的荷二版本

取 $N=2$ 的最近邻临界 $\beta_\chi$，有限自由盒包含 $D=Q_R=[-R,R]^3\cap\mathbb Z^3$ 以及两窗支撑，记全空间自由态
$$
 K^{\rm circ}(x)=\langle z_x^2\bar z_0^2\rangle,\qquad
 Y_R=\sum_{x\in Q_R} K^{\rm circ}(x),\qquad z_x=e^{\mathrm i\theta_x}.
$$
则上述两条独立球面链还有
$$
 \boxed{\qquad
 \mathbb EI^2\le C\,P\, Y_R\log(2R)
                 \big[\log(e |Q_R|/P)\big]^C .\qquad}                \tag{9}
$$
此处 $P$ 仍用实际有限盒的一访概率。常数依赖固定模型，且与盒大小、磁窗及 $R$ 无关。

首先对支撑于 $Q_R$ 的 $h\ge0$ 证明
$$
 \left\|\sum h_x q_x\right\|_{2p}\le (Cp)^C\, b_*,
 \qquad b_*=\|h\|_2\sqrt{Y_R\log(2R)},\quad p\in\mathbb N,\ p\ge1.    \tag{10}
$$
这里 $q_x=\tfrac12\sin(2\theta_x)$。展开后取绝对值，各个中性 Fourier 矩由 Ginibre 增边单调性受全空间值控制。在[逐点隔离半径界 (1)](isolation.md)中取 $2p$ 个双荷，每个标签指向一个最近的其它标签。记 $b_r=(Y_r/|Q_r|)^{1/2}$，$W_{xy}=b_{\max(1,|x-y|_\infty)}$。每点付 $h_x$ 和出边的 $W_{xy}$。舍去最近性限制后，按该文末节的二进壳求和，
$$
 \sup_y\sum_x W_{xy}^2\le C Y_R\log(2R).
$$
因此入树每个叶子求和至多 $C b_*$。对圈，令 $D_h=\operatorname{diag}(h)$，则
$$
 \|D_h^{1/2} W D_h^{1/2}\|_{\rm HS}^2
 =\sum h_x h_y W_{xy}^2\le C b_*^2 ,
$$
其中用 $2h_xh_y\le h_x^2+h_y^2$。每个长度 $k\ge2$ 的圈是这个矩阵的 $k$ 次幂的迹，至多 $(C b_*)^k$。图数至多 $(2p)^{2p}$，得到 (10)。这一步保留了权的二范数，允许权取二访核的一行。

其次，(10) 只给伸展指数尾，故改用有限阶展开。令 $k\ge1$，$Z=\sum_x h_x L_x$。在 $Z^k$ 中按出现过的点集 $A$ 分组，每点出现 $n_x\ge1$ 次，$\sum n_x=k$。由 $L_x^{n_x}\le n_x! L_x e^{L_x}$ 抵消多项系数中的分母，使用 (4)，再用 $h_x^{n_x}\le h_x\|h\|_\infty^{n_x-1}$，
$$
 \mathbb E_f Z^k
 \le k!\sum_{m=1}^k \binom{k-1}{m-1}
  \|h\|_\infty^{k-m}\frac{C^m}{m! S_f}
 \left\langle M_f^1 M_f^{\alpha(m)} Q^m\right\rangle .
$$
组合数是 $m$ 个正整数之和为 $k$ 的方案数。Cauchy–Schwarz 和 (10) 使末尾的期望至多 $C S_f [(Cm)^C b_*]^m$，且 $\|h\|_\infty\le C b_*$。因此 $\|Z\|_k\le(Ck)^C b_*$。回到 (8) 的逐行证明，取 $k=\lceil\max(2,\log(|D|/P))\rceil$，得 (9)。

固定 $R$ 和两窗先取自由盒穷竭，(1) 与 (9) 可以对左端取上极限。其右端 $P$ 由一访四腿公式传极限，无需求无限体积路径的唯一性。对常值同窗 $f=f'=1_{Q_R}$，由 $H_{xx}(x)=1/[N(N+2)]$、所有项非负及 $S_f\le |Q_R|^2$ 得 $P\ge c |Q_R|^{-3}$，故 (9) 中全部损失只为 $\log(2R)$ 的固定次幂。一般 $N$ 可先对固定窗取[周期端点](../continuity/endpoint.md)的热力学极限，再考察 $R$ 增长，(1) 保持原样。只有 (9) 的隔离半径输入用到 XY 的临界性。

## 与磁场亏损的距离

(1) 与 (9) 的两条链分别来自两个独立系统。对 XY，球面一访概率也等于圆周普通单流的一访概率，这由 $N=2$ 时 $H_{ab}(x)=\langle z_a z_b\bar z_x^2\rangle/4$ 及单分量二点的因子 $1/2$ 得到。故同窗时 $P$ 与[差方向相遇矩](countbound.md)中的融合平方和相同。但差方向两条链是由两份流合并后再配对出来的，(8) 中二访核的乘积等式没有在那种律下证明。这里得到的相遇概率下界尚不能直接用作磁场四阶亏损下界。
