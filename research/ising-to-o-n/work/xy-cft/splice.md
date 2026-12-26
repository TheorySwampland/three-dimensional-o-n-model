# 把可见根移到主窗附近的一元证明

**研究推导，待复核。** 在[有界域的首参数判据](pole/bounded.md)中，要在固定主窗加正小增量的一片测试内找到无穷远磁腿可见的首根。以下只用[共振论证](pole/resonance.md)中的前两个局部根图，不用双重围道积分，也不需要先证主窗首根简单或同号平方为零。

## 源和首项

三维最近邻零场自由 XY 在 $\beta_\chi$。取非高斯复返聚点 $P$，复二点为无接触的 $|x-y|^{-2\Delta}$，$0<2\Delta<3$。设 $P_r$ 是 $r^\Delta Z(r\,\cdot)$ 的律，以下 $r\downarrow0$ 沿 $P_r\to P$ 的一列。取[两槽记号](pole/first.md#两端的响应与根簇的重心)，简写
$$
     a(u)=H_{P,A}(-u^2),\quad b(v)=H_{P,B}(-v^2),\quad
                   b_r(v)=H_{P_r,B}(-v^2) .
$$
在主窗允许的开片内取首根 $\alpha>0$ 的重数 $m$ 最小的 $A$，即 $a(\alpha)=0$。在所有非负紧支光滑窗对 $B$ 和它们的全部正实根中，取被无穷远响应 $T^+$ 看见的根 $\beta$，使其重数 $n$ 最小。这样的 $B$ 由[远端亏损](pole/deficit.md)保证。这里 $B$ 不受主窗限制。

用 $A$ 的负测试加权积分选 $x$ 在允许区域内，使 $Q^-_{P,A}(x;-u^2)$ 在 $\alpha$ 有极点。令 $B_r(y)=r^{\Delta-3}B((y-x)/r)$，
$$
  p_r(u,v)=E_P\exp(\mathrm i u V_A+\mathrm i v V_{B_r}),\qquad
  Q(u)=Q_{P,A}(x;-u^2),\qquad T(v)=T_{P,B}(-v^2).
$$
二分量的括号是 $[Q,T]=Q^+T^-+Q^-T^+$。记 $\epsilon=r^\Delta$。用[可变缩窗 (2)](pole/return.md#作用与两端)，在每个复紧集上
$$
  p_r(u,v)=a(u)b_r(v)-\epsilon\,u v [a(u)Q(u),b(v)T(v)]
                  +o(\epsilon).                                     \tag{1}
$$
右侧带响应的两项已经乘回分母，故包括零点处的导数。$Q,T$ 各分量的极点至多一阶，且
$$
       [\operatorname{Res}_{\alpha}uQ(u),
         \operatorname{Res}_{\beta}vT(v)]>0
$$
由[同号留数](source.md)及选择成立。

## 只看两个固定自变量

在 $\alpha,\beta$ 处各取闭小盘 $D_a,D_b$，不包入各自的其他根。对小 $r$，$b_r$ 在 $D_b$ 中有可见根，因为 $b_r T_{P_r,B}$ 收敛且 $T^+$ 的总留数不趋零。放回 $P$ 只把响应乘上 $\epsilon$。由 $n$ 的最小性，全部 $n$ 枚根合在一处，记为 $\beta_r$。

令 $v$ 走过不碰 $b$ 的根的固定连通紧集，含零的邻域和 $\partial D_b$，还可包含任意固定的穿孔闭环带。由 (1)，在 $D_a$ 中 $\partial_u^{m-1}p_r$ 有唯一简单根 $U_r(v)$，在该紧集的连通邻域全纯。对 $p_r(u,su)$ 先用充分小的正实 $s$，由最小性在首根附近的 $m$ 枚根都必须重合。用 $v=su(s)$ 作局部换元，这条根在固定 $v$ 下仍有 $m$ 重，因为 $u(0)=\alpha\ne0$。于是由恒等定理，
$$
            p_r(u,v)=(u-U_r(v))^m L_r(u,v)
$$
在整块成立，$L_r$ 于 $D_a$ 无零点。在 $v$ 近 $\beta$、$u$ 避开 $a$ 的根时类似有 $n$ 重根 $V_r(u)$。此处从 $v$ 轴出发用可见性是开条件及 $n$ 的最小性，故 $V_r(0)=\beta_r$。

由上述简单根方程及 (1) 直接得到
$$
 \begin{aligned}
   (U_r(v)-\alpha)/\epsilon
        &\longrightarrow F(v)=m^{-1}
                    [\operatorname{Res}_{\alpha}uQ(u),vT(v)],\\
   (V_r(u)-\beta_r)/\epsilon
        &\longrightarrow D(u)=n^{-1}
                    [uQ(u),\operatorname{Res}_{\beta}vT(v)] .
 \end{aligned}                                                       \tag{2}
$$
例如第二式在 $\beta_r$ 处将 (1) 对 $v$ 求 $n-1$ 阶导数，未扰动项精确为零。故不需要 $\beta_r-\beta$ 的速率。$F,D$ 在另一根处各有非零简单极点。

将 $v$ 固定为 $\beta_r$，由 $n$ 重因子和 (2)，在 $\partial D_a$ 上一致有
$$
       \epsilon^{-n} p_r(u,\beta_r)\longrightarrow
              \frac{b^{(n)}(\beta)}{n!}\,a(u)(-D(u))^n .
$$
**右侧必须在 $\alpha$ 可去。** 若 $n>m$，两侧乘 $(u-\alpha)^{n-m}$，由最大模原理仍在全盘一致收敛，左侧在中心为零，右侧不为零。因此 $n\le m$。交换两侧，固定 $u=\alpha$ 即得 $m\le n$，所以 $m=n$。

## 一条实线段

若首根在该开片始终不被 $T^+$ 看见，记无穷远正腿的整个分子为
$$
      N_r(u,v)=\lim_{|y|\to\infty}|y|^{2\Delta}
                   E_P[Z(y)e^{\mathrm i u V_A+\mathrm i v V_{B_r}}] .
$$
同样先从 $v=su$ 开始，再延拓到 $v$ 的连通邻域，$N_r$ 沿 $U_r$ 也消失至少 $m$ 阶。

取充分大的实数 $K>\max_{\partial D_b}|F|+1$。因 $F$ 有一阶极点，$F(v)=-K$ 在 $\beta$ 的穿孔小邻域有简单解。将该解及一个小闭邻域也纳入 (2) 的固定紧集。于是对所有靠近 $-K$ 的复数 $z$ 及小 $r$，
$$
                U_r(v)=\alpha+\epsilon z
$$
在该邻域有简单解。

沿实线段 $0\le u\le\alpha-\epsilon K$，$p_r(u,\cdot)$ 在 $\partial D_b$ 不为零。确实 $u$ 远离 $\alpha$ 时用 (1) 及首根性，接近 $\alpha$ 时圈上的全部可能根只有 $U_r(v)$，由 (2) 不在线段上。故 $D_b$ 内始终有 $n$ 枚根。在线段右端附近，上面求出的简单解在 $p_r$ 中已有 $m=n$ 重，占尽全部根，并在 $N_r$ 中至少同重。因此
$$
         u\longmapsto\oint_{\partial D_b} N_r(u,v)/p_r(u,v)\,dv
$$
在右端邻域为零，且沿整段全纯，在零处也应为零。但 $u=0$ 时被积式为 $\mathrm i\epsilon v T^+_{P_r,B}(-v^2)$，圈内留数非零。矛盾。

于是主窗附近有一片首根可见，再用[平面外移动增量](pole/bounded.md#在平面一侧移动全部增量)即可。以上极限中，先选定各个盘及紧集再送 $r$，没有要求变形的增量区间有统一大小。
