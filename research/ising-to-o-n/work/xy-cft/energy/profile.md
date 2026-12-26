# 不用应力张量的正角能量

**条件推导，待复核。** 使用[时间片和光锥切口](horizon.md)的强局域共形磁网、双锥时间片及该页记号。下面只用有序切口上的半侧模包含，导出全部实连续剖面上的交换平移，并把它们实现为一份正能量测度。不需预先在零面上定义能动张量的限制，不需径向离散谱。

## 结论

存在 $C(S^1,\mathbb R)$ 加法群在磁空间上的强连续酉表示 $U$，对每个 $f$ 记
$$
        U(sf)=e^{-isP_f},\qquad P_f\ge0\quad(f\ge0).
$$
所有 $P_f$ 强对易。置 $\lambda=e^{2\pi t}$，则
$$
 \boxed{\begin{aligned}
   D_f(t)&=U((1-\lambda)f)D_0(t),\\
   U(h)\mathcal A_f U(h)^*&=\mathcal A_{f+h},\qquad
   D_f(t)\mathcal A_g D_f(t)^*
                          =\mathcal A_{f+\lambda(g-f)} .
 \end{aligned}}                                                     \tag{1}
$$
这里的 $0$ 是零剖面，采用[逆高度的常数平移](horizon.md#逆高度)定义，并不将它的代数假定为全时空代数。$f$ 为仿射 $b_0-\mathbf b\cdot n$ 时 $U(f)=S_b$，即特殊共形变换。

特别地，对于任意 $f,g$ 以及 $m=\min(f,g),\,M=\max(f,g)$，
$$
                D_f(t)D_m(-t)=D_M(t)D_g(-t).                        \tag{2}
$$
这是[光锥模可加性](https://arxiv.org/pdf/1703.10656)的酉群形式。因而不需要先在公共域上对四个无界模算子相加减。

## 有序三元组

对 $f<g$，以 $V_{f,g}$ 记[半侧模包含 (4)](horizon.md#标准模作用)中的酉群。由该文 (3) 及 (4)，
$$
 \begin{aligned}
       D_g(t)&=V_{f,g}(1-\lambda)D_f(t),\\
       \mathcal A_{f+s(g-f)}
          &= V_{f,g}(s)\mathcal A_f V_{f,g}(s)^*
                                             &&(s>0),\\
       V_{f,f+s(g-f)}(u)&=V_{f,g}(su)         &&(s>0).
 \end{aligned}                                                       \tag{3}
$$
第二行用 $s=1$ 的包含公式，再用 $D_f$ 伸缩。第三行把第二行两边取模群，因 $V_{f,g}$ 保持真空，再按第一行比较。两酉群在零点邻域相同即可定出整个群。

对 $0<f<g$，简写 $V_f=V_{0,f}$。由第一行，
$$
          V_g(u)=V_{f,g}(u)V_f(u)
$$
先于 $u=1-\lambda<1$ 成立。把 $u$ 换为 $u+v$，利用三个一参数群的群律，在 $u,v$ 都足够小时有
$$
                      V_f(u)V_{f,g}(v)=V_{f,g}(v)V_f(u).
$$
由取小步幂，这一对群完全交换，且上面的分解对所有 $u$ 成立。特别有
$$
               V_{f+s(g-f)}(u)
                     =V_f((1-s)u)V_g(su)\qquad(s>0).               \tag{4}
$$
对任意两个严格正的 $f,g$，把 $g$ 乘充分大的常数即可使 $f<c g$。因 (3) 给出 $V_{cg}(u)=V_g(cu)$，故 $V_f,V_g$ 作为群仍然交换。

## 正锥上的加性

在 (4) 中用 $cg$ 代 $g$，取 $s=1/(1+c)$。左边剖面变成 $\frac{c}{1+c}(f+g)$。再用一次齐次性就得到
$$
                      V_{f+g}(u)=V_f(u)V_g(u).
$$
因此 $U(f)=V_f(1)$ 按群差唯一延拓到所有实连续函数，且沿直线 $U(sf)$ 都强连续。Stone 生成元 $P_f$ 在共同谱表示下为实函数，对 $f>0$ 非负。对一般 $f$，取 $c>\|f\|_\infty$，$P_{c\pm f}\ge0$ 给
$$
                   |P_f|\le\|f\|_\infty P_1                          \tag{5}
$$
作为共同谱上的不等式，而且 $f\ge0$ 时 $P_f\ge0$。故在 $P_1$ 的各有限谱带上一致连续，在全空间强连续。

## 仿射函数和任意平移

对严格正的仿射 $f(n)=b_0-\mathbf b\cdot n$，先整体加一正数，将零与 $f$ 换成正常数 $c$ 与 $c+f$。由仿射换图和 $D_c(t)$ 的几何作用有
$$
       \mathcal A_{c+f}=S_b\mathcal A_c S_b^*,\qquad
                      D_c(t) S_b D_c(t)^*=S_{\lambda b}.
$$
后一式可在群中对[双锥公式 (1)](horizon.md#过去光锥的任意内邻域)所用的几何变换直接计算。将双锥的共有尖端送到无穷，逆坐标 $x/x^2$ 中 $S_b$ 即平移，$D_c(t)$ 即关于对应顶点的 $\lambda$ 倍伸缩。群中的恒等式从恒等元连续提升到覆盖群。

故 $D_{c+f}(t)D_c(-t)=S_{(1-\lambda)b}$。由 (3) 及 $0<c<c+f$ 的群分解，左边就是 $U((1-\lambda)f)$。这给出 $U(f)=S_b$，再按群差包含任意仿射函数。

至此对严格正的 $f$，(1) 首行已由 (3) 给出，且 $\mathcal A_f=U(f)\mathcal A_0 U(f)^*$。一般实 $f$ 先加正数 $c$，再利用已经确定的 $U(c)$ 和
$$
               D_0(t)U(c)D_0(-t)=U(\lambda c)
$$
移回，得到同样两式。这就推出 (1)，且 (2) 两侧均为 $U((1-\lambda)(f-m))$。

## 物理能量与方向

令 $\mathcal I$ 是[欧氏单位球反演](../coboundary/minimum.md#由反演取得的型)的酉，**不含**系数共轭。物理平移采用 $e^{i(b_0 H-\mathbf b\cdot\mathbf P)}$ 的约定。设
$$
                         \mathcal E(f)=\mathcal I P_f\mathcal I .
$$
则
$$
  \boxed{\quad
                \mathcal E(1)=H,\qquad
                \mathcal E(n_j)=P_j,\quad j=1,2 .
        \quad}                                                       \tag{6}
$$
在实时间几何中，$\mathcal I$ 的点位作用为 $x\mapsto-x/x^2$，由此 $\mathcal I S_b\mathcal I$ 即平移 $-b$。所需的生成元等式也可在互异严格正时间点词上按球反演对时间、空间平移逐一共轭取得。于是 (6) 来自上述仿射函数和群的符号约定。

$\mathcal E$ 在物理能量的每一有限带上给出一份正算子值 Borel 测度，值域在同一个交换代数内。在一个共同谱表示中，它相当于为谱点 $\xi$ 选取一份圆上的正测度 $e_\xi$，有
$$
        \mathcal E(f)(\xi)=\int f(n)\,de_\xi(n),\qquad
      \int(1,n)\,de_\xi(n)=(H,\mathbf P)(\xi) .
$$
事实上由 (5) 在可数稠密的有理线性测试表上同时取正和有界的版本，逐谱点连续延拓后用 Riesz 表示，Borel 集的可测性按单调类给出。这里没有断言归一化后的测度是投影值的。在质量零谱上，由正性和 (6)，$H>0$ 时必为质量 $H$ 位于方向 $\mathbf P/H$ 的单点测度。

这份测度定义在整份磁空间，区别于只在高频壳上取得的[波包读数](../surface/sky.md)。它由模群确定，尚未将它写成局部张量的零线积分，也尚未单凭它推出四磁腿 $B>0$。
