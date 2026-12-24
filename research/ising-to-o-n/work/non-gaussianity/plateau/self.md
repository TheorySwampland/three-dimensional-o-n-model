# 四阶修正的两种颜色都消耗磁振幅下降量

**研究推导，待复核。** 取[相对四阶尺度平均](../arrival/tangent.md#假设与结论)的三维最近邻零场铁磁单位球面模型，固定有限 $N\ge2$，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态上先取热力学极限。采用该页 W、$m_i,h_i,I=[a,b),H=\sum_{i\in I}m_i\to\infty,\ J\asymp H$ 及归一四阶分布 $\mathcal U$ 的共同子列。特别假定该页的 (1)。这里不要求 $m_i$ 逐级趋零。用[四阶全式](../arrival/shadow.md#三枚带星磁腿的互协方差与四阶修正的全式)的记号
$$
     P(x)=\frac1{4\pi |x|},\qquad B(x)=\tfrac12\Delta |x|^{-2},\qquad
     C_{ab,cd}=u\delta_{ab}\delta_{cd}
              +v\left(\frac{\delta_{ac}\delta_{bd}+\delta_{ad}\delta_{bc}}2
                                  -\frac{\delta_{ab}\delta_{cd}}N\right).
$$
颜色下标 $a,b$ 与区间端点只按所在公式使用。实色磁窗 $X_t^a$ 用该页的 $s^a$，不乘 $\sqrt2$。由[递减磁振幅](../arrival/radial.md#单步下降趋零时的极限)，在 $m_i\to0$ 的尺度上，$2^i\le t<2^{i+1}$ 的磁二点极限为 $gP$，其中 $g=2\pi c_\rho$，$c_\rho$ 取该页 (2) 的常数。

## 结论

在上述分布收敛的子列上，
$$
    \boxed{\qquad
       0<c_N:=u+\frac{(N-1)(N+2)}{2N}v
                          \le 6 g^2\liminf\frac HJ .
         \qquad}                                                      \tag{1}
$$
严格正性来自[剩余项消失](../arrival/nonzero.md#结论)的 $u,v\ge0,\ u+v>0$。此处的上界来自一枚带 Laplace 的磁窗在三次乘积上的反射投影。更精确的形式是下文的 (5)。本页没有排除非零的 $C$。

## 平滑选择尺度

沿子列再取 $H/J$ 达到下极限。固定原递减列的 $\rho$，取 $\varepsilon\downarrow0$ 足够慢，使
$$
          \sup_{i\ge a/2}h_i=o(\varepsilon^3),\qquad
                 L=\lceil\varepsilon^{-2}\rceil=o(a).
$$
可如[尺度平均的假设](../arrival/tangent.md#假设与结论)先使 $a\to\infty$。在 $I$ 外及 $I$ 内 $m_i>\varepsilon$ 处标坏点。令 $w_i$ 在到坏点的距离不超过 $L$ 处为零，距离至少 $2L$ 处为一，中间线性插值。则
$$
       \#\{i\in I:w_i<1\}\lesssim H\varepsilon^{-3},\qquad
             \sum_i(w_{i+1}-w_i)^2\lesssim H\varepsilon .             \tag{2}
$$
事实上区间内坏点至多 $H/\varepsilon$ 枚。对后续任一固定格点指标差 $l$，可用 $h_{i+l}$ 上控每个尺度的四窗，所以把 $w_i$ 插入原四阶平均，归一仍用原 $J$，极限不变。支撑内任意给定范围的 $m_{i+l}\le\varepsilon$，并且在 $i$ 上求和为 $O(H)$。

记 $\mathcal D$ 为下式沿子列在穿孔空间上的局部一致极限，
$$
       \frac1J\sum_i\frac{w_i}{2 M_i}
             \int_{2^i}^{2^{i+1}} t^5 D_*(t x)\,\frac{dt}t,
       \qquad D_*=\text{格点核 }L_{\rm lat}^2G\text{ 的多线性插值} .    \tag{3}
$$
这里 $G=\langle z_0\bar z_x\rangle$，$L_{\rm lat}=-\Delta_{\rm lat}$。因 $G$ 为实色二点的两倍，分母有二。按[离开原点的界](../summable/laplacian.md#离开原点的界)及[相对费用 (1)](../arrival/radial.md#结论)，在任一固定紧环带上，$t^5 D_*(tx)/M_i$ 的一致范数及 Lipschitz 常数均为 $O(m_{i+l})$，其中 $l$ 可按环带固定。故有上述聚点。改变 $t$ 的固定倍率，只须比较相差有界个指标的 $w_i/M_i$。在任一个权非零时，分母之比与一之差为 $O(\varepsilon)$，权的改变量为 $O(1/L)$。乘上单项上界求和得 $\mathcal D$ 为 $-5$ 次齐次，且有立方对称。格点反射所需的取整误差、分离的二点核从格点求和换到插值积分的误差在各尺度只多 $O(1/t)$，平均后消失。

## 与三次乘积的反射内积

在同一张坐标或面对角镜面严格一侧取实光滑紧支窗。星号表示在磁窗上施加 $-\Delta$ 的格点差分，含 $t^2$ 因子。记 $Y_a=X_t^a(f)^*$。再取普通磁窗的三次 Wick 乘积
$$
       Z_{bc;e}(p,q;r)
          ={:}X_t^b(p)^* X_t^c(q)^* X_t^e(r){:} .
$$
其定义是从原乘积减去三种同侧二点收缩乘余下一腿，二点用当前格点的真实磁二点。所有反射内积都按 $J^{-1}w_i\,dt/t$ 积分。下式用 $x$ 表 $Y$ 的位置，$y,z,w$ 表 $Z$ 的位置，撇号位置已经镜射到另一侧。按分离测试理解，得到
$$
 \begin{aligned}
    \langle Y_a(x),Y_{a'}(x')\rangle
        &=\delta_{aa'}\mathcal D(x-x'),\\
    \langle Y_a(x),Z_{bc;e}(y',z';w')\rangle
        &=C_{ae,bc}\,\delta(y'-z') B(x-y') P(x-w'),\\
    \langle Z_{bc;e}(y,z;w),Z_{b'c';e'}(y',z';w')\rangle
        &=g\,\delta_{ee'} C_{bc,b'c'}\,\delta(y-z)\delta(y'-z')
                                     B(y-y')P(w-w').
 \end{aligned}                                                       \tag{4}
$$
上式是整体半正定的极限矩阵。第一行是 (3)。第二行只剩四阶累积量，代入三枚星的[接触式 (2)](../arrival/shadow.md#两枚带星的点对与第三枚星)，因星号取负 Laplace 而为正。含跨面点质量的项均为零。

说明第三行。给定有限窗表，在本段内用 $\sigma_i$ 记固定范围的 $m_{i+l}$ 之和。单枚星与镜侧星、普通窗的二点分别是 $O(\sigma_i),O(\sqrt{\sigma_i})$，由 (3) 所用的反射估计与 Cauchy 得到。任意四阶累积量是 $O(\sigma_i)$，六阶累积量为 $O(\sigma_i^{3/2})$，见[六窗估计 (2)](../summable/average.md#六阶)。Wick 扣项正好消去所有含纯同侧二点块的分拆。三个跨侧二点的乘积是 $O(\sigma_i^2)$。在四加二的分拆中，若二点含星，同样可略去，因为 $\sum_i w_i \sigma_i^{3/2}=o(J)$。只余普通两腿跨侧配对，二点核按当前磁窗趋于 $gP$，在权支撑上一致，故可在四阶平均外提出。对所剩四枚星使用[两对重合式 (2)](../arrival/tangent.md#假设与结论)，得到第三行。这个计算允许同侧窗相交，所有同侧二点先在格上扣除。固定光滑窗的格点差分换成连续差分及镜面取整，误差按原四窗界乘趋零量处理。

由于 (4) 在跨侧有正间隙，右边对每个 $Z$ 只读 $y=z$ 的零阶限制，且关于 $w$ 连续。故可在 (4) 的极限内积中先取 $y=z$ 为共同的点 $x$，再取 $w=x$。具体地用非负单位积分的光滑小窗 $f_\epsilon$ 靠拢 $x$，令 $p=q=\sqrt{f_\epsilon}$，选 $f_\epsilon$ 为光滑窗的平方，$r=f_\epsilon$，$Y$ 也用 $f_\epsilon$。先取 (4) 再送 $\epsilon\downarrow0$。记所得 $Z$ 为 $Z_{bc;e}(x)$。因 $\sum_k C_{ak,a'k}=c_N\delta_{aa'}$，取
$$
                      R_a(x)=Y_a(x)-g^{-1}\sum_k Z_{ak;k}(x)
$$
得 $R$ 的反射核为
$$
     \boxed{\qquad
          \delta_{aa'}\,[\,\mathcal D-(c_N/g) BP\,](x-x')
                        \quad\text{在分离反射下半正定} .
               \qquad}                                              \tag{5}
$$
所取 $R$ 与 (4) 中每个 $Z$ 的反射内积均为零。此处 $BP$ 只用在原点外，等于 $1/(4\pi |x|^5)$。

## 接回递减量

按[角频率限制](../summable/laplacian.md#反射空间中的角频率)和[剩余的两个角项](../summable/laplacian.md#剩余的两个角项)，(5) 中的标量核球面平均非负。若为负，加一个严格正倍数的 $BP$ 使平均为零。它保留分离反射正性，因为 $|x|^{-5}$ 是 Yukawa 核的正混合。所得核在 $e_1$ 严格正，正好与所引论证矛盾。

取[二点带权和](../arrival/radial.md#二点的带权和)的光滑径向窗 $\psi$，$\int_1^2\psi(s)\,ds/s^3=1$。则 $\int \psi BP=1$。该页定义的 $Q_i,Z_i=Q_{i+1}-Q_i$ 给出
$$
         \frac{c_N}g\le \int\psi\mathcal D
             =\lim\frac1{2J}\sum_i w_i\,\frac{Q_{i+1}-Q_i}{M_i}.
$$
确实 $Z_i$ 是原格点求和版的 $t^5D_*(tx)$ 对 $\psi(x)dx\,dt/t$ 在第 $i$ 段的积分，取整误差仍如 (3)。由该页 (2)、(6) 及递减列的构造，
$$
           Q_i/M_i=-24\pi c_\rho+O(\sqrt{m_i})=-12g+O(\sqrt{m_i}).
$$
对常数主项，$\sum_i w_i(Q_{i+1}-Q_i)/M_i$ 的贡献为 $12g\sum_i w_i m_i$。写误差为 $e'_i$，则余项是
$$
       \sum_i(w_{i-1}-w_i)e'_i-\sum_i w_i m_i e'_{i+1}.
$$
第一项由 (2) 和 Cauchy 为 $O(H\sqrt\varepsilon)$，第二项同阶因为相邻处 $m_{i+1}\le\varepsilon$。用 $\sum w_i m_i\le H$ 即得 (1)。
