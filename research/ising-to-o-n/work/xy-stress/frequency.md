# 均匀临界方柱上的三条低频线

**研究推导，待复核。** [接缝整数荷式](integer.md)还有按切向动量的版本。对两型都能在**真实临界耦合**和完整等耦合的有限方柱中找到三条过缝线的负项。每条线和总动量均可任意接近零，该组的 $\beta_\chi N/H$ 没有下界。这个分组与[小耦合的整数荷负项](orientation.md)不同。

## 动量表

取[接缝记号](integer.md#接缝和两个标量)，$\beta=\beta_\chi$。对下半图的未归一权，令
$$
    A_m(i;\mathbf x)_{a_0,\ldots,a_m}
           =\int s_{u_i}^{a_0}\prod_{j=1}^m (s^-_{x_j})^{a_j}\,d\mu_- .
$$
每一 $x_j$ 只在其 $w$ 坐标作酉 Fourier 变换，取约定 $e^{-ipx}$，$p_j\in(-\pi,\pi]$。用 $\int f\,d\omega_b$ 表示对 $m$、颜色、远端横点 $i$、各 $e_3$ 坐标及频率求和，权为 $b^m|\widehat A_m|^2/m!$。只有奇数 $m$ 可出现，由内部半周反号即得。置
$$
    P=\sum_j p_j,\qquad t_j=p_j/2,\qquad T_*=\sum_j t_j,\qquad
    C=\prod_j\cos t_j,\quad S=\sum_j\sin t_j\prod_{l\ne j}\cos t_l .
$$
则有
$$
 \boxed{\begin{aligned}
    H_F&=2\int\sin^2 P\,d\omega_\beta,&
    \beta N_F&=2\int\sin P\sum_j\sin p_j\,d\omega_\beta,\\
    H_D&=4\int C\sin^2 T_*\cos T_*\,d\omega_{2\beta},&
    \beta N_D&=\int\sin T_*\,S\,d\omega_{2\beta}.
 \end{aligned}}                                                     \tag{1}
$$
第一行也是[逐腿动量与总动量](../xy-cft/mirror/momentum.md#有限图)的相对错位一格版本。

确实在跨缝指数 $\beta\sum_xs^-_x\cdot(Ms^+)_x$ 中加 $\lambda\sum_x C_x$，把加项合入 $M$。对 $F,D$ 两型分别得切向乘子
$$
       1+(2i\lambda/\beta)\sin p,\qquad
       1+e^{-ip}+(\lambda/\beta)(1-e^{-ip}).
$$
展开指数，远端相对错开 $d$ 个切向格步时，第 $m$ 项在 $d\omega_\beta$ 里乘 $\Re(e^{-idP}\prod M(p_j))$。这由上侧同一份半图的平移和 Plancherel 得到。用于 $N$ 的 $d$ 分别为一、零，取零处导数。用于 $H$ 时作原两份远端的差，第二行用 $\cos T_*-\cos(3T_*)=4\cos T_*\sin^2 T_*$。固定图的各次和、一次导数都绝对收敛。

## 下界和缺项

令 $[x]$ 取角度主值，$D(x)=|x-[x]|$。由 $\sin x[x]\ge\sin^2 x$、$|p-\sin p|\le |p|^3/6$ 得
$$
 \begin{aligned}
  \beta N_F\ &\ge H_F-
       2\int |\sin P|\left(D(P)+\tfrac16\sum_j|p_j|^3\right)d\omega_\beta,\\
  \beta N_D\ &\ge H_D/4+
        \int C(1-\cos T_*)\sin^2T_*\,d\omega_{2\beta}\\
       &\hspace{16mm}-
        \int C|\sin T_*|\left(D(T_*)+
                \sum_j(\tan |t_j|-|t_j|)\right)d\omega_{2\beta}.
 \end{aligned}                                                       \tag{2}
$$
第二行用 $C\ge0,\ S=C\sum_j\tan t_j$，端点按乘回 $C$ 后的连续值。单线可直接用 (1) 得 $\beta N_F=H_F$ 与 $\beta N_D\ge H_D/4$。因此两型均可仅在 $m\ge3$ 上计 (2) 中各附加积分。若不发生主值绕转，且各线三次代价之和至多为 $|\sin P|$ 或 $|\sin T_*|$ 的固定小比例，则该组有正向控制。仅用逐线的小频假设达不到这一点。

## 实际有质量的负项

取 $\epsilon>0$ 充分小，$\delta=\epsilon^4$。在 $m=3$ 中，

* $F$ 取 $(p_1,p_2,p_3)=(-\epsilon,-\epsilon,2\epsilon+\delta)$。有 $\sin P\sim\delta$，$\sum_j\sin p_j\sim-\epsilon^3$。
* $D$ 取 $(t_1,t_2,t_3)=(\epsilon,\epsilon,-2\epsilon+\delta)$。有 $C\to1$，$\sin T_*\sim\delta$，而 $S=\sin T_*+\sin t_1\sin t_2\sin t_3\sim-2\epsilon^3$。

在各自的一只开邻域上，$H$ 的乘子为正，$\beta N/H$ 的逐组比值至多 $-c/\epsilon$。邻域可避开一切 $p_i+p_j=0\bmod 2\pi$，$i\ne j$。下面证明对每个固定允许的 $R,T$，当 $L$ 充分大时邻域内至少有一个非零权。可以先把 $R,T$ 取任意大。

### 有限厚度的横向衰减

固定 $T$，单个半柱对横向周期最短距离有与大 $L$ 无关的指数二点界。先将半柱续接为端层各加长至少 $L+2T$ 的完整方柱。由 Ginibre 和[零场续接比较](integer.md#接缝和两个标量)，固定横距处原二点的上极限不超过全格值。此界对任一删弱的原半柱也成立。取以一个磁点 $x$ 为心、横向半径 $r$ 的方块，包含全部厚度。删掉出块边再插值，由[跨组配对](../os/cluster.md)和增边比较，对外点 $y$ 有
$$
 G(x,y)\le C\beta\sum_{ab\ {\rm 出块}}
     \big(G(x,a)G(b,y)+G(x,b)G(a,y)\big).
$$
其中 $a$ 在内、$b$ 在外。出块边数 $O_T(r)$，固定 $r$ 先送 $L$ 的上极限中两项的首因子均为 $O_T(r^{-1-\alpha})$，用[全格严格磁幂](../large-charge/magneticpower.md)即可。因此先选 $r=r(T)$，再取 $L$ 充分大，使所有远腿的系数之和小于 $1/2$。每次至多走 $r+1$ 步，迭代得所需指数界。斜切面逐层可用 $k e_1+iw+j e_3$ 编号，横向一步至多改变一格。

### 三频的解析性

固定远端 $i=0$，四个颜色全取一，三个接缝点固定在同一条通过零的横行。以归一半图期望计算这四点的累积量。由刚才的指数二点界和[逐色配对](../os/cluster.md)，它在三个行坐标上有一致指数尾。确实四个点的横向直径为 $D$ 时，可分成有 $cD$ 间隔的两组。在 $1+3$ 的情形，每项都有至少一条跨边。在 $2+2$ 的情形，先扣掉组内配对再用跨组界。三枚接缝点同时在原点时，内部旋转不变性给
$$
 E[s_{u_0}^1(s_0^1)^3]-3E[s_{u_0}^1s_0^1]E[(s_0^1)^2]
                 =-\tfrac34 E[s_{u_0}^1s_0^1]<0.
$$
绝对值有依赖 $R,T$ 的正下界，只需保留一条固定路径。因此任一局部极限的累积量 Fourier 级数都为实解析且不恒零。这里可取不带体积因子的 Fourier 和，恢复酉及未归一系数只乘非零常数。

三种断开配对各有一对接缝腿相配，切向平移不变性使其变换只在相应两频和为零处非零。在所选邻域，累积量与原矩的变换相同。若存在无界 $L$ 列使整个邻域内的权全零，取局部极限，利用指数尾和频率网格稠密性，迫使解析函数在开集上为零，矛盾。故 (1) 这两个负组确实在真实耦合上出现。

固定 $T$ 先撤周期的次序也适用于全格读数。原半柱和整柱在固定厚度均有上述指数尾，沿接回周期边插值可用同一上盖，故得到无限水平自由薄层的整面和。再送 $T\to\infty$ 时由对称性有 $E[C_x]=0$。其与两磁腿的配对在 $|x|\gg R$ 由两条跨组边及全格二点上界控制，费用 $O_R((1+|x|)^{-2-2\alpha})$，故可撤厚度。最后才送 $R$。负组的结论并未估计它在这些极限中的相对质量，不能据此决定全格临界总和的符号。
