# 磁场律的几何变分不能由有限有号测度表示

**研究推导，待复核。** 取[任一归一共形磁聚点](noether.md#三层量词)的磁场律 $\mu$，也适用于 W 选出的同一磁场。只用一个实分量 $X=\Phi^1$，其二点为 $k(x-y)=|x-y|^{-2\Delta}$，$1/2<\Delta<3/4$，有[逐颜色 Wick 上盖](../os/cluster.md#分量不等式)。下面给出[局部形变问题][ising]的 XY 版本，包括一个定量测试。它和[固定模板不紧](investigation.md#同一模板的普通欧氏涂抹不紧)使用的对象不同。

## 变分与测试类

取非零 $v\in C_c^\infty(\mathbb R^3;\mathbb R^3)$，流为 $\varphi_t$，写
$$
 \begin{aligned}
      e^\circ(v)&=(Dv+Dv^{\mathsf T})/2-(\operatorname{div}v)I/3,\\
      \mathcal D_v f&=-\operatorname{div}(vf)
                       +(\Delta/3)(\operatorname{div}v)f,\\
      (\Theta_t X)(x)&=|\det D\varphi_t(x)|^{\Delta/3} X(\varphi_t x).
 \end{aligned}
$$
最后一式按测试换元定义，两色同作。记 $\mu_t=(\Theta_t)_*\mu$。对光滑柱函数 $F$ 写 $\mathcal W_v(F)=\left.\partial_t E_{\mu_t}F\right|_0$。对磁多项式恰是每次把一个窗 $f$ 换成 $\mathcal D_v f$ 再求和，故由[单应力 Ward](investigation.md#从欧氏插入到算子值分布)给出 $\partial_i v_j$ 对应的响应。

* 仅测试**常数与二次磁多项式**，任一联合概率实现 $E[Y F]=\mathcal W_v(F)$ 都有 $E[|Y|\log(1+|Y|)]=\infty$。原格实现若对每份这样的固定测试有相应极限，其 $L\log L$ 范数必趋于无穷。
* 要求在**所有磁特征函数** $F=e^{iX(f)}$ 上实现时，不存在任何有限复测度 $\rho$ 满足 $\int F\,d\rho=\mathcal W_v(F)$。要求在所有有界且各阶导数有界的光滑柱函数上实现时亦然。特别不能在磁场律上或其任一概率扩张上用可积随机变量实现这一类响应。
* 在 $e^\circ(v)\ne0$ 的任一点附近即可测得 $\mu_t\perp\mu$，对该邻域及全部充分小的非零 $t$ 成立。此处测得的是局部场律。上述测度结论没有对只给出有限阶多项式矩的任意测度作同样排除。

## 短磁对阵列

紧支分部积分给 $2\int|e^\circ(v)|^2=\int|Dv|^2+\frac13\int|\operatorname{div}v|^2$，故存在非零应变处。对两枚分离磁点，二点响应除以原二点为
$$
 L_v(x,y)=-2\Delta\frac{(x-y)\cdot(v(x)-v(y))}{|x-y|^2}
        +\tfrac\Delta3(\operatorname{div}v(x)+\operatorname{div}v(y)).
$$
当 $x,y$ 趋近一点 $x_0$，连线方向趋于 $n$ 时极限为 $-2\Delta n^t e^\circ(v)(x_0)n$。在任一非零应变处附近选小球与方向锥，使之同号且离零。由
$$
       k_t(x,y)=|\det D\varphi_t(x)\det D\varphi_t(y)|^{\Delta/3}
                  k(\varphi_t x-\varphi_t y)
$$
可知 $k_t/k$ 的时间导数在同一范围内对小时间仍同号且一致离零。确实两点差除以原距离可写成导数沿线段的平均，连续延伸到指定方向的零距离。

在小球内布置间距 $4r$ 的规则阵列，点数 $m\asymp r^{-3}$。每点放两枚质量一的非负光滑窗 $f_j,g_j$，中心相隔 $rn$，半径为 $\epsilon r$，取同一固定形状，$\epsilon$ 足够小使所有配对位移在选定锥中。记
$$
 b=E_\mu[X(f_j)X(g_j)]=b_1 r^{-2\Delta},\qquad
       P_r=\frac1{mb}\sum_j X(f_j)X(g_j)-1 .
$$
有 $E_\mu P_r=0$，$|\mathcal W_v(P_r)|\ge c$，且
$$
 \boxed{\qquad
       |E_{\mu_t}P_r|\ge c |t|,\qquad
       \operatorname{Var}_{\mu_t} P_r\le C r^{4\Delta}
                          \quad(|t|\le t_0).
       \qquad}                                                       \tag{1}
$$
第一式由固定符号。第二式用四点 Wick 上盖，换元后的窗仍非负。两组间相距 $d$ 时，减去组内配对后剩两种跨组配对，各二点不超过 $C(d+r)^{-2\Delta}$。同组也有 $C r^{-4\Delta}$ 上盖。以 $b^2$ 除后逐行求和，再除以 $m$，由 $4\Delta<3$ 得到 (1)。没有用协方差逐个为正。

## 有界柱测试的障碍

固定 $0<|t|\le t_0$，沿 $r=2^{-j}$ 用 (1) 及 Borel–Cantelli，$\mu$ 下 $P_r\to0$，$\mu_t$ 下 $\liminf |P_r|\ge c|t|$。同一局部事件已区分两律。

更定量地取 $t=A r^{2\Delta}$，$A$ 固定充分大。Chebyshev 不等式表明，事件 $|P_r|<ct/2$ 在两律下的概率差至少 $3/4$。在有限窗坐标上用连续紧支光滑函数逼近其指示，可取一枚 $0\le F_r\le1$ 的光滑柱函数，使两期望差至少 $1/2$。若有有限测度表示，流的群律给
$$
       \left|\frac d{ds}E_{\mu_s}F_r\right|
            =|\mathcal W_v(F_r\circ\Theta_s)|
            \le\|\rho\|_{\rm TV} .
$$
因 $\Theta_s$ 只换窗，仍是同类测试。期望可微由窗在 Schwartz 空间内光滑变化及一致二阶矩界给出。取中值即要求 $\|\rho\|_{\rm TV}\ge (2A)^{-1}r^{-2\Delta}$。任意小的 $r$ 均可取，矛盾。测试支撑可在原邻域内留固定余量，再令 $r$ 足够小。

只给出 $e^{iX(f)}$ 的表示也能推出上述紧支光滑柱公式。对有限维光滑紧支函数作 Fourier 反演，频率 $\xi$ 对应 $f=\sum_j\xi_j f_j$。测度一侧由总变差控制，零时微分一侧至多付 $C_{\mathbf f}|\xi|$，因其绝对值至多为 $E|X(\mathcal D_v f)|$，并且在小时间内同样有一致的一阶估计。故可按快速下降的 Fourier 权积分。

## 仅用二次测试的熵障碍

取 $\|P\|_{\exp L}=\inf\{b'>0:E(e^{|P|/b'}-1)\le1\}$。有
$$
                  \|P_r\|_{\exp L}\le C/\log(1/r).                    \tag{2}
$$
为证，列出 $2m$ 个窗的磁变量，均除以 $\sqrt{2mb}$，所得向量记 $V$，协方差记 $\Sigma$。有 $|P_r|\le1+|V|^2$。对角项之和有界，非负矩阵每行和由 $2\Delta<3$ 及阵列计数上盖为 $C r^{2\Delta}$。因此当 $2u\|\Sigma\|\le1/2,\ u>0$ 时，逐项用 Wick 上盖并计算同协方差高斯二次型，
$$
       E e^{u|V|^2}\le\det(1-2u\Sigma)^{-1/2}
                        \le e^{2u\operatorname{tr}\Sigma}.
$$
取 $u=2c_0\log(1/r)$。由 $e^x-1\le xe^x$、Cauchy–Schwarz 及 (1)，
$$
 E(e^{u|P_r|/2}-1)
    \le (u/2)\|P_r\|_2 (E e^{u|P_r|})^{1/2}
    \le C u r^{2\Delta}e^{Cu}\longrightarrow0
$$
当 $c_0$ 足够小，即得 (2)。这项证明只用正窗磁矩。

与 $e^x-x-1$ 共轭的 Young 函数为 $(1+y)\log(1+y)-y$，记后者的 Luxemburg 范数为 $\|\cdot\|_{L\log L}$。由 Young 不等式，任意联合实现均须满足
$$
       c\le |E[Y P_r]|
             \le 2\|Y\|_{L\log L}\|P_r\|_{\exp L}.
$$
送 $r\downarrow0$ 即得结论。对原格 $Y_a$，先固定阵列 $r$。令 $P_{r,a}$ 将磁窗都换成原格版本，常数保持。由二阶和四阶矩收敛，上述协方差行和、迹及二阶范数在充分小格距均有同阶上盖。格点 Wick 上盖给 (2) 的同一结论，故
$$
      \liminf_{a\downarrow0}\|Y_a\|_{L\log L}\ge c'\log(1/r).
$$
这里的 $a$ 可沿所给实现列，$c'>0$ 与 $r$ 无关。最后送 $r\downarrow0$。这是按探针分辨率的下界，尚未把右端的 $r$ 换成格距 $a$。

本页的证明只用 $0<\Delta<3/4$、齐次二点、逐色 Wick 上盖和明确的几何响应。若 $4\Delta\ge3$ 而 $2\Delta<3$，将 (1) 的方差阶在等号处改成 $r^3(1+|\log r|)$，大于时改成 $r^3$，后续相应选取方差上界的平方根为时间单位即可。故在这些输入可得时，证明也适用于其他分量数。它不需要先把实时间应力算子解释为磁场概率空间中的乘子。

[ising]: https://github.com/TheorySwampland/research-atlas-cache/blob/cb5552ea1fdc63ee1d7e33581e3c5fee4f462329/problem/0013-three-dimensional-ising-limit/attempt/20261219-stress-field-extension/probability.md
