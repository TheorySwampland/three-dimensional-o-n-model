# 正场二阶矩长度与非高斯性

三维自由 $XY$ 模型取 $\beta_\chi\le\beta\le\beta_m$。齐次实场下置
$$
 \chi_T(h)=\sum_x K_h(x)=M(h)/h,\qquad
 \xi(h)^2=\frac{\sum_x x_1^2 K_h(x)}{2\chi_T(h)},\qquad
 Q(h)=hM(h)\,\xi(h)^3.
$$
由[正场刚度](stiffness.md)，
$$
 \rho(h)=h M(h)\,\xi(h)^2,\qquad
 Q(h)^2=\frac{\rho(h)^3}{h M(h)}.
$$
$Q$ 与一个二阶矩长度立方体内的正场压强增量双边可比。下文只用二阶矩，不要求质量乘以二阶矩长度有正下界。

## 有限尺度的不等式

记 $G(x)=\langle s_0\cdot s_x\rangle_0$，
$X_R=\sum_{x\in Q_R}G(x)$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，$h_R=(R^3X_R)^{-1/2}$。取连续光滑紧支撑 $f$，$0\le f\le1$，在 $[-1,1]^3$ 上等于一。令
$$
 F_R=\sum_x f(x/R)X_x,\qquad
 d_R=\frac{-\kappa_4(F_R)}{3\langle F_R^2\rangle_0^2}.
$$
$X_x$ 为格点的第一自旋分量。存在常数 $C_f<\infty$，使对每个 $R\ge1$ 和每个 $t>0$，令 $h=t h_R$，$a=1+C_f t^2\sqrt{d_R}$，有
$$
 \boxed{\quad
 \frac{X_R}{2a}\le \chi_T(h),\qquad
 Q(h)\ge \frac{t^2}{2a}
 \left[\frac{\epsilon^2}{6}
       \left(1-a\frac{X_{\lfloor\epsilon R\rfloor}}{X_R}\right)_+\right]^{3/2}
 \quad(0<\epsilon<1).
 \quad}                                                                  \tag{1}
$$

**证明。** 由[逐点 Lee–Yang 响应](response.md)在场 $h f(\cdot/R)$ 的原点读数，
$$
 M(h)\ge\langle X_0\rangle_{hf(\cdot/R)}
 \ge\frac{h\langle X_0 F_R\rangle_0}
           {1+h^2\langle F_R^2\rangle_0\sqrt{d_R}} .
$$
有限场支撑先在有限自由盒取此式，再送到全空间。分子中的协方差至少为 $X_R/2$，分母的方差至多为 $C_f R^3 X_R$，用[粗倍增](../infrared/scale.md)即可。故有 (1) 第一式。另一方面 $0\le K_h(x)\le G(x)/2$，立方对称给
$$
 6\xi(h)^2
 =\frac1{\chi_T(h)}\sum_x |x|^2 K_h(x)
 \ge \epsilon^2 R^2
 \left(1-\frac{X_{\lfloor\epsilon R\rfloor}}{2\chi_T(h)}\right).
$$
最后 $Q(h)=h^2\chi_T(h)\xi(h)^3$，代入即可。

## 高斯子列的必要条件

若某列 $R\to\infty$ 有 $d_R\to0$，且对于某固定 $\epsilon>0$ 和 $\delta>0$，
$$
 X_{\lfloor\epsilon R\rfloor}\le(1-\delta)X_R,                              \tag{2}
$$
则任意固定 $t>0$ 都有
$$
 \liminf_R Q(t h_R)\ge c(\epsilon,\delta)t^2.                              \tag{3}
$$
定量地，可让 $t=c_0(f,\delta)d_R^{-1/4}$ 随半径增长，取 $c_0$ 足够小，仍有 $Q(t h_R)\gtrsim d_R^{-1/2}$。此时 $t h_R\to0$，因 (1) 已给 $h\le 2a/X_R$，而 $X_R\to\infty$。若 $d_R=0$，直接取任意大 $t$ 与 (1) 第一式矛盾。

特别地，若
$$
 \boxed{\qquad\sup_{0<h\le1}Q(h)<\infty,\qquad}                            \tag{4}
$$
则任意确定性正归一化下，协方差不全为接触项的任一弱子列极限均非高斯。在[纪录尺度](../infrared/scale.md)取非退化子列，亦得到非高斯重构的存在。说明如下。按[极限场结论](../os/field.md)，可用规范方差单位，且光滑测试的四阶矩收敛。对高斯子列，固定 $f$ 的 $d_R\to0$。另一方面分离二点密度为非负实解析函数，不全为零时在任意非空开壳上有正积分。因而可在 $1/2<|x|_\infty<1$ 选取非负测试见证这种质量，规范二点下即得 (2)。更直接地，用两朵非负光滑凸起使卷积支撑于该壳，卷积格点对计数至多 $C R^3$，而方差单位平方与 $R^3X_R$ 可比。若格距为任意 $b\downarrow0$，取 $R=\lfloor1/b\rfloor$，支撑严格位于开壳，且 $bR\to1$，测试的变化在 Schwartz 拓扑中趋零。式 (3) 与 (4) 矛盾。此处即使协方差还含有非零接触部分也适用。

这个判据直接使用正场二阶矩。由 $m_T(h)\gtrsim(hM(h))^{1/3}$ 可经[刚度上界](stiffness.md#正场刚度)推出 (4)，反向没有使用。若只知 (4)，本文不据此推出固定端柱曲率有界或排除全部接触子列。

## 状态方程

(4) 还给出 $M(h_R)\asymp\sqrt{X_R/R^3}$。下界见[有限半径比较](equation.md)。由此 $h_R M(h_R)\gtrsim R^{-3}$，故 (4) 给 $\xi(h_R)\lesssim R$。取充分大固定 $A$，二阶矩界使 $Q_{\lfloor AR\rfloor}$ 内至少保留一半横向行和，故 $\chi_T(h_R)\le X_{\lfloor AR\rfloor}\lesssim X_R$。再用 $M(h_R)^3\gtrsim h_R$，得到 $X_R\gtrsim R^{3/2}$。于是[临界指数的条件结论](equation.md#曲率一致有界的推论)也都成立。

最后，(4) 是充分条件，临界模型尚未验证。它避开了对易感度比值的全尺度严格下界，也不要求场诱导的最慢谱分量承担全部二阶矩。
