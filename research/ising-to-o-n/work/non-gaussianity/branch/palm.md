# 从定标时间均匀抽点以后，两侧的占据测度独立

**研究稿，待复核。** 取[首个指数标记](first.md)的模型、假设与[时空聚点](order.md) $\eta$。窗口 $E$ 为有界开球，$T$ 是其总定标实际时间，空间投影为 $\zeta$，$\mathbb M$ 为两端 $f,g$ 的未归一化极限桥测度。两端位置 $A,B$ 与 $\eta$ 同时取极限。$f,g$ 非负光滑紧支而且非零。

## 按时间加权的条件独立性

在
$$
             d\mathbb M(\omega)\,d\eta_\omega(t,x)
$$
这个有限正测度下抽样。即先按全程在 $E$ 内的时间 $T$ 加权，再沿该时间均匀抽点。记
$$
     \zeta_{<t}(C)=\eta([0,t)\times C),\qquad
     \zeta_{>t}(C)=\eta((t,\infty)\times C).
$$
给定抽中的空间位置 $x$，有
$$
    \boxed{\qquad
            (A,\zeta_{<t})\quad\text{和}\quad(B,\zeta_{>t})
                        \quad\text{条件独立} .
       \qquad}                                                       \tag{1}
$$
此处记录的是两侧的无序占据测度。抽取时刻本身等于 $\zeta_{<t}(E)$；$T-t$ 等于 $\zeta_{>t}(E)$。不把整个格点前缀的额外资料并入条件独立性。

更具体地，给两个独立非负连续势 $w_1,w_2$ 在 $\overline E$ 上，写
$$
                  u_f(w)=Gf-G_E(w\,u_f(w))\quad\text{于 }E .
$$
其中 $G_E$ 为限在 $E$ 上的 $G$ 积分算子，$Gf$ 为全空间卷积。此解由
$\sqrt w\,u_f(w)=(I+\sqrt w\,G_E\sqrt w)^{-1}\sqrt w\,Gf$ 唯一确定。则
$$
 \begin{aligned}
 &\mathbb M\int \phi(x)
       \exp\big[-\zeta_{<t}(w_1)-\zeta_{>t}(w_2)\big]\,d\eta(t,x)\\
 &\hspace{28mm}
       = \alpha \int_E \phi(x)
                   u_f(\alpha w_1)(x)u_g(\alpha w_2)(x)\,dx .         \tag{2}
 \end{aligned}
$$
只须在[两段的矩 (3)](first.md#第一段与最后一段可以分别读出)中，将 $P_1$ 标记的权换成 $w_1$、$P_2$ 的权换成 $w_2$。在小强度取级数，再在两个右半平面作延拓。为允许不带 $w$ 的 $\phi$，用 $u_f(w)$ 的上式复原不带 $\sqrt w$ 的因子。它在 $E$ 上属于 $L^2$，两个因子的乘积可积。取有界连续 $\phi$ 即可，继而取有界 Borel 测试。

两势都为零时 $x$ 的密度为 $\alpha (Gf)(Gg)$。再将 $f,g$ 分别乘任意非负连续端点测试，在 (2) 中除以该密度，给两侧联合 Laplace 泛函为各自边缘泛函的乘积。可取生成有界集上测度弱拓扑的可数测试集并用有限维 Laplace 唯一性，得 (1)。特别地，$A$ 的条件密度为 $f(a)G(a-x)/(Gf)(x)$，$B$ 的条件密度为 $g(b)G(x-b)/(Gg)(x)$。

## 两枚时钟标记之间

还有不区分两枚标记方向的公式。取 $x,y$ 两处分别标 $B_2$，按初末分量同为第一读取。两者之间取势 $w_2$，外面的两段共同取 $w_1$。定义
$$
                  \mathcal R(w)
                    =G_E-G_E\sqrt w(I+\sqrt w G_E\sqrt w)^{-1}
                                      \sqrt w G_E .
$$
它的核由下式或相同行和级数在小势下读出。对有界非负权也可用双线性型理解。则
$$
 \begin{aligned}
  &\mathbb M\iint
     \exp\!\left[-\zeta_{\rm out}(w_1)-\zeta_{\rm mid}(w_2)\right]
                      d\eta(s,x)d\eta(t,y)\\
  &=\alpha^2\left[
       u_f(\alpha w_1)(x)\mathcal R(\alpha w_2)(x,y)u_g(\alpha w_1)(y)
       +u_f(\alpha w_1)(y)\mathcal R(\alpha w_2)(y,x)u_g(\alpha w_1)(x)
                    \right]dx\,dy.                                  \tag{3}
 \end{aligned}
$$
$\zeta_{\rm mid}$ 取 $s,t$ 之间，$\zeta_{\rm out}$ 取其余部分。两侧对任意 $x,y$ 的连续乘积测试配对。证明用[单位矩阵标记](scalar.md)及同一矩阵次序式，辅助标记仍为 $w_1P_1$ 和 $w_2P_2$。两个翻转在中间留下第二分量，外面是第一分量。对前后共用的 $w_1$ 的幂次，分到两段的二项式系数恰给两个指数系数。中间求和为 $\mathcal R(\alpha w_2)$，改变两枚标记的次序给另一项。在小势处作绝对收敛计算，再用相同延拓得 (3)。若取 $w_1=0,w_2=\lambda$ 常数，左边的指数恰为 $e^{-\lambda|s-t|}$，所以可任意分辨两时刻的间隔。

## 限制的一个用法

若在上述按时间加权的极限中有一列可测随机集合 $C_n=C_n(x,A,\zeta_{<t})\subset E$，满足 $|C_n|\to0$ 依概率，则
$$
      \mathbf1_{\{B\in C_n\}}\longrightarrow0,\qquad
      \zeta_{>t}(C_n)\longrightarrow0
                \qquad\text{于该加权测度的 }L^1 .
$$
确实给定 $x$ 及这份前段，$B$ 有上节的密度，后段期望测度有密度
$$
                \alpha G(x-y)\frac{(Gg)(y)}{(Gg)(x)}
                    \quad (y\in E),
$$
后者在 (2) 处对 $w_2$ 求一阶即得。两种密度对 $x\in E$ 一致可积，因为 $G$ 在有界区域可积且 $Gg$ 在 $\overline E$ 有正下界。可先限制集合体积再去掉概率小的例外。

这个结论不能直接用于格点稀疏坏集。若集合仍依赖于格点前缀中没有由极限框架记录的资料，需要另证一种统一绝对连续性，或先将它覆盖在以上条件中允许的可测集合内。
