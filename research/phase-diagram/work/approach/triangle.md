# 三条指定路中同时保留两处局部二荷

研究推导，待复核。使用[两次标记的树图设定](../disorder/interlacing.md#保留两条路)，有限各向同性铁磁单位球面图，至少三根空轴。零场要求 $N\ge3$，有非负同轴实场则要求 $N\ge4$。各窗 $f,g,b$ 非负，允许支撑重叠。取三根互异空轴 $X,Y,Z$，记
$$
 \begin{aligned}
     K(f,g)&=E X_f X_g,\\
     A_f(g,b)&=E X_f X_g Y_f Y_b,\\
     T(f,g,b)&=E X_f X_g Y_f Y_b Z_g Z_b .
 \end{aligned}
$$
在实配对展开中，第二项指定两条路从 $f$ 出发，第三项是每对窗之间恰有一条指定路，普通边和其它路不改动。全部指标按标签计。

## 三角形

置
$$
        B=K(f,g),\quad D=A_f(g,g),\quad M=A_b(f,g),\quad
                           L=A_f(g,b),\quad R=A_g(f,b).
$$
有
$$
       \boxed{\qquad
              B\,T(f,g,b)\ \le\ 4 L R+2D M .
               \qquad}                                            \tag{1}
$$
这与[单独保留两条路 (1)](../disorder/interlacing.md)中的 $T\le 2K(g,b)L$ 可以取较小者。特别当 $f,g$ 是小窗，$b$ 是整盒时，第一项有两个不同小窗处的二荷比，第二项中则有一份两个小窗之间的二荷。这里不能直接舍弃第二项。

取三个[未来零向量](../anisotropy/null.md#三个方向)，各乘 $\sqrt{2/3}$，于是各自双线性平方为零，不同向量的内积恰为一。考虑相应生成函数
$$
        F(x,z,y)=E\exp(x u_1\cdot s_f+z u_2\cdot s_g+y u_3\cdot s_b).
$$
$F(-\mathrm i x,-\mathrm i z,-\mathrm i y)$ 是实稳定多项式的紧一致极限，且 $F$ 在原变量的各单项式只来自不同组之间的收缩。沿用[交错的稳定逼近](../disorder/interlacing.md#零点向外的交错)或直接对锥管内非零性及各偏导用极限。特别令 $F_{jk}(y)=[x^j z^k]F$，则有非负常数 $p,r,u$ 使
$$
 \begin{aligned}
    F_{11}(y)&= B+M y^2,\\
    F_{21}(y)&= L y+p y^3,\qquad
    F_{12}(y)= R y+r y^3,\\
    F_{22}(y)&= D/2+T y^2+u y^4 .
 \end{aligned}                                                      \tag{2}
$$
例如 $F_{22}$ 的最低项两种配对除以 $2!^2$，中间项为三组各选哪条腿接下一组，$2^3$ 种选择除以 $2!^3$。可先在连通图取严格正窗，故各常数严格正，最后按连续性还原，其中不同连通分量可用趋零的额外铁磁边连接。

令 $s\ge0$。由相邻两列在 $y=-\mathrm i\sqrt s$ 上的实根交错，$F_{21}$ 的非零正根平方 $L/p$ 和 $F_{12}$ 的 $R/r$ 均至少为 $B/M$。再由 $F_{21}$ 与 $F_{22}$ 交错，$F_{22}$ 的两个正根平方中至少一个不小于 $B/M$。因此
$$
               p B\le L M,\quad r B\le R M,\quad u B\le T M .
                                                                    \tag{3}
$$
最后一式用了 $T/u$ 是两根平方之和。交错时所乘的非零相位不改根。

对实稳定多项式 $\partial_x\partial_z[F(-\mathrm i x,-\mathrm i z,-\mathrm i y)]$ 在 $x=z=0$、$y=\sqrt s$ 用两坐标的 Rayleigh 差非负，得
$$
      (B-Ms)(D/2-Ts+u s^2)
                         +s(L-p s)(R-r s)\ge0 .                    \tag{4}
$$
为明确实轴取值，此处可以先固定 $y$ 实，再在 $x$ 取零。作为 $z$ 的函数，$x$ 的对数导数在上半平面有非正虚部，因对 $x$ 的全部根都在下闭半平面。它在 $z=0$ 的实导数非正，正给 Rayleigh 差。分母为零时用连续性。随后取逼近极限。取 $s=B/(2M)$，由 (3) 有
$$
                \tfrac12 T s\le D/2+2sLR/B ,
$$
即为 (1)。

## 沿路长度的二阶矩

在三维偶周期最近邻图上，$\beta$ 取正紧段，实场齐次 $0\le h\le1$。写 $S=\sum_x K(0,x)$，$\Sigma$ 为全一表，单点窗以位置代替，令
$$
    k_x=K(0,x),\quad p_x=A_0(x,x),\quad
        w_x=A_0(x,\Sigma),\qquad
    r_x=\frac{w_x}{S k_x},\quad t_x=\frac{\sqrt{p_x}}{k_x}.
$$
设 $D_{\rm path}$ 是按 $\Sigma,\Sigma$ 两枚空轴标签配对的整条路步数，端点按原权抽取，归一化质量 $V S$。则
$$
 \boxed{\begin{aligned}
    E D_{\rm path}&\asymp\sum_x k_x r_x,\\
    E D_{\rm path}^2
      &\le C E D_{\rm path}
            + C S\sum_x k_x\min\{r_x,\ r_x^2+t_x^2\}.
 \end{aligned}}                                                     \tag{5}
$$
$r_x\le2,t_x\le1$ 用[两枚同点标签的半正定式](../disorder/interlacing.md#保留两条路)。$r_x$ 的加权平均即 $A_0(\Sigma,\Sigma)/S^2$。故 (5) 可以区分这个平均很小且两种比值在多数尺度都小的情形，与比值只在一部分位置很大的情形。

事实上沿路切一条有向边，在前后两段分别用 $X,Y$ 标记，得
$$
      V S E D_{\rm path}
            =\beta \sum_{i\sim j\ {\rm 有向}}E X_\Sigma X_i Y_j Y_\Sigma
                   \asymp V A_0(\Sigma,\Sigma).
$$
再沿路按前后次序切两条有向边，给三段分别用三种色，得
$$
      V S E\binom{D_{\rm path}}{2}
                  \le C V\sum_x T(0,x,\Sigma).
$$
两式都用到了移动割口一端一个格步只花固定倍。具体地，每一外色只出现两次，给定各坐标绝对值后符号独立，展开各色的边和纵场，只余指定的局部奇偶。再固定各副本数奇偶后，剩余普通副本和场腿数各为给定奇偶的 Poisson 数，所有均值一致有界。故给定至多六枚实色外腿的正权部分，任一固定处的入射次数均值一致有界。移动一枚外腿沿该键新增一份同色副本，使旧点的配对改接新边、新点处配对到新标签，副本编号消去阶乘。新点增加一对的费用由 $1/(N+\text{旧腿数})$ 给出，平均有固定正底。反向同理。给同色两枚腿不同编号，这个增加操作可逆到其像。因而允许把每个割口并到一个点，也可在求和时固定其它标签。

最后 (1) 中 $B=k_x$，$D=p_x$，$L=R=w_x$ 用格点反射，$M\le 2 S^2$ 由 $K(\Sigma,\cdot)^2-A_\Sigma$ 的非负二次型用 Cauchy，两个对角元至多为 $S^2$。结合 $T\le2 S w_x$ 即得 (5)。

例如，若 $\vartheta=A_0(\Sigma,\Sigma)/S^2$，只要
$$
                       \sum_x k_x(r_x^2+t_x^2)\le C S\vartheta^2 ,
                                                                    \tag{6}
$$
便有 $E D_{\rm path}^2\lesssim(E D_{\rm path})^2$，因平均步数有正底。这里 (6) 是待证条件，并未把反向 Cauchy 的下界用作上界。在实际易面图只有两根最强的空轴时，第三色沿途的权会变化，(5) 不能直接沿该临界线援用。
