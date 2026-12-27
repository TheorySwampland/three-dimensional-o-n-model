# 小壳响应在直连桥上保留每次实际停止

**研究推导，待复核。** 取[末图的小壳响应](outlet.md#结论)的全部假设，特别为三维最近邻 $N=3,4$、零场同温偶周期端点极限、W、真面幂次间隔的有效余图 $q$、宽二荷纪录和外档条件，$b_s/g_s\to d>0$。记 $\mu=\mu^q_{U,P}$ 为一访归一的直连桥，$p$ 为它的末图。取内紧盒 $K$，按其内的定标时间 $t$ 读位置 $X_t=I_t/s$。另用 $\varphi_r,I_r,\gamma$ 及 $f_x^r=\varphi_r(\cdot-x)/I_r$ 作同页的小壳窗。

## 结论

对有界连续 $\psi$，有
$$
 \boxed{\quad
   \lim_{r\downarrow0}\limsup_s
       \int\sup_a
       \left|\int_{t>a,\, X_t\in K}
          \psi(X_t)\left(\frac{V_p(I_t,f_{X_t}^r)}{\gamma}-1\right)\,dt
                 \right|d\mu=0 .
        \quad}                                                     \tag{1}
$$
$a$ 用原始步列的实时间或只在 $K$ 内的钟都可。特别给定任意不预读停留及终点的停法 $\sigma$ 和报告权 $|J_\sigma|\le1$，可在 (1) 中换走第二根外端。令 $p'$ 表 $U\to z$ 这条桥的末图，则
$$
 \begin{aligned}
 &\int J_\sigma\int_{t>\sigma,\, X_t\in K}\psi(X_t)\,dt\ d\mu\\
 &\quad=\int d\ell(z)\!\int d\mu_{U,z}^q\, J_\sigma
       \int_{t>\sigma,\, X_t\in K}\psi(X_t)
            \frac{\varphi_r(z/s-X_t)}{\sqrt g\, I_r}
            \frac{V_{p'}(I_t,P)}{\gamma}\,dt+o(1).
 \end{aligned}                                                     \tag{2}
$$
右侧 $z$ 是未放大的格点腿；误差按先格距后壳半径的次序，对停法及报告一致。这里仍有末图的外端响应，不将它看成确定的常数。整条路径反向时结论也成立。

## 用一枚隔开的时间锚点

以 $L$ 表 $K$ 内的空间占时，$T=L(K)$。先限 $a_0\le T\le A_0$，其中 $0<a_0<A_0<\infty$。按[小占时费用 (4)](twohalf.md#切口前后)和时间高矩，保留的测度有界，所失的一访随 $a_0\downarrow0,A_0\uparrow\infty$ 趋零。$R_r$ 的总均值趋于同一份体积，由[一次响应 (4)](outlet.md#两种次数和一根额外腿)。在保留的测度上 $R_r(K)-T$ 的一次绝对积分也趋零，由该页的空间二阶式及 Cauchy。故放开这一步的损失可同时对两份钟支付。

沿先送格距后送 $r$ 的任意联合聚点，保留两份 $[0,1]\times K$ 上的测度
$$
    \Lambda=\lim\int\delta_{(u(t),X_t)}dt,\qquad
    \mathcal R=\lim\int\delta_{(u(t),X_t)}
                   \frac{V_p(I_t,f_{X_t}^r)}{\gamma}\,dt,
$$
$u(t)$ 是 $K$ 内累计时间除以 $T$。空间边缘相同，记作 $L$，由[空间等式 (1)](outlet.md#结论)对可数稠密测试即得。$\Lambda$ 时间边缘为 $T\,du$。$L$ 的高度边缘无原子，由层高矩；边界位置的一次量为零。由[两侧壳平均](twohalf.md#切口前后)，取该处壳列 $k_l$，使 $\sum_l\|k_l\|_1<\infty$。则在 $\Lambda$ 几乎处处，沿同一子列
$$
              \frac1n\sum_{l\le n}\int k_l(y-x)L(dy)\longrightarrow 2 .
$$
可在内盒逐次穷竭和对角选列，因每个固定的旧壳只给有限项，不影响平均。极限只看空间边缘，故对 $\mathcal R$ 几乎处处也成立。

为确定相同的时间坐标，取三处时间位置 $i,j,k$，其中 $k$ 与另两处的高度间隙至少 $\delta s$，$i,j$ 可以任意接近。取先 $i$ 后 $k$ 再 $j$ 或其反序的原始三次切口。在任一选定次序以 $T_{\rm ord}$ 记该量。则
$$
  \int\frac{T_{\rm ord}}{b^3}
            \left(1+\frac{V_p(i,f^r_{i/s})}{\gamma}\right)d\mu
         \le C_\delta(1+m_s(i)+m_s(j)+m_s(k)) .                    \tag{3}
$$
这里的 $m_s$ 为覆盖盒的双臂终点边缘。确实 $i,j$ 两处同取负荷，$k$ 及两弱端取正，若有附加臂也将其窗取正。规定的分段都在这张平面角表中，没有 $ij$ 边。用[双弱端的交错上界](valve.md#两根同向弱端放入树界)中每枚真点仅需 $\sqrt g$ 的情形，两个弱端不能互配。这里不用选树，所有可能的异号边已有普通行上界，因窗满足[逐点条件 (2)](valve.md#结论)，常数在送格距后不读 $r$。用 $b\asymp g$ 即得 (3)。

在 $[0,1]$ 取两段正距有理时间区间和中间一段非空开区间。第一段用 $\Lambda$ 或 $\mathcal R$ 取 $(u,x)$，第二段用 $\Lambda$ 取 $(v,y)$，中段用 $\Lambda$ 留一枚与两点的高度都相距大于 $\delta$ 的锚。乘 $k_l(y-x)$ 后在聚点的积分至多为 $C_\delta\|k_l\|_1$，由 (3) 及对 $m_s$ 的一次积分，上述严格条件用开集下逼近。逐 $l$ 求和可得几乎处处的可和性。中段有正 $\Lambda$ 时间且 $L$ 在任何等高面没有质量，故可按 $x$ 取一份固定有理 $\delta$ 使符合要求的锚有正质量，对近 $x$ 的 $y$ 仍然如此。

因此在 $\Lambda,\mathcal R$ 各自几乎处处，
$$
         \frac1n\sum_{l\le n}\int k_l(y-x)\Lambda(dv,dy)
                              \ \longrightarrow\ 2\delta_u(dv).
$$
其一次时间矩的一半给出 $u$ 为 $x$ 和同一样本的函数。两份测度有同一空间边缘和同一时间图，所以相同。按[有序换窗](../axispair/terminal.md#每份交叉响应在全部后段上取等)的有限网格夹逼，$\Lambda$ 的时间边缘无原子，故所有后段同时取等。总量高矩给出一次绝对误差结论。撤去 $T$ 的截断后即得 (1)。

最后在 (1) 中将报告权乘进时间积分，把 $V_p(I_t,f_{X_t}^r)$ 接回为一根新臂。保持本次切口以前的所有步列与实际停留，交换原后段与新增臂。按[切口换端](../axispair/terminal.md#换臂只动一枚接点)，各点占用的总量未变，原后段现为 $V_{p'}(I_t,P)$ 的新臂。$X_t$ 在换端前后相同，故可以保留由它选取的窗，得到 (2)。
