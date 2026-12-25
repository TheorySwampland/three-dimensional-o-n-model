# 每点一次有界角观测

三维自由 XY，仍用[双层切口](cut.md)的几何。可以在每个点只读**一个带噪角**，无需随机安排读数次数，噪声密度上下均有严格正常数界。每次预测只涉及这一点的圆谐波。以下为研究推导，待复核。

## 点通道与消边

角度积分一律取归一化 Haar 概率。写
$$
 P_q(x)=\sum_{k\in\mathbb Z} q^{|k|}e^{ikx}
       =\frac{1-q^2}{1-2q\cos x+q^2},\qquad 0<q<1 .
$$
固定有限 $\beta>0$ 和度数上界 $D$。存在只依赖于 $\beta,D$ 的 $0<\rho_0<1$，使得对 $\rho\in[\rho_0,1)$，以下独立局部报告总能降级为一份给定后完全消去割边的记录
$$
               U_i=\theta_i+\xi_i\pmod{2\pi},\qquad
                         \xi_i\text{ 的密度为 }P_\rho .             \tag{1}
$$
只需在割边的所有端点各读一次。先验允许两侧各有任意势与已知本侧报告，跨边作用仍为 $\sum\beta\cos(\theta_i-\theta_j)$。

先处理一条边。写 $K(x)=e^{\beta\cos x}=\sum k_n e^{inx}$，由两个指数的幂级数，$k_n>0$ 且 $k_n\le C^{|n|+1}/|n|!$。令
$$
       G_q(x)=\sum_n k_n q^{-|n|} e^{inx}.
$$
当 $q\uparrow1$ 时 $G_q$ 一致趋于 $K$，故可固定 $q<1$ 使 $\min G_q>0$。在给定端角 $x,y$ 后读一个辅助角 $z$，密度为
$$
                 H(z\mid x,y)=e^{-\beta\cos(x-y)}
                                      P_q(x-z) G_q(y-z).             \tag{2}
$$
由 $P_q*G_q=K$，积分为一。各边给定原自旋后独立读 (2)，则指数项消去割边，余项逐点分离。

**如何只用 (1)。** 对 $H$ 在 $x,y$ 的 Fourier 系数 $h_{nm}(z)$，有某个 $c>0$ 使
$$
         \sup_z\sum_{n,m}e^{c(|n|+|m|)}|h_{nm}(z)|<\infty.
$$
这由 (2) 三个因子的系数直接卷积即可。因而
$$
         B_\eta(z\mid u,v)=\sum_{n,m}\eta^{-|n|-|m|}h_{nm}(z)e^{inu+imv}
$$
在 $\eta\uparrow1$ 时一致收敛到 $H(z\mid u,v)$。后者在三重圆上有严格正下界，故可固定 $\eta<1$ 使 $B_\eta$ 严格为正。它对 $z$ 积分为一，因为逆卷积不改变常数。若 $u,v$ 分别由 $x,y$ 加独立 $P_\eta$ 噪声产生，再按 $B_\eta$ 随机化，就得到 (2)。

最后，一个顶点若触及 $d\le D$ 条割边，需要给定它的 $x$ 后独立生成 $d$ 个 $P_\eta$ 角。密度 $\prod_{j\le d}P_\eta(u_j-x)$ 对 $x$ 仍有一致指数可和的系数，并有严格正下界。对 $x$ 做同样的逆卷积，所有 $d\le D$ 可统一取 $\rho$ 充分接近一。因此一次 (1) 就可独立降级得到该点供各边使用的整份报告。先逐点再逐边执行，即得论断。

## 几何加权的谐波响应

取[有号屏蔽](../pressure/kernel.md)的三维 XY、极限标度律及固定半径组。已有中间壳逐点报告 $Y_t$。在壳内取一对相邻分隔层，在割边端点各读一次 (1)，按任意顺序揭露。$\mathcal F_j$ 含 $Y_t$ 及已读的前 $j$ 个角，$i_j$ 为下一个顶点。置
$$
       \delta_{j,k}=\mathbb E[e^{ik\theta_{i_j}}\mid A,\mathcal F_j]
                  -\mathbb E[e^{ik\theta_{i_j}}\mid\mathcal F_j],
       \qquad
       V=\sum_j\sum_{k\ge1}\rho^{2k}|\delta_{j,k}|^2 .
$$
固定任一个 $\rho\in[\rho_0,1)$，则 (S) 等价于对所有半径组有
$$
    \boxed{\qquad
       \lim_{t\to\infty}\limsup_{a\downarrow0}\mathbb E[1\wedge V]=0 .
             \qquad}                                                \tag{3}
$$
事实上每次两种预测的角密度均在 $[(1-\rho)/(1+\rho),(1+\rho)/(1-\rho)]$ 内。条件相对熵与这两密度差的平方积分等价，后者按 Parseval 恰为 $2\sum_{k\ge1}\rho^{2k}|\delta_{j,k}|^2$。似然跳幅和单步能量有界，故[逐次揭露的停时证明](letter.md#跳跃的截断)给
$$
        c_\rho\mathbb E[1\wedge V]\le
        \mathbb E\|\mathcal L(A\mid Y_t,U)-\mathcal L(A\mid Y_t)\|_{\rm TV}
               \le C_\rho\sqrt{\mathbb E[1\wedge V]} .
$$
用 (2) 得到的消边记录和[单端比较](cut.md#原格判据)夹住中间量即得 (3)。

在边长 $L$ 的原格上，$V$ 中只须计至 $k\le (1+\epsilon)\log L/|\log\rho|$。其余项按 $|\delta_{j,k}|\le2$ 和双层点数 $O(L^2)$ 一致趋零。还未证明保留项在 (3) 的次序下趋零。
