# 迟时必须出现的大次数方差方向

研究推导，待复核。取[大自环下界](precision.md)的 $H=\{x_i(a)\ge c u\}$、$\lambda$、$W_i,\bar W_i$，其中 $i$ 固定。记 $L=\log(1/u)$，沿弱场原幂同阶序列。以下结论适用于每个 $N\ge3$，附加假设为
$$
       \int_H\bar W_i\log_+(\bar W_i/M)\,d\lambda=o(u^{11}L).
                                                                    \tag{1}
$$
当 $N=3,4$ 时只要 $\operatorname{Ent}_\lambda(\bar W_i)=o(M L)$，由[真实半径上的反向比较](radius.md#三四分量的两种可能)即可。其它维数不在这里假设这种比较。

## 用可见自环归一的方向

固定真实半径 $a$，把时钟从 $t_0$ 重新计时，记 $m=n(t_0)$。在普通初始律 $\mu_{t_0}^a$ 与以 $W_i(t_0,m)/\bar W_i(a)$ 改权的初始律 $\nu_{i,t_0}^a$ 之间作凸组合，后一项比例为 $0<\theta<1$。再加各点独立的 $K_j\sim\operatorname{Poisson}(\tau b_j)$，$b_j=1-a_j$，所见为 $n=m+K$。以 $\mathbb E_\theta$ 表示这份给定 $a$ 后的期望。令
$$
 \begin{aligned}
  U_\tau(n)&=W_i(t_0+\tau,n)/\bar W_i(a),&
     F_\theta(n,\tau)&=\frac{U_\tau(n)-1}{1-\theta+\theta U_\tau(n)},\\
  v_j&=F_\theta(n,\tau)-F_\theta(n-e_j,\tau),&
        P_j&=\mathbb E_\theta[K_j\mid n],\\
  C_\theta&=\operatorname{Cov}_\theta(m\mid n).
 \end{aligned}
$$
若 $n_j=0$ 置 $v_j=0$。下面同时平均半径和混合参数，写
$$
  [Z]_\tau=\int_H\bar W_i(a)
                    \int_0^1(1-\theta)\mathbb E_\theta Z\,d\theta\,d\lambda(a).
$$

给定 $0<\epsilon<2$，令 $T=u^{-2+\epsilon}$。存在 $\sigma\in[T,T u^{-\epsilon/2}]$，使
$$
   \boxed{\begin{aligned}
       \int_\sigma^\infty
                 \left[\sum_j P_j v_j^2\right]_\tau\,\frac{d\tau}{\tau}
                              &\asymp_\epsilon u^{11} L,\\
       \int_\sigma^\infty
                    [v^\mathsf T C_\theta v]_\tau\,\frac{d\tau}{\tau}
                &\ge \left(\frac12-o(1)\right)
                   \int_\sigma^\infty
                 \left[\sum_j P_j v_j^2\right]_\tau\,\frac{d\tau}{\tau}.
   \end{aligned}}                                                      \tag{2}
$$
尤其若可对某个 $\epsilon$ 把第二行左端在全部这类起始时间上一致估到 $o(u^{11} L)$，就排除了 (1) 下的同阶序列。注意 $P_j$ 是补入的自环条件均值，可能很小。这里的 $\tfrac12$ 只在积分意义下给出，不代表任一典型表都有这么大的商。

## 用相对熵支付全部混合

在 $\theta$ 混合后，所见 $n$ 的密度相对普通律为 $1-\theta+\theta U_\tau$，$F_\theta$ 是其对数关于 $\theta$ 的导数。相对熵在 $\theta=0$ 处函数值和一阶导均为零，二阶导是 $\mathbb E_\theta F_\theta^2$。因此
$$
        D(\tau):=[F_\theta^2]_\tau
          =\int_H\bar W_i\,D(\nu_{i,t_0+\tau}^a
                              \Vert\mu_{t_0+\tau}^a)\,d\lambda .
$$
有
$$
        D(0)\lesssim u^{11}L,\qquad
        D(Tu^{-\epsilon/2})\gtrsim_\epsilon u^{11} L .
                                                                    \tag{3}
$$
第一项在固定 $t_0$ 用 $\bar W_i\ge f$ 和 $\mathbf1_H\le C A_i(a)/u^4$，其中 $A_i(a)$ 是活动角的实际二次谐波。由[带次数矩的双场估计](dual.md#给所选高斯轴加均值)，$\mathbb E_{t_0} W_i A_i(a)\log(W_i/f)\lesssim M^3 L$。后一项用[迟时门槛 (1)](precision.md#结论)，其时刻为 $t_0+u^{-2+\epsilon/2}$，在该处 $W_i/M\gtrsim u^{-\epsilon/2}$ 的一部分给出全部所需质量，再按 (1) 拆去 $\bar W_i$ 的贡献。由[固定半径的无穷时间端](radius.md#固定半径的次数过程)，$D(\infty)=0$，平均时用起始熵支配。

## 二阶时间式

在每组固定的 $a,\theta$ 下，$F_\theta$ 是从混合初始律出发的逆向鞅。用[时间式 (2)–(3)](clock.md#两个平方恒等式)，初始系数取 $\mu_{t_0}^a$ 的系数乘 $1-\theta+\theta U_0$，以后只加独立自环。置
$$
      I_\theta=\tau^{-1}\mathbb E_\theta\sum_j P_j v_j^2,\qquad
      J_\theta=\mathbb E_\theta[v^\mathsf T C_\theta v] .
$$
则对 $0<s<r$，
$$
 \begin{aligned}
        \mathbb E_\theta F_\theta(s)^2
           -\mathbb E_\theta F_\theta(r)^2
                         &=\int_s^r I_\theta\,d\tau ,\\
      2\int_s^r J_\theta\,\frac{d\tau}{\tau}
                         &\ge rI_\theta(r)-sI_\theta(s)
                                               +\int_s^r I_\theta\,d\tau .
 \end{aligned}                                                       \tag{4}
$$
这里第二式是把 $(\tau^2 I_\theta)'=2J_\theta-\tau^2 S_\theta$ 除以 $\tau$ 再分部，舍去了非负平方。对正的给定 $\theta<1$，测试有界，前向和逆向的速率满足同一有限图估计。

记 $I(\tau)=\tau^{-1}[\sum P_j v_j^2]_\tau$。按 Tonelli 积分第一式并送上端至无穷得 $\int_s^\infty I=D(s)$。由 (3) 在 $[T,T u^{-\epsilon/2}]$ 的对数平均可选 $\sigma$ 使 $\sigma I(\sigma)\le C_\epsilon u^{11}$。在第二式去掉 $rI_\theta(r)$，取上述平均并送 $r$ 至无穷，便得 (2)。
