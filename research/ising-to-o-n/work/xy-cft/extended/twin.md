# 两个实际样本的有限柱差可保留接近混合矩本身的幂

**研究推导，待复核。** 三维临界自由 XY。沿用[两条真实链的假设及距离](../analytic/mobile.md#距离及窗口)，去掉 $Q$ 无非磁三次正底的条件，并允许任意 $1<\rho\le2$。两条真实报告记作 $p_j,q_j$，共同步长为 $\ell=\log b$。仍用[低层检测柱](../analytic/twostep.md)的 $F_i,J,\Delta x,\Delta u,D$，均只在不动磁场 $Q$ 的磁空间上选定。$s$ 是第零步 $q$ 侧角格长的对数。所用[实际偏移表](offset.md)是 $q$ 侧的一份，写 $\Delta(s)=\|(1-\Pi)\mathbf Z_s\|_{\eta_a}$，不要和磁柱差混用。

## 结论

给定 $0<\delta<\rho-1$，可取一份固定有限高带和表。设 $d\to0$，$L=\log(e/d)$，$C_*$ 充分大，$\lambda$ 充分小，并有
$$
        d_j\le d e^{\lambda|j|}\quad(|j|\le 2C_* L),\qquad
                         L=o(m_I(s)).
$$
$q$ 侧所需的各个固定倍对数窗口趋于 $Q$，保持同一实际规则及相应的重启深度。可在 $C_*$ 后取 $\eta_a$ 足够小。则对 $j=0,1$ 及支在半宽 $R$ 内的任意有界柱 $f$，
$$
 \boxed{\begin{aligned}
      |(p_j-q_j)f|&\le C(1+R)^C
                         (|\Delta x|+\mathcal E)\|f\|_\infty,\\
             |\Delta u|&\le o(1)|\Delta x|+C\mathcal E,\\
     \mathcal E&=d^{\rho-\delta}+\Delta(s)^{2-\delta}.
 \end{aligned}}                                                      \tag{1}
$$
而且对任意固定整数 $j$ 及固定 $f$，
$$
       (p_j-q_j)f=D_{J^{-1}\Delta x} f+
                        o_f(1)|\Delta x|+O_f(\mathcal E).             \tag{2}
$$
无三次磁方向时第一项及小量项取零。两侧可交换时可取两侧上盖中较小者。没有要求 $p_0,q_0$ 之差与它们到 $Q$ 的距离可比。特别 $\Delta(s)\le d^{\rho/2}$ 时，任意给定接近 $\rho$ 的指数仍可用。反过来，当前结论只控制有限柱的真概率差，不把整个混合距离以同幂付回。

## 把偏移表的误差放入共同参数

先取 $\xi>0$ 充分小，$20\xi<\delta$。以下先用
$$
     d_*=\max\{d,\Delta(s)^{(2-\delta)/(\rho-8\xi)}\},\qquad
                       L_*=\log(e/d_*).
$$
若 $\rho$ 较小，进一步取 $16\xi<\rho\delta/2$。从而
$$
           \frac{\rho-8\xi}{2-\delta}>\frac{\rho}{2},\qquad
           d_*^{\rho-8\xi}\le d^{\rho-\delta}+\Delta(s)^{2-\delta}.
$$
对每个所需固定倍 $L_*$ 的窗口，由[时间偏移的重标](reserve.md#用一枚附加磁词读出梯度)和 $m_I(s)\gg L_*$，取 $\eta_a$ 足够小可令全部偏移距离连同所需指数误差至多 $z=d_*^{\rho/2}$。该处可将原强参数取更小，以支付截断带边缘。因 $\Delta(s)\to0$，$d_*\to0$。对下文仅在证明内把 $d_*,L_*$ 记为 $d,L$。由此可以使用[两种层权 (1)](budget.md#两种层权)，所需任何固定倍的窗口在参数次序中都只涉及 $q$ 侧的真实传递。

## 传递势差并分开两种余项

令 $K=\lceil C_* L\rceil$，$-K\le i,j\le K$。用[移动参照的势差](../analytic/couple.md#把每一步误差取到近二次) $V_j=(F_{p_j})^\sharp-F_{q_j}$，相等号 $\equiv$ 忽略常数和普通平移差。仍有
$$
                V_{j+1}\equiv\mathcal P_j V_j+Z_{j+1}.
$$
每个 $Z$ 可截幅至 $d^{-\epsilon}$ 及半宽 $L^2$，$\epsilon=\xi/1000$。初端 $Z_{-K}=V_{-K}$ 去常数只用此界，其余的 $Z$ 在本层真实一阶还可取 $d^{\rho-\epsilon}$。确实[同一盒换律 (2)](../equator/overlap.md#实际假设和距离)允许 $\gamma<\rho$ 任意接近 $\rho$，因为[实际势的全部固定矩](../analytic/absolute.md#结论)可以先取足够高，输出矩取足够近一。再取 $\lambda C_*$ 足够小。原有的[势误差式 (2)](../equator/balance.md#结论)和[实际近二次截断的证明](../analytic/couple.md#把每一步误差取到近二次)只须将该处第一个矩的指数换成 $\rho-\epsilon/2$，其它高矩和空间尾不变。截断余项可在 $C_*$ 选好后取到任意高幂，即使推到末端也小于 $d^3$。

用[全部起点的合并](../analytic/couple.md#合并各起点)，每个矩阵或函数标上 $0,1$ 表示[两种层权](budget.md#两种层权)的两部分。令
$$
     w_j=d e^{\lambda|j|}+d^{-\omega}e^{-c'(j+K)},\qquad
           A_*=\max_{-K\le i\le K}|a_i|/w_i,
               \qquad \omega=\xi/10 .
$$
$c'$ 预取充分小。将所有上标 $1$ 的核放到等式右端，便有
$$
 \begin{aligned}
       a_j &=\sum_{i<j} M^0_{i,j-i} a_i+r_j^0+r_j^1,\\
       V_j &\equiv\sum_{i<j} L^0_{i,j-i}a_i+W_j^0+W_j^1,\\
       |r_j^0|+\|W_j^0\|_{1+\sigma,m;j}
                          &\le C_m d^{-\omega}e^{-\alpha(j+K)},\\
       |r_j^1|+\|W_j^1\|_{1+\sigma',m;j}
                          &\le C_m d^{\rho-2\xi}(1+A_*) .
 \end{aligned}                                                       \tag{3}
$$
第三行来自初端。末行用了 $O(L)$ 次求和及 $\max w_i\le2d^{-\omega}$，所有下标的 $i$ 从 $-K$ 起。这一步不用 $a_i$ 已经先有界。常数、平移差及相应原函数保留[移动递推](../analytic/couple.md#合并各起点)的约定。

令 $O^0_{i,l}$ 是把 $L^0_{i,l}$ 放入[磁观测的配对](../analytic/signal.md#有限步观测的稳定性)所得的矩阵。以 $\mathcal L_j,\mathcal W_j,\mathcal B_j$ 记各自的反向条件期望、真实有号泛函及势配对。对固定观测柱 $F_\beta$，按[一次真实式 (5)](../equator/columnpair.md#结论)有
$$
     |\mathcal B_j(F_\beta,V_j)|\le C d e^{\lambda|j|}.
$$
因 (3) 末行只配固定柱，它的 $1+\sigma'$ 矩可在 $C_*$ 后任意接近一。用[局部协方差 (4)](../equator/columnpair.md#取一份连续的局部泛函)取足够高的对偶矩即可，常数可依赖 $C_*$。于是
$$
       \left|\sum_{i<j} O^0_{i,j-i}a_i\right|
                       \le C w_j+O(d^{\rho-2\xi})(1+A_*).           \tag{4}
$$
正如[真实系数的控制](../analytic/couple.md#由实际柱控制系数)，$M^0,O^0$ 在固定正的指数权下趋于磁极限的核。$c'>0$ 取到小于对应指数以及[单侧左逆](../analytic/signal.md#观测的行矩阵)的指数，$\lambda$ 再充分小。把 (3) 首行及 (4) 换为固定卷积并用单侧左逆，$w_{j-l}/w_j\le e^{(c'+\lambda)l}$，得
$$
          A_*\le C+o(1)A_* + C d^{\rho-2\xi-1}(1+A_*).
$$
故 $A_*\le C$。这里 $C_*$ 在 $c'$ 以后选取，并无须大于 $1/\sigma'$ 的任何倍数。

## 中央部分的磁响应

以下的指数选取都用 $1+\sigma$，与 $C_*$ 无关。令
$$
                   A=\max_{|n|\le K/2} e^{-\gamma |n|}|a_n| ,
$$
$\gamma$ 取小于[实际反向收缩 (3)](../analytic/twostep.md#一份真实链的反向收缩)在 $1+\sigma$ 及 $\rho$ 所需各个固定对偶矩上的指数，又小于几何卷积和磁预解在单位圆附近的相应指数。按此取 $C_*$ 足够大，再使 $\lambda<\gamma/2$ 及上述一步误差都成立。则在中央四分之一段 $|j|\le K/4$，(3) 的初端项和 $i<-K/2$ 的全部第一份核贡献可取到 $O(d^3)$。对 $V_j$ 有代表
$$
      V_j\equiv V_j^0+V_j^1,\qquad
      \|V_j^0\|_{1+\sigma,m;j}\le C_m(Ae^{\gamma |j|}+d^3),\qquad
      \|V_j^1\|_{1+\sigma',m;j}\le C_m d^{\rho-2\xi}.                \tag{5}
$$

若 $A\ge d^{\rho-5\xi}$，按[温和增长的低层](../analytic/twostep.md#只留下温和增长的低层)在达到最大值的时刻归一。该处可取在 $|j|<K/8$，由 $A_*\le C$ 和 $C_*$ 充分大。式 (3) 的源除以 $A$ 均趋零，故归一极限仍满足该处的双向齐次卷积，核是 $M_l$。因 $(1-z')H(z')^{-1}$ 在单位圆附近全纯，解只能为常向量。最大处若无界，向中心方向的指数衰减与此矛盾。故自零时起沿子列，$a_i/A\to v\ne0$，$H(1)v=0$，而 $V_j^0/A$ 在每个固定盒的配对中趋于 $L(1)v=U_3 y$，$y\ne0$。这里的 $H,L$ 是[固定磁观测矩阵](../analytic/signal.md#观测的行矩阵)中的幂级数。识别使用的仅为 $M^0,L^0$ 的共同极限。若三次磁层为空，此情形已不可能。

最后对固定 $j$ 以及半宽 $R$ 的模一柱，取 $f_l=\mathcal L_{j+l-1}\cdots\mathcal L_j f$。重复[柱值的反向求和 (5)](../analytic/twostep.md#把柱值差交给这份低层)，有
$$
      (p_j-q_j)f
        =\sum_{0\le l<\lfloor K/8\rfloor}
                    \mathcal B_{j+l}(f_l,V_{j+l}^0)
                              +O_j((1+R)^C d^{\rho-3\xi}) .        \tag{6}
$$
确实对 $V^1$ 只需 $f_l$ 的模界及空间尾，在 $\sigma'$ 所需的高矩下至多 $C(1+R)^C$，由[终端投影 (3)](../analytic/twostep.md#一份真实链的反向收缩)可取。故整份费用只多 $O(L)$。并未用到末端 $K/8$ 步上的这个高矩收缩率。末端 $\mathcal W$ 用 $\rho/(\rho-1)$ 及相应固定层权，截短空间和每层反向一步的误差可按 $\rho-\epsilon$ 预留，由 $C_*$ 充分大和 $\lambda$ 小支付。主和对 $V^0$ 才使用 $\gamma$ 所选的对偶矩及几何衰减。

因此 (6) 的主和至多 $C_j(1+R)^C(A+d^3)$。若 $A$ 达到门槛，除以 $A$ 后按固定长度极限和几何求和，得到 $D_y f$，由检测柱的单射即有 $A\le C|\Delta x|$，再得 (2)。若未达门槛，(6) 已给 $O_j((1+R)^C d^{\rho-5\xi})$。相邻两步相减，并换回原来 $d_*$ 的记法，便得 (1)–(2)。
