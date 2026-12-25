# 任意面内点集的净流分布与周长

研究推导，待复核。在[轮廓处停止](tiling.md#在轮廓处停止)的格子上，可以把净穿越二阶矩的温度预算传给**绝对一阶矩**与**每个整数值的概率**。常数无需随格子面积或周长指数增长。实际不要求方格、凸性或连通。证明中先在真空中作小角展开，关键是其误差要按周长付费，再用[相位极化式](../interface/twist.md#归一化的极化)有限次倍增。

## 结论

三维最近邻零场铁磁 XY 全格自由态，固定 $0<\beta\le\beta_c$。取坐标半整面，全部穿面边从左向右，位置按 $\mathbb Z^2$ 编号。取任意非空有限 $B\subset\mathbb Z^2$，记 $P$ 为横向平面上恰有一个端点在 $B$ 的最近邻边数。记
$$
        I=\sum_{i\in B} n_i,\qquad
        V=\mathbb E_0 I^2,\qquad
        A(t)=\mathbb E_0\cos(tI).
$$
$n_i$ 是相应穿面边上两向 Taylor 箭数之差。下标 $0$ 取真空，$p$ 取任意固定有限支撑、总和零的整数荷表。给定 $B,p$ 后所有量都可先在大自由盒中计算再取极限。写
$$
        D=\mathbb E_p I^2-V,\qquad
        R(t)=A(t)-\mathbb E_p\cos(tI).
$$
有仅依赖 $\beta$ 的 $c,C,\nu,\gamma>0$，对 $|t|\le\pi$ 一致满足
$$
 \boxed{\begin{aligned}
       &cP\le V\le CP,\qquad
             e^{-Vt^2/2}\le A(t)\le e^{-cPt^2},\\
       &0\le \log A(t)+Vt^2/2\le CP|t|^{2+\nu},\\
       &0\le R(t)\le
              C(D+e^{-P^\gamma})t^2 e^{-cPt^2}.
 \end{aligned}}                                                     \tag{1}
$$
前两行不涉及源。特别是大周长下的真空净数有局部中心极限定理，第三行则比较**同一个周长上**两份不同的物理律。令 $\pi_a^+(k)=(\Pr_a(I=k)+\Pr_a(I=-k))/2$，则
$$
 \boxed{\begin{aligned}
 \sup_{k\in\mathbb Z}\left|\pi_0^+(k)-
                     \frac{e^{-k^2/(2V)}}{\sqrt{2\pi V}}\right|
                   &\le C P^{-(1+\nu)/2},\\
 \sup_{k\in\mathbb Z}|\pi_p^+(k)-\pi_0^+(k)|
                   &\le CP^{-3/2}(D+e^{-P^\gamma}),\\
 0\le\mathbb E_p|I|-\mathbb E_0|I|
                   &\le CP^{-1/2}(D+e^{-P^\gamma}).
 \end{aligned}}                                                     \tag{2}
$$
最后两式只在周长较大时有利。未要求 $\beta$ 属于假设的开温带，也未使用有源图在此面有反射对称性。

## 真空二阶矩的局部近似

以 $K(i,j)$ 表示真空中穿面两边的净数协方差。由[角流谱和自旋幂次的关系 (4)](../../../ising-to-o-n/work/infrared/plane.md#从自旋异常指数到电流增益)及[严格幂](endpoint.md)，存在 $0<\delta<1/2$ 使
$$
      |K(i,j)|\le C(1+|i-j|)^{-3-\delta},\qquad
                  \sum_j K(i,j)=0.
$$
第二式可将全格协方差作三维 Fourier 变换，因绝对可和而连续，梯度方向为零模，故在横频零时法向对角元处处为零，再沿法向频率积分。对 $i\ne j$ 有 $K(i,j)\le0$，这是[穿面角流的折叠正性](../../../ising-to-o-n/work/ising-iii/current.md#有限盒中的正性与总和)和不同边上净数与实角流的二点恰好差一个负号。这个符号在任一关于该面对称的有限自由直积盒也成立，行和由整个面的确定零净数给出。因此
$$
                 V=\sum_{i\in B,\ j\notin B} -K(i,j).                \tag{3}
$$
对固定 $z$，$i\in B,\ i+z\notin B$ 的点数至多 $P|z|_1$。逐个 $i$ 用同一个从 $0$ 到 $z$ 的最短步列作平移，必跨过一次边界，固定步号和边界边便确定 $i$。由此 (3) 中 $|i-j|_\infty>l$ 的尾至多为 $CP l^{-\delta}$，且 $V\le CP$。

取整数 $m\ge 16$，将平面划为边长 $m$ 的格方块，在两个横向坐标上均匀选取整数平移。只保留每块下方和上方各 $m$ 层作独立的自由直积盒，删去其它边。记各盒的 $I$ 方差之和为 $V_m$，则某个平移满足
$$
                V\ge V_m\ge V-CP m^{-\kappa}                        \tag{4}
$$
其中 $\kappa>0$。第一式是[相位曲率的单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)。为证第二式，用 $l=\lfloor m^{1/12}\rfloor$，先在 (3) 中舍去远于 $l$ 的点对。如果两点没有同时在块内距壁至少 $\sqrt m$ 处，也舍去，按平移平均所损至多 $CPm^{-1/2}$。余下各对在小盒的对应项与原值之差至多
$$
                   C m^{-(1+\delta)/2}\log(2m).
$$
事实上真空二阶矩的差正半定，两个对角元有[空带估计 (3)](../interface/winding.md#在一条边附近留出空带)，用 Cauchy 即可。近对总数至多 $CP l^3$。各小盒用 (3) 的有限盒式，未入选各对也非负。于是损失除以 $P$ 后至多
$$
      C\left(l^{-\delta}+m^{-1/2}
                   + l^3 m^{-(1+\delta)/2}\log(2m)\right),
$$
取平均所给的一个平移即得 (4)。

## 真空相位

由[真空整数电流的倍角比较 (3)](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)有 $A(t)\ge e^{-Vt^2/2}$。对实相位，$A(t)$ 的负对数随任一边强增大而不减，见[相位单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)。在每条平面边界边处，可用相应两条穿面边和它们两端的横向连接组成单位方圈。用有界度贪心法可同时选至少 $cP$ 个互不接触的方圈，图只保留这些边。每个方圈的读数是单边净量，有取 $\pm1$ 的固定正概率。所以上述单调性给 $-\log A(t)\ge cP(1-\cos t)$，从而 $V\ge cP$ 并得 (1) 首行。

为保留精确的二次项，在 (4) 的删边图上估 $-\log A(t)$。至多 $P$ 个块有非零读数，因为部分覆盖的块内至少有一条边界边。每块的读数 $J$ 满足 $\mathbb E_0 J^4\le C m^4$。确实把该块中至多 $m^2$ 条入面边上的实角差加上 $-\mathrm i/m$，逐角取模给
$$
       \mathbb E_0\exp(J/m)
              \le \exp\{\beta m^2(\cosh(1/m)-1)\}\le C
$$
且 $-J$ 同律。于是 $\log u\le u-1$ 和余弦的四阶余项给
$$
   -\log A(t)
       \ge V_m t^2/2-CPm^4 t^4
       \ge Vt^2/2-CP(t^2 m^{-\kappa}+m^4 t^4).
$$
对 $0<|t|\le1$ 取 $m=\lceil16 |t|^{-1/4}\rceil$，对其余 $t$ 直接用首行，得到 (1) 第二行，允许取 $0<\nu\le\min(\kappa/4,1)$。

## 有源比较

由[相位的共同记录](../erosion/phase.md#两列定向和共同记录)有 $R(t),D\ge0$。且
$$
      |\mathbb E_p e^{\mathrm i t I}|\le A(t),\qquad
              0\le r(t):=R(t)/A(t)\le2 .
$$
第一式在 $p\ne0$ 时只须把相位表加一个梯度，真空不变，而有源特征函数可乘任意模一相位，随后用 $R\ge0$。已有正分母，故由[相位极化 (2)](../interface/twist.md#归一化的极化)有
$$
          |r'(t)|\le\frac{\sqrt{D R(2t)/2}}{A(t)^2}.                 \tag{5}
$$
具体取两自变量为 $t$ 和 $\epsilon$ 倍的同一入面边表，再除 $2\epsilon$ 令 $\epsilon\downarrow0$。可先取有限图，固定点集、荷表后的全部特征函数和固定阶导数按局部矩传极限。由 (1) 前两行在 $0\le t\le1$ 有
$$
       \sqrt{A(2t)}/A(t)^2\le e^{C Pt^{2+\nu}}.
$$
这里两项含 $V$ 的部分完全抵消。置 $H(t)=\sup_{0\le s\le t}r(s)$，对 (5) 积分，得
$$
         H(t)\le C t \sqrt D\, e^{CPt^{2+\nu}} H(2t)^{1/2}.
$$
迭代 $k$ 次且 $2^k t\le1$ 时，终值用二支配，
$$
         H(t)\le C (Dt^2)^{1-2^{-k}}
                    \exp\{C Pt^{2+\nu}2^{(1+\nu)k}\}.                \tag{6}
$$
常数与 $k$ 无关，因为 $\sum_j (1+j)2^{-j}<\infty$。

取 $2^k$ 在 $t^{-\xi}/2$ 与 $t^{-\xi}$ 之间，其中 $0<\xi<\nu/(1+\nu)$。在 $0<t\le t_0$，$t_0$ 充分小，(6) 的指数项乘 $A(t)$ 至多为 $e^{-cPt^2}$，且 $t^{-2\cdot 2^{-k}}$ 一致有界。再取
$$
          0<\gamma<\min(\xi/4,1/2),\qquad
            D_*=D+e^{-P^\gamma}.
$$
在 $t\le P^{-1/4}$ 时，$D_*^{-2^{-k}}\le \exp(2t^\xi P^\gamma)\le C$。因此 $0<t\le\min(t_0,P^{-1/4})$ 给出 (1) 末行。其余 $t$ 直接用 $R(t)\le2A(t)$，因为 $Pt^2\ge c\sqrt P$ 足以支付 $t^{-2}e^{P^\gamma}$，只须减小指数常数。负角由偶性处理，完成 (1)。

## 概率和绝对矩

由前两行的指数上界，
$$
    |A(t)-e^{-Vt^2/2}|
       \le CP |t|^{2+\nu}e^{-cPt^2}\qquad(|t|\le\pi).
$$
在 $[-\pi,\pi]$ 上作 Fourier 反演，正态核在区间外的尾为 $O(e^{-cP})$，得到 (2) 第一式。第二式对 $R(t)$ 直接积分。第三式使用整数 $n$ 上的恒等式
$$
        |n|=\int_{-\pi}^{\pi}\frac{1-\cos(nt)}{1-\cos t}\,
                                               \frac{dt}{2\pi}.
$$
对 (1) 第三行除以 $1-\cos t$ 积分即得。比如按[截面铺格](tiling.md)的孔径，用全格流对每个落在固定多项式范围内的格子进行这个比较，可以保留 $P^{-1/2}$ 的因子。这里虽然两份偶化过的整数净数分布极近，还没有得到所有格子同时成立的逐样本耦合。
