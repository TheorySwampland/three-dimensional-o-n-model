# 红外振幅、自由场与齐向边界

## 二分结论

取[高温端点](endpoint.md)中 $N=2,3,4$ 的任一选定态。取 $N=1$ 时，也可使用下述频率与调和论证，条件是所取临界 Ising 态由可和高温态局部收敛而来，并具备下文列出的反射与配对条件。记 $g(x)=\mathbb E(s_0\cdot s_x)$，$X_n=\sum_{|x|_\infty\le n}g(x)$。存在确定常数 $A\ge0$ 使

$$
 \lim_{n\to\infty}\frac{X_n}{n^2}=A B,
 \qquad B=\int_{[-1,1]^3}\frac{dx}{4\pi |x|}.
 \tag{1}
$$

$|x|$ 表示欧氏长度。未经方差定标的场

$$
 \Psi_R(f)=R^{-5/2}\sum_{x\in\mathbb Z^3}f(x/R)s_x
$$

沿**全部实数** $R\to\infty$ 在强 Schwartz 对偶上收敛，任意联合 Schwartz 矩也收敛。极限是高斯场，协方差为

$$
 \mathbb E[\Psi^i(x)\Psi^j(y)]
 =\frac{A\delta_{ij}}{4\pi N|x-y|}.
 \tag{2}
$$

$A=0$ 时这里指零场。由此有二分。

* 若 $A>0$，则[端点的盒归一场](endpoint.md)也沿全部格距收敛，极限为 $N$ 个独立的等强度无质量高斯自由场，单分量强度为 $1/(NB)$，即 (2) 中 $A/N$ 换成 $1/(NB)$。任意确定性正单位的任一非零弱子列极限只与它相差正数倍。
* 若有任何非高斯非零子列极限，则必有 $A=0$，即 $X_n=o(n^2)$。当 $N=2,3,4$ 时，下文的格点 Ward 估计还推出 $m^+(\beta_*)=0$。从而所有零场自由与周期近似有同一局部极限，包括固定温度 $\beta_*$ 的自由态。此处只给出必要条件。$A=0$ 本身没有排除改用较大单位后得到高斯子列的可能，也没有证明 $\beta_m=\beta_*$。

证明分三步。频率夹逼依赖立方反射正性与非负二点函数。空间旋转和互异点实解析性采用 [Qiu, arXiv:2612.26587v1, Theorem 1.1](https://arxiv.org/pdf/2612.26587v1#page=3)。高阶高斯性直接由零范数、调和性和两组配对估计得到。

## 一，窄锥频率夹逼

令 $g_j$ 为趋向选态的高温可和二点函数，$\widehat g_j(p)=\sum_x g_j(x)e^{ip\cdot x}$，$F_j(t)=\widehat g_j(te_1)$。根据[频率比较](../../infrared/scale.md)，对所有 $j$，

* $\widehat g_j$ 非负并随每个 $|p_i|\in[0,\pi]$ 不增。$t^2 F_j(t)$ 不减，$F_j(1/n)\asymp X_{n,j}$，常数与 $j,n$ 无关。
* 在 $x_1+x_2$ 为偶的子格，关于对角法向的谱单调性给
  $$
  \widehat g_j(a,b,c)+\widehat g_j(a+\pi,b+\pi,c)
  \ge \widehat g_j(a+b,0,c)
  $$
  对 $a,b\ge0$、$a+b\le\pi/2$ 成立，另两坐标同理。

这里需要对移频项付**加法常数**。折回频率立方体后两个移频坐标的绝对值至少 $\pi/2$，故该项至多 $F_j(\pi/2)\le F_j(1)\le C X_{1,j}\le 27 C$。合并两次得

$$
 F_j(|p|_1)-C'\le \widehat g_j(p)\le F_j(|p|_\infty)
 \qquad (|p|_1\le\pi/2).
 \tag{3}
$$

上界在整个频率立方体成立。又 $F_j(t)\le C''/t^2$，且 $0<s\le t\le\pi$ 时

$$
 (s/t)^2 F_j(s)\le F_j(t)\le F_j(s).
$$

故可在 $(0,\pi]$ 的紧子集上一致抽取 $F_j\to F$。同时 $\widehat g_j$ 被可积的 $C''/|p|_\infty^2$ 控制，频率测度的弱极限由每个格点位移上的 $g_j\to g$ 唯一确定。该极限有密度 $\widehat g$，(3) 对 $F,\widehat g$ 几乎处处成立。这里 $F$ 由高温轴向极限定义，不把三维密度在零测度的轴上的任意取值当成定义。

置

$$
 A=\lim_{t\downarrow0}t^2F(t).
$$

该极限因单调性与有界性存在。$X_n\asymp F(1/n)$，故若 $A=0$ 已得 (1)，若 $A>0$ 则 $X_n\asymp n^2$。下面将求出精确常数，因而最终 $A$ 与抽取 $F$ 的子列无关。

对任意 $R\to\infty$，在 $[-\pi R,\pi R]^3$ 定义 $h_R(q)=R^{-2}\widehat g(q/R)$，外面延为零。它们被 $C/|q|_\infty^2$ 控制，任一局部测度弱极限的密度 $h$ 由 (3) 满足

$$
 \frac{A}{|q|_1^2}\le h(q)\le \frac{A}{|q|_\infty^2}
 \quad\text{几乎处处}.
 \tag{4}
$$

固定紧集上两侧的极限可直接用支配收敛。对 $\widetilde f_R(q)=R^{-3}\sum_x f(x/R)e^{iq\cdot x/R}$，单分量协方差等于

$$
 \frac1N\int h_R(q)\,\widetilde f_R(q)
    \overline{\widetilde u_R(q)}\,\frac{dq}{(2\pi)^3}.
$$

在上述频率立方体内，$\widetilde f_R$ 有一致的任意幂衰减。对最大坐标作 $m$ 次离散分部求和，差分的 $R^{-3}$ 加权绝对和至多 $C_{m,f}R^{-m}$，且 $|e^{iq_i/R}-1|\ge 2|q_i|/(\pi R)$。在紧集上则由 Riemann 和一致收敛到 $\widehat f$。故 $h/N$ 正是相应子列的单分量谱密度。

由于 $n=\lfloor R\rfloor$ 时 $n^3 X_n/R^5$ 一致有界，$\Psi_R$ 是[盒归一场](endpoint.md)乘一个有界数。先取场与该数的收敛子列，得到矩收敛与空间旋转不变性。故 $h$ 为径向函数，几乎处处写成 $H(|q|)$。由 Fubini，对几乎每个半径 $r$，(4) 对球面上几乎所有方向成立。任意窄的轴向锥都有正球面测度，沿允许方向趋于一条坐标轴，两个界都趋于 $A/r^2$，故 $H(r)=A/r^2$。用 $(-\Delta)^{-1}$ 在三维的基本解，得到 (2)，含所有接触项在内。

最后，$R=n$ 时二点位移测度为 $\frac1{N n^2}\sum_x g(x)\delta_{x/n}$，共同平移的中心测度是 $n^{-3}\sum_y\delta_{y/n}$。正测度收敛和 (2) 的盒边界零质量给出 (1)。这证明 $A$ 与辅助频率子列无关。

## 二，调和性迫使任一极限高斯

$A=0$ 时每个非负测试的二阶矩已消失，所有极限都是零场。现在设 $A>0$，固定一个极限并只看第一分量。写 $C(x,y)=A/(4\pi N|x-y|)$，$S_k$ 为其欧氏矩测度，$W_k$ 为协方差 $C$ 的 Wick 和。单轴 Wick 上界给 $0\le S_k\le W_k$，两边均无对角质量。$S_k$ 在两两不同的构形上有实解析密度。下文在该区域中把测度和密度同记。

**调和性。** 取支撑紧含于正时间半空间的实光滑测试 $f$，$\vartheta$ 表示时间反射。因 $C$ 为基本解且两个支撑分离，

$$
 \mathbb E[\Psi^1(\vartheta\Delta f)\Psi^1(\Delta f)]=0.
$$

反射正半定内积的 Cauchy–Schwarz 给 $\mathbb E[\Psi^1(\vartheta\Delta f)P]=0$，其中 $P$ 为正时间内任意涂抹场多项式。故 $\Delta_{x_1}S_k=0$ 在第一点位于负时间而其余点位于正时间的互异构形上成立。由实解析性与三维有序互异构形空间的连通性，它在全部互异构形上成立。Wick 和也逐点满足同一调和方程。

**可去奇点。** 奇数阶由内部对称消失。设 $k\ge4$ 为偶数，已知 $S_{k-2}=W_{k-2}$。固定两两不同的 $x_2,\ldots,x_k$，考察

$$
 u(x_1)=S_k(x_1,\ldots,x_k)-W_k(x_1,\ldots,x_k).
$$

令 $x_1$ 趋于固定的 $x_j$。取组 $D=\{1,j\}$ 和其余标签，单色[跨组估计](cluster.md) (1) 给出

$$
 |S_k-C(x_1,x_j)S_{k-2}(x_{D^c})|
 \le \sum_{P:\ 1j\notin P}\prod_{ab\in P} C(x_a,x_b).
$$

格点不等式先在非负测试上取极限，再由密度连续性转成互异点逐点不等式。对 $W_k$，相同的右侧正是扣掉 $1j$ 边后的和。由归纳两项中的潜在极点完全相消，故 $u$ 在每个 $x_j$ 附近有界。它是三维有限去点空间上的调和函数，逐个点可去，延拓为全空间调和函数。无穷远处 $|u|\le W_k=O(|x_1|^{-1})$，Liouville 定理给 $u=0$。归纳即成，且无接触质量把等式推广到完整矩测度。

单分量由次高斯矩确定性得到高斯律。对 $N=2$ 用[两轴旋转缺口](../gaussian.md)，对 $N=3,4$ 用[两块夹逼](cluster.md)得到全向量联合高斯。因此所有子列给同一律，紧性与矩一致可积性给全格距收敛。这个步骤对 Ising 只需单轴证明，亦可用[两副本配对](../cluster.md)获得同样的跨组估计。没有调用无质量 Wightman 场的额外分类定理。

## 三，正边界的格点 Ward 控制

这一节只适用于连续旋转自旋 $N=2,3,4$。对任意固定 $\beta$，取零场铁磁有限近似的平移不变局部极限 $\mu$，容许近似温度趋于 $\beta$。记 $G_\mu(x,y)=\mathbb E_\mu(s_x\cdot s_y)/N$。对有限域 $D$ 的正边界态，记 $L$ 为纵向，$U$ 为一条横向轴，$m_x(D)=\mathbb E_D^+L_x$。由[外部正场夹逼](endpoint.md)的证明，固定 $D$ 后把有限近似中 $D$ 以外所有顶点的纵场送至无穷，可得

$$
 0\le \mathbb E_D^+[U_xU_y]\le G_\mu(x,y)\qquad(x,y\in D).
 \tag{5}
$$

此比较无需 $m^+=0$。它只用加纵场时横向二点不增。

令 $\eta$ 为 $D$ 中实函数，在内边界为零，$\mathcal R_\eta$ 为逐点速度 $\eta_x$ 的 $L,U$ 平面旋转，取 $\mathcal R_\eta L_x=-\eta_xU_x$，$\mathcal R_\eta U_x=\eta_xL_x$。记 Gibbs 指数为 $B_D$。球面 Haar 分部积分给出

$$
 \begin{aligned}
 \sum_x f_x\eta_xm_x(D)
 &=-\mathbb E_D^+\left[\left(\sum_x f_xU_x\right)\mathcal R_\eta B_D\right],\\
 \mathbb E_D^+[(\mathcal R_\eta B_D)^2]
 &=-\mathbb E_D^+[\mathcal R_\eta^2 B_D]\\
 &=\beta\sum_{xy\text{ 内边}}(\eta_x-\eta_y)^2
 \mathbb E_D^+[L_xL_y+U_xU_y]\le \beta\sum_{xy}(\eta_x-\eta_y)^2.
 \end{aligned}
$$

外场项消失因为 $\eta$ 在内边界为零。对非负 $f$，由 Cauchy–Schwarz 和 (5)，

$$
 \left(\sum_x f_x\eta_xm_x(D)\right)^2
 \le \beta\sum_{xy}(\eta_x-\eta_y)^2\sum_{x,y} f_x f_y G_\mu(x,y).
 \tag{6}
$$

取 $D=Q_{2R}$，$f=\mathbf1_{Q_R}$，$\eta=\min(1,2-|x|_\infty/R)$ 于 $D$ 内，外面为零。离散梯度平方和至多 $C R$。对 $x\in Q_R$，有 $D\subset x+Q_{3R}$，按正边界区域单调性，$m_x(D)\ge m_0(Q_{3R})$。代入得

$$
 m_0(Q_{3R})^2\le \frac{C\beta}{N}\frac{X_{2R}}{R^2}.
 \tag{7}
$$

若某列 $X_{2R}/R^2\to0$，则 $m^+(\beta)=0$。[零磁化夹逼](endpoint.md)随即识别所有普通零场自由和周期极限。若 $m^+(\beta_*)>0$，则对高温端点选态由 (1)、(7) 必有 $A>0$，上述证明给出高斯自由场及全格距收敛。不能从 $m^+=0$ 单独推出 $A=0$。

## 方法边界

频率的轴向极限和整个三维谱密度在同一组选定的高温态上抽取。并未假定不同高温选态给同一个 $A$。若沿某一选态有 $A=0$，则 $N=2,3,4$ 时由 (7) 和零磁化夹逼，端点的零场自由与周期局部极限事实上全部一致。若 $m^+>0$，所有高温侧选态的盒归一场均由 (1)–(2) 给出同一高斯律，未定标的振幅可以在论证中依赖选态。

对 Ising，前两步需要可和高温态趋于临界态、立方与两类镜面反射正性、非负二点、单轴 Wick 与跨组比较。有限零场铁磁 Ising 的 Wick 和跨组比较见[两副本证明](../cluster.md)，高温侧与临界自由态的识别可用 Griffiths 体积和温度单调性。第三步涉及连续内部旋转，没有直接的二值自旋版本。
