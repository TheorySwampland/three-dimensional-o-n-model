# 奇异荷表共用同一份确定自能

**条件定理，研究推导待复核。** 在[临界长波对应](critical.md)的两侧输入下，给出一种只放普通单位标签的实现。允许目标散度为任意紧支中性实测度 $\rho$，包括原子与奇异连续部分。两边使用完全相同的宏观点表，各自按单点乘子定标。在点表变得奇异的外层极限，未归一对数可能同时发散，但相减后趋于零。下面的估计控制的是对数的**绝对差**，无需假设发散项有共同的正则变化余量。

## 共同的磨光长度

固定非负紧支光滑单位质量核 $\xi$，支在单位球。令 $\rho_\eta=\xi_\eta*\rho$，$\xi_\eta(x)=\eta^{-3}\xi(x/\eta)$。用
$$
 \begin{aligned}
  A_T(v)&=T^3 A(t,v/T^2),\qquad a_*=\frac2{3\sqrt{3c_*}},\\
  D_T(\eta,F)&=\inf_{\operatorname{div}v=\rho_\eta}
                               \left\{\int A_T(v)-v(F)\right\},\\
  D_*(\eta,F)&=\inf_{\operatorname{div}v=\rho_\eta}
                               \left\{a_*\int|v|^{3/2}-v(F)\right\},\\
  \omega(r)&=\sup_{0<|v|\le r}
                \left|\frac{A(t,v)}{|v|^{3/2}}-a_*\right|.
 \end{aligned}
$$
由小源三次律 $\omega(r)\downarrow0$ 于零。记 $\eta=\eta_T\downarrow0$，$T\eta\to\infty$。对支撑和总变差有共同界的 $\rho$、有界实 Schwartz 窗族，有
$$
 \boxed{\quad
   |D_T(\eta,F)-D_*(\eta,F)|
      \le K\left[
         (T\eta)^{-1/2}
           +(1+\log(1/\eta))\,\omega\!\left(\frac K{T\eta}\right)
             \right] .
    \quad}                                                         \tag{1}
$$
$K$ 与两种费用的大小无关。若没有任何小源余项速度，仍可选一份共同的 $\eta_T$ 使右边趋零。例如取
$$
     \log(1/\eta_T)=\min\left(\sqrt{\log T},
                                     \omega(T^{-1/2})^{-1/2}\right)
$$
对充分大 $T$ 使用，零的负幂取正无穷。若 $\int_0^1\omega(r)\,dr/r<\infty$，则只要求 $T\eta_T\to\infty$，证明中可改用更细的分层界。

## 实际配分

固定 $T$ 时，对光滑表 $\rho_\eta$ 按[同一格点阵列](placement.md#装入格点)放置 $O(k)$ 枚单位标签。XY 宏观位置与 GG 的 $z_i=x(p_i)/(TL)$ 取完全相同的点。XY 使用真二点单位及 $Y=X/k$，GG 使用[纯逐点公式 (2)](array.md#两套乘子)及 $Y=J_N(\cdot/(TL))/(TL^3)$，后一式表示窗的相同缩放，$k=L^2$。两边都以 $s=k^{3/2}$ 为速度，各自的未归一正测度记为 $\Xi^{\rm pt}$。取限如下。

* XY 先对每份表去格距，GG 每层先取任意无偏正方偶周期热力学聚点。之后固定 $T$ 令 $N,L\to\infty$ 任意联动，实际阵列可以同时依赖两者。
* 最后才送 $T\to\infty$。取使 (1) 右端趋零的长度，或用下文的分层条件。

固定 $T$ 时
$$
      \lim_{N,L} s^{-1}\log \int e^{s v(F)}\,d\Xi^{\rm pt}(v)
           =\begin{cases}
               -D_*(\eta,F)&\text{XY},\\
               -D_T(\eta,F)&\text{GG}.
             \end{cases}                                           \tag{2}
$$
第一行由[真实单位点阵](fractal.md#条件及结论)。第二行由[逐点费用 (14)](../step/atom.md#真实配分的逐点乘子)，其非对角假设由[装入格点 (2)](placement.md#结论)保证。第一重长度 $L$ 下的散度是将 $\rho_\eta$ 按 $x\mapsto Tx$ 推前的测度，缩回给 $\int A_T(v)$。两份内层大偏差的费用均为相应的未减极小值积分。

于是 (1) 给两份对数压强之差趋零。还可以在两侧都乘上**同一数**
$$
                        \exp\{s\,D_*(\eta,0)\}.
$$
此时两侧都有[临界概率律的全部三式 (2)](critical.md#共同结论)，取 $c_*$ 和 $\rho$ 的同一相对费用。这里保留未归一测度。这由 (1) 零窗版本和[带源变分稳定性](stability.md#结论)得到，XY 端使用同页[临界费用自身的变分收敛](stability.md#恢复)和[有限能量费用 (1)](covariant.md#有限能量荷表)。相应归一律无需任何额外因子。对任何两份表作对数比也可使用 (2)，因为控制的是绝对差。以上不要求 $\rho$ 的 Coulomb 能或三半次场能有限。

## 统一比较的试场

下文常数对同一类 $\rho,F$ 一致，取 $0<\eta<1/2$。记 $V_\eta=V_{\rho_\eta}$。卷积平方反比核给
$$
  \|V_\eta\|_\infty\le K\eta^{-2},\quad
  \|V_\eta\|_{3/2,\infty}\le K,\quad
  \int |V_\eta|^{3/2}\le K(1+\log(1/\eta)),\quad
                  \int |V_\eta|^2\le K/\eta .
$$
前两条由总变差及[球重排](measure.md#coulomb-场和紧支化)，第三条在固定球内按弱界分层，球外用中性后的三次反比尾。最后一条直接按弱界积分。

设 $v$ 为 $D_T(\eta,F)$ 或 $D_*(\eta,F)$ 的任一极小场。由[磁源增长 (4)](lorentz.md#凸结构)及 $V_\eta$ 的试值，
$$
   \int |v|^{3/2}\le K(1+\log(1/\eta)),\qquad
                   \|v\|_{3/2,\infty}\le K.                        \tag{3}
$$
第一式用 $T\eta\ge1$ 和线性窗的 Young 界。第二式是[有实窗的弱估计 (3)](lorentz.md#结论)，临界积分用[临界磁通方程](endpoint.md#结论)及[相对费用的取等](relative.md#取等与连续性)。

取 $0<\sigma\le\eta$，再用一非负光滑单位核 $\chi$ 支在单位球，置
$$
          z=\chi_\sigma*v,\qquad r=V_\eta-\chi_\sigma*V_\eta,\qquad
          w=z+r .
$$
于是 $\operatorname{div}w=\rho_\eta$。由 (3) 对小球的一次积分界，$\|z\|_\infty\le K\sigma^{-2}$，且 $\|z\|_{3/2,\infty}\le K$，后一式对平移后的任意集合用同一积分界即可。按卷积后核的导数有
$$
       |r(x)|\le K\sigma\int
                      \frac{d|\rho|(y)}{(\eta+|x-y|)^3},\qquad
                  \|r\|_\infty\le K\sigma\eta^{-3}.                 \tag{4}
$$
在两倍平滑半径内用梯度落在 $\xi_\eta$ 上的缩放，远处用核本身的导数。

对任意 $b$ 满足 $\|b\|_{3,\infty}\le1$，有
$$
                         \int |r b|\le K\sigma/\eta .               \tag{5}
$$
确实对 (4) 中每个 $y$，在 $|x-y|<\eta$ 及其外倍径壳上用 $\int_{B(y,R)}|b|\le K R^2$，相加即得。特别对 $b$ 为 $\sqrt{|z|}$ 或 $\sqrt{|r|}$ 的常数倍可以使用，因为 $r$ 由两份弱三半次场作差得到同样弱界。故
$$
   \left|\int |w|^{3/2}-\int |z|^{3/2}\right|\le K\sigma/\eta,
       \qquad |w(F)-v(F)|\le K(\sigma+\sigma/\eta).                \tag{6}
$$
后者的卷积差直接将卷积移至实窗，用其一阶导数及 (3) 的弱界。$w,z$ 均有界且有三半次积分，故也可在二次费用中使用。

## 两向取极值

取 $\sigma=\sqrt{\eta/T}$。$z,w$ 的模均至多 $K\sigma^{-2}$，故除以 $T^2$ 后至多 $K/(T\eta)$。对 $b=z,w$ 有
$$
     \left|\int A_T(b)-a_*\int |b|^{3/2}\right|
          \le K(1+\log(1/\eta))\,\omega(K/(T\eta))
$$
由 (3) 和 (6)。若 $v$ 极小化三半次项，给 $D_T$ 用 $w$，以该式换 $A_T(w)$，再按 (6) 换为 $z$，最后用 Jensen 得 $\int |z|^{3/2}\le\int |v|^{3/2}$。若 $v$ 极小化 $A_T$，在 $D_*$ 用 $w$，先以 (6) 换 $z$，再把它的三半次积分换成 $\int A_T(z)$，此时 Jensen 给 $\int A_T(z)\le\int A_T(v)$。两次倾斜项都只用 (6)。这给 (1)。

若用更细的分层，在 $|b|\le1$ 上取 $\omega(T^{-2})$，其余逐倍径层用弱三半次估计，每层三半次积分一致有界。故 (1) 右端的第二项可替为
$$
    K'\left[(1+\log(1/\eta))\omega(T^{-2})
                       +\int_{T^{-2}}^{K'/(T\eta)}\omega(r)\frac{dr}{r}\right].
$$
若 $\omega$ 满足所述 Dini 条件，则 $\omega(T^{-2})\log T\to0$，由在 $[T^{-2},T^{-1}]$ 上积分得到。又 $\eta\ge1/T$，故只需 $T\eta\to\infty$ 即足。
