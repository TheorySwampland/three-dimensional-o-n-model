# 拟光向的两条割线与碰撞的角系数

**条件定理，待复核。** 取[带迹应力投影](endpoint.md)与[过段解析性](segment.md)的条件。以下把每个足够高的碰撞角频率精确写成相位加权和。最后一节结合[物理螺旋度](../pairball/helicity.md)给出各项的极限。

## 归一化

记
$$
 \begin{gathered}
   a=h-\tfrac12,\quad b=k-\tfrac12,\quad
   \delta=\Delta-\tfrac12\in(0,\tfrac14),\qquad
   r=\tanh(\xi/2),\quad s=\tanh(\eta/2),\\
   u=r^2,\quad v=s^2,\quad t=rs,\qquad
   z=\frac{1+u}{1-u},\quad w=\frac{1+v}{1-v}.
 \end{gathered}
$$
$t$ 在本页只表距离比。固定 $0<t<1/2$，在正轴 $t^2<u<1$ 起取正根，始终用 $s=t/r$。定义
$$
 \begin{aligned}
       L_t(u)&=\frac{-64\,r^5s\, F(z,w)}
                    {(1-u)^{3+\delta}(1-v)^{1+\delta}},\\
       P_a(r)&=3(1+r^4)+(4a^2+2)r^2+6ar(1+r^2).
 \end{aligned}
$$
由[双级数 (1)](endpoint.md#结论)直接微分，
$$
       L_t(u)=\sum_{h,k} c_{hk}P_a(r)
                    \frac{e^{-a\xi-b\eta}}{(1-u)^\delta(1-v)^\delta}.
                                                                    \tag{1}
$$
确实 $\partial_z^2(e^{-a\xi}/\sinh\xi)$ 是 $e^{-a\xi}/\sinh^5\xi$ 乘
$3+(a^2+2)\sinh^2\xi+3a\cosh\xi\sinh\xi$。

在 $u$ 平面上，$L_t$ 全纯于
$$
                \mathbb C\setminus([0,t^2]\cup[1,\infty)).
                                                                    \tag{2}
$$
对非实 $u$ 取主根 $r$。则两根都有正实部，
$\xi=\log((1+r)/(1-r))$ 与 $\eta=\log((1+s)/(1-s))$ 均取主支。负实轴两侧对应的 $z,w$ 都趋于 $(-1,1)$ 内且取相反边。由[整段解析 (1)](segment.md#结论)及其局部一致性，$F$ 的两边界值一致。更详尽地，$u$ 趋于负轴时，两边的虚部大小未必相等。所引解析先给出沿相等虚部趋近时的分布边值相同。两个半管中有多项式界，因[混合谱计数](../pairball/plane.md#一个混合核)和 $\Re\xi,\Re\eta$ 在内紧区分别与虚部的绝对值可比。对置管的边缘唯一性遂给双变量过段。也可直接在 $(x,t')=((z+w)/2,(z-w)/(2i))$ 中使用该证明，$x$ 的小复扰动只是两端磁窗相对夹层的复时间位移。两端的正时间余量严格，故同一个双线性型给出联合全纯延拓，实轴的外推误差在实 $x,t'$ 的局部矩形上一致，两常数定理先作 $t'$ 再作 $x$ 即可。两根同时换号使 $r^5s$ 不变，故得 (2)。

## 两岸的差

写
$$
         E_c(x)=\left|\frac{1-\sqrt x}{1+\sqrt x}\right|^c,
                    \qquad x>0,\ x\ne1 .
$$
用 $J_t(U)=\Im L_t(U+i0)$ 记上岸的虚部，实系数给下岸的相反数。按 (1)，当 $U>1$，
$$
 \begin{aligned}
 J_t(U)&=-\sum_{h,k} c_{hk}\sin\pi(h-\Delta)\,
       \frac{P_a(\sqrt U) E_a(U) E_b(t^2/U)}
                  {(U-1)^\delta(1-t^2/U)^\delta},\\
 J_t(t^2/U)&=\sum_{h,k} c_{hk}\sin\pi(k-\Delta)\,
       \frac{P_a(t/\sqrt U) E_a(t^2/U) E_b(U)}
                  {(U-1)^\delta(1-t^2/U)^\delta}.
 \end{aligned}                                                      \tag{3}
$$
第一式中 $(1-r)/(1+r)$ 落在负轴下岸，第二式的相应比值落在上岸。相位中的 $\Delta$ 包含 $1/2$ 及两处分母的 $\delta$。

以[相位估计](phase.md)的 $\tau$ 记
$$
    B_t(U)=o(1)\, t^{-\Delta}
               \min\{1,\sqrt U\,t^{\tau/2}\}
                            (1-U^{-1})^{-\delta}.
$$
则
$$
         |J_t(U)|\le U^{5/2} B_t(U),\qquad
         |J_t(t^2/U)|\le U^{1/2} B_t(U) .                            \tag{4}
$$
这里 $o(1)$ 在 $t\downarrow0$ 时对 $U>1$ 一致，并允许先把 (3) 逐项取绝对值。确实第一式中的两权有效长度分别为 $\sqrt U,\sqrt U/t$，第二式交换。$P_a$ 扣掉第一式的 $U^2$ 后两式都至多付相应频率比的二次多项式。在 $1<U\le2$ 用低端的固定指数衰减。故可用[全频和 (3)](phase.md#同时计所有较小的频率)，并用 $\Delta-\delta=1/2$。

## 两侧的 Laurent 系数

有实二次以下多项式 $p_t$ 使
$$
 \boxed{\quad
  L_t(u)=p_t(u)+
    \frac1\pi\int_1^\infty\frac{u^3 J_t(U)}{U^3(U-u)}\,dU
       +\frac1\pi\int_0^{t^2}\frac{J_t(U)}{U-u}\,dU .
       \quad}                                                       \tag{5}
$$
为说明大、小圆的处理，固定 $t$，则 $L_t=O_t(|u|^{5/2})$ 于无穷远，$L_t=O_t(|u|^{-1/2})$ 于零附近。先避开负轴，按 (1) 用原始[二幂块界 (2)](../pairball/plane.md#一个混合核)。当 $|u|$ 很大或很小时，注意两份衰减率都至多损失 $|\cos(\arg u/2)|^{-1}$，频率多项式同样只付该数的固定幂。过负轴时以半径 $|u|/4$ 的小圆对 $\log|L_t|$ 用次均值不等式。距负轴小于 $|u|/10$ 的点用这一圆，圆弧横穿负轴的角度有一致余量，故损失的对数积分一致有界，得到所述无角度损失的上盖。$1,t^2$ 附近分别至多有距离的 $-\delta$ 次幂，因一根对应高频时已有固定指数衰减，另一根远离自己的割线。对 $L_t$ 在 $t^2<|u|<1$ 的 Laurent 系数，次数 $n\ge3$ 时将积分圆向外推到无穷远，次数 $-n\le-1$ 时向内收至零。割线同号按 (3) 取值，得到 (5)。两项在 (2) 内部均正常收敛。

在 $|u|\asymp t$ 上，左割线积分为
$o(t^{1+\tau/2-\Delta}\log(2/t))$，右割线积分为
$o(t^{3+\tau/2-\Delta}\log(2/t))$。确实将左割线写作 $U=t^2/V$，分别付 $O(t)$ 和 $O(t^3)$ 后，两项只需
$$
    \int_1^\infty V^{-3/2}(1-V^{-1})^{-\delta}
                          \min\{1,\sqrt V\,t^{\tau/2}\}\,dV
                =O(t^{\tau/2}\log(2/t)).
$$
更准确地，将 $L_t(u)=\sum_j p_j(t)u^j$ 用在中环，$n\ge1$ 时
$$
 \begin{aligned}
     \frac{p_{-n}(t)}{t^{2n}}
        &=-\frac1\pi\int_1^\infty J_t(t^2/V)V^{-n-1}\,dV,\\
     p_{n+2}(t)
        &= \frac1\pi\int_1^\infty J_t(V)V^{-n-3}\,dV.
 \end{aligned}                                                      \tag{6}
$$
当 $n\ge2$ 时上界中可删去对数。在欧氏圆 $u=t e^{i\theta}$ 上，$t$ 是两段距离之比，$\theta$ 是有向夹角。于是 (6) 给碰撞时全部负频率与从三起的正频率。首个负频率在上述估计下仍可能大于一次项。

## 投影在高偏心比上的幂增益

对[相位估计](phase.md#交叉正积分)的 $e_{MN}$ 使用
$$
       e_{MN}\le C
           \left(\frac{\min(M,N)}{\max(M,N)}\right)^\sigma ,
              \qquad \sigma>\Delta-\tau/2 .                        \tag{7}
$$
[物理螺旋度 (1)](../pairball/helicity.md)给 $\sigma=1/4$，因 $\Delta<3/4$ 已满足 (7)。则 (6) 的所有积分可在 $t\downarrow0$ 时逐项通过极限。详细地，对每个 $n\ge1$，
$$
 \begin{aligned}
 \lim_{t\downarrow0}\frac{p_{-n}(t)}{t^{2n}}
     &=-\frac3\pi\sum_{h,k}c_{hk}\sin\pi(k-\Delta)
                       \int_1^\infty \frac{E_b(V)\,dV}
                                         {(V-1)^\delta V^{n+1}},\\
 \lim_{t\downarrow0}p_{n+2}(t)
     &=\frac{-1}\pi\sum_{h,k}c_{hk}\sin\pi(h-\Delta)
                   \int_1^\infty \frac{P_a(\sqrt V) E_a(V)\,dV}
                                         {(V-1)^\delta V^{n+3}} .
 \end{aligned}                                                      \tag{8}
$$
两式逐项绝对可和。证明时对左式把 $P_a(t/\sqrt V) E_a(t^2/V)$ 以常数上盖，右式相应因子至多一。两份积分的剩余上盖分别为 $C(1+b)^{-2-2\delta}$、$C(1+a)^{-2-2\delta}$，均只需用 $n=1$。这是用 $E_b(V)\le e^{-2b/\sqrt V}$，同时吸收 $P_a(\sqrt V)/V^2$ 中的频率比幂。对左式，在 $M\ge N$ 时由[平方相位界 (2)](phase.md#交叉正积分)得块上盖
$$
       C N^{-2-2\delta}(MN)^\Delta
                          (N/M)^\sigma\, N(N/M)^{\tau/2}.
$$
在 $M\ge N$ 上直接求和只剩 $O(1)$。在 $N(N/M)^{\tau/2}$ 与一之间作幂插值，取 $\gamma<1$ 充分接近一使 $\sigma+\gamma\tau/2>\Delta$。用 $[N(N/M)^{\tau/2}]^\gamma$ 后按 $M$ 求和给 $C N^{\gamma-1}$。在 $M<N$ 上原始块界直接给 $C N^{-1}$。两项都对二幂 $N$ 可和。右式交换 $M,N$ 即可。

(7) 的后果是第一个负频率在物理角上的大小为 $O(t)$，且其一次项由左割线的已知谱权给出。即使已有 (7)，也还需辨认 (8) 中低 $k$ 时的有号系数之和，才可判定[应力端点](endpoint.md#极限只有两种)。
