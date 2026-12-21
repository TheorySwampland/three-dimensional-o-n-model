# 弱场开链在连续路径空间紧

采用[弱场占用定理](occupation.md)的全部设定，特别是固定有限整数 $N\ge2$，固定有序点 $\beta$，先取正场体极限再撤场。写 $R=h^{-1/2}$。以 $X_R(kh)=x_k/R$ 作线性插值，在 $T_R=h\ell$ 后常值延拓，$X_R$ 在本页指路径。令 $\omega(X,\delta)=\sup_{|s-t|\le\delta}|X(t)-X(s)|_\infty$。

## 结论

在按场腿取样的 $\Pr^\circ$ 下，对每个 $\epsilon>0$ 和 $0<\delta<1$，

$$
 \boxed{\quad
       \limsup_{R\to\infty}
          \Pr^\circ\{\omega(X_R,\delta)>\epsilon\}
       \le C \delta^{-2}\exp(-c\epsilon^2/\delta) .
 \quad}                                                               \tag{1}
$$

因而 $(T_R,X_R)$ 在 $\mathbb R_+\times C([0,\infty),\mathbb R^3)$ 上紧，路径用局部一致拓扑。以下为研究证明，待复核。这里仍未由占用测度本身断言行进顺序。使用[两个横向坐标](path.md)后能进一步识别整条极限路径。

## 整条路径的单面最大值

记 $M=\nu_{\beta,h}(s_0\cdot e_X)$，$K$ 为任一横向二点。按[两场腿换标号](../arm/visit.md#正场下的总长度)，由零出发的每一条路 $\gamma$ 的概率为 $h w(\gamma)/M$，$w$ 不限制终点。对任一带号格轴 $e$ 和正整数 $b$，

$$
       \Pr^\circ\{\max_{k\le\ell} e\cdot x_k\ge b\}
                       \le 2\Pr^\circ\{e\cdot x_\ell\ge b\}.           \tag{2}
$$

事实上在 $e\cdot y<b$ 的终点，所有触面路的质量至多为 $K(0,\vartheta y)$，$\vartheta$ 为关于 $e\cdot y=b$ 的反射，见[截面预测](../arm/visit.md#只观察六张平面)。直接在偶周期盒用两面证明，固定端点和步数上限送体积，再去掉步数上限即可。把这些界乘 $h/M$ 求和，恰得到终点在严格对侧的概率。再加上终点在面上和对侧的部分即证。

记 $H_R^e=\max_{t\le T_R}e\cdot X_R(t)$。令 $T$ 为率 $\alpha=m/(2d)$ 的指数变量，$B$ 为与之独立、生成元 $D\Delta$ 的三维布朗运动，$D=\rho/(2d)$。则

$$
 \big(T_R,Z_R,\mathcal L_R,(H_R^e)_e\big)
    \ \Longrightarrow\
 \left(T,B_T,\int_0^T\delta_{B_s}\,ds,
                  (\max_{s\le T}e\cdot B_s)_e\right).                \tag{3}
$$

前三项已有联合收敛，六个高度由 (2) 紧。任取联合聚点，每个极限高度至少为极限占用测度在相应方向的支撑上确界，因为中点全在对应闭半空间内。连续布朗路在正时长的占用支撑正是其像。另一方面 (2) 给出每个高度在任一正门槛处的上尾至多为布朗终点上尾的两倍。由一维反射原理，先固定时长再对独立时长积分，这恰是同一布朗最大值的上尾。各高度的几乎处处下界都须取等，得到 (3)。特别是对每个 $b>0$ 及 $0<a\le 5$，

$$
 \limsup_R\Pr^\circ\{T_R\le a,\ \max_{k\le\ell}|x_k|_\infty/R\ge b\}
                         \le C\exp(-c b^2/a).
                                                                         \tag{4}
$$

这个联合界保留了短时长条件。单独对所有时长的最大值作尾估计不足以得到 (1)。

## 任意一次切出的路段

对 $0\le i<j\le\ell$，写 $\gamma_{ij}$ 为从第 $i$ 步到第 $j$ 步的格路，按起点平移至零，保留全部步子。令 $F$ 为非负的格路函数，在零步路上取零。置 $b_h=6\beta+h$。有

$$
 \boxed{\begin{aligned}
  h\,\mathbb E^\circ\sum_{j=1}^{\ell} F(\gamma_{0j})
                 &\le b_h\,\mathbb E^\circ F(\gamma),\\
  h\,\mathbb E^\circ\sum_{i=0}^{\ell-1} F(\gamma_{i\ell})
                 &\le b_h\,\mathbb E^\circ F(\gamma),\\
  h^2\,\mathbb E^\circ\sum_{0\le i<j\le\ell} F(\gamma_{ij})
                 &\le b_h^2\,\mathbb E^\circ F(\gamma).
 \end{aligned}}                                                        \tag{5}
$$

这一步不要求有序。为说明常数，先在正场环面计一次给定有向格路 $\zeta:x\to y$ 的出现，$v$ 为包含首尾的访问表。对无指定外腿的整图，遍历每一条开链和两种定向。每格点的平均出现次数由[前缀删段式 (1)–(2)](../../phase-diagram/prefix.md#精确密度)的正场有限图计算给出，为

$$
 w(\zeta)\left\langle
       (h+\beta L_x^X)(h+\beta L_y^X)
                         -\beta^2 L_x^Y L_y^Y
                 \right\rangle^{[v]},
 \qquad L_x^a=\sum_{u\sim x} s_u^a .
$$

其中 $[v]$ 是按该路升维后的剩余律，仍只用前 $N$ 个坐标。这里删去的两端必须各自通向场腿，直接相连的部分由 $Y$ 项扣去，包含 $x=y$ 的重访。所扣项非负，故至多为 $b_h^2 w(\zeta)$。只要求起点是原链起点时，第一端直接接场腿，所得为 $h w(\zeta)\langle h+\beta L_y^X\rangle^{[v]}$，另一端相同。两端都指定即为 $h^2 w(\zeta)$。三种计算都只用一个横向颜色。分别除以每格点的平均场腿数 $hM$，再求和得 (5)。固定 $h$ 可由[链长尾 (8)](occupation.md#未改权的开链)先传有界截断，再用单调收敛。

## 从短段最大值到连续模

给定 $\delta,\epsilon$，取 $h<\delta/4$。若连续模超过 $\epsilon$，则有 $0\le i<j\le\ell$ 使 $(j-i)h\le2\delta$ 且两点间最大范数距离超过 $\epsilon R$。确实线段上任意两点间的坐标差不超过其两对端点间的最大坐标差。令 $F$ 检查一段的时长至多 $4\delta$、从其起点的最大位移至少为 $\epsilon R/2$。只要左端选在 $i$ 或之前 $\delta$ 时长内，右端选在 $j$ 或之后 $\delta$ 时长内，该检验都通过。

每个端点若离所对应的原链端不足 $\delta$，就只选那个原链端。否则至少有 $\lfloor\delta/h\rfloor$ 个选择。按两个端点是否固定，在整链、两种单端和双端四项中至少一项给出事件，于是

$$
 \Pr^\circ\{\omega(X_R,\delta)>\epsilon\}
       \le C(1+b_h/\delta)^2\,\mathbb E^\circ F(\gamma)
$$

由 (5) 成立。最后用 (4) 得 (1)。这也控制了可能只占趋零时长的往返远游。
