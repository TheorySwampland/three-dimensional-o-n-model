# 磁化阈值的无场侧选态

本节把[高温端点](endpoint.md)和[红外二分](infrared.md)推广到 $N=2,3,4$ 的齐向边界磁化阈值本身。空间为三维，零场最近邻铁磁单位自旋。定义

$$
 \beta_m=\inf\{\beta\ge0:m^+(\beta)>0\}.
$$

即使未证明 $N=3,4$ 的磁化率或自发磁化随温度单调，也有 $0<\beta_*\le\beta_m<\infty$。选取任意 $\beta_j\uparrow\beta_m$，在每个 $\beta_j$ 先取零场自由边界热力学极限，再选其任意局部弱子列极限 $\mu_m^-$。则

* $\mu_m^-$ 是 $\beta_m$ 的平移、立方与内部 $O(N)$ 不变 Gibbs 态，具备坐标点面、键面和面对角点面的反射正性，磁化率发散，并满足[端点估计](endpoint.md) (1)。
* 规范向量场满足同样的全阶聚簇与 OS 重构，至少有一条格距子列给出非零 Wightman 二点分布。
* $X_n/n^2$ 有极限。若极限为正，则规范向量场沿全格距收敛到无质量高斯自由场。若极限为零，则 $m^+(\beta_m)=0$，所有普通零场自由与周期近似有同一局部极限，允许温度同时趋于 $\beta_m$。
* 对 XY，$\mu_m^-$ 正是固定 $\beta_m$ 取的自由态。对 $N=3,4$，在未证 $m^+(\beta_m)=0$ 时，这里没有将所选临界态等同为固定 $\beta_m$ 的唯一自由或周期极限。

## 局部固定与二点衰减

$\beta<\beta_m$ 时 $m^+(\beta)=0$，由[零磁化夹逼](endpoint.md)已有共同的零场自由和周期极限 $\mu_\beta$。先在包含 $Q_R$ 和 $y\notin Q_R$ 的足够大有限零场自由图中，给 $y$ 一点加纵场 $t\to\infty$。原图 $O(N)$ 不变，故

$$
 \mathbb E[s_0\mid s_y]=g(0,y)s_y,
 \qquad
 \lim_{t\to\infty}\mathbb E_{t e_y} L_0=g(0,y).
$$

这里 $L_x=e\cdot s_x$，等式由稳定子对称、球面齐性与取点积得到。把 $Q_R$ 外其余点也施加趋于无穷的纵场，只会增加 $\mathbb E L_0$，因非负齐向场中的纵向乘积正关联。于是穷竭后

$$
 0\le g_\beta(y)\le m_0^+(Q_R,\beta)\qquad(y\notin Q_R),
$$

故 $g_\beta(y)\to0$。这一步只用对**纵场**的比较，无需把一簇边的点积耦合单调加大。

## 不要求可和的频率估计

共同自由态继承全部所需镜面反射正性。逐坐标的协方差是 $g_\beta/N$，取 $\sqrt N\,s^1$ 时为 $g_\beta$。因上述衰减，沿每个坐标和面对角方向，条件一维谱测度在零频率的原子系数积分为零。因此[条件谱与离轴代表的推导](../../infrared/sharpness/extension.md)完全适用。它给出总谱绝对连续、离坐标平面的连续密度 $f$，以及

$$
 F(t)=\lim_{\varepsilon\downarrow0} f(t,\varepsilon,\varepsilon),
 \qquad X_n\asymp F(1/n),\qquad
 X_n/n^2\le C X_r/r^2\quad(1\le r\le n).
$$

该推导中使用的粗倍增可按[端点证明](endpoint.md)的块方差 Cauchy–Schwarz 得到。所有常数可与 $\beta<\beta_m$ 无关，因 $g_\beta(0)=1$。若 $\beta_m=\infty$，任意有限 $\beta$ 均有零磁化与共同热力学极限。端点证明的周期格球冠下界迫使固定 $x$ 的 $g_\beta(x)\to1$ 随 $\beta\to\infty$，与 $X_n\le C n^2$ 矛盾。

取 $\mu_m^-$ 时，所有固定有限和的界、正配对上界与反射正性都传到极限。取 $\sqrt N\,s^1$ 作频率比较时各常数与 $\beta$ 一致。为使用[窄锥频率夹逼](infrared.md)，还要把相对的频率常数改成加法常数。对 $a,b,c>0$、$a+b+c<\pi/2$，在对角子格比较 $(a,b,c)$ 与 $(a+b-\varepsilon,\varepsilon,c)$。移频项至多 $F(\pi/2)\le C$，故

$$
 f(a,b,c)\ge f(a+b-\varepsilon,\varepsilon,c)-C
 \ge f(a+b+c-2\varepsilon,\varepsilon,\varepsilon)-2C
 \ge f(a+b+c,\varepsilon,\varepsilon)-2C .
$$

取 $0<\varepsilon<\min(a,b,c)$ 后令其趋零。于是 $F(|p|_1)-2C\le f(p)\le F(|p|_\infty)$ 几乎处处在低频成立。$F(t)$ 递减、$t^2F(t)$ 递增及 $f\le C/|p|_\infty^2$ 都已由条件谱得出。沿选定的同一组 $\mu_{\beta_j}$ 抽取 $F_j$ 的局部一致极限，三维谱测度以各格点 Fourier 系数确定。[红外二分](infrared.md)第一节其余步骤原样适用。对每个固定 $\beta<\beta_m$，这也直接给出其 $X_n/n^2$ 极限及未定标高斯结论，包括 $A=0$ 的情形。

## 磁化率的端点发散

对任意 $\gamma$ 满足 $m^+(\gamma)>0$，由[周期磁化率与正边界](endpoint.md)的压强比较，$\chi_L(\gamma)\to\infty$ 沿全部偶边长成立。由逆磁化率 Lipschitz 界，每个 $\beta<\beta_m$ 有

$$
 \limsup_{L\to\infty}\chi_L(\beta)^{-1}
 \le 6(\beta_m-\beta).
$$

只需求使 $m^+(\gamma)>0$ 的 $\gamma$ 的下确界，不用此集合为区间。若 $\chi(\mu_\beta)$ 有限，则切面收缩给 $\chi_L(\beta)\to\chi(\mu_\beta)$，因该温度下周期局部极限已唯一。若无限，下面的下界显然也成立。故

$$
 \chi(\mu_\beta)\ge [6(\beta_m-\beta)]^{-1}.
$$

若 $\mu_m^-$ 的二点可和，则固定某个 $R$ 的切面系数小于 $1/2$。沿所选 $\beta_j$ 对充分大 $j$ 有系数小于 $3/4$，故可迭代得到一致指数尾，与上述下界矛盾。因此 $\mu_m^-$ 的二点不可和，每层切面系数至少一，得 $X_n\ge cn$。同样由逆磁化率 Lipschitz 界在 $\beta_m$ 本身取极限，得 $\chi_L(\beta_m)\to\infty$。故固定 $\beta_m$ 的任意周期局部极限也不可和，否则对应子列有一致切面收缩。

点态上界 $g(x)\le C X_n/n^3$ 当 $|x|_\infty=n$ 时由 [Qiu, Proposition 5.1、式 (28)](https://arxiv.org/pdf/2612.26587v1#page=19) 得到，验证与[高温端点](endpoint.md)相同。其余场紧性、矩收敛、反射正性、聚簇、非退化纪录子列及红外二分于是适用。该证明没有排除 $\beta_*<\beta_m$ 的可能。
