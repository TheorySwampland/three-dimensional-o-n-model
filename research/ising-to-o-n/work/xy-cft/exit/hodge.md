# 正反两个热算子给同阶外微分估计

**条件定理，待复核。** 对[局部报告的原函数问题](form.md#局部微分形式估计)，给出只涉及单个精度下的后验协方差的充分条件。所用二次型允许出现无界的正曲率。与[确定性输运](../isolation/transport.md)相比，不要求反向雅可比的跨时段联合矩。可在同一二阶范数内工作。二次型假设本身未在 XY 证明。

## 数据和二次型

设 $X$ 为有限维实信号，$E e^{A|X|^2}<\infty$ 对每个固定 $A>0$ 成立。这里只为交换微分使用这一点，不要求其常数对维数一致。$Z$ 是独立标准高斯。取
$$
 Y_s=e^{-s/2}X+Z,\quad \mu_s=\mathcal L(Y_s),\quad
      C_s(y)=\operatorname{Cov}(e^{-s/2}X\mid Y_s=y),
            \qquad 0\le s\le T .
$$
以下概率与相应 Lebesgue 密度沿用同一符号。记 $\|\cdot\|_s$ 为 $L^2(\mu_s)$ 范数，外微分形式用正交外积基。固定 $j\ge1$。设非负可积函数 $a(s)$ 使几乎每个 $s$ 有
$$
   \int \|C_s\|_{\rm op}|u|^2d\mu_s
        \le \sigma \|\nabla u\|_s^2+a(s)\|u\|_s^2,\qquad
                 0<\sigma\le \frac1{4(j+1)}                         \tag{1}
$$
对任意光滑紧支标量 $u$ 成立。可以按系数相加用于向量或形式，也可直接假设对各次数的矩阵二次型成立，见下文。

在终点设有同伦 $K_k$，$k=j,j+1$，使 $dK_j+K_{j+1}d=1$ 于 $j$ 形式，$\|K_k\omega\|_T\le B\|\omega\|_T$。例如用[同阶高斯原函数](../isolation/energy.md)。则在初点同样有同伦 $H_k$，且
$$
   \boxed{\quad
    \|H_k\omega\|_0\le C_j\left(B+1\right)
                       \exp\left((j+1)\int_0^T a(s)\,ds\right)
                         \|\omega\|_0 .
       \quad}                                                       \tag{2}
$$
等式可按分布理解。特别地 $H_j\omega$ 为原函数，误差 $\omega-dH_j\omega$ 的二阶范数由同一常数乘 $\|d\omega\|_0$ 控制。

## 分开的两个方向

令 $A=\tfrac12(\Delta-y\cdot\nabla)$，$\mu_s$ 满足 $\partial_s\mu_s=A^*\mu_s$，$\Delta$ 逐系数作用。记 $P_s=e^{sA}$，在 $k$ 形式上用
$$
                     P_s^{(k)}=e^{-ks/2}P_s.
$$
这是 $y\mapsto e^{-s/2}y+(1-e^{-s})^{1/2}Z'$ 的平均拉回。因 $dP_s^{(k)}=P_s^{(k+1)}d$ 且 $\mu_0 P_s=\mu_s$，
$$
                \|P_s^{(k)}u\|_0\le e^{-ks/2}\|u\|_s .
$$
独立于此，对初点形式 $\omega$ 解
$$
    \dot u_s=\tfrac12\Delta u_s+\mathcal L_{b_s}u_s,\quad
                      b_s=y/2+\nabla\log\mu_s,\quad u_0=\omega .       \tag{3}
$$
$\mathcal L_b=d\iota_b+\iota_b d$ 为 Lie 微分。故这个方向也与外微分交换。零次就是给定低精度表后预测高精度函数的方程。高次还含作用于每一个微分槽的 $\nabla b_s$，不能只对各系数作条件期望。

记 $d_s^*=\sum_i\iota_i(-\partial_i-\partial_i\log\mu_s)$ 为在 $\mu_s$ 下的伴随。因 $P_s^{(k)}$ 的生成元为 $\Delta/2+\mathcal L_{-y/2}$，
$$
      \frac d{ds}\big(P_s^{(k)} u_s\big)
             =P_s^{(k)}(\Delta+\mathcal L_{\nabla\log\mu_s})u_s
             =-P_s^{(k)}(dd_s^*+d_s^*d)u_s .                       \tag{4}
$$
右端第二步逐个坐标用外乘和内乘的反对易关系即可。于是在两个次数上都定义
$$
           H_k\omega=P_T^{(k-1)}K_k u_T
                     +\int_0^T P_s^{(k-1)}d_s^* u_s\,ds .            \tag{5}
$$
对 (4) 积分及用终点同伦式，得 $dH_j+H_{j+1}d=1$。

## 一次能量估计

写 $C^{[k]}$ 为对各槽分别作用再求和。密度配方给 $\nabla^2\log\mu_s=C_s-I$，故 $\nabla b_s=C_s-I/2$。由 (3) 及 $\partial_s\mu_s=A^*\mu_s$，分部积分得
$$
  \frac d{ds}\|u_s\|_s^2
        =-\|\nabla u_s\|_s^2-k\|u_s\|_s^2
                          +2\int\langle u_s,C_s^{[k]} u_s\rangle\,d\mu_s .
                                                                    \tag{6}
$$
确实两份标量生成元之和是 $\Delta+\nabla\log\mu_s\cdot\nabla$，而 $A|u_s|^2$ 中额外的梯度平方有系数一。由 (1) 末项至多为 $\tfrac12\|\nabla u_s\|_s^2+2k a(s)\|u_s\|_s^2$。实际只须这个形式版本。用积因子 $\exp(ks/2-2k\int_0^s a)$，得
$$
    e^{kT/2}\|u_T\|_T^2+
       \frac12\int_0^T e^{ks/2}
             (\|\nabla u_s\|_s^2+k\|u_s\|_s^2)\,ds
                       \le e^{2k\int_0^T a}\|\omega\|_0^2 .         \tag{7}
$$
同时由 (4) 的算子恒等式，
$$
          \|d_s^* u_s\|_s^2+\|d u_s\|_s^2
            =\|\nabla u_s\|_s^2+
                  \int\langle u_s,(I-C_s)^{[k]}u_s\rangle\,d\mu_s
            \le \|\nabla u_s\|_s^2+k\|u_s\|_s^2 .
$$
在 (5) 第二项用 (7) 及带 $\exp(-ks/2)$ 积分的 Cauchy，第一项直接用 $B$。即得 (2)。

## 有限表中的解和交换

先取光滑紧支初值。给定 $s$，在 $0\le r\le s$ 解
$$
     dZ_r=dB_r+b_{s-r}(Z_r)\,dr,\qquad Z_0=y .
$$
$B_r$ 为标准布朗运动。把 $\omega$ 沿 $y\mapsto Z_s(y)$ 拉回并取平均即得 $u_s$。下面给出直接的可积性理由。

任给 $c>0$ 及固定 $l$，后验中信号 $V=e^{-s/2} X$ 满足
$$
     E[|V|^l\mid Y_s=y]\le (c|y|)^l+C_{c,l}.
$$
事实上分母 $E e^{-|y-V|^2/2}$ 由 Jensen 下界为 $e^{-C-|y|^2}$，分子在 $|V|>c|y|$ 用任意固定大阶平方指数矩。故 $b_s$ 至多线性，且 $\|\nabla b_s\|\le C_c+c|y|^2$，$c$ 可任意小。更高阶固定阶导数均按多项式增长。光滑性和局部 Lipschitz 由高斯卷积给出。给定布朗路径后是常微分方程，$\sup_r|Z_r|\le C_T(1+|y|+\sup_r|B_r|)$。一阶位置导数由变分方程有 $C_{c,T}e^{c(|y|^2+\sup|B_r|^2)}$ 上界，仍可任取小 $c$。更高阶导数通过非齐次变分方程归纳，固定阶只增加固定个这样的因子及多项式，故有同类型的界。

因此可交换平均和任意固定阶的空间导数，拉回与 $d$ 交换。把区间在最先一小段处分开，余段给 $u_{s-\delta s}$，第一段的 Itô 公式给生成元 $\Delta/2+\mathcal L_{b_s}$。位置导数没有额外的布朗项。由上述可积上界和系数连续性，这给 (3) 及连续的时间导数。各阶导数的任意小平方指数增长足以用截断在 $\mu_s$ 下分部积分，因为 $\mu_s$ 有共同的正阶平方指数矩。故 (4)–(7) 均成立。对一般输入用大球截断和局部磨光在 $d$ 的图范数逼近，(2) 使 (5) 延拓，外微分按分布取极限即可。

## 自然盒数

若初点的自然盒数为 $m\ge2$，可取 $T\le C\log m$ 时到达[终段 (2)](../isolation/energy.md#条件及结论)适用且 $B$ 一致有界的低剂量。若中间各个精度都有 (1) 且 $a(s)\le C\log m$，则整个原函数只付
$$
                       \exp(C'(1+\log m)^2).
$$
在 $m$ 为 $\log\log(1/D)$ 的固定幂时，这小于 $\log(1/D)$ 的任意固定正幂。相比只按自然盒体积付费，这可以在[对数半径的转移](../isolation/reduced.md)中容许更大的终点盒。这里仍须另得二次型界 (1)。
