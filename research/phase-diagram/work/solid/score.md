# 指定绕数后每枚方向的条件均值与单键改权

研究推导，待复核。续[合计表后的绕数](posterior.md)。在同一张低侧图中，给出两份真空的全部合计表，再指定一列定向的绕数。每枚支方向的条件均值乘以这个绕数的条件概率，可以用给定合计表后的方向与绕数的协方差近似。用奇函数反演使误差也带上绕数因子，故结论涵盖固定整数一。相应的**指定整数绕数**真实改权可代替绕数方差改权，并保留超对数亏量。

## 整数点的方向向量

沿用[方差图](variance.md#结论)中 $V=\mathbb E W^2$、$B_e=\sum_{j\in e}d_j^2$ 及接收键 $e$ 和付款键集 $U$。沿用[合计表](posterior.md#结论)中的 $\mathbb P$、$k^\circ$、$\chi$、$W_\sigma$。对任一整数 $n$，令
$$
  p(n)=\Pr(W=n),\quad
  \pi_n=\Pr(W_\sigma=n\mid k^\circ),\qquad
  m_j(n)=\mathbb E[\sigma_j\mathbf1_{\{W_\sigma=n\}}\mid k^\circ].
$$
$j$ 是 $e$ 上一枚带编号的支。向量 $m(n),d$ 分别收集 $e$ 上各支的 $m_j(n),d_j$。所有表上的概率和期望在未注明时均用 $\mathbb P$。任给固定 $L>0$，$b$ 充分大时有
$$
 \boxed{\qquad
     \mathbb E\sup_{0<|n|\le R^L\sqrt V}
       \left\|\frac{2V}{n}\sqrt{\pi V}\, e^{n^2/(4V)}m(n)
                         -\mathbf1_{\{n\equiv\chi\}}d\right\|^2
                                                   \le R^C/V .
       \qquad}                                                       \tag{1}
$$
向量范数为普通欧氏范数，$C$ 不依赖柱高幂次 $b$。同一上界对任意预先给定的 $e\in D$ 也成立。

对 $n\ne0$ 写
$$
 \begin{aligned}
      u_e(n)&=\mathbb E[N_e\mid W=n]-\mathbb E[N_e\mid W=0]
                             =J_e\partial_{J_e}\log\frac{p(n)}{p(0)},\\
      \frac{d\nu_{e,n}}{d\mathbb P}
                       &=\frac{\|m(n)\|^2}{\mathbb E\|m(n)\|^2}.
 \end{aligned}
$$
在给定 $W_1=n,W_2=0$ 的合计表律上，$\nu_{e,n}$ 正是按该表上定向条件均值的平方和 $\|m(n)/\pi_n\|^2$ 再计重所得的表律，零概率的表忽略。记 $\nu_e$ 为原方差平方改权。对任给 $D_*>0$，$b$ 可以充分大，使在 (1) 同一整数范围内，一致地有
$$
 \boxed{\begin{aligned}
       & u_e(n)=\frac{n^2J_e h_e}{2V^2}(1+O(R^{-D_*})),\qquad
          h_e=\partial_{J_e} V,\\
       & \big\|\mathcal L_{\nu_{e,n}}(k^\circ)
                  -\mathcal L_{\nu_e}(k^\circ\mid\chi\equiv n)\big\|_{\rm TV}
                                                \le R^{-D_*},\\
       & \frac{-1}{\log R}\sum_{f\in U}
                       J_f\partial_{J_f}\log u_e(n)
                                            \longrightarrow+\infty .
 \end{aligned}}                                                       \tag{2}
$$
特别 $n=1$ 时，改权只用普通物理流在一个整数等式上的条件，不需要取无穷小角。$u_e(1)$ 仍有 $R$ 的固定负幂下界。

## 插入一枚方向的精确二次矩

记 $F(z)=\mathbb E e^{zW/\sqrt V}$。在分母非零时写
$$
     A_e(z)=\frac{\mathbb E[N_e e^{zW/\sqrt V}]}{F(z)} .
$$
选固定 $Q$ 足够大，置 $T=R^Q$，见[无条件复指数矩 (2)、(3)](posterior.md#无条件复指数矩)。对 $|z|\le 4T$，
$$
        A_e(z)=\mathbb E N_e+
                       \frac{J_e h_e}{2V}z^2+O(R^C |z|^4/V^2).
                                                                    \tag{3}
$$
确实在角 $t=-\mathrm i z/\sqrt V$ 的转移中，$A_e$ 是层内 $J_e\cos\nabla_e\theta$ 的期望，$e$ 不在切口。沿用该处复角圆盘 $|t|\le c R^{-4}$。首投影的算子范数有绝对上界，因为投影围道长 $O(\gamma)$，预解式范数为 $O(1/\gamma)$。首投影秩一，迹范数也有此界。非首幂项按同一围道估计，在以首值幂归一后迹范数至多 $e^{C R^2-c M/R^2}$。所以在这个复圆盘内 $A_e$ 有界。函数为偶，关于 $z$ 的原点二阶导数是 $\operatorname{Cov}(N_e,W^2)/V=J_e h_e/V$。Cauchy 余项给 (3)。另外所有 $y\in\mathbb R$ 有 $|A_e(\mathrm i y)|\le J_e$，直接用真实角图。

令
$$
      \psi_j(z)=\mathbb E[\sigma_j e^{zW_\sigma/\sqrt V}\mid k^\circ],
        \qquad Q_j(z)=e^{-z^2/4}\psi_j(z/2).
$$
给定表时 $Q_j$ 为奇整函数。设 $z=x+\mathrm i y$，由两列条件独立，
$$
 \begin{aligned}
       \mathbb E\sum_{j\in e}|\psi_j(z/2)|^2
          &= \mathbb E\left[(N_e^{(1)}-N_e^{(2)})
                         e^{(x W_1+\mathrm i y W_2)/\sqrt V}\right]\\
          &= F(x) F(\mathrm i y)\big(A_e(x)-A_e(\mathrm i y)\big).
 \end{aligned}                                                       \tag{4}
$$
这里用了 $\sum_{j\in e}\sigma_j\xi_j=N_e^{(1)}-N_e^{(2)}$。故 $|z|\le 2T$ 时，由 (3) 和[复指数矩 (3)](posterior.md#无条件复指数矩)，
$$
                   \mathbb E\|Q(z)\|^2
                      =\frac{J_e h_e}{2V}|z|^2+O(R^C/V^2).
$$
恰好 $Q'(0)=d/(2\sqrt V)$，且 $\mathbb E\|d\|^2=2J_e h_e$。在半径 $2T$ 的圆周积分，Taylor 展开中不同次数正交。因此减掉一次项后的余项向量
$$
                    U(z)=Q(z)-\frac{z d}{2\sqrt V}
$$
在圆周上平方范数的角平均再取期望至多 $R^C/V^2$。由 Cauchy 积分，得到
$$
                 \mathbb E\sup_{|z|\le T}\|U(z)\|^2\le R^C/V^2 .
                                                                    \tag{5}
$$
这一步是在均方中扣掉完整的一次项。

## 反演到包括一在内的各整数

取 $n\equiv\chi$，置 $x=n/\sqrt V$。按[半周期反演 (6)](posterior.md#单列的奇偶反演)，
$$
       \sqrt{\pi V} e^{x^2/4}m(n)
           =\frac1{2\sqrt\pi}\int_{-\pi\sqrt V}^{\pi\sqrt V}
                                     e^{-y^2/4} Q(x+\mathrm i y)\,dy.
                                                                    \tag{6}
$$
将一次项积到整个实轴就得到 $n d/(2V)$。对于 $1\le|x|\le R^L$，用 (5) 控制 $|y|\le T/2$ 的积分误差。对其余部分用 (4)、(3) 和[所有实角上界](posterior.md#无条件复指数矩)，
$$
         \mathbb E\left\| e^{-y^2/4} Q(x+\mathrm i y)\right\|^2
                           \le C\exp(-R^{-C_0}y^2).
$$
一次项的尾部也由 $\mathbb E\|d\|^2\le R^C$ 控制。取 $Q>L+C_0+10$，即使把所需的全部整数逐个求和也得到比任意负幂更小的平方尾界。由于 $2V/|n|\le 2\sqrt V$，故此范围得 (1)。

对于 $0<|x|\le1$，改用实偏移为零的反演，
$$
    \sqrt{\pi V} e^{x^2/4}m(n)
      =\frac{e^{x^2/4}}{2\sqrt\pi}
         \int_{-\pi\sqrt V}^{\pi\sqrt V}
           (-\mathrm i\sin(xy/2)) e^{-y^2/4}Q(\mathrm i y)\,dy .
$$
这里余弦积分由奇性为零。一次项在实轴上的高斯积分仍为 $n d/(2V)$。用 $|\sin(xy/2)|\le |xy|/2$，余项和高频尾都额外有 $|x|$ 因子，故乘 $2V/|n|$ 后仍只多出 $2\sqrt V$ 和可积的 $|y|$ 权。这就证明了 (1)，不相合时两项均为零。

## 从方向向量到实际计重

给定 $W_1=n,W_2=0$ 等价于 $W_\sigma=W_\xi=n$。两列仍条件独立，故
$$
    \mathbb E\|m(n)\|^2
      =\mathbb E\big[(N_e^{(1)}-N_e^{(2)})
                         \mathbf1_{\{W_1=n,W_2=0\}}\big]
      =p(n)p(0)u_e(n).
                                                                    \tag{7}
$$
由 (1)、Cauchy 及 $\mathbb E B_e\le R^C$，
$$
 \mathbb E\sup_{0<|n|\le R^L\sqrt V}
   \left|\frac{4V^2}{n^2}\pi V e^{n^2/(2V)}
                        \|m(n)\|^2-\mathbf1_{\{n\equiv\chi\}}B_e\right|
                                                    \le R^C/\sqrt V .
$$
右边可以任意小于 $\mathbb E B_e\ge R^{-C}$ 的固定逆幂倍。又[合计表 (1)](posterior.md#结论)给
$$
       \mathbb E[\mathbf1_{\{n\equiv\chi\}} B_e]
            =(1+O(R^{-D'}))J_e h_e,\qquad
       p(n)p(0)=(1+O(R^{-D'}))\frac{e^{-n^2/(2V)}}{2\pi V}
$$
其中 $D'$ 任意预先选大。结合 (7) 及归一化，得 (2) 的前两式。

最后，对于每个 $f\in U$，直接对 (7) 作对数强度导数，因方向表给定次数后与强度无关，得
$$
      -J_f\partial_{J_f}\log u_e(n)
        =\mathbb E[N_f\mid W=n]+\mathbb E[N_f\mid W=0]
                                      -\mathbb E_{\nu_{e,n}} k^\circ_f.
                                                                    \tag{8}
$$
右边可换成 $2\mathbb E N_f-\mathbb E_{\nu_e} k^\circ_f$，每项误差可小于 $R^{-10}$。说明如下。

* 由[两绕数的后验 (1)](posterior.md#结论)，前两项之和等于合计表的条件均值，可先将表律换成原律限制到所需奇偶。末项按 (2) 前两式作同样替换。
* 取 $l>2L+4$，对 $k_f^\circ\le R^l$ 的部分直接用总变差，误差目标取大于 $l+12$。余项用逐键指数矩，$\|m(n)\|^2\le k_e^\circ$，以及 (7) 和 (2) 给出的归一化下界。所付至多为 $R$ 的固定幂乘 $e^{R^{2L}}$，仍由截断尾吸收。对原 $\nu_e$ 用其二次矩界。
* 去掉奇偶约束时，对原两份律的 $k_f^\circ$，以及方差改权的 $B_e k_f^\circ$，各乘 $(-1)^\chi$ 后的期望都小于任意负幂。用[奇偶的角配分证明](posterior.md#改权的尾部)，只多一次 $f$ 的对数强度导数，角配分比在 $\pi$ 仍然指数小。

由于 $|U|\le C R^5$，加总并用[方差改权亏量 (2)](variance.md#结论)证明 (2) 的末式。
