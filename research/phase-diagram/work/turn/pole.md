# 在单点条件均值中剥一因子

研究推导，待复核。起于原单元的[带场一访估计](../../../ising-to-o-n/work/non-gaussianity/rise/pin.md)。这里用[单端正极点](../inequality/ratio.md#条件均值的正极点分解)去掉解析截断的对数及加性误差。先不限制被动块的维数。

取有限铁磁图，$N\ge3$，自旋含实际长度 $\sqrt{q_j}\in(0,1]$，作用为点积键及非负同向场 $h_j X_j$。记 $X,Y,Z$ 为三根正交坐标。只要求
$$
                   h_i+\sum_j J_{ij}\le B
$$
于被测位置 $i$。取任意非负窗 $f$，令
$$
             L_i(f)=\langle X_i Y_i Y_f\rangle_h
                    =\langle Z_i Y_i Y_f Z_h\rangle_h
                    =\tfrac18 U_i^h(f,h),
$$
其中 $\zeta=Y+\mathrm i Z$，$U_i^h(f,g)=
\langle\zeta_i^2\bar\zeta_f\bar\zeta_g\rangle_h$。第一等式之后的换位在 $X,Z$ 平面共同转动，最后一步在 $Y,Z$ 旋转，或按[一访的两次转动](../../../ising-to-o-n/work/non-gaussianity/rise/pin.md#两次转动)计数。窗允许含 $i$。

令 $P$ 为包含 $X$ 轴的任意非平凡真子空间，维数为 $d$，令 $\alpha_i=|P s_i|^2/q_i$，此处 $P$ 也表示正交投影。取条件期望的连续版本
$$
                   \psi(a)=\langle X_f\mid\alpha_i=a\rangle_h .
$$
则每个固定整数 $m\ge1$ 都有
$$
    \boxed{\quad
       \sup_{0\le a\le1}|\psi^{(m)}(a)|
                      \le C_{B,N,m} L_i(f)/q_i .
       \quad}                                                       \tag{1}
$$
常数不读其它任何点上的场、键、图大小或 $q$ 的正下界。尤其当右边为零时条件均值为常数。

## 带一次插入的端点核

记 $x=X_i/\sqrt{q_i}$，取 $s_i/\sqrt{q_i}=x e_X+\sqrt{1-x^2}\,e_Y$，$z=x+\mathrm i\sqrt{1-x^2}$。固定这个单位方向后记未归一核为 $K(x)$。将其除以 $K(0)$ 不影响以下计算。沿[实极点分解](../inequality/ratio.md#条件均值的正极点分解)作有限逼近，得到
$$
 \begin{aligned}
       K_n(x)&=e^{h_i\sqrt{q_i}x}\prod_l(1+\theta_l x),\qquad
                      0<\theta_l<1,\\
       F_n(z)&=c_0+c_1 z+
            \sum_{b} w_b\,\frac{z+b}{1+\theta(b)x},\qquad
                         \theta(b)=\frac{2b}{1+b^2}.
 \end{aligned}                                                       \tag{2}
$$
所有系数 $c_0,c_1,w_b$ 非负。$b>0$，$\theta(b)$ 对应上行的一个因子。$b$ 和 $1/b$ 可用同一枚因子，下面各项单独计算。$F_n$ 逼近给定上述方向时 $X_f+\mathrm i Y_f$ 的条件均值。确实把其它位置先缩回单位球面，放大或缩小源、边及外腿，锥管逼近中的两个源沿 $i$ 的单点变量为 $r=1/z$ 与 $1/r$ 的非负仿射式。取在各处插入 $\exp(w(X_f+\mathrm i Y_f))$ 的对数导数，$i$ 自身那项直接给 $\sqrt{q_i} f_i z$。原文中的分母常数并入 $w_b$ 即为 (2)。逼近的核及带插入未归一核在单位圆上一致收敛。

在所有充分靠后的逼近上，
$$
             h_i\sqrt{q_i}+\sum_l\theta_l\le C_B .
$$
事实上 $K(1)/K(0)\le e^{2B}$，而 $\log(1+\theta)\ge\theta/2$。每个剥去一枚因子的余核、原核，在任意固定复圆盘上一致有界。这里只要上界，不需各极点离 $-1$ 有统一正距。

## 逐项留下同一个费用

对 $b$ 项写
$$
      R_b=K_n/(1+\theta(b)x),\qquad
                 r_b=h_i\sqrt{q_i}+\sum_{l\ne l(b)}\theta_l .
$$
$c_1 z$ 也作一项，取 $b=\theta(b)=0$，不剥因子。设 $\mathcal E_a$ 为在先验给定 $\alpha_i=a$ 后的角平均，对只读 $x$ 的函数即取 $x=\sqrt a\,t$，$t$ 为 $d$ 维单位球面的一根坐标。旋转协变使一般给定 $s_i$ 时的纵向均值只读 $x$，横向均值是沿 $s_i$ 的横向投影。故 $b$ 项对 $\psi$ 的逼近贡献为
$$
    w_b\frac{\mathcal E_a[(x+b)R_b]}{\mathcal E_a K_n}
     =w_b\left[b+(1-b\theta(b))
                   \frac{\mathcal E_a[x R_b]}{\mathcal E_a K_n}\right].
                                                                    \tag{3}
$$
常数项消掉了可能很大的 $b$，且 $|1-b\theta(b)|\le1$。$R_b(0)=1$，在每个固定圆盘上 $|R_b-1|\le C_B r_b$，常数可读圆盘。按偶次级数，$\mathcal E_a[xR_b]$ 是 $a$ 的整函数，在 $|a|\le2$ 至多 $C_B r_b$。分母也在此盘有界，在 $0\le a\le1$ 至少一，因所有偶次系数非负。由 Cauchy，商在实段各阶导数至多 $C_{B,m} r_b$。

另一方面，设 $d\omega_N$ 是 $N$ 维单位球面的一根坐标先验。条件于 $x$ 后在垂直方向旋转，$Y_iY_f$ 给出 $\sqrt{q_i}(1-x^2)/(N-1)$ 乘 $F_n$ 虚部除以 $\sqrt{1-x^2}$。因此
$$
      \frac{L_i(f)}{q_i}=\lim_n
      \frac{\sum_b w_b\int x(1-x^2) R_b(x)\,d\omega_N(x)}
           {(N-1)\int K_n\,d\omega_N}.
$$
每个分子积分至少为 $r_b\int x^2(1-x^2)\,d\omega_N$，因余核的线性系数恰为 $r_b$，其余奇次系数非负。故 $\limsup_n\sum_b w_b r_b\le C_{N,B} L_i(f)/q_i$。将 (3) 的导数估计求和即可。取极限时，可先用各阶一致界和实段上一致收敛，再对任意固定阶取导数。这也给出两个端点的估计。
