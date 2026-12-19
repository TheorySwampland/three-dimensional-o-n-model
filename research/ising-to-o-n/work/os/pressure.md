# 从大场增压读出接触系数和非接触短距质量

在[簇和白噪声分解](disintegration.md)的假设下，仍写 $\Phi=\Psi+\sqrt\alpha W$，单分量非接触二点的位移密度为 $k\ge0$。对非零光滑紧支测试 $f\ge0$ 写

$$
 P_F(t)=\log\mathbb E e^{tF^1(f)}\qquad(F=\Phi,\Psi),\qquad
 L(r)=\int_{[-r,r]^3} k(x)\,dx .
$$

以下证明

$$
 \boxed{\quad
 \lim_{t\to\infty}\frac{2P_\Phi(t)}{t^2}
 =\lim_{t\to\infty}\frac{P_\Phi'(t)}{t}
 =\alpha\|f\|_2^2 .
 \quad}                                                                 \tag{1}
$$

若 $k$ 不恒为零，对充分大的 $t$ 取唯一的 $r=r(t)>0$ 满足 $t^2r^3L(r)=1$，则更精确地有

$$
 \boxed{\quad
 P_\Phi(t)-\tfrac12\alpha t^2\|f\|_2^2
 =P_\Psi(t)\asymp_f tP_\Psi'(t)\asymp_f r^{-3}.
 \quad}                                                                 \tag{2}
$$

这些极限先沿格距子列得到连续磁场，再取大场，未要求格点自旋在任意同时变化的强场下一致收敛。

## 上界

令 $m(l)$ 为[固定端磁化](../continuity/arm.md)，$g(l)$ 为轴向点积。对整数半径 $s$，以 $h_i=t f(i/R)/N_R$ 在全格加场。按[正场次可加性](../lee/response.md)把每个 $i$ 周围 $i+Q_s$ 内外的场分开，外部场的影响不超过整个边界对齐，内部场仅用零场响应。因此

$$
 \frac{d}{dt}\log\mathbb E e^{t\Phi_R^1(f)}
 \le \frac{m(s)}{N_R}\sum_i f(i/R)
 +\frac t{2N_R^2}\sum_{|i-j|_\infty\le s} f(i/R)f(j/R)G(i-j).             \tag{3}
$$

外部项亦可由把 $i+\partial Q_s$ 上场强送到无穷直接得到。固定 $r>0$ 取 $s=\lfloor rR\rfloor$。柱曲率有界给 $m(s)^2\le Cg(2\lfloor s/2\rfloor)$。在 $Q_{\lfloor s/5\rfloor}\setminus Q_{\lfloor s/10\rfloor}$ 上，逐点 $G$ 至少为该轴值。故

$$
 \limsup_R\frac{R^3}{X_R}m(s)^2\le C r^{-3} L(r).
$$

此处刻意避开原点，没有在右边加入 $\alpha$。由二点测度收敛，(3) 中第二项的极限为

$$
 t\alpha\|f\|_2^2+
 t\int_{|z|_\infty\le r} k(z)\int f(x)f(x+z)\,dx\,dz .
$$

测试函数的离散自卷积一致逼近，所用立方壳的边界无质量。由[统一矩](field.md)可以对固定 $t$ 传递导数。扣除白噪声因子后，有

$$
 0\le P_\Psi'(t)
 \le C\|f\|_1\sqrt{L(r)/r^3}+t\|f\|_2^2 L(r).                             \tag{4}
$$

左边由对称性与凸性。先送 $t\to\infty$ 再送 $r\downarrow0$ 得 (1)。若 $k$ 非零，由分离点解析性及非负性，$L(r)>0$ 对每个 $r>0$ 成立，$r^3L(r)$ 连续严格递增且从零到无穷。对上述 $r(t)$，(4) 给 $P_\Psi(t)\le tP_\Psi'(t)\lesssim_f r^{-3}$。

## 下界

若 $f_1,\ldots,f_m$ 是非负紧支测试且支撑两两不交，则

$$
 \log\mathbb E\exp\left(\sum_j\Psi^1(f_j)\right)
 \ge\sum_j\log\mathbb E e^{\Psi^1(f_j)}.                               \tag{5}
$$

事实上先用纵向场的铁磁性得到 $\Phi_R$ 的结论，固定 $m$ 后传给极限。白噪声对这些测试的增压恰可加，故可扣掉。若 $\sum f_j\le f$ 且余项与它们有交叠，仍可在余项也与它们在 Lebesgue 意义下不相交时补入余项，使用其对称性与 (5)。立方体分块的测试 $f\mathbf1_B$ 通过 $L^2$ 逼近同样可用，因有界区域内二点型在 $L^2$ 上连续，一致指数矩来自格点 Wick 界和独立白噪声分解的 Jensen 不等式。

在 $f\ge c_f>0$ 的开集内取至少 $c'_f r^{-3}$ 个边长 $4r$、互不重叠的立方体 $B_j$，忽略零体积边缘。每个立方体上的实际测试 $f\mathbf1_{B_j}$ 都有

$$
 \operatorname{Var}\Psi^1(f\mathbf1_{B_j})\ge c_f'' r^3 L(r).
$$

只须把第一点限于中心边长 $2r$ 的区域，第二点取在离它至多 $r$ 的范围内。因分布对称，每项增压不小于 $\log(1+t^2 c_f'' r^3 L(r)/2)$。按 (5) 求和即得 (2) 下界。

## 内在含义

(1) 刻画最大的独立高斯部分。若 $\Phi$ 还分布等于某个随机场加独立中心高斯场 $Z$，对任一非负测试沿单分量方向以 Jensen 即得 $\operatorname{Var}Z^1(f)\le\alpha\|f\|_2^2$。同一结论适用于任意内部方向。对任意实向量测试也成立，因为 $\Psi$ 是两轴簇符号和，给定簇测度后逐因子 $\cosh$ 可把各分量测试换为绝对值作上界。对两轴再用 Hölder 分开，绝对值可用非负光滑紧支上包络控制，(4) 使所得 $P_\Psi(t)=o(t^2)$。因而所有紧支向量测试上的独立高斯协方差都按二次型受 $\alpha I$ 控制。特别地 $\Psi$ 没有非零的独立高斯加项。

若 $L(r)\asymp r^s$ 在 $r\downarrow0$ 时成立，则 $P_\Psi(t)\asymp t^{6/(3+s)}$。反之，若 $P_\Psi(t)\asymp t^p$ 对某 $p>0$ 成立，(2) 及 $t^2r^3L(r)=1$ 给 $L(r)\asymp r^{6/p-3}$。这两步也可取对数指数。这里的 $L$ 只读出同一连续极限内部的短距质量，不能把这个条件直接当作原格点模型在所有尺度上已有单一指数。
