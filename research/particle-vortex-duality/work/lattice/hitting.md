# 多个磁通值的首次命中

**研究推导，待复核。** 使用原 GG 连续真空的[水平磁通路径](path.md)及[等时能量型](tail.md#真空的等时能量型)。令 $k\ge2$，$Z$ 为 $k$ 枚实线性无关的平滑紧支测试，$\rho$ 为[等时密度](restart.md#任意有限组的正密度)，$M$ 为其能量矩阵，$z\in\mathbb R^k$ 任意固定。以白化后的坐标和密度记
$$
        X=M^{-1/2}(Z-z),\qquad
        \rho_*(x)=\sqrt{\det M}\,\rho(z+M^{1/2}x).
$$
$X$ 的扩散矩阵为恒等。写 $\tau_r=\inf\{t\ge0: |X_t|<r\}$，未命中取无穷。

## 结论

对每个固定 $T>0$，
$$
 \boxed{\qquad
   P\{\tau_r<T\}\sim T\rho_*(0)\,c_k(r),\qquad
 c_k(r)=
   \begin{cases}
       \pi/\log(1/r),& k=2,\\[2pt]
       \tfrac12(k-2)|\mathbb S^{k-1}|\,r^{k-2},& k>2 .
   \end{cases}
 \qquad}                                                         \tag{1}
$$
因此任一指定的 $z$ 在任意有限时间段被精确命中的概率为零。这也传给有空带的正带荷端点积分，由[有界盒的互相绝对连续性](normal.md#分离的-euclidean-读数)和可数稠密时刻读数即可。首项系数在此只对普通真空给出。

## 真空变分式

令 $P_r=\mathbf1_{\{|X|<r\}}$ 为时间零投影，$L>0$，定义
$$
       C_L(r)=\inf_{\psi\in\operatorname{Dom}H^{1/2},\
                           P_r\psi=P_r\Omega}
                          \{\mathcal E[\psi]+L\|\psi\|^2\}.
$$
则
$$
                          C_L(r)=L E e^{-L\tau_r}.                 \tag{2}
$$
事实上对 $\lambda>0$，
$$
 (\Omega,e^{-T(H+\lambda P_r)}\Omega)
        = E\exp\left(-\lambda\int_0^T
                            \mathbf1_{\{|X_t|<r\}}\,dt\right).
$$
由有界算子的 Duhamel 展开和有序板配对逐项成立。路径连续，开球的占时严格正当且仅当 $\tau_r<T$（$T>0$）。对 $T$ 作 Laplace 变换后，极限有
$$
  E e^{-L\tau_r}
       =\lim_{\lambda\to\infty}
          \left[1-L(\Omega,(H+L+\lambda P_r)^{-1}\Omega)\right].
$$
将右边乘 $L$。逆算子的平方配方将其写成
$\mathcal E[\psi]+L\|\psi\|^2+\lambda\|P_r(\Omega-\psi)\|^2$
的下确界，取 $\psi=\Omega-v$ 即可。随 $\lambda$ 增大，近极小者在型域有界，任意弱聚点满足所需约束，下半连续性给 (2)。这里用的是完整真空 Hamiltonian，未要求 $X$ 本身有 Markov 性。

## 上界

用 $\psi=u(X)\Omega$，其代价为
$$
                  \int\left(\tfrac12|\nabla u|^2+L|u|^2\right)
                                                        \rho_*\,dx .
$$
[等时型公式](tail.md#真空的等时能量型)先对平滑函数成立，分片光滑的紧支 Lipschitz 截断由普通 $H^1$ 逼近和密度有界性传递。固定外半径 $a>0$，在 $|x|\le r$ 取一，$|x|\ge a$ 取零，中间取径向调和插值。其无权梯度代价为
$$
           \frac{|\mathbb S^{k-1}|}{2\int_r^a t^{1-k}dt}
                                     \sim c_k(r).
$$
无权平方积分为 $o(c_k(r))$。在 $k=2$ 用 $\log(a/|x|)/\log(a/r)$ 平方积分；在 $k>2$ 用 $C(r/|x|)^{k-2}$，按 $k=3,4,\ge5$ 分别给 $O_a(r^2),O_a(r^4\log(1/r)),O_a(r^k)$。先以球内 $\sup\rho_*$ 控制，再令 $a\downarrow0$，得
$$
                   \limsup_{r\downarrow0} C_L(r)/c_k(r)
                                                      \le\rho_*(0).
\tag{3}
$$

## 下界

取 $0\le\phi\in C_c^\infty(\{|x|<1\})$，积分为一，$w_r=\phi(X/r)\Omega$。任一容许 $\psi$ 有
$$
        C_L(r)\ge
        \frac{|(\Omega,w_r)|^2}{(w_r,(H+L)^{-1}w_r)},\qquad
             (\Omega,w_r)\sim r^k\rho_*(0).
\tag{4}
$$
此为 $(H+L)^{1/2}$ 的 Cauchy–Schwarz，已使用 $P_rw_r=w_r$。令 $p_t^*(x,y)$ 为 $X_0,X_t$ 的真空密度，则分母为
$$
       r^{2k}\int_0^\infty e^{-Lt}
                   \int\phi(u)\phi(v)\,p_t^*(ru,rv)\,du\,dv\,dt.
$$
对 $t\ge1$，密度有统一上界，因两端各留固定热板而中间为压缩。对 $0<t\le1$，由[多时刻核 (3)](path.md#任意排列的时间间隔)和[密度极限 (5)](path.md#由小窗收紧到指定值)，
$$
 \begin{aligned}
 p_t^*(ru,rv)&\le Ct^{-k/2}e^{-c r^2|u-v|^2/t},\\
 t^{k/2}p_t^*(ru,rv)&=
      \rho_*(0)(2\pi)^{-k/2} e^{-r^2|u-v|^2/(2t)}+o(1)
 \end{aligned}                                                     \tag{5}
$$
第二式在 $r,t\to0$ 且 $r/\sqrt t$ 有界时一致。

若 $k>2$，换元 $t=r^2 s$。对 $u,v$ 积分后，第一式给可积界 $C_\phi\min(1,s^{-k/2})$。所以
$$
      \lim_{r\downarrow0}
          \frac{(w_r,(H+L)^{-1}w_r)}{r^{k+2}}
         =\rho_*(0)
             \iint\phi(u)\phi(v)
              \frac{2|u-v|^{2-k}}{(k-2)|\mathbb S^{k-1}|}\,du\,dv .
$$
取旋转对称的 $\phi$ 集中于 $1-\eta<|x|<1$。对固定半径 $s,t$ 两单位均匀角分布，$|u-v|^{2-k}$ 的平均为 $\max(s,t)^{2-k}$。这是先在较小球内用调和平均，等半径按极限或直接径向积分。因此 $\eta\downarrow0$ 时右侧趋于 $\rho_*(0)2/((k-2)|\mathbb S^{k-1}|)$。

若 $k=2$，(5) 第一式给 $0<t<B r^2$ 部分至多 $C_B r^4$，$t>a$ 部分至多 $C_{a,L}r^4$。在 $B r^2<t<a$，先取 $B$ 大、$a$ 小，第二式的 $t\,p_t^*(ru,rv)$ 可一致任意接近 $\rho_*(0)/(2\pi)$，$e^{-Lt}$ 也可同时接近一。于是分母渐近为 $\rho_*(0)r^4\log(1/r)/\pi$。两种情形代回 (4)，结合 (3) 得
$$
                     C_L(r)\sim\rho_*(0)c_k(r).
$$

## 从 Laplace 变换回到固定时间

把 $\tau_r$ 在有限轴上的分布除以 $\rho_*(0)c_k(r)$。由 (2) 其 Laplace 变换对每个 $L>0$ 趋于 $1/L$。乘 $e^{-t}$ 后是质量趋于一的有限测度，尾由 $L=1/2$ 处的有界性一致控制，极限唯一为 $e^{-t}dt$。在任意有限区间恢复原权，端点无原子，得到 (1)。这里没有将命中概率直接由不同时间球事件的独立性估计。
