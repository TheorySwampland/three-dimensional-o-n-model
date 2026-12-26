# 后验前四个特征值积分的截断尾

**条件定理，研究推导待复核。** 用[移动参数的整个函数](analytic.md)和[稠密表的三形式](../pulse/gaussian.md)。只沿虚轴估计时，路径上外幂演化可以取成酉矩阵。用一枚有紧支撑的测试把参数作 Fourier 反演，可将不共形要求的增长定位在指定的有限区间。允许先选确定的非齐次观测时钟。

## 路径与必要条件

取 W。[连续时间的设计](analytic.md#数据微分和配对)给出半径 $l$ 上的信号 $S$，设 $\mu_1$ 为 $S$ 加单位高斯的律。沿用该页半径 $l^4$ 到 $2l^4$ 的光滑截断，所有真实路径都用这一个截后先验。令 $Q_t$ 为确定性、分段连续可微的对称正定矩阵，$0\le t\le1$，分段端点取单侧极限且正定。允许按设计选择。设某个固定 $C_0$ 下
$$
       l^{-C_0}I\le Q_t\le l^{C_0} I,\qquad
       T_t=\int_0^t Q_s\,ds,\qquad T_1=I .
$$
以 $\mathcal V$ 计度量的变化，
$$
 \mathcal V=\int_0^1\|Q_t^{-1/2}\dot Q_t Q_t^{-1/2}\|_{\rm op}\,dt+
        \sum_{t\text{ 为断点}}
               \|\log(Q_{t-}^{-1/2}Q_{t+}Q_{t-}^{-1/2})\|_{\rm op}.
$$
在实际观测
$$
       Y_t=T_t S+\int_0^t Q_s^{1/2}\,dW_s
$$
中，$W$ 为独立标准布朗运动。记 $m_t,C_t$ 为给定 $Y_t$ 的信号均值和协方差。令 $\Lambda_k(A)$ 为实对称矩阵的最大 $k$ 个特征值之和，置
$$
               V_4=\int_0^1 \Lambda_4(Q_t^{1/2}C_t Q_t^{1/2})\,dt .
$$

若磁场不共形，则在有正配对的设计上，有固定 $c,C>0$，对每个 $\epsilon>0$ 及所有 $0\le u\le c l$ 均有
$$
           \boxed{\quad
               \Pr(V_4\ge u)
                    \ge l^{-C_\epsilon}
                        \exp\{-(1+\epsilon)u-C_\epsilon\mathcal V\}.
                  \quad}                                           \tag{1}
$$
常数可依赖 $C_0$，幂和常数与时钟的其它选择无关。这里要求 $\mathcal V\le c_2 l$，其中 $c_2>0$ 是足够小的固定数。(1) 对截断前的真实信号亦成立。特别可取 $Q_t=I$。更一般地，若在所需表上能取 $\mathcal V=o(l)$ 的时钟，对某个固定 $\delta>0$ 使
$$
                E e^{(1+\delta)\min(V_4,c l)}=e^{o(l)}
$$
对每个充分小的固定 $c>0$ 成立，即得共形。还可只在一列 $\mathcal V+\log l=o(u_l)$、$u_l=o(l)$ 的单点证明
$\Pr\{V_4\ge u_l\}\le e^{-(1+\delta)u_l}$。用的是同一份信号和同一条噪声路径，未用各时刻后验的独立补样。

## 变时钟的公式

以下 $\mu_t=\mathcal L(Y_t)$，$g_t=T_t^{-1}y-m_t$，$H_t=d_{\mu_t}^*$。令
$$
 \begin{aligned}
     P_t&=\tfrac12 \Delta_{Q_t}-(Q_t T_t^{-1}y)\cdot\nabla,\qquad
        L=\partial_t-P_t,\quad \Delta_Q=\sum_{ij}Q_{ij}\partial_i\partial_j,\\
     A_{k,t}&=(Q_t C_t)^{[k]},\qquad
                            d_Q f=\sum_i (Q e_i)^\flat\wedge\partial_i f .
 \end{aligned}
$$
上标 $[k]$ 是外幂上的导数表示，即逐槽作用后求和，$v^\flat$ 是欧氏对偶。此处的 $A_{k,t}$ 作用在与测试形式配对的**向量**上。令 $a_t$ 为[平移三链](analytic.md#两个演化恒等式)，三枚速度各乘 $T_t$。有
$$
             L a_t=A_{3,t}a_t+H_t d_{Q_t} a_t,\qquad
                 (L-A_{k-1,t})H_t=H_t(L-A_{k,t}).                  \tag{2}
$$

说明矩阵次序。后验似然正比于
$\exp(y\cdot S-S^\mathsf T T_t S/2)$，故 $\nabla m_t=C_t$。条件于 $Y_t=y$ 的 $Y_s$ 是均值为 $T_s T_t^{-1}y$、协方差为 $T_s-T_sT_t^{-1}T_s$ 的高斯，$s<t$。同一条件下的整段过去是相应的高斯桥。将测试形式沿此仿射变换拉回，对 $s$ 从左在 $t$ 处求导，得到
$\mathcal L_{Q_t T_t^{-1}y}-\Delta_{Q_t}/2$，其中 $\mathcal L$ 为 Lie 导数。另一方面测试的正向生成元是 $\mathcal L_{Q_t m_t}+\Delta_{Q_t}/2$，其矩阵部分转置到三链为 $A_{3,t}$，密度演化的标量部分为 $P_t$。这两种测试导数之差为
$$
     \mathcal L_{Q_tg_t}-\Delta_{Q_t}
                    =d(d_{Q_t})^*_{\mu_t}+(d_{Q_t})^*_{\mu_t}d .
$$
逐项展开，$(d_Q)^*_{\mu_t}=\sum_i\iota_{Q e_i}(-\partial_i+g_i)$，$Q$ 不随空间坐标 $y$ 变化。与 $a_t$ 配对，准确项消失，另一项转置给出 (2) 首式。正向测试生成元与 $d$ 交换，给出第二式。$Q_t$ 的断点处 $T_t,\mu_t,a_t,H_t$ 连续，无额外跳项。

按[两个有源方程 (5)](analytic.md#记录移动次数)取
$$
 \begin{aligned}
    L B_t(z)&=z A_{4,t}B_t(z)+d_{Q_t}a_t,\\
    L D_t(z)&=z A_{3,t}D_t(z)+A_{3,t}a_t+
                                   (H_t A_{4,t}-A_{3,t}H_t)B_t(z),
 \end{aligned}
$$
均取零初值。则
$$
           (1-z)D_t(z)=a_t-H_t B_t(z).                            \tag{3}
$$
各时刻仍是整个函数。用上述高斯桥的条件平均作积分方程即可。对每个固定 $j$、$1<p<\infty$，
$$
       \|\nabla^j a_t\|_{p,\mu_t}\le C_{p,j}l^{C_{p,j}} t^3,\qquad
          \|g_t\|_{p,\mu_t}\le C_p l^C t^{-1/2}.                    \tag{4}
$$
第一项按[密度导数 (4)](analytic.md#两个演化恒等式)的证明，测试指数取 $p/(p-1)$，$\tau$ 用严格在一和该指数之间的[弱矩](../hodge/band.md#两端都用弱矩)，其余因子各取足够高的固定矩。$\|T_t\|\le l^{C_0}t$，三枚速度仍提供 $t^3$。第二项用 $\|T_t^{-1}\|\le l^{C_0}/t$ 和真实路径的单时刻高斯表示。$m,C$ 及其各固定阶空间导数因信号截断有确定性多项式上界。

## 给定路径以后

沿一条真实路径，令 $U_k(s,t;z)$ 为
$$
       \partial_t U_k=z A_{k,t}(Y_t) U_k,\qquad U_k(s,s;z)=I .
$$
在 $\mathbb R^n$ 的 $Q_t^{-1}$ 内积及其外幂内积中，$A_{k,t}$ 是自伴非负的，最大特征值是 $\Lambda_k(Q_t^{1/2} C_t Q_t^{1/2})$。对欧氏范数有
$$
       \|U_k(s,t;z)\|\le
                l^C e^{C\mathcal V}
                 \exp\left((\Re z)_+
                     \int_s^t\Lambda_k(Q_r^{1/2}C_r Q_r^{1/2})\,dr\right)
                                                   \quad(k=3,4).   \tag{5}
$$
确实对每个解向量的动态范数平方求导，度量的导数至多付 $k$ 倍相对导数范数。跳变也只付定义中的相应对数项乘 $k$。端点与欧氏度量互换只付固定幂。尤其在不变度量的每段上，虚参数演化为酉。$Q=I$ 时全程如此。

用整段高斯桥表示积分解，$B_t(z)$ 是下式在给定 $Y_t$ 后的条件平均，
$$
            \mathcal B_t(z)=
             \int_0^t U_4(s,t;z)\,(d_{Q_s}a_s)(Y_s)\,ds.
$$
这可逐项展开有序积分并对相邻时刻条件化。求 $B_t$ 的空间导数时，对桥平均内的每个 $Y_r$ 用导数 $T_r T_t^{-1}$。其范数至多 $l^{2C_0}$。矩阵传播的导数给
$$
      \int_s^t U_4(r,t;z)\, z (\nabla A_{4,r})(Y_r)[T_rT_t^{-1}v]\,
                                          U_4(s,r;z)\,dr
$$
的形式，$v$ 是所求的方向。因此只会多一份 $|z|$，且两段区间不重叠。在有限 $l$ 上，信号有界、条件积分分子及分母至多有关于 $|y|$ 的指数增长与相反上盖，足以在任意紧参数集上按桥微分。记这样得到的路径表达为 $\mathcal B^{(1)}_t(z)$。

同理在第二个方程中，给定 $Y_s$ 后，$Y_s$ 以前的桥与以后的路径独立。把 $B_s,\nabla B_s$ 换为 $\mathcal B_s,\mathcal B^{(1)}_s$，再加上 $[s,1]$ 的三次传播，就得 $\mathcal D_1(z)$，其给定 $Y_1$ 的平均为 $D_1(z)$。具体在 $H_s A_{4,s}-A_{3,s}H_s$ 中将空间导数按乘法展开，落到 $B_s$ 的项才用 $\mathcal B_s^{(1)}$。令
$$
                f(z)=\langle \mathcal D_1(z),\omega(Y_1)\rangle .
$$
对几乎每条路径，这是整个函数，且存在不依赖 $z$ 的非负随机数 $P$ 使
$$
  \boxed{\quad
    |f(z)|+\|\mathcal B_1(z)\|
       \le P(1+|z|)e^{C\mathcal V+(\Re z)_+ V_4},
           \qquad \|P\|_p\le C_p l^{C_p}\quad(1<p<\infty).
       \quad}                                                       \tag{6}
$$
实际上每项中先作四次、后作三次，故各段 (5) 的实指数合计至多 $(\Re z)_+ V_4$。其余只需至多固定个 (5) 的度量代价、截断信号的确定幂界和 (4)。例如 $\mathcal B_s$ 去掉矩阵传播的上界后，其余源项积分的 $p$ 阶范数至多 $C_p l^{C_p}s^4$。空间导数除去 $1+|z|$ 后亦同。$g_s$ 多付 $s^{-1/2}$，时间积分仍收敛。先以这些模的时间积分作 $P$，再用 Minkowski 与 Hölder 即得 (6)，不需要对复参数取网格。

## 一枚紧支测试

固定非负、非零 $\psi\in C_c^\infty((0,1))$，用 $\widehat\psi(\xi)=\int e^{-i\xi r}\psi(r)\,dr$。对 $u\ge0$ 置
$$
        \mathscr I_u(f)=\frac1{2\pi}\int_{\mathbb R}
                     e^{-i\xi u}\widehat\psi(\xi) f(i\xi)\,d\xi .
$$
逐路径有
$$
                   |\mathscr I_u(f)|\le C_\psi P e^{C\mathcal V}
                                           \mathbf1_{\{V_4\ge u\}}. \tag{7}
$$
模上界直接沿虚轴使用 (6)。为证支撑，用 $f(z)=e^{rz}$ 时该积分为 $\psi(r-u)$。一般情形可把积分移到 $\Re z=b>0$，其余因子变为 $\int e^{-z(u+r)}\psi(r)\,dr$。反复对 $r$ 分部积分，得到 $C_N(1+|z|)^{-N} e^{-bu}$ 上盖。先作有限 $b$ 的矩形移线，再用 (6) 令 $b\to\infty$，在 $V_4<u$ 时趋零。

由 (3) 及[原始配对 (1)](analytic.md#数据微分和配对)，记 $b_*=\langle a_1,\omega\rangle_{\mu_1}$，则
$$
       (1-z)E f(z)=b_*-\langle B_1(z),d\omega\rangle_{\mu_1}.
$$
在虚轴 (6) 使第二项至多 $C l^C (1+|z|)e^{C\mathcal V-c_*'l}$，$c_*'>0$ 是三形式余项的指数。若 $\mathcal V=o(l)$，则
$$
             E\mathscr I_u(f)
                = b_* e^{-u}\int_0^1 e^{-r}\psi(r)\,dr
                                             +O(e^{-c' l}).
$$
这里 $1/(1-z)=\int_0^\infty e^{zr-r}\,dr$。取 $u\le c l$，$c$ 足够小，便有
$$
         c' e^{-u}\le C e^{C\mathcal V}E[P\mathbf1_{\{V_4\ge u\}}].
$$
对 $P$ 用 Hölder，取 $p=(1+\epsilon)/\epsilon$ 得 (1)。该论证原样适用于 $\mathcal V\le c_2 l$，其中 $c_2$ 为充分小的固定正数。过大的度量变化会破坏移线以前的精度。截断矩条件及单点条件随即由 Markov 不等式得到。

## 撤去信号截断

把截断前后的报告放在同一信号和同一噪声上。记 $A$ 为截断前的信号 $S^0$ 的模超过 $l^4$。取 $D=(1+|S^0|^2)\mathbf1_A$，则 $ED\le e^{-c l^5}$。对两种路径各取
$$
        M_t=E[D\mid Y_s,\ 0\le s\le t]=E[D\mid Y_t],
$$
最后一步由高斯桥与整份先验独立。Doob 不等式给两边的 $\sup_t M_t\le e^{-c'l^5}$，例外概率 $O(e^{-c'l^5})$。正时刻的后验可用连续似然公式，故亦可只对有理时刻使用该不等式。

在 $A^c$ 上，两条路径相同，给定 $A^c$ 和该报告值的信号后验也相同。两边给 $A$ 的后验质量和其上信号的二次矩贡献都至多为各自的 $M_t$。在两个好事件交上，两份协方差之差的算子范数至多 $C l^8 e^{-c'l^5}$，故 $V_4$ 之差小于一。对截后版本用 $u+1$，缩小 $c$ 并吸收例外概率即得原表的 (1)。

该检验只测积分的一个尾部值，阶数可任意接近一。它仍用四个最大特征值之和，未能由单时刻的多盒检验推出所需的严格上尾。
