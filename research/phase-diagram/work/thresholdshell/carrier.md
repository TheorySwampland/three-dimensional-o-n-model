# 一份给定方向的近邻能量带任意外部动量

研究推导，待复核。三维最近邻铁磁单位球面，任意固定有限 $N\ge2$。逆温度 $\beta$ 限于有序集内任意紧区间 $J$，$h=R^{-2}$，纵轴 $e$。沿用[变场微分](../thermal/motion.md)的场波、$a_x=\mu_H s_x$ 及 $\mathcal V=h\sum_x a_x\cdot\partial_{H_x}$，记 $D=\partial_\beta$。每个 $D$ 同时改变全部普通近邻边。

固定一根格轴 $v$，以 $\mathbf e_v$ 记其正单位向量。取关于格点居中的读数
$$
  U_{v,x}=\tfrac12 s_x\cdot (s_{x+\mathbf e_v}+s_{x-\mathbf e_v}),
  \qquad U_v(q)=\sum_x e^{-\mathrm i q\cdot x} U_{v,x},
  \qquad E_v(q)=\mu_H U_v(q)/V .
$$
给定 $j$ 枚场波 $h b_l e^{\mathrm i k_l\cdot x}$，按各自参数一次微分，在 $H=he$ 读数，始终取 $q=\sum_l k_l$。$(E_v(q))_j$ 就是 $U_{v,0}$ 的相应局部期望导数。所有频率及 $D$ 导数先在齐次场的体量上计算。特别允许 $k_l$ 彼此独立。

## 结论

对任意固定 $j\ge1,\ d\ge0,\ \epsilon>0$，取 $\delta>0$ 充分小，在 $\max_l R|k_l|\le c R^\delta$ 有
$$
 \boxed{\quad
       |(D^d E_v(q))_j|\le C_\epsilon R^{-2+\epsilon},\qquad
       |(D^d\mathcal V E_v(q))_j|\le C_\epsilon R^{-3+\epsilon}.
       \quad}                                                       \tag{1}
$$
第二式的 $D$ 在 $\mathcal V$ 以外。对于 $j=0$ 有
$$
      \mathcal V E_v(0)= h M D M/3 = h m Dm/3+O_\epsilon(R^{-3+\epsilon})
                                                                    \tag{2}
$$
及其任意固定阶温度导数，$M=\mu_h(e\cdot s_0)$，$m=m_*(\beta)$。常数允许依赖于 $J$ 和固定参数。先在有界缩放频率上使用时，各界还可取任意固定阶缩放频率导数。这比[单个热源波](../thermal/inhomogeneous.md)在低频率省下半幂。

## 频率传递的变化

在[传递式 (1)](../thermal/motion.md#单位长度给出的微分)取 $F$ 含一枚 $U_v(q)$，其余标号无动量。这一式不变，合并任意若干 $k_l$ 后总和仍是 $q$，对 $h$ 微分时 $q$ 不动。传递中的幅度 $F_j$ 定义在全部 $j$ 枚独立格频率上。$F_0$ 只读 $q=0$。下列三处给出所需修改。

* [体量与插值](../thermal/motion.md#体量与插值规则)取带能量的位置为原点。相位只用相对坐标。带标号的原表和单腿递推可以保留合计动量为零的仿射子空间，使用时在求和中把 $q$ 解出。插值步长不变。$P=\max_l R|k_l|$ 有界时，从全零频率相减的高阶插值现在取 $j$ 个独立变量。$U_{v,x}$ 用两条相对边的平均，故同时反演仍消掉一次项。全零处仍具内部转动不变性。
* 在[小频率传递](../thermal/motion.md#频率小的时候减去零频)的归一化幂为零、目标衰减指数 $b<2$ 的情形，$P$ 很大时可能只有一枚大的场动量。选 $b/2<\sigma<1$，由红外界及 $M$ 远离零，$P\ge C_\sigma$ 时这一枚就有 $1-h Q_{b_l}(k_l)/M\ge\sigma$，其余均非负。积分因子可用 $(r/R)^{2\sigma}$，仍足以传递 $b$。正归一化幂大于 $b$ 的情形本来就不需计大动量数。
* 零阶场微分在 $q=0$ 的表只含一份 $U_v(0)$ 和若干径向平滑频带。由立方对称性，该值及其 $D$ 导数恰为用全部近邻能量的三分之一。施加 $\mathcal V$ 后仍然如此。

## 加入频带后的估计

具体列出复用的迭代。以 $X_n$ 表示[平滑频带](../thermal/packet.md)中扣掉当前均值的二次式，取
$$
      F_{\mathcal I}=V^{-1}\kappa_H(U_v(q),X_{n_1},\ldots,X_{n_{r-1}}),
                \qquad d_r=3(r-2)/2,\qquad r\ge2 .
$$
有
$$
  R^{-d_r}|(D^d F_{\mathcal I})_j|\le C_\epsilon R^{-3/2+\epsilon}
                  \qquad (r\ge3,\ j\ge0\ \text{或}\ r=2,\ j\ge1).
                                                                    \tag{3}
$$
为说明外部动量没有增加新的假设，按原迭代次序检查每个输入。

1. [真实能量矩 (1)](../thermal/heat.md#真实近邻能量的任意阶矩)允许有界的任意边权，实虚部分开即给实际倾斜下的同一中心矩。故[第一轮场微分](../thermal/packet.md#第一轮场微分)中 Cauchy 及上述传递先给 $|(E_v(q))_j|\lesssim_\epsilon R^{-3/2+\epsilon}$。这里只改能量的相位，所有 $X_n$ 和均值方向估计均不变。
2. [两轮估计 (3)–(7)](../thermal/velocity.md#加一枚或两枚自旋)只删 $X_n$ 或加单腿。若把两枚单腿分入两组，正好一组含 $U_v(q)$，其场和单腿输入的动量和仍是 $q$。大块项使用的单腿仍是一对互反频率，取出的标号不是 $U_v$。用原归一化，$\sigma=0,1/2$ 两轮，大块项的代价仍为 $C_\epsilon R^{5/2-\sigma+\epsilon}l^{-3}$，故对 $r\ge2$ 有
$$
 R^{-d_r}|(\mathcal V F_{\mathcal I})_j|
    \le C_\epsilon R^{-1-\sigma+3\delta+\epsilon}
      +R^{-1/2}\sum_{n<l}\sqrt n\,R^{-d_{r+1}}
                                     |(F_{\mathcal I,X_n})_j| ,
$$
其中 $l\asymp R^{1-\delta}$。有大标号时的起始界仍为 $C_\epsilon R^{-1-\sigma+7\delta/2+\epsilon}$。上述频率传递与小标号和式每步所得的 $\delta/2$ 增益给第一轮任意 $b<1$。用 $b>1/2$ 在单能量版本取得 (1) 首式的 $d=0$，第二轮即得 (3) 的 $d=0$。
3. 对 $d\ge1$ 用[有序温度迭代 (6)–(16)](../thermal/smoothness.md#为什么保留当前中心)。仅含 $X$ 的表以及均值各阶估计直接用已有结论，特别仅含 $X$ 的表求温导时加入的是**无相位**的完整近邻能量。已有一枚 $U_v(q)$ 的表始终将 $D^d$ 放在完整响应外，故单腿表 (11) 与大块项 (12) 仍只需一组携带该动量。交换项 $[D^d,\mathcal V]$ 将均值的动量传给新增单腿，不改 $q$。粗起点用有界边权矩，仍可取指数 $-3d-1$。于是该页 (13)–(16) 不变，从粗指数升到任意 $\nu_*<1/2$，再把含频带的指数升到任意小于 $1+\nu_*-4\delta$。这给 (1) 首式和 (3)。

最后对[单能量的均值平方微分](../thermal/slope.md#一对场波作用在均值平方上)的右边直接取 $D^d$，不交换次序。有 $j\ge1$ 时，
$$
     h^{-1}|(D^d\mathcal V E_v(q))_j|
       \le C_\epsilon R^{2+O(\delta)+\epsilon}l^{-3}
                       +\sum_{n<l}\sqrt n\,|(D^d F_{U_v(q),X_n})_j| .
$$
第一项用大块项的最终指数，和式用 (3)。预先缩小 $\delta,\epsilon$ 即得 (1) 末式。全零场波的 (2) 用立方对称性与[小场各阶温导](../thermal/smoothness.md#结论)。
