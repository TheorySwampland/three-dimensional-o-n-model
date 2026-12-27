# 光面测度和物理 Pauli–Lubanski 标量

**研究推导，待复核。** 用[推进平均的二重交换](gaussian.md)的任一磁聚点。$N$ 是相反零向旋转，$K$ 是右楔推进，$k=P_y$ 是横向平移；为免与 $k$ 混淆，用 $B=P_{\mathrm{id}}$ 表光面测度的一阶矩，$\mathrm{id}(y)=y$。取符号
$$
                    \mathcal W=pN+kK-2HB .                          \tag{1}
$$
这是三维 Pauli–Lubanski 标量的一个号。在[两对 Weyl 变量](../action/radial.md#去掉横向坐标)上，$K=ip\partial_p,\ B=pY,\ Y=-i\partial_k$，质量空间中的零自旋部分有 $N=-i(k\partial_p+2H\partial_k)$，故该处 $\mathcal W=0$。直接由庞加莱代数，$\mathcal W$ 在群光滑向量上对称且与全部平移和保时向连通 Lorentz 作用交换。对称性也可由 $[N,p]=-ik,\ [H,B]=ik/2$ 核对。本页只要求该微分式，未选取其它角算子的自伴扩张。

## 双交换

取 $\xi,\eta\in\mathcal C$，$f$ 实光滑紧支，$g$ 同类或 $g(y)=y^2$。有
$$
 \boxed{\begin{aligned}
 -[[\mathcal W,P_f],P_g]\,(\xi,\eta)
    &=\langle\xi,\big(
        pP_{\mathcal B(f,g)}
           +P_{f'}P_g+P_fP_{g'}-B P_{f'g'}
                        \big)\eta\rangle,\\
 \mathcal B(f,g)&=y f'g'-f'g-fg' .
 \end{aligned}}                                                     \tag{2}
$$
左边按以下四项定义，
$$
 -\langle\mathcal W\xi,P_fP_g\eta\rangle
 -\langle P_fP_g\xi,\mathcal W\eta\rangle
 +\langle\mathcal W P_f\xi,P_g\eta\rangle
 +\langle P_g\xi,\mathcal W P_f\eta\rangle .                        \tag{3}
$$
后两项按 $\mathcal W P_f$ 所在一端作对偶。对紧支 $f$，$\mathcal W P_f\eta$ 在 $\mathcal D_0$ 多乘一阶 $p$ 权的图上连续。确实 $pNP_f\eta$ 用[一槽图界 (1)](gaussian.md#一槽图界)。由 $[K,P_f]=iP_f,\ [k,P_f]=iP_{f'}$，$kK P_f\eta$ 属于原 Hilbert 空间，$[k,P_f]$ 的符号对应 $e^{itk}P_fe^{-itk}=P_{f(\cdot-t)}$。由于 $B$ 与 $P_f$ 交换，$BP_f\eta=P_fB\eta$ 在 $H^{1/2}$ 的域内，这由 $\mathcal C$ 的群导数图界和[紧支剖面的图界](opposite.md#旋转后用守恒)成立，故 $H BP_f\eta$ 可按能量形式读。$P_g\xi$ 的相应图范数已由[一阶差商](opposite.md#图范数中的一次导数)控制。

对 (1) 的三项分别计算。$pN$ 项等于[旋转双交换 (3)](gaussian.md#不带楔方向的交换式)在第一槽改为 $p\xi$ 后的值，因为 $p$ 与两剖面都交换。$p\xi\in\mathcal C$，由真空不变可将平移微分移到制备的群平均上。这里若分项保持 (3) 的对称写法，第一交叉端移位时须用 $(pN)^*=Np=pN-ik$，$HB$ 项的相反修正恰好抵消。$kK$ 项由两个一次交换给
$P_{f'}P_g+P_fP_{g'}$。$-2HB$ 项由[能量的精确二次式](../action/speed.md)极化给 $-BP_{f'g'}$，因为 $-[[H,P_f],P_g]=P_{f'g'}/2$。具体可先在两槽同时用 $e^{-isP_f-itP_g}$，取能量混合差商。交叉项只需两份一阶差商在能量图中收敛，另一项将 $H$ 放在未变化的向量上，在原范数对两份强交换相位取混合差分即可。故 (2) 不需 $P_g\eta$ 在 $\mathcal W$ 的强域内。

## 二次剖面和圆周

在 $p>0$ 上记 $Y=B/p,\ R=\widehat R$，$\sigma$ 为[标准化形状](../modular/shape.md)。$R=0$ 时取 $\sigma=\delta_0$。在 $g(y)=y^2$ 的情形，(2) 的右端算子为
$$
 \begin{split}
   &pP_{y^2 f'-2y f}+Q P_{f'}+2B P_f-2B P_{y f'}\\
   &=p^2\int\left(((y-Y)^2+R^2) f'(y)-2(y-Y)f(y)\right)
                       \,d\sigma(z),\qquad y=Y+Rz .                \tag{4}
 \end{split}
$$
第二行直接由前三阶以内的系数合并，乘 $f,f'$ 的部分都紧支，不需横向三阶矩。对每个共同谱点固定 $Y,R>0$，置 $F(z)=f(Y+Rz)$，则 (4) 是
$$
                   p^2 R\int\big((1+z^2)F'(z)-2zF(z)\big)
                                                          \,d\sigma(z).
$$
这就是[圆周能量形状](../weakform/circle.md#休止系中的条件角平均)的旋转导数。具体令 $\varepsilon_\sigma(dz)=(1+z^2)\sigma(dz)/2$，圆坐标 $\theta=2\arctan z$，则
$$
        \int\big((1+z^2)F'-2zF\big)\,d\sigma
                  =4\int\partial_\theta
                       \left(\frac{F(z)}{1+z^2}\right)
                                               \,d\varepsilon_\sigma.
$$
因此若该读数对一个固定形状或平均形状及所有 $F$ 都为零，则其圆周测度只能为均匀分布，实轴上即 $2\,dz/[\pi(1+z^2)^2]$。给定 $Y,R$ 时的等式是对右端谱函数的解释。未把依赖 $Y,R$ 的测试偷放进左端非交换算子中，也没有断言左端在一般磁一次输入上为零。
