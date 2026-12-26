# 有序区真实横向指数质量的平方根下界

研究推导，待复核。固定有限 $N\ge2$，三维最近邻单位球面，$\beta$ 在有序集的任一紧区间。沿用[同一平面的正场](ramp.md)，取 $h=R^{-2}$，$\lambda=m_*(\beta)/\rho_*(\beta)$，$T_h$ 为一根横向二点。置
$$
       \tau_h=\sup\{a\ge0:\sum_{x\in\mathbb Z^3}
                                      e^{a|x_1|}T_h(x)<\infty\}.
$$
$N\ge3$ 时这也是[正交场下的一荷质量](../../../ising-to-o-n/work/continuity/charge-mass.md#定理)，利用场外尚有两根轴。在有序区，$m_*$ 和 $\rho_*$ 一致离零。

## 结论

有
$$
  \boxed{\qquad
      \frac15\le \liminf_{h\downarrow0}
                   \frac{\tau_h}{\sqrt{\lambda h}}
         \le\limsup_{h\downarrow0}
                   \frac{\tau_h}{\sqrt{\lambda h}}
                 \le1.
       \qquad}                                                       \tag{1}
$$
最外两侧对所取温区一致。因而对每个 $0<c<1/5$ 和整数 $k\ge0$，
$$
     \sum_x (1+|x|_\infty/R)^k e^{c\sqrt\lambda |x|_\infty/R}T_h(x)
                            \le C_{k,c} M(h)/h .                   \tag{2}
$$
(1) 下界用第一次涨落修正的误差严格好于 $R^{-1}$，只从低频极限本身不能排除极小权重的慢模。尚未证明 (1) 的比值趋于一。以下论证允许有序紧区间内的任意温度列。

## 归一谱在主要质量附近集中

按[平面谱](ramp.md#平面谱)写
$$
     \sum_{x_2,x_3}T_h(j,x_2,x_3)=\int r^{|j|}\,d\omega(r),
         \qquad d\gamma(r)=\frac{h}{M(h)}
                                 \frac{1+r}{1-r}\,d\omega(r).
$$
$d\gamma$ 为概率，$r\in[0,e^{-\tau_h}]$。在 $r=e^{-b}$ 时置
$$
      U=\frac1{4R^2\sinh^2(b/2)},\qquad
      U_0=\frac{\rho_*+c_*/R}{m_*+2d_*/R}.
$$
$r=0$ 时 $U=0$，$c_*,d_*$ 为[刚度与磁化的首个修正](../thermal/correction.md#结论)中的 $c,d$。对 $p$ 在零的邻域，
$$
 \int \frac{d\gamma}{1+4R^2\sin^2(p/(2R))U}
        =\frac{\widehat T_h((p/R)e_1)}{M(h)/h}
        =\frac1{1+p^2 U_0}+O_\epsilon(R^{-5/4+\epsilon}).
$$
第一式是几何级数，第二式含到四阶的 $p$ 导数，见[各阶场波的涨落修正 (1)](../thermal/fluctuation.md#结论)，显式二阶谱由[刚度与磁化 (2)](../thermal/correction.md#结论)给出。固定 $h$ 时 $\tau_h>0$ 允许取导。比较 $p^2,p^4$ 系数，格点正弦的四次修正仅为 $O(R^{-2})$，得到
$$
      \mathbb E_\gamma U=U_0+O_\epsilon(R^{-5/4+\epsilon}),
          \qquad
      \mathbb E_\gamma (U-U_0)^2\le C_\epsilon R^{-5/4+\epsilon}.
                                                                    \tag{3}
$$
期望不超过上确界，给出 (1) 的右端。对任意 $\delta\in(0,1)$，若 $b\le (1-\delta)\sqrt\lambda/R$，则 $U-U_0\ge c_\delta>0$。该段的谱质量至多 $C_{\delta,\epsilon} R^{-5/4+\epsilon}$。

## 选面时保留衰减系数

先说明各分量数下的切面输入。$N\ge3$ 用[同场切面式 (6)](../../../ising-to-o-n/work/continuity/charge-mass.md#二在有垂直实场的切面与四点)。$N=2$ 时，任取把两点 $u,v$ 分开的有限点割 $S$，有
$$
        T_h(u,v)\le C\sum_{z\in S}T_h(u,z)T_h(z,v).
$$
事实上有限图中，$Y_u,Y_v$ 之间的实配对开路必命中此割。固定 $z$ 的命中权至多为 $C\int(1-p_z^2)d\mu_{uv,h}$，见[单次命中 (2)、(3)](../../../ising-to-o-n/work/large-charge/defect.md#三个精确读数)。由[有号横场检验 (5)](../../../ising-to-o-n/work/xy-cft/arm/pairing.md#一枚访问点)，此式至多为所写的乘积乘常数。所有顶点总邻强和纵场一致有界，故常数一致。对固定点割取周期极限即可。这一用法无需两根空轴。

令
$$
     l=\left\lceil\frac{5}{4(1-\delta)\sqrt\lambda}
                                     R\log R\right\rceil .
$$
在 $r=e^{-b}$ 的单份谱上，第一坐标满足 $|x_1|\ge l$ 的比例至多 $2 e^{-b l}$。故由 (3)，
$$
        \sum_{|x_1|\ge l} T_h(x)
          \le C_{\delta,\epsilon}\chi(h) R^{-5/4+\epsilon}
          \le C_{\delta,\epsilon} R^{3/4+\epsilon}.
$$
按坐标置换，最大范数大于等于 $l$ 的和亦有相同界。在半径 $l+1$ 到 $l+\lceil R\rceil$ 的立方壳中，有一层使切面式的首端系数和至多
$$
                  a=C_{\delta,\epsilon} R^{-1/4+\epsilon}.
$$
确实每个点在这些入射边中只被使用有界次，割的内外层同时计入。切面给出的第二核的起点离原点至多 $l'=l+\lceil R\rceil+1$。利用平移不变性迭代，对于 $j\ge0$，
$$
                  \sum_{|x|_\infty\ge j l'} T_h(x)
                                     \le a^j\chi(h).
$$
于是 $\tau_h\ge\log(1/a)/l'$，除以 $\sqrt\lambda/R$，送 $R\to\infty$ 后令 $\epsilon,\delta\downarrow0$，得到 (1) 的 $1/5$。在 (2) 中不能只用此粗迭代的首段。将 (1) 代回平面正谱，取 $c<c'<1/5$，在每份谱上 $b\ge c'\sqrt\lambda/R$。逐项求几何级数给第一坐标版本的 (2)，再用三坐标之和覆盖最大范数即得。
