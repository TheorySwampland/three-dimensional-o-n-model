# 任意温度的小隙处第一荷首函数矩与能量导数

研究推导，待复核。取[可见坐标](visible.md)的有限连通正耦合截面，$2\le N<\infty$，先送时间至无穷。记 $P$ 为真空转移，$\pi$ 为其平稳层律，
$$
      \ell=e^{-E_1},\quad b=1-\ell,\quad
      \ell_j=e^{-E_j},\quad
      \eta=2b-\frac{N-1}N(1-\ell_2),\quad
      \Delta=\eta-b^2,\quad
      a=\frac{N+2}{2N}.
$$
令 $F$ 为[归一第一荷协变向量](pulse.md)，即 $P F=\ell F$，$F(gs)=gF(s)$，$\pi|F|^2=1$。用 $g_0$ 表示 $1-P$ 在内部不变量的常数正交补上的谱隙，若空间为零则取一。下文不需要预设有序或 $\ell$ 有给定的尺寸渐近式。

## 结论

以 $G=|F|^2$，取任意已知下界 $0<g\le g_0$。若 $a g>\eta$，则
$$
 \boxed{\begin{aligned}
       \pi(G-1)^2 &\le \frac{\Delta}{a g-\eta},\\
       |\partial_\beta\ell|^2
           &\le (\partial_\beta^2\log\lambda)\,\Delta
                      \max\left(1,\frac{g}{2(a g-\eta)}\right).
 \end{aligned}}                                                     \tag{1}
$$
这里 $\lambda$ 为真空首值，所有键随 $\beta$ 线性改变。若 $N\ge3$，可取 $g=b$，条件在 $b<(N-2)/(2N-2)$ 时自动满足，右侧的两个系数给出
$$
          \pi G^2\le \frac{N+2-2Nb}{N-2-2(N-1)b},\qquad
          \max\left(1,\frac{g}{2(a g-\eta)}\right)
                     \le\frac N{N-2-2(N-1)b}.
$$
在 $2\le N\le4$，可取 $g=1-\ell_2$，则 $b<2/3$ 即足够，且
$$
        \pi G^2\le\frac{(N+2)/N-(3N+2)b/(2N)}{1-3b/2},\qquad
        \max\left(1,\frac{g}{2(a g-\eta)}\right)
                     \le\frac{2-b}{2-3b}.
$$

对每个固定 $N\ge2$，实际上有 $\delta_N,\epsilon_N>0$，使所有 $b\le\epsilon_N$ 的截面都有
$$
        \pi |F|^{4+\delta_N}\le C_N .
                                                                    \tag{2}
$$
若有实数 $p>2$ 和整数 $j\ge2$ 满足
$$
          (1-1/p)^2<\frac{(N-1)(j-1)}{j(j+N-2)},                      \tag{3}
$$
可在 (2) 取 $4+\delta_N=2p$，常数与小隙阈值可依赖 $p$。对 $2\le N\le4$，$2<p<4$ 全可取。

## 二次无迹张量与热导数

由[整层谱隙](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/gap.md)，$g=b$ 总可用。由[反号偶子空间的谱隙](parity.md)，$2\le N\le4$ 时 $g=1-\ell_2$ 可用。[荷凸性](../../../ising-to-o-n/work/continuity/charge-face.md)给 $\ell_j\le\ell^j$。特别地
$$
                \eta\le 2b/N+(N-1)b^2/N .
$$

取平稳链相邻层 $s,t$，令 $u=|F(s)-F(t)|^2/2$，$\mathcal D=1-P$ 的 Dirichlet 型记为 $\mathcal D(\cdot)$。由[无迹张量 (4)](pulse.md#第一二荷控制模长)在自旋单步的版本及 $\mathbb E u=b$，
$$
       \operatorname{Var}u+a\mathcal D(G)
                         \le \Delta+\eta\operatorname{Var}G .
$$
于是 $\mathcal D(G)\ge g\operatorname{Var}G$ 给 (1) 首行，并给
$$
 \begin{aligned}
      \operatorname{Var}u+\tfrac12\mathcal D(G)
            &\le\Delta+(\eta-g/N)_+\operatorname{Var}G\\
            &\le\Delta\max\left(1,\frac{g}{2(a g-\eta)}\right).
 \end{aligned}
$$
代入[实际热涨落的 Cauchy 界 (5)](budget.md#单步热涨落与层内涨落)即得 (1) 次行。该步只对层作用作两次微分，任意线性改键都适用。对两种 $g$ 分别代入上述荷凸性即得显式界。其中 $g=1-\ell_2$ 时 $ag-\eta=3g/2-2b$，可用 $g\ge2b-b^2$。

在本题 $L$ 宽的最近邻正方截面，任意逆温度区间 $I$ 上有
$$
       \int_I\left|\partial_\beta\sqrt{\min(b,\epsilon_N)}\right|^2
                                d\beta\le C_N L^2 .
$$
确实小隙处 $\Delta\le2b/N$，而 $\int_I\partial_\beta^2\log\lambda\le6L^2$。这只用有限宽度的真空量。右端尚有面积代价，未给出有序分支右端所需的对数导数估计。

## 任意径向幂和球谐阶

记 $M_k=\pi|F|^k$，$\alpha=j(j+N-2)/(N-1)$。令 $Y_j$ 为球面 $j$ 次球谐的单位评价向量，取全体实正交归一球谐再除以维数的平方根。对 $x\in\mathbb R^N$ 定义
$$
             U(x)=|x|^pY_j(x/|x|),\qquad V(x)=|x|^{2p-2}x ,
$$
两者在零点置零。写 $r=|x|,\ s=|y|$。下式适用于 $p>1$，
$$
    |U(x)-U(y)|^2+
           \left(\alpha\frac{2p-1}{p^2}-1\right)(r^p-s^p)^2
             \le \alpha (V(x)-V(y))\cdot(x-y).                       \tag{4}
$$
径向部分由 Cauchy 直接给出
$$
             (r^p-s^p)^2\le\frac{p^2}{2p-1}
                                      (r-s)(r^{2p-1}-s^{2p-1}) .
$$
角向部分用[球谐弦长界 (6)](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/spectrum.md#二从一阶升到任意阶)和 $2r^p s^p\le r^{2p-1}s+s^{2p-1}r$。两者相加就是 (4)。

将 (4) 用于相邻的两个 $F$，平均并除以二。右侧由第一荷方程为 $\alpha b M_{2p}$。左侧首项为 $\mathcal D(U(F))$，由于协变性及最高荷为 $j$，其值至少为 $(1-\ell_j)M_{2p}$。固定截面上所有矩均有限。故若
$$
      A=\alpha\frac{2p-1}{p^2}-1>0,\qquad
      A g>\alpha b-(1-\ell_j),
$$
就有
$$
               M_{2p}\le
                 \frac{A g}{A g-\alpha b+1-\ell_j}\ M_p^2 .             \tag{5}
$$
取 $g=b$ 时，(3) 恰保证 $A>\alpha-j$，而 $1-\ell_j\ge jb-O_j(b^2)$。这使 (5) 的系数在 $b$ 充分小时一致有界。取 $j=2$，$N\ge3$ 时可选稍大于二的 $p$。若 $2\le N\le4$，可选 $g=1-\ell_2$，只需 $2A>\alpha-j$，取 $j=4$ 对所有 $2<p<4$ 成立。最后对 $p>2$ 用
$$
           M_p\le M_{2p}^{(p-2)/(2p-2)} M_2^{p/(2p-2)}
$$
和 $M_2=1$ 即得。此处的高矩只使用真实首向量与各阶单步谱界，与有序区内的层方向逼近无关。
