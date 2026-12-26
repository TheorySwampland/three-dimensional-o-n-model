# 热力学李杨边与横向指数质量的割线比较

**研究推导，待复核。** 三维最近邻自由 XY，固定 $0<b<\beta_\chi$。$m=m_{\rm ax}(b)$，$m_T(h)$ 为[正场横向质量](screen.md)，场项 $h\sum X_i$。按[最近零点界](zero.md)及[实磁压强测度](field.md#实压强与零点)，有唯一有限正测度使
$$
        \frac{M_b(h)}{2h}=\int_{[0,\infty)}\frac{d\lambda_b(s)}{1+sh^2},
   \qquad \alpha_b=(\sup\operatorname{supp}\lambda_b)^{-1/2}
        \ \ge\ \frac{c}{\sqrt{\chi(b)\,(1+m^{-3})}} .
$$
$\alpha_b$ 以**原格磁场**计，是热力学李杨边。上确界为零时按无穷理解。实际 $\alpha_b$ 有限，因为 $\chi(b)>0$ 而 $M_b(h)$ 有界。这里用的是热力学极限的测度，不要求所有有限图的最近零点都在此边以外。

对 $0\le h<H$ 有
$$
      \boxed{\qquad
      \frac{2}{\pi}\arcsin\sqrt{\frac{\alpha_b^2+h^2}{\alpha_b^2+H^2}}
                          \ m_T(H)\ \le\ m_T(h)\ \le\ m_T(H).
      \qquad}                                                       \tag{1}
$$
可以与[连续吸收时钟 (2)](../../../ising-to-o-n/work/large-charge/clock.md#事件与质量)的 $h/H$ 取较大的下界。本页给 $h=0$ 时的非零增益，
$$
     \frac{2}{\pi}\arctan(\alpha_b/H)\ m_T(H)\le m,\qquad
        m_T(H)/m\le C(1+H/\alpha_b).                               \tag{2}
$$
与[沿右半平面的割线](../../../ising-to-o-n/work/lee/slit.md)相比，要把实磁场跨过零点延拓，先对**周期轮廓**的横向核使用热力学的首根位置。小场增量的二次上界另见[直径及吸收路径](screen.md)。

## 从热力学零点到横向轮廓

取任意两张实周期表 $|f|,|g|\le1$，写
$$
        V_{f,g}(h)=\operatorname{av}_x \sum_y
                         f_x g_y K_{b,h}(x,y).
$$
平均在一个共同周期内，记 $K_{b,h}=\mathbb E_{b,h}Y_xY_y$。这些函数在
$$
              \mathcal O=\mathbb C\setminus
                       \{\mathrm i s:|s|\ge\alpha_b\}
$$
有一致局部有界的全纯延拓，常数不依赖周期或表。先对 $x\in\mathbb R$，在一份有限自由盒体积 $V$ 以场 $x$ 作基准。用[横向 Hessian 的确定表示](equation.md#任意横向轮廓的导数上界)，同一证明也给任意奇阶，$l\ge0$ 时有
$$
   \frac{|\partial_x^l V_{f,g}^{\rm box}(x)|}{l!}
       \le C(l+1)\int
             \frac{s^{l/2}}{(1+x^2s)^{1+l/2}}\,d\lambda_{\rm box}(s).
                                                                        \tag{3}
$$
$V_{f,g}^{\rm box}$ 按盒内求和再除以 $V$，$\lambda_{\rm box}=V^{-1}\sum_j\alpha_j^{-2}\delta_{\alpha_j^{-2}}$ 用齐次场的正虚根。确实每一项迹由 $\operatorname{Tr}|D-\mathrm i x|^{-l-2}$ 上盖，其中模指逆矩阵的相应奇异值幂，有 $l+1$ 项。有限截断到真配分时，偶阶按所引页取极限；奇阶也可直接对邻近两个偶阶的正积分使用 Cauchy–Schwarz，再将右侧改为那两个积分的几何平均。以下仅需这一上界。

按 (1) 之前的最近根下界，所有有限盒测度在同一有界区间，式 (3) 给各阶导数的局部一致界。实轴原函数的极限来自固定位置自由耗尽和 $G_b/2$ 的可和上盖。故逐阶也收敛。热力学测度本身支在 $[0,\alpha_b^{-2}]$，因此
$$
          \frac{|V_{f,g}^{(l)}(x)|}{l!}
             \le C(l+1)\lambda_b([0,\infty))
                                  (\alpha_b^2+x^2)^{-l/2}.
$$
奇数阶采用两偶阶几何平均也得同式。Taylor 余项先给实轴局部解析，再由系数界给圆盘 $|z-x|<\sqrt{\alpha_b^2+x^2}$ 上的延拓。各盘交叠时也有共同实区间，故这些延拓相合。圆盘并正是 $\mathcal O$。奇偶对称性使 $V_{f,g}(\sqrt z)$ 在割去 $(-\infty,-\alpha_b^2]$ 的复平面内单值全纯。

## 指数率的调和比较

对正整数 $n$，取周期 $2n$ 的两张指示表，其时间层号分别是 $0,n\bmod 2n$，横向恒一。写 $V_n=V_{f,g}$。由整层正谱和[正场屏蔽判据](../../../ising-to-o-n/work/lee/screen.md#屏蔽判据)，
$$
     V_n(h)=\frac1{2n}\sum_{j\in\mathbb Z}
                   \sum_{y\in\mathbb Z^2}K_{b,h}(0,((2j+1)n,y)),
        \qquad -\frac1n\log V_n(h)\ \longrightarrow\ m_T(h).
$$
上界用归一化整层几何尾，下界只留第 $n$ 层，其正谱底恰给指数率。$h=0$ 时同样成立。实场正向单调性给 $V_n(u)\le V_n(H)$ 对全部 $u\ge H$ 成立。

在竖带 $0<\operatorname{Re}w<\pi/2$ 上取
$$
            z=(\alpha_b^2+H^2)\sin^2 w-\alpha_b^2 .
$$
左边界映到负实割线，右边界映到 $[H^2,\infty)$。给定 $0\le h<H$，对应的实点为
$w_h=\arcsin\sqrt{(\alpha_b^2+h^2)/(\alpha_b^2+H^2)}$。
在矩形 $\varepsilon<\operatorname{Re} w<\pi/2,\ |\operatorname{Im}w|<B$ 上，
$\log |V_n(\sqrt z)|$ 有与 $n$ 无关的有限上界，右边则至多 $\log V_n(H)$。先对 $n$ 取指数率，由次调和性得
$$
              m_T(h)\ge \omega_{\varepsilon,B}(w_h)\,m_T(H)
$$
其中 $\omega$ 是右边的调和测度。送 $B\to\infty$，该测度趋于 $(w_h-\varepsilon)/(\pi/2-\varepsilon)$。例如比较条带线性调和函数，在水平边的误差可用
$C\cos(\operatorname{Re}w-\pi/4)\cosh(\operatorname{Im}w)/\cosh B$
控制。最后送 $\varepsilon\downarrow0$，得 (1)。这里先固定紧矩形才送 $n$ 至无穷，无需在真实零点上取复边值。

## 给定一份实磁场时的正质量检验

取任意 $R\to\infty$、$0<b_R<\beta_\chi$ 及临界单位 $v_R^2=X_R/R^3$。以下等价，
$$
 \boxed{\begin{aligned}
      &\liminf_R Rm_{\rm ax}(b_R)>0,\\
      &\liminf_R R^3 v_R\alpha_{b_R}>0
               \quad\text{且存在固定 }H>0\text{ 使 }
                       \liminf_R Rm_T(b_R,H/(R^3v_R))>0.
 \end{aligned}}                                                     \tag{4}
$$
第一项推出第二项时，横向用 $K_h\le G_b/2$。李杨边下界用 $\chi(b_R)\le C X_R$，此式在质量只有下界时仍由整层几何尾截在固定倍数的 $R$ 内。反向直接用 (2)。因此有正场屏蔽时，若零场质量塌缩，则原格热力学压强的李杨边也一定塌缩。这一判据不使用磁可见性、投影取等或柱曲率。与[有限阶状态方程](equation.md)的区别在于这里须测原格的真实热力学李杨边，不能仅凭极限函数在零处解析就断言 (4) 的第二行。
