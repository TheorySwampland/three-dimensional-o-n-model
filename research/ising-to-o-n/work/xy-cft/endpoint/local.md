# 三枚近标和一枚远标，任意正增长足够

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的任一非高斯、伸缩协变磁场子列，复二点 $G(x,y)=|x-y|^{-q}$ 无接触，$0<q=2\Delta<3$。令 $R\to\infty$ 是该子列的格距倒数，$X_l$ 是普通二点的盒和。现只假设对这批 $R$ 有某个 $\rho>0$ 使
$$
      X_l/X_R\le C_0(l/R)^\rho\qquad (1\le l\le R).                 \tag{1}
$$
则[同号点裂的最高次数](degree.md) $d=1$。这里不要求 $q\le3/2$、全格距收敛、伸缩协变以外的共形输入，或二点平方和的估计。以下以**一次远标与三次近标**直接处理同圈项，可替代[临界指数证明](closing.md)中指定开迹的分数插值。

## 几何、定标和上界的取法

反设 $d\ge2$。按照[互补正端转移](transfer.md)及[带号消失式](closing.md#统一单位与取极限)的测度、物理单位及极限次序。为避免与远端参数混淆，下文以 $L$ 表示远负端的距离参数，以 $h=1/R$ 表格距。记 $d\widehat\nu_+$ 为两端均为正剂量时，按整个真空、主指数及远端费用归一的无色测度，$d\widehat\nu_\lambda$ 为保留原符号的相应测度。后者逐点至多为前者。用 $M_f,M_g,C_{fg}$ 表示[条件一阶与同圈响应](signed.md#带外腿的有色表示)在正剂量下的定标值。具体每个探针窗 $f$ 读
$$
           M_f=\sum_i h^3 f(hi) M_i,\qquad
            M_i=2 b(h)^2 M_{\mathbf 1_i}(|\lambda|).
$$
对 $D_f(\ell)$ 也把 $2b(h)^2$ 乘入窗，$b(h)$ 是[格点场单位](positive.md#单位和极限)。两密度 $f,g$ 光滑非负，支撑在两枚相距正数的固定小立方盒中。$\limsup_*$ 仍表示在固定 $T,L$ 下截止送 $N\to\infty$ 的全部迭代上极限。

设 $\beta=3-\rho<3$，必要时先减小 $\rho$ 使 $q\le\beta$ 且 $\beta>0$。由 (1)、盒单位及[位置比较](../../infrared/scale.md)，在固定有界区域上
$$
       1+G_h(i,j)\le C (|hi-hj|+h)^{-\beta},\qquad
                          h^3 b(h)^2\le C h^{3-\beta}.              \tag{2}
$$
[正图短边比较](positive.md#在正图上估计短边)与[子环数一致的计数](transfer.md#与子环数无关的计数)均只需在每个固定比例有二点行和与分离点上界，先沿子列取极限即可。此处的 $q$ 可为任意上述指数。故固定 $T,L$ 时可用常数 $C_{T,L}$ 的粗界，固定互离位置取完转移后所有端系数又有与 $T,L$ 无关的界，远负端每腿仍付 $O(L^{-q})$。以下只在最后奇性由 (2) 可积或点位已分离的读数中直接换回这个常数。对跨尺度递推将单列理由。

## 开迹均值的二阶尾

对任意 $\epsilon>0$，用 [Gram 扣除](../pole/arc.md)及[二三阶式](closing.md#条件均值的分数矩)，
$$
 \begin{aligned}
   \limsup_*\int M_f^2\,d\widehat\nu_+ &\le C,\\
   \limsup_*\int \sum_{|hi-hj|<\epsilon}
                  h^6 f(hi)f(hj) M_i M_j\,d\widehat\nu_+
                                      &\le C\epsilon^{3-\beta},\\
   \limsup_*\int \sum_{\rm sep} h^9 f(hi) f(hj) f(hk)
                          M_iM_jM_k\,d\widehat\nu_+ &\le C_\epsilon,
 \end{aligned}                                                       \tag{3}
$$
其中 $\rm sep$ 要求三点两两距离至少 $\epsilon$。前两式只需一条短边的费用，末式避开全部短边。常数对 $T,L$ 一致。

若 $M_f>K$，按 $h^3f(hi)M_i/M_f$ 独立取三点。三点分离的概率加上三倍首两点相近的概率至少为一。因此
$$
         \limsup_*\int M_f^2\mathbf1_{M_f>K}\,d\widehat\nu_+
                        \le C \epsilon^{3-\beta}+C_\epsilon/K .      \tag{4}
$$
取 $K\to\infty$ 再令 $\epsilon\downarrow0$。同理处理 $g$。本段只需二点短距离质量一致消失，故本段本身在没有 (1) 时也成立，将 $C\epsilon^{3-\beta}$ 改成对应近对角质量的上极限即可。

## 闭圈的一次远标

用[剂量标记](signed.md#正剂量的标记)的增广测度 $\widehat{\widetilde\nu}_+$，对每个实际闭圈写
$$
                X_\ell=D_f(\ell),\qquad Y_\ell=D_g(\ell).
$$
本段所有圈和只计**未取到剂量标记**的闭圈。置 $\mathscr C=\sum_\ell X_\ell Y_\ell$。由条件 Jensen，
$$
          \int C_{fg}^{3/2}\,d\widehat\nu_+
              \le \int \mathscr C^{3/2} \,d\widehat{\widetilde\nu}_+ .
$$
两种容易控制的读数是
$$
            \sum_\ell X_\ell Y_\ell,\qquad
            \sum_{\ell\ne n} X_\ell Y_\ell X_n Y_n .                 \tag{5}
$$
它们积分后的 $\limsup_*$ 至多为绝对常数，允许依赖两窗。每圈在两处各一枚标记。把第一处全取为 $\delta$ 角正双腿，第二处全取为负双腿。每个物理副本内部各窗腿同号，故没有短边，按[两圈切口](../pole/loop.md#从同圈到两次开迹估计)及正图转移得上界。第一项同法，也可直接用两次异地重叠。

现在在一条闭圈上放三枚第一窗的标记 $i,j,k$，一枚第二窗的标记 $l$。闭圈按实际次序切开，取交替的 $\delta$ 双荷方向，共四枚，因偶数而可行。把六种排列及两种起始方向全部相加即可放宽约束，原点处的标记编号与[复荷切口](signed.md#与复荷切口的同一测度)相同。等价地，此质量已在带四次 $O$ 插入的正剂量展开中。**在每一层，前三枚只可能产生一对内部异号配对**。若它们两两相隔至少 $r$，总费用至多 $C_{T,L}r^{-2\beta}$，固定 $r>0$ 的迭代上极限中则为 $Cr^{-2\beta}$。这一步只用了点位分离后的正图 Wick 界，跨层短边在正图上也只付常数。尤其不需要对四个位置积分裸的平方二点。

## 在三枚近标中分格

只将第一窗所在的固定立方盒依次按整数 $m$ 等分各边。令 $\mathcal P_j$ 为第 $j$ 层，边宽 $r_j=r_0 m^{-j}$，$X_\ell(B)$ 为只读 $B$ 内的份额。写
$$
        V_j=\int\sum_{B\in\mathcal P_j}\sum_\ell
                       X_\ell(B)^3 Y_\ell \,d\widehat{\widetilde\nu}_+ .
$$
每个 $B,\ell$ 上以份额为权抽三点。若三点两两间距至少 $r_{j+1}$ 的概率小于一半，则有一个直接子格占质量至少 $1/162$。这是最大范数下三对并集和每格至多 $27$ 个邻格的估计。否则以两倍的分离三点和上界 $X_\ell(B)^3$。于是对 $r_{j+1}\ge h$，
$$
         V_j\le 162^3 V_{j+1}+E_j,
        \qquad E_j\le C_{T,L,m} r_j^{6-2\beta},\qquad
          \limsup_* E_j\le C_m r_j^{6-2\beta}.                      \tag{6}
$$
$E_j$ 是分离的四标记费用。确实三枚第一窗标记的体积给 $C r_j^9$，母格数 $O(r_j^{-3})$，第二窗只给常数。代入上一节的界得到 (6)。

在最后一级 $J$ 令 $h\le r_J<m h$。由 (2)，$X_\ell(B)\le C_m h^{3-\beta}$，故用 (5) 首项得
$$
                       V_J\le C_{T,L,m} h^{6-2\beta} .
$$
取 $m$ 足够大，使 $162^3 m^{-(6-2\beta)}<1$。于是 (6) 迭代的底层项消失，整个余项级数受可和几何列支配。在任意固定 $T,L$，粗界常数对各层及子环数一致，因此可以先在每个固定的 $E_j$ 上取迭代上极限，再求可和级数。由较强的第三个界得到
$$
            \limsup_*\int\sum_\ell X_\ell^3 Y_\ell
                        \,d\widehat{\widetilde\nu}_+\le C .          \tag{7}
$$
同理有 $\sum X_\ell Y_\ell^3$ 的一致积分上界。由 (5)、(7) 及 $X^2\le1+X^3$，有 $\sum X_\ell^2 Y_\ell$ 与 $\sum X_\ell Y_\ell^2$ 的上界。令 $c_\ell=X_\ell Y_\ell$，使用
$$
    \mathscr C^{3/2}\le\sum_\ell c_\ell^{3/2}
                  +\left(\sum_{\ell\ne n} c_\ell c_n\right)^{3/4},
    \qquad
    2c_\ell^{3/2}\le X_\ell^2Y_\ell+X_\ell Y_\ell^2,
$$
第一式由 $\mathscr C^2$ 展开及次可加性。正剂量总质量也有统一上界。故 $C_{fg}$ 的 $3/2$ 阶矩在 $\limsup_*$ 中一致有界。

## 零配对与正奇项

回到[带号分解](signed.md#负剂量只在总质量中保留)。$C_{fg}$ 用 Hölder 付混合符号总质量的 $1/3$ 次幂。$M_f M_g$ 在两者不超过 $K$ 时至多付 $K^2$ 乘总质量，余部由 Cauchy、(3)、(4) 控制。依次取 $*$、$T\to\infty$、$L\to\infty$。由[两端转移与零质量](strict.md#两端总质量为零的极限)，混合符号总质量趋零。再送 $K\to\infty$、$\epsilon\downarrow0$，两处互离重叠的响应亦趋零。这与[最高次整除的正奇项](../kelvin/exclusion.md#最高次整除留下严格正奇项)矛盾，故 $d=1$。

这一路只在 (6) 的几何级数中用到严格正的历史增长率 $\rho$。仅有二点极限无接触时，小尺度格点盒和还可以在很长的对数区间内几乎不变，不能直接用同一递推。
