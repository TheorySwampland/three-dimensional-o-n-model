# 正场中两个配对终点的方向偏置

取三维最近邻铁磁 XY，$\beta=\beta_\chi$，实场指数为 $h\sum_i \cos\theta_i$，先令自由盒穷竭全格。记
$$
 M(h)=\langle\cos\theta_0\rangle_h,\quad K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,
 \quad m(h)=\sup\{s\ge0:\sum_x e^{s|x_1|}K_h(x)<\infty\}.
$$
定义
$$
 P(h)=hM(h),\qquad Q(h)=P(h)/m(h)^3,\qquad
 \rho(h)=\frac{h^2}2\sum_x x_1^2K_h(x).
$$
这里 $P$ 是压强增量的对数场导数，$Q$ 使用指数质量定义的长度。以下写 $Y,Z$ 为[双份同场的两个配对终点](../lee/partner.md)沿第一格轴的**带符号位移**，起点取原点。其共同边缘为
$$
 \mathbb P_h(Y=k)=\frac h{M(h)}\sum_{x_1=k}K_h(x).
$$
二者在有限图上给定重数和根端点后条件独立同分布。因而
$$
 B(h)=\sup_{0<s\le m(h)}\mathbb E_h[\sin(sY)\sin(sZ)]\in[0,1]
$$
仅测条件终点分布的奇部。即使单个终点的位移很大，若其条件分布左右对称，此读数也为零。

## 必要条件

固定充分小的 $h_0>0$。对整数 $j\ge0$ 置
$$
 b_j=\sup\{Q(h) B(h):0<h\le h_0,\ e^j\le Q(h)<e^{j+1}\},
$$
空集取零。引用[临界剩余刚度为零的研究稿](../continuity/onset.md)，则
$$
 \boxed{\quad \sup_R\mathcal T_R=\infty
   \quad\Longrightarrow\quad
   \sum_{j\ge0}\log^2(2+j)\, b_j=\infty .\quad}                           \tag{1}
$$
特别地，对任一固定 $\epsilon>0$，若只在 $Q(h)$ 充分大时能证明
$$
 Q(h)B(h)\le \frac{C}{(1+\log Q(h))^{1+\epsilon}},
                                                                            \tag{2}
$$
则原题刚度一致有界。式 (2) 可只在下一节指定的离散频率上验证。此判据允许指数质量比 $P^{1/3}$ 小，未假设由最慢谱分量承担二阶矩。本文没有证明 (2)。

## 实场导数和有界奇探针

先明确引用的双份公式。在有限盒取两份同场自旋，分别写成 $u+v,u-v$。按边和源次数展开两角的乘积余弦权，给定有标号重数后两角各自独立取平衡定向，在每点分别均匀配对入出半边，源边的另一端不配。由原点源边按计数加权选一个共同根，读取两个角层中根的配对终点。[配对终点 (2)、(4)、(5)](../lee/partner.md) 给出联合律的全格极限和
$$
 U(h):=h\rho'(h)=P(h)\mathbb E_h[YZ]\ge0,\qquad
 \rho(h)=P(h)\mathbb E_h[Y^2]/2,\qquad U(h)\le2\rho(h).
                                                                            \tag{3}
$$
特别是双线性型 $(f,g)\mapsto\mathbb E_h[f(Y)g(Z)]$ 在实 $L^2$ 边缘空间上半正定，因为有限图上为两个条件均值的内积，极限先用有限支撑再用边缘二阶矩逼近。

令 $m=m(h)$。由[正场反射谱](../lee/screen.md)，$m>0$，轴向边缘是归一化几何核 $r^{|k|}$ 的正混合，$0\le r\le e^{-m}$。反射正性先给 $k\ge0$ 的谱矩，收敛半径排除 $r>e^{-m}$ 的正测度，反射得负半轴。由[临界质量上界](../lee/series.md)可选 $h_0$ 使 $m\le1$。于是
$$
 \rho(h)\le C P(h)/m^2,\qquad
 \mathbb E_h[Y^2\mathbf1_{m|Y|>a}]\le C e^{-a/2}\mathbb E_h[Y^2]
 \quad (a\ge0).                                                            \tag{4}
$$
第一式用每个几何核的二阶矩 $2r/(1-r)^2$。第二式给 $k^2 r^k$ 乘 $e^{mk/2}$ 再求和，利用 $\sum_{k\ge1} k^2 x^k=x(1+x)/(1-x)^3$ 和 $r e^{m/2}\le\sqrt r$。参数 $r=0$ 时二阶矩为零。

对任意正整数 $n$，有绝对常数 $C,c>0$ 使
$$
 \boxed{\quad
 U(h)\le C n^2 m(h) Q(h) B(h)+C e^{-cn}\rho(h).
 \quad}                                                                   \tag{5}
$$
为证此式，取 $\delta=m/(2n+1)$，以 $A_n$ 表示 $\arcsin x$ 截到 $x^{2n+1}$ 的 Taylor 多项式，令 $F(y)=A_n(\sin(\delta y))/\delta$。级数各系数非负且总和为 $\pi/2$。当 $|\delta y|\le1/2$ 时有 $|F(y)-y|\le C 2^{-2n}|y|$，其余点用 $|F(y)-y|\le C|y|$。由 (4) 得
$$
 \mathbb E_h[(Y-F(Y))^2]\le C e^{-cn}\mathbb E_h[Y^2].
$$
每个奇次幂 $\sin^{2l+1} v$ 是各奇频 $\sin(jv)$ 的线性组合，系数绝对值之和至多一，直接展开两个复指数即可。故 $F$ 是 $\sin(j\delta y)$ 的线性组合，系数绝对值之和至多 $C n/m$，且 $1\le j\le2n+1$。对 (3) 的半正定型使用三角不等式，其诱导半范数不超过边缘 $L^2$ 范数，故
$$
 (\mathbb E_h[YZ])^{1/2}
 \le (C n/m)\sqrt{B(h)}
       +\big(\mathbb E_h[(Y-F(Y))^2]\big)^{1/2}.
$$
平方乘 $P(h)$ 即给 (5)。整个证明仅需频率 $s=jm(h)/(2n+1)$，其中 $n\ge1$、$j$ 为不超过 $2n+1$ 的正奇数。

## 按终止场的质量取尺度

反设 (1) 的级数收敛。将证明
$$
 \boxed{\quad
 \rho(h)\le C m(h)\left(1+\sum_{j\ge0}\log^2(2+j)b_j\right)
       \quad (0<h\le h_0).
 \quad}                                                                  \tag{6}
$$
临界剩余刚度为零给 $\lim_{t\downarrow0}\rho(t)=0$，故
$\rho(h)=\int_0^h U(t)\,dt/t$。固定终止场 $h$，写
$$
 u=\log\frac{P(t)}{m(h)^3},\qquad
 n(t)=\lceil A\log(2+|u|)\rceil .
$$
由 $M$ 随场不减且在正轴连续可微，$dt/t\le du$。由[质量单调性](../lee/slit.md)有 $m(t)\le m(h)$，从而 $u\le\log Q(t)$。在 $Q(t)<1$ 的部分，(3)–(4) 给 $U(t)\le C P(t)^{1/3}=C m(h)e^{u/3}$，且 $u<0$，积分代价至多 $C m(h)$。

在 $Q(t)\ge1$ 时用 (5)，其误差项的总积分至多
$$
 C\rho(h)\int_{-\infty}^\infty (2+|u|)^{-c A}du\le\tfrac12\rho(h)
$$
只须固定 $A$ 充分大。对每个 $j$ 的主项，用
$$
 \frac{m(t)}{m(h)}=\left(\frac{e^u}{Q(t)}\right)^{1/3}\le e^{(u-j)/3},
 \qquad u<j+1.
$$
于是主项在该组上的积分至多
$$
 C m(h)b_j\int_{-\infty}^{j+1} e^{(u-j)/3}\log^2(2+|u|)\,du
 \le C m(h)b_j\log^2(2+j).
$$
最后一步以 $v=j+1-u$ 换元，再用 $2+|u|\le(3+j)(1+v)$。这里按 $P(t)$ 积分，未要求 $Q(t)$ 单调，也未预设 $m(t)$ 随场变化的任何幂律。求和并吸收误差即得 (6)。

最后，对每个充分小的 $\mu\ne0$，由质量连续、严格正且在零场趋零，能取 $m(h)=2|\mu|$。用[正场屏蔽的二阶矩形式 (3)](../lee/stiffness.md)及 (6) 得 $g_{\beta_\chi}(\mu)\le C\mu^2\rho(h)\le C' |\mu|^3$。由[自由柱与压强比较 (7)](proof.md)即得原边界下的刚度上界。这证明 (1)。全程先固定正场取自由穷竭和配对终点律，再积分正场，最后才读零场自由柱。临界性用于零场剩余刚度消失和正场横向质量趋零，有序相不满足前一输入。
