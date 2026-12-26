# 首入面上各级硬壳响应的同一份上界

**条件推导，待复核。** 在[随机首入面](face.md)的 W、H 和一荷纪录反例中，令 $M=m_h^{p'}(u)$，$M_l=m^p_{u+\partial Q_l}(u)$，$1\le l\le r$。在 $M_l$ 中只钉这一座壳。仍用原来的实路及其停留，以下可把[覆盖、软响应与窗口损伤 (1)–(3)](face.md#一个同时成立的结论)和本页结论在同一正概率事件上实现。

对任意固定 $\delta>0$ 有
$$
          \boxed{\qquad
               1\le M_l/M\le C_\delta (s/l)^{2-\Delta+\delta}
                             \qquad(1\le l\le r).
                 \qquad}                                           \tag{1}
$$
实质是一个积分上界。取 $3-2\gamma<d<2$。给定固定的首入层 $t$，以前缀权 $d\alpha_h$ 记从 $x$ 读到 $u\in\partial Q_t$ 的步列和时间，不读到达时的停留。取任意小的固定 $\epsilon>0$，以 $\mathcal A$ 记前缀满足
$$
         N_a(S\cap Q_l(y))\le D(s/l)^\epsilon (l/a)^d
                     \qquad (1\le a\le l\le r,\ y\in\mathbb Z^3)
                                                                    \tag{2}
$$
的事件。只要 $\epsilon$ 依赖于 $\delta$ 取足够小，对任意固定 $D$，都有
$$
         \int_{\mathcal A} M_l\,d\alpha_h
                       \le C_{D,\delta} (s/l)^{2-\gamma+\delta/2}m .
                                                                    \tag{3}
$$
此式不需要对 $t$ 平均。在随机入口层上，下文把 (3) 的 $\gamma$ 提高至 $\Delta$。由[局部覆盖 (1)](face.md#贴面和局部的覆盖数)可将 $D$ 固定到使 $\mathcal A$ 在真实前缀律 $M\,d\alpha_h/m$ 上的概率充分接近一。将提高后的估计用于二进 $l$，以 $\delta/2$ 的余量求和，再由 $M_l$ 随 $l$ 不增及 $M_l\ge M$，即得 (1)。

## 每个好窗在切断前换一次终点

固定半径 $l$，取 $0<\theta<1$，稍后取小。取充分大的固定整数 $N_0$，令
$$
                  N=\lceil N_0 (s/l)^\theta\rceil.
$$
先设 $l\ge N$，$a=\lfloor l/N\rfloor$。在步长 $a$ 的公共网格上取距 $u$ 在 $[l/4,3l/4]$ 的中心 $z$，置 $J_z=Q_a(z)$。称 $Q_{32a}(z)$ 碰到 $S$ 的中心为坏中心。由 (2)，其数至多 $C D (s/l)^\epsilon N^d$。用[有孔壳中访问到硬钉 (2)](../report/cut.md#从根到硬外沿的真实路径)及同文的坏中心上界，
$$
     M_l\le C N^{-1-\gamma}
                \sum_{z\ \text{好}} m_{J_z}^{p'}(u)
             + C D(s/l)^\epsilon N^{d-1-2\gamma}
                                         M_{\lfloor l/8\rfloor}.
                                                                    \tag{4}
$$
用的是未切断的全图余振幅 $p'$。起点 $u$ 在原盒中，壳磁化与自由切口中相同。好窗的磁化只在 $J_z$ 硬钉。取 $N_0$ 大，确保所有放大窗在 $Q_{8r}(u)$ 中，碰前缀与碰 $S$ 等价。

对一个**预定的** $z$，有
$$
       \int_{z\ \text{好}}m_{J_z}^{p'}(u)\,d\alpha_h
             \le C m_{J_z}(x)\le C'(a/s)^\gamma m .                \tag{5}
$$
首式先在 $J_z$ 加非负有限场 $w$，用[首次入口换场 (4)](../report/orthant.md#在首次入口换掉旧场)。虽然现在入口取在 $\partial Q_t$，好事件已经给出前缀避开 $Q_{32a}(z)$，因此
$$
                   d\alpha_h\le d\alpha_0\le C d\alpha_w .
$$
第二个比由 $Q_{8a}(z)$ 内部与 H 一致控制，所引论证只用这段保护。新的全程路必须在接到 $w$ 以前首次进入 $Q_t$，故把 $m_w^{p'}(u)$ 积回 $d\alpha_w$ 至多为 $m_w(x)$，并非每个可能的 $u$ 各付一次。令 $w$ 趋于硬钉即得首式。最后用同文 (6) 的小盒响应及[一荷纪录 (4)](half.md#假定单根比较有无界损失)。

## 对切口附近的面积求和

固定 $t$ 时，所有可能的 $z$ 位于 $\partial Q_t$ 的 $l$ 邻域，共至多 $C(s/l)^2 N^3$ 个。令 $I_l=\int_{\mathcal A}M_l\,d\alpha_h/m$。由 (4)、(5)，
$$
          I_l\le C(s/l)^{2-\gamma} N^{2-2\gamma}
              + C D(s/l)^\epsilon N^{d-1-2\gamma}
                                             I_{\lfloor l/8\rfloor}.
                                                                    \tag{6}
$$
在 $l<N$ 时用 $M_l\le1$，有
$$
      I_l\le \frac1m\int d\alpha_h
            \le\frac1m\sum_{u\in\partial Q_t}G(x,u)
            \le C s^{2-\gamma}.
$$
第二步取 $d\alpha_0$，以到达处的零步二点 $G_{p'}(u,u)=1$ 按[首次进入重拼](../erasure/entrance.md#首次进入时重拼)。末步可将 $u$ 和外邻点所在的单位盒硬钉，再用 (5) 中同一小盒估计，因单点硬钉给出 $G(x,u)$。

先取 $\theta$ 使 $\theta(2-\gamma)<\delta/2$，再取 $\epsilon<\theta(1+2\gamma-d)$。终端 $l<N$ 时 $s\le (N_0+1)(s/l)^{1+\theta}$，故已有 (3)。在 (6) 代入小半径的 (3)，取 $N_0$ 充分大，使余项吸收所需的不等式
$$
          C D N_0^{d-1-2\gamma}16^{2-\gamma+\delta/2}<1/2
$$
成立。第一项的指数至多 $2-\gamma+\theta(2-2\gamma)$，所以可取统一归纳常数，得到 (3)。

## 入口平均使纪录常数消去

现在用 (4) 的另一种上界。好中心的 $Q_{32a}(z)$ 未碰前缀，且 $u$ 在 $Q_{12a}(z)$ 外。由[一荷纪录 (3)](half.md#假定单根比较有无界损失)及 $A(a)\le A(s)$，十倍盒有界重叠，
$$
      \sum_{z\ \text{好}}m^{p'}_{J_z}(u)
         \le \frac{C A(s)}{v_a}\sum_{i\in Q_l(u)}G_{p'}(u,i).
$$
另由[一行响应的面积估计](face.md#一行响应只付面积)的重拼，用未切图的 $G_{p'}$，得
$$
    \mathop{\rm Av}_t\int\sum_{i\in Q_l(u)}G_{p'}(u,i)\,d\alpha_h
       \le C(l/s)\sum_{i\in Q_{10s}}G(x,i)
       \le C(l/s)v_s m/A(s).
$$
记 $\bar I_l=\mathop{\rm Av}_t I_l$。因 $v_s/v_a\le C_\xi(s/a)^{3-\Delta+\xi}$，对任意固定 $\xi>0$，
$$
       \bar I_l\le C_\xi (s/l)^{2-\Delta+\xi} N^{2-\gamma-\Delta+\xi}
            + C D (s/l)^\epsilon N^{d-1-2\gamma}\bar I_{\lfloor l/8\rfloor}.
$$
终端直接用前节的 $\sum_{u\in\partial Q_t} G(x,u)$ 再平均，得 $\bar I_l\le C v_s/(s A(s))\le C_\xi s^{2-\Delta+\xi}$。先减小 $\xi,\theta$ 使 $(1+\theta)(2-\Delta+\xi)<2-\Delta+\delta/2$，再取 $\epsilon$ 小、$N_0$ 大，按 (6) 后同样的吸收即得 $\bar I_l\le C_{D,\delta}(s/l)^{2-\Delta+\delta/2}$。这证明了 (1)。

这里的 $2-\Delta$ 来自入口层平均和一荷的真实纪录，未据此识别真实响应指数。尤其未能由 (1) 和窗口损伤小推出半盒的软硬比较。
