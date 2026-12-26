# 真角外表相位导数的向量表示

**有限图恒等式，研究推导待复核。** 任意有限铁磁 XY 图，允许平行边、非负纵场和其方向的实角偏移。给定任一批真角 $y$，用 $dy$ 为其乘积 Haar 概率。各边及场腿上有实相位表 $\alpha$ 和固定实方向 $a$。令
$$
        q_y(t)=\int\exp\sum_e J_e
                \cos(D_e\theta+\alpha_e+t a_e)\,d\theta_{\rm in},
                         \qquad t\in\mathbb R .
$$
$D_e\theta$ 可包含 $y$ 的固定项，纵场用固定零角标签，$d\theta_{\rm in}$ 为其余点的 Haar 概率。另取
$$
        q_*(t)=q_0(t)\big|_{\alpha=0},\quad
        Q(t)=\int q_y(t)\,dy,\quad Q_+(t)=Q(t)\big|_{\alpha=0}.
$$
前者将 $y$ 全钉零，后者把 $y$ 也积分。$X,Y$ 分别为 $Q_+$ 和 $q_*$ 在无偏移下的净整数流沿 $a$ 的读数。因而 $Q_+(t)/Q_+(0)=E e^{\mathrm i tX}$，$q_*(t)/q_*(0)=E e^{\mathrm i tY}$。取二者独立。记
$$
         M_j= 4^{-j}
              E|X^2-Y^2|^j,\qquad M_0=1 .
$$
有
$$
 \boxed{\qquad
         \int |\partial_t^k q_y(t)|\,dy
             \le Q_+(0)\sum_{j=0}^k {k\choose j}
                                    \sqrt{M_j M_{k-j}} .
     \qquad}                                                        \tag{1}
$$
左边可以在 $t$ 的任意实值取，上界不依赖 $\alpha$ 或 $t$。这里 $X$ 和 $Y$ 只在**无实背景**的铁磁图中计算。若 $\alpha=0,t=0$，后文给出每个 $M_j$ 可换用有号的 $4^{-j}E(Y^2-X^2)^j$。

## 共同向量

对每条边写 $D_e\theta=d_e\theta_{\rm in}+\lambda_e(y)$，$d_e$ 为整数线性形式，允许为零。以 $Z(B)$ 表只在内点积分且相位为 $B$ 的配分函数，记
$$
         I_m(B)=\int\prod_e\cos(d_e\theta_{\rm in}+B_e)^{m_e}
                                     \,d\theta_{\rm in},\qquad
                  w_m=\prod_e(2J_e)^{m_e}/m_e! .
$$
由[两份角相加相减的展开 (2)](../../walsh/finite/opposite.md#任意相位)，
$$
             Z(B+C)Z(B-C)=\sum_m w_m I_m(B) I_m(C).
$$
在复紧集上绝对收敛，因每边余弦幂的模有固定的指数上界。取实 Hilbert 空间中的向量
$$
      \psi_y(t)_m=
           \sqrt{w_m/q_*(0)}\,
             I_m\big((\lambda(y)+\alpha+t a)/2\big).
$$
有
$$
         \boxed{\quad
           \langle\psi_y(s),\psi_y(t)\rangle
                    =q_y((s+t)/2)\frac{q_*((s-t)/2)}{q_*(0)} .
               \quad}                                             \tag{2}
$$
特别 $q_y(t)=\|\psi_y(t)\|^2$。同一展开以 $C=\bar B$ 后直接给出任一实相位 $\delta$ 和实表 $b$ 的复配分比较
$$
                |Z(\delta+\mathrm i b)| Z(0)
                          \le Z(\delta) Z(\mathrm i b),
$$
因为左边取模前是 $B=(\delta+\mathrm i b)/2$ 的平方和，右边是模平方和。下文只须用 (2) 的实参数。

## 只用固定阶矩

对 (2) 两个变量各求 $j$ 阶导数、再置 $s=t$ 并积分。以 $I$ 记产生 $X$ 的全图净流，则
$$
   \int\|\partial_t^j\psi_y(t)\|^2dy
       =\frac{Q_+(0)}{4^j}
          E\left[(Y^2-X^2)^j
                  \exp\{\mathrm i(tX+\alpha\cdot I)\}\right] .
                                                                    \tag{3}
$$
确实无背景的全图 Fourier 权至少为零，保留 $\alpha$ 只多一个相位。两个导数分别乘 $\mathrm i(X+Y)/2$、$\mathrm i(X-Y)/2$，得到上式。因而模至多为 $Q_+(0) M_j$，并解释了零背景零参数下的有号版本。再对 $q_y(t)=\langle\psi_y(t),\psi_y(t)\rangle$ 微分，逐项在向量及 $y$ 上作 Cauchy，即得 (1)。特别任意 $j$ 均有 $E(Y^2-X^2)^j\ge0$，不必对两种图的整数流作逐样本耦合。

沿一列图，若有正常数 $c_n$ 使 $c_n Q_+(0)$ 一致有界，且对任意 $A>0$ 有与 $j$ 无关的 $C_A$ 满足
$$
      \limsup_{n\to\infty}
          ( E |X|^{2j} + E |Y|^{2j} )
                           \le C_A(2j)! A^{-2j}
                     \qquad(j=0,1,\ldots),
$$
则有
$$
  \boxed{\quad
    \limsup_{n\to\infty}\sup_{t\in\mathbb R}
       \int c_n |\partial_t^k q_y(t)|\,dy
                       \le C'_A(k+1) k! A^{-k}.
        \quad}                                                       \tag{4}
$$
因为 $|X^2-Y^2|^j\le|X|^{2j}+|Y|^{2j}$，又 $(2j)!\le4^j(j!)^2$。对每个紧实区间先取 $A$ 大于该区间的最大绝对值。由 (4) 及带积分余项的 Taylor 公式，先送 $n\to\infty$ 再送截断次数趋于无穷，即可由零点各阶系数一致恢复 $c_n q_y(t)\,dy$ 本身的有号配对及全部固定阶导数。这里的恢复以总变差质量计，不需给任一张变化着的图证明指数矩的一致可积。
