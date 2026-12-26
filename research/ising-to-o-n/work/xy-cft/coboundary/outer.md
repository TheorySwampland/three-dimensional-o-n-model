# 真实质量谱上的高斯窗与右半平面变分

**研究推导，待复核。** 用[复返场的质量谱及截锥谱窗](bessel.md)。以下估计作用于全词生成元 $Q$ 的余项 $Z$，只在一次质量空间上取期望。与[时间轴外函数](../recurrent/outer.md)相似，按真实的边缘范数调节标量；这里用半轴支撑直接给出上界。

## 质量导数的上盖

记
$$
 \begin{aligned}
     Z[h]&=\int_0^\infty
               \langle h,(1-M([0,r]))h\rangle_{\mathcal K}\,dr,\\
     g_\beta(m)&=e^{-\beta m^2},\qquad
             w(\beta)=\|g_\beta\|^2,\qquad
             G(s)=\log\big(e^{\alpha s}w(e^{2s})\big),\\
     l(a)&=\tfrac12\log(1+a^2),\\
     \mathcal L G(s)&=\frac1\pi\int_0^\infty
           [G(s-l(a))-G(s)+l(a)G'(s)]\,\frac{da}{a^2}.
 \end{aligned}
$$
$M$ 是[截锥的压缩谱测度](order.md#只留下质量方向的压缩测度)，第一行正是全空间 $Z$ 的压缩形式。由[累计谱两端指数 (1)](bessel.md#共同谱)，$G$ 光滑且 $G(s)=o(|s|)$。对于 $\beta=e^{2s}$，
$$
        \boxed{\quad
           \frac{Z[g_\beta]-\|\partial_m g_\beta\|^2}
                  {4\beta\,w(\beta)}
                        \ \le\ \mathcal L G(s).
        \quad}                                                        \tag{1}
$$
导数指对测试函数求导，范数使用实际质量测度，不要求其有密度。该积分核非负、无漂移，二阶矩带正指数余量。

## 一条可调整的曲线

固定 $\beta>0$，先用任意右半平面 $\Re z>1$ 上的有界全纯标量 $A(z)$，要求连续到边界、在 $1$ 附近闭半平面光滑，$A(1)=1$，$A(\bar z)=\overline{A(z)}$。记 $g=g_\beta$，取
$$
        f(z)= A(z)\exp(-\beta m^2/z)
              =z A(z)\int_0^\infty e^{-zr}
                           J_0(2m\sqrt{\beta r})\,dr .                 \tag{2}
$$
由[支撑和范数界 (2)–(3)](bessel.md#支撑结论)，右边为绝对收敛的向量积分，且 $r$ 处的 Bessel 向量在 $\mathcal K_{4\beta r}$ 中。在 $\Re z\ge1$ 上有 $\|f(z)\|\le C(1+|z|)^\kappa$，其中 $\alpha/2<\kappa<1/2$，因为指数平方模至多 $e^{-2\beta m^2/|z|^2}$，再用累计谱上界。

我们先证
$$
       \frac{Z[g]}{4\beta}\ \le\
           \frac1{2\pi}\int_{\mathbb R}
                      \|g-f(1+ia)\|^2\,\frac{da}{a^2}.                \tag{3}
$$
取 Fourier 核 $e^{-iat}$，令 $h(t)$ 为 $(g-f(1+ia))/(ia)$ 的逆变换。由刚给的增长界和零点的光滑性，$h\in L^2(dt;\mathcal K)$。对任意 $T>0$ 记 $P$ 为 $\mathcal K_{4\beta T}^\perp$ 上的正交投影。则 $P f(1+ia)$ 的逆变换支在 $[T,\infty)$。确实，(2) 的积分只须从 $T$ 开始，在 $\Re z\ge1$ 上乘 $e^{(z-1)T}$ 后范数至多 $C_T(1+|z|)$。对任何支在 $(-\infty,T)$ 的光滑紧支测试，将 Fourier 反演的直线从 $\Re z=1$ 推到正无穷，其变换由分部积分得任意幂衰减，乘 $e^{-(\Re z-1)T}$ 后还有严格指数余量。故配对为零。

于是 $Ph$ 的分布导数在 $(-\infty,T)$ 上是 $Pg\,\delta_0$。由负半轴上的平方可积性，几乎处处 $0<t<T$ 有 $P h(t)=Pg$。取所有正有理 $T$ 并用谱测度右连续性，知 $g-h(t)\in\mathcal K_{4\beta t}$ 对几乎处处 $t>0$ 成立。因此
$$
                 \langle g,(1-M([0,4\beta t]))g\rangle
                          \le\|h(t)\|^2.
$$
对 $t$ 积分再用 Plancherel 即得 (3)。

## 按真实范数选外函数

将 (3) 右边展开，得
$$
 \frac1{2\pi}\int_{\mathbb R}
         [\|f(1+ia)\|^2-\|g\|^2]\frac{da}{a^2}
                         -\Re\langle g,f'(1)\rangle .                 \tag{4}
$$
这里用右半平面的 Poisson 积分在 $1$ 处向内求导。确实，在实轴增长阶 $\kappa<1$ 时可对 $\Re\langle g,f(z)\rangle$ 用该公式，先在半圆中作 Poisson 积分，半圆弧的调和测度对固定内点为半径倒数量级，故其贡献趋零。在 $1+x$ 的值减去边界值再除以 $x$，由共轭对称性边界差近零为 $O(a^2)$，送 $x\downarrow0$ 得公式。

令 $L(a)=\tfrac12\log(w(\beta)/w(\beta/(1+a^2)))\le0$。取光滑偶截断 $L_n=\chi(a/n)L(a)$，其中 $0\le\chi\le1$，在单位区间为一，支在两倍区间。用
$$
           A_n(z)=\exp\!\left(\frac1\pi\int_{\mathbb R}
                            \frac{L_n(a)}{z-1-ia}\,da\right).
$$
实部的 Poisson 积分给 $|A_n|\le1$，边界模为 $e^{L_n}$。由光滑紧支性积分在闭半平面光滑，亦可用一侧 Fourier 积分验证。偶性和 $L_n(0)=0$ 给 $A_n(1)=1$，且
$$
                   A_n'(1)=\frac1\pi\int_{\mathbb R}
                                            L_n(a)\frac{da}{a^2} .
$$
在 (4) 中第一积分的方括号在 $|a|\le n$ 恒零，其余用 $C_\beta(1+|a|)^{2\kappa}$ 上盖，故积分趋零。又 $L(a)=O(a^2)$ 于零附近、在无穷远至多对数增长，故导数可以取极限。代入 (3) 得
$$
 \frac{Z[g]}{4\beta}\ \le\
       \frac{w(\beta)}{\pi}\int_0^\infty
          \log\!\frac{w(\beta/(1+a^2))}{w(\beta)}\,\frac{da}{a^2}
                         -\beta\|mg\|^2 .                             \tag{5}
$$
注意 $\|\partial_m g\|^2=4\beta^2\|mg\|^2$，以及
$$
       G'(s)=\alpha-4\beta\|mg\|^2/w(\beta),\qquad
       \frac1\pi\int_0^\infty l(a)\frac{da}{a^2}=\frac12 .
$$
后一式一次分部积分即可验证。故 (5) 恰为 (1)。

该变分未预设真实 $Z$ 就是二点质量变量的微分算子。[支撑 (2)](bessel.md#支撑结论)只给了足以构造候选的包含方向。
