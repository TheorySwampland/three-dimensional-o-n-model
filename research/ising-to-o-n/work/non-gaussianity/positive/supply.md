# 保留一套开边，把另两根轴作条件平均

**研究推导，待复核。** 采用[开边单向运动](../reconnect/rotation.md)的零场单位球面有限图，固定整数 $N\ge3$。保留第一根轴 $X$ 的符号开边，将第二、第三轴 $Y,Z$ 作为一张条件圆周图。这样既有一套始终合并的开块，也有两种不同颜色可用于[条件二点的四次估计](../reconnect/cluster.md#固定半径的两窗双角比较)。

## 有限图上的运动

三轴都含 $\sqrt2$。固定其余分量的全部真实坐标，用 $r_i^2=X_i^2+Y_i^2+Z_i^2$，$x_i=|X_i|$，$\rho_i^2=r_i^2-x_i^2$。只对 $X$ 色开边，状态保留 $x$、开边表及固定的其它分量，记原律为 $\mu$。第 $i$ 点的开块为 $C_i$，$u_C(f)=\sum_{i\in C}x_i f_i$。给定状态，块符号独立等概，与 $Y,Z$ 条件圆周图独立。帽表示这份条件平均，置
$$
       V(i,g)=\widehat{Y_iY(g)},\qquad
       J=\sum_C u_C(f)u_C(g)-V(f,g)
$$
对两枚非负格点磁窗 $f,g$ 使用。$V$ 含实际半径，$V=\widehat{Z Z^{\mathsf T}}$ 也成立。以下 $J_{ij}$ 始终是原来的单位自旋边强。

在每张有限图上有只开边的过程，其连续运动和闭边 $e=ij$ 的开启率为
$$
 \boxed{\begin{aligned}
    \dot x_i&=u_{C_i}(f)V(i,g),\\
    q_e&=J_{ij}h_e\big[x_j u_{C_i^+}(f)V(i,g)
                                 +x_i u_{C_j^+}(f)V(j,g)\big] .
 \end{aligned}}                                                     \tag{1}
$$
$C_i^+$ 为加边后的开块，$h_e$ 在已经同块时为一，否则为 $1/2$。由圆周 Ginibre，$V(i,g)$ 随时间不增，$J$ 不减。从 $\mu$ 出发在时间 $t\ge0$ 的密度 $L_t$ 满足
$$
                     L_t\le e^{tJ},\qquad
                 \int L_t^{-1}\,d\mu\le\int e^{-2tJ}\,d\mu .       \tag{2}
$$

确实取共同转动 $\mathcal R X_i=Y_i,\ \mathcal R Y_i=-X_i$，令 $H=X(f)Y(g)$。对状态测试 $D$，先给定自旋把开边平均，记为 $\widetilde D$。则 $\mathbb E H\mathcal R\widetilde D=\int JD\,d\mu$。角导数打在 $x_i$ 时平均后即给 (1) 的速度。打在开边概率上时，和[跳率证明](../reconnect/rotation.md#跳率)一样，闭边上只留两端同符号的事件，平均第一轴后给 $h_e$ 及加边后开块。第二轴的 $Y_iY(g)$ 独立平均给 $V(i,g)$。故正向生成元 $A$ 有 $\int AD\,d\mu=\int JD\,d\mu$。

反向过程把连续速度换负，开的 $X$ 边用关闭率
$$
        J_{ij}\frac{x_j u_{C_i}(f)V(i,g)+x_i u_{C_j}(f)V(j,g)}
                       {e^{J_{ij}x_ix_j}-1}.
$$
此率与正向满足逐边的密度平衡。两过程均不碰到开区间边界。事实上 $V(i,g)=O(\rho_i^2)$，由给定邻点后在圆上积分的一次项，或配分幂级数，常数可依有限图和窗。故正向有限时间不碰 $x_i=r_i$。反向若 $i$ 孤立则速度为 $O(x_i)$，否则每条相邻开边的关闭率至少为 $c|\dot x_i|/x_i$，不能在下一次跳跃前到零。跳跃数有边数上界。于是可直接沿开区间内运动换元，再用逐边平衡，同[反向路径公式](../reconnect/rotation.md#过程与反向路径)得到 $L_t=\overline{\mathbb E}\exp(\int_0^t J\,ds)$，右侧从给定状态反向运行。用 $J$ 单调和 Jensen 得 (2)。

## 速度和极限

取三维最近邻、[偶周期端点](../../continuity/endpoint.md) $\beta_*$，W 和[可积二荷牛顿纪录](../plateau/selector.md) $R$，先取热力学极限。两窗 $f,g$ 为固定非零光滑非负紧支磁窗，单位 $1/(R^3\sqrt{g_R})$，用同一字母表示母窗。约定 $u_C(dx)$ 按同一磁单位取块测度。令 $m_R=R^3 b_R$，定义
$$
    \Gamma_{R,t}(h)=\frac1{m_R}\sum_i h(i/R)x_i u_{C_i}(f)V(i,g),
         \qquad M_{R;s,t}=\int_s^t\Gamma_{R,a}\,da .
$$
在有限图也可另取一枚非负磁窗 $f_0$ 代替读数中的 $f$，记为 $\Gamma_{R,t}^{f_0,g}$，不改变过程。特别有
$$
       \Gamma_{R,t}(h)=\widehat{H T_{XY}(h)},\qquad
          T_{XY}(h)=\frac1{m_R}\sum_i h(i/R) X_iY_i .
$$
在固定充分短的 $[0,T]$ 上，(2) 给 $\sup_t\int L_t^{200}d\mu\lesssim1$ 和反密度的一阶界。因为 $J\le\widehat{X(f+g)^2}$，$-J\le\widehat{Y(f+g)^2}$，由 Jensen 及原磁窗的次高斯界即可。可让 $T$ 只依赖两枚驱动磁窗的方差界。

对任一非负非零光滑紧支 $h$，速度的全部固定阶矩一致有界，均值一致有正下界。确实先在 $\mu$ 下用 Jensen 及磁窗、张量高矩，均值趋于 $\alpha\int h(G*f)(G*g)>0$，再由 (2) 换律。于是可联合保留任意固定时刻或独立均匀时刻的速度、以及 $dt\,\Gamma_{R,t}$ 的弱极限，后者可写成 $dt\,\Gamma_t$，见[时间分解](../skew/flow.md#测度取极限)。下文在固定时刻使用下标 $t$ 时指保留该时刻的共同极限，时间分解所得的密度只在几乎处处意义下使用。

对每个 $p\ge2$，固定紧盒 $K$、光滑紧支非负近似单位 $\eta_l$，有
$$
      \mathbb E\int_s^t\int_K|\eta_l*\Gamma_a|^p\,dx\,da
                           \lesssim_{p,K}(t-s)l^{1-p}.              \tag{3}
$$
这里 $0<l<1$。在原律下可把 $\Gamma_{R,t}$ 再读成两色开边速度的条件均值，额外揭开 $Y$ 轴的绝对值、开边和第三色即可。密度以 $\exp(T\widehat{X(f+g)^2})$ 上控，这一项在额外揭开时不变。因此 Jensen 及[速度的空间矩 (4)](../reconnect/motion.md#速度的空间矩)的证明原样给出 (3)。时间分解上用下半连续性，任一直接保留的单时刻速度也有对应的不乘时间长度的上界。

对连续时刻记
$$
    D_R(t;h)=\frac1{m_R}\sum_i h(i/R)(x_i(t)^2/2-1/N).
$$
增量恰为 $M_{R;s,t}(h)$。格距极限上令 $D_t$ 为 $D_R$ 的连续极限，$\lambda=1/N$，$c=1-\lambda$。由原律的磁场和无迹张量联合极限及 (2)，每一固定时刻的 $D_t$ 关于
$$
               \alpha(cP_X-\lambda P_{\perp}),\qquad
               P_X=\tfrac12{:}\Phi_X^2{:},\quad
               P_\perp=\tfrac12\sum_{j\ne X}{:}\Phi_j^2{:}
$$
的律有统一的四阶密度矩，$\Phi_j$ 为独立牛顿磁高斯。两份平方可由[局部二次提取](../thickness/recovery.md#局部平方)恢复，并有连续路径版本，满足
$$
      \boxed{\quad
          M_{s,t}=\alpha(P_X(t)-P_X(s))
                          =\alpha(P_\perp(s)-P_\perp(t)).
               \quad}                                               \tag{4}
$$
为说明 (4)，使用[沿流取点](../skew/flow.md#沿流的取点律)的证明。零时刻对 $(D_R,\Gamma_{R,0}(dx))$ 作联合取点，可把 $\Gamma_{R,0}$ 中的帽号完全撤掉，因为 $D_R$ 只读状态。由[取点平移 (1)](../thickness/shift.md#两种正测度)，所得振幅场正是 $D_0+cL_{xf}-\lambda L'_{xg}$ 的混合，两条布朗桥各自独立。用 $g$ 替换第二条的终点不改变该文所用的远近两壳均值与协方差估计。时间换律用 (2)，由同一取点的 Cauchy 即给该页 (5)–(6)。于是 $D_t$ 的局部平方提取增量为 $\alpha(c-\lambda)(D_t-D_s)$，解两行线性式得到 (4)。该证明只在换律及空间矩处用到过程的构造，均已由 (2)–(3) 保证，故无需限制 $N$。特别 $\mathbb E M_{s,t}(h)\asymp_h t-s$。

## 将速度换成平滑积

在任一过程中定义两份正磁测度
$$
        A_t=\sum_C u_C(f)u_C,\qquad
        B_t=\frac1{R^3\sqrt{g_R}}\sum_i V(i,g)\delta_{i/R}.
$$
$A_t$ 随时间不减，$B_t$ 不增。两者各自在紧集有一致高矩，按非负光滑包络用条件 Jensen 即可。取非负对称光滑核 $\eta$，支在单位盒，原点附近严格正，质量一，$\eta_\epsilon(x)=\epsilon^{-3}\eta(x/\epsilon)$。对每个固定光滑紧支 $h$，
$$
     \limsup_R\sup_{t\le T}\mathbb E\left|
       \Gamma_{R,t}(h)-\alpha\int h(x)
                 (\eta_\epsilon*A_t)(x)(\eta_\epsilon*B_t)(x)\,dx
                                \right|\lesssim_h\sqrt\epsilon .    \tag{5}
$$
这里 $\limsup_R$ 含在前的热力学上极限，也允许对 $f_0,g$ 的同样读数。事实上差为 $H$ 乘原场的混色 Wick 平方逼近误差的条件均值，两个条件角组独立。在原律下先取格距极限后，该误差的二阶矩为 $O_h(\epsilon)$，同[局部小块 (2)](tiny.md#局部小块的质量)中对平滑核的估计。更高固定阶范数也有 $O_h(\sqrt\epsilon)$ 界，由联合矩极限及高斯二次式的矩比较。用 Hölder、(2) 及磁窗高矩得 (5)。
