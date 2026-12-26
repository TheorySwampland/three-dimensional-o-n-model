# 热读数只需检验二阶条件矩

**概率定理，研究推导待复核。** 设 $L_f$ 是一组实中心高斯变量，关于 $f$ 线性。用 $\mathcal G$ 表示这组变量生成的信息，假定高斯线性空间可分。取实 $E$，有 $\mathbb E e^{c|E|}<\infty$，且 $(E,L)$ 与 $(E,-L)$ 同律。写 $\mathbb E_s$ 为 $e^{sE}$ 的归一化倾斜。假设有一族对正线性组合封闭、线性张成稠密的方向 $f$，在每个此类方向及 $0\le s<s_0$ 有
$$
   \mathbb E_s e^{tL_f}
       =e^{g_s(f)t^2/2}\prod_k(1+y_{k,s}(f)t^2),\qquad
   g_s(f),y_{k,s}(f)\ge0,\quad \sum_k y_{k,s}(f)<\infty .         \tag{1}
$$
只需 $s_0>0$ 足够小。在非负窗、沿途仍为铁磁 XY 的热倾斜中，用[零点乘积的极限](tangent.md#补偿磁窗)即得 (1)。

## 结论

给定 $\mathcal G$，$E$ 的条件均值 $Q$ 是常数加第二高斯混沌，条件方差 $v$ 属于至多四阶的高斯混沌。若
$$
                      v=\operatorname{Var}(E\mid\mathcal G)
                               \quad\text{为常数},                 \tag{2}
$$
则 $E-Q$ 与 $\mathcal G$ 独立，且对充分小的正负 $s$，在 $\mathbb E_s$ 下全部 $L_f$ 仍联合中心高斯。方差允许变化，无需检验更高阶的条件矩。

## 前两阶

对 $U\in L^2(\mathcal G)$，写
$$
               \widehat U(f)=
       \mathbb E[U\exp(L_f-\tfrac12 \mathbb E L_f^2)] .
$$
若 $\widehat U(tf)$ 在上述方向是 $t$ 的至多 $m$ 次多项式，则 $U$ 只含至多 $m$ 阶的高斯混沌。事实上每个更高阶的 Hermite 系数在这些方向的对角为零，对正线性组合极化、再取稠密极限即得。

令 $P_s(t)=\log\mathbb E_s e^{tL_f}$，在原点附近联合解析。由 (1)，$d(s)=-\partial_t^4 P_s(0)=O(s)$，$2l$ 阶累积量在 $l\ge2$ 时为 $O_l(d(s)^{l/2})$。于是 $\widehat Q(tf)=\mathbb E E+\partial_s P_0(t)$ 至多四次，其中 $\partial_s$ 表示先对 $s$ 求导再在零处读取。用[一次热响应 (5)](tangent.md#原图的热响应)的熵估计，绝对值至多 $O_f(1+t^2)$，故只有常数和二次项。特别 $d(s)=O(s^2)$。再求一次 $s$ 导数，只可能留下至多四次项。用全方差公式，
$$
   \widehat v(tf)=\operatorname{Var} E+
     \left.\partial_s^2 P_s(t)\right|_{s=0}
                -\operatorname{Var}_{tf}(Q),
$$
最后一项指高斯按 $e^{tL_f}$ 平移后的方差，至多二次。这给出结论中的混沌次数。

## 非负零点质量由方差余量控制

记 $\eta=E-Q$。令 $V_s(f)=\mathbb E_s L_f^2$，$V_s^Q(f)$ 为仅用 $e^{sQ}$ 倾斜时的方差。后一倾斜下仍为中心高斯。事实上在标准高斯坐标中 $Q$ 除常数外为实对称 Hilbert–Schmidt 矩阵给出的 Wick 二次式，谱分解后逐点完成平方即可。可积性亦由条件 Jensen 得到。定义
$$
                        \delta_s(f)=V_s(f)-V_s^Q(f).
$$
固定小 $s\ge0$，给定 $\mathcal G$ 后在分子用 Jensen，
$$
                 \mathbb E e^{tL_f+sE}\ge\mathbb E e^{tL_f+sQ}.
$$
两侧对数除以 $t^2/2$，令 $t\to+\infty$，(1) 中的和用支配收敛，得 $g_s(f)\ge V_s^Q(f)$。故
$$
       0\le 2\sum_k y_{k,s}(f)\le\delta_s(f),\qquad
       |\kappa_{2l,s}(L_f)|\le 2(2l-1)!(\delta_s(f)/2)^l
                                                 \quad(l\ge2).      \tag{3}
$$
这里已将整个已知的二次倾斜从方差中扣去。

## 第一个不恒定条件矩

设 $m_j=\mathbb E[\eta^j\mid\mathcal G]$。反设有第一个不恒定的 $m_r$，则 $r\ge3$。在下式只需取到有限阶，
$$
  R(s,f)=\frac{\mathbb E e^{sE+L_f}}{\mathbb E e^{sQ+L_f}}
            =\sum_{j=0}^{2r}\frac{s^j}{j!}
                       \mathbb E^Q_{s,f} m_j+O_f(s^{2r+1}),           \tag{4}
$$
其中 $\mathbb E^Q_{s,f}$ 用 $e^{sQ+L_f}$ 归一化。条件 Jensen 和 Hölder 保证 $E,Q,\eta$ 各有小指数矩，故此处对 $s,L_f$ 的系数操作均可在原点邻域解析地完成。按最小性，$[s^i]R(s,f)$ 在 $i<r$ 时与 $f$ 无关。所以 $\delta_s(f)=O_f(s^r)$，只须将 $f$ 换为 $tf$ 后读对数的 $t^2$ 项。

由 (3)，$\log R(s,tf)$ 在 $s$ 的次数小于 $2r$ 时，相应系数关于 $t$ 至多二次。在 $2r$ 次时至多四次。这先在零附近成立，再由实轴解析延拓。因为直到 $r-1$ 阶都与 $t$ 无关，重新取指数后对 $R(s,tf)$ 仍有相同的次数界。

由 (4) 按 $j$ 递增得
$$
       m_r,\ldots,m_{2r-1}\ \text{均至多二阶},\qquad
                  m_{2r}\ \text{至多四阶}                           \tag{5}
$$
于高斯混沌中。确实，$j$ 次系数中首次出现的量为 $\widehat m_j(tf)/j!$。此前各个 $m_i$ 至多二阶，在高斯倾斜 $\mathbb E^Q_{s,tf}$ 中协方差不依赖 $t$，均值对 $t$ 线性，所以此前各项及其 $s$ 系数均至多二次。有限维投影逼近和小指数矩可传递此断言。于是逐次使用 Hermite 系数的检验即可。

现在对 $\eta$ 在按 $e^{t L_f}$ 倾斜后的律插值。由 (2)、(5)，
$$
   |\widehat m_r(tf)|
     \le (\mathbb E \eta^2)^{r/(2r-2)}
                 (\widehat m_{2r}(tf))^{(r-2)/(2r-2)}
     \le C_f(1+|t|)^{\,2(r-2)/(r-1)} .
$$
最后指数严格小于二，而 $\widehat m_r(tf)$ 是偶二次以下多项式，故为常数。由 Hermite 检验 $m_r$ 恒定，矛盾。全部条件矩都恒定后，$\eta$ 的小指数矩给出独立性。条件于 $\mathcal G$ 作任意小的实倾斜，磁场只按 $e^{sQ}$ 变化，完成证明。
