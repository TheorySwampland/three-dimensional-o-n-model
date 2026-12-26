# 已有局部磁报告时高阶消矩仍给超过三次的平方响应

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。假设[全格距非零磁极限 W](../normalization.md)及[标准柱曲率 H](../../os/vector/twist.md)。[孤立真角替换](point.md)用到整道无观测空带。这里允许直到目标所在格点都有真实的高斯测量，且各窗口可以重叠。关键是揭开近处资料时，分别给定与不给定外部目标的两次预测更新有同一份[无场二点主项](../witten/posterior.md)。在同一份实际报告上相减后，漂移和鞅差的平方都有超过空间维数的幂次。

## 结论

写 $G(x-y)=E(s_x\cdot s_y)$，$\chi_r=\sum_{Q_r}G$，$a_r=\sqrt{\chi_r/r^3}$，$b=\chi_r^{-1/2}$。此处 $a_r$ 采用盒单位，与[点角版](point.md)的轴向单位可比。记 $q=2\Delta\in(1,3/2)$。取 $1\le h\le r/16$。在任意有限点表上给出报告
$$
                Y=b A s+\xi,\qquad
                     \|A\|_{\ell^2\to\ell^2}\le C_0 ,
$$
$\xi$ 是独立标准实高斯，$A$ 每一行的空间支撑最大范数直径至多 $h$。允许两色混合。$T,H_0$ 联合只读 $Q_{4r}$ 外的真场及私有随机数。$Z$ 表 $Q_{4r}\setminus Q_{3r}$ 的完整真角。

取实权 $c_x$ 支在 $Q_h$，$\sum |c_x|\le C_1$，消去总次数低于 $k$ 的多项式。包括[点减去有号平均](point.md#参数及报告)。令
$$
     D=\sum_x c_x s_x,\qquad
     \mathfrak d D= E[D\mid T,H_0,Y]-E[D\mid H_0,Y] .
$$

存在 $\delta>0,\ 0<\lambda<1$ 与充分大的固定 $k$，使下式对每个固定 $0<\epsilon<1$ 成立。取 $L=\lfloor r(h/r)^\lambda\rfloor$，$Y_{\rm far}$ 为不碰 $Q_L$ 的所有行，则
$$
 \boxed{\quad
   E|\mathfrak d D|^2\le C_\epsilon a_r^2 (h/r)^{3+\delta}
            \min\{1,I(T:Z\mid H_0,Y_{\rm far})\}^{1-\epsilon}.
       \quad}                                                       \tag{1}
$$
常数允许依赖 $C_0,C_1$。在只取最后因子为一时，左端可改为任意固定阶范数的平方。

## 附加外部资料的比较

先给定 $\mathcal F=(H_0,Y_{\rm far})$，再把其余各行 $A_*$ 在独立标准 Brownian 噪声中同时揭露，
$$
             Y_*(t)=t b A_*s+B(t),\qquad 0\le t\le1.
$$
以 $\mathcal F_t$ 表已有资料，$m_t,m_t^T,m_t^Z$ 分别表仅给这些资料、再给 $T$、再给 $Z$ 的三种条件均值，$\Delta_t=m_t^T-m_t$。后两种分别计算。以下先取 $h/r$ 充分小，故 $2L\le r/4$，且碰到 $Q_L$ 的所有行都支在 $Q_{2L}$ 内。给定 $Z$ 后内外独立。因各行直径至多 $h$，没有同一行能同时接触厚壁两侧未给定区，故知道远处各行后仍有分隔。于是给定 $\mathcal F_t,Z$ 后，$T$ 和未揭近报告都不再相关，且对内部测试 $F$，
$$
       m_t^T F=E[m_t^Z F\mid T,\mathcal F_t],\qquad
       I(T:Z\mid\mathcal F_t)\le I(T:Z\mid\mathcal F).
$$

写 $J=\min(1,I(T:Z\mid\mathcal F))$。若对每个固定有限 $p$ 有
$\|m_t^Z F\|_p\le C_p U_F$，则
$$
        \|\Delta_t F\|_{2+\epsilon}
           \le C_\epsilon U_F\,J^{(1-\epsilon)/2}.                 \tag{2}
$$
确实在给定 $T,\mathcal F_t$ 和只给 $\mathcal F_t$ 的两份 $Z$ 后验下，$m_t^Z F$ 是同一个函数。两份律的变差 $v$ 至多二，且 $E v^2\le C J$。按两份律之和对该函数取 $p$ 阶矩根，记为 $W$，则 $\|W\|_p\le 2^{1/p} C_p U_F$，差至多 $W v^{1-1/p}$。用 Hölder，$p$ 充分大时达到 (2)，因 $1/(2+\epsilon)>(1-\epsilon)/2$。特别地，对两因子之差作乘积展开，只要另一因子有全部固定阶估计，就可用 (2) 保留 $J$ 因子到二阶。

## 两项后验矩

任一时刻已有的高斯报告都可由逐点标准高斯报告 $C_0 b s+\xi'$ 私有降级得到。确实路径终值充分，时间 $t$ 的归一化行只把 $A_*$ 乘 $\sqrt t$。将全表信号矩阵除以 $C_0$ 得压缩，再补上剩余协方差的独立噪声即可。给定 $Q_{3r-1}$ 外全部真角后，外侧高斯噪声也可另抽。因此[单根预测 (4)](../witten/lattice.md#模型与位置)和[二点主项 (1)](../witten/posterior.md#真实条件矩)都可用条件 Jensen 传给 $m_t^Z$。对 $x,u\in Q_{2L}$ 及各固定 $p$，得
$$
 \begin{aligned}
       \|m_t^Z s_x\|_p &\le C_p a_r,\\
       \|m_t^Z(s_x s_u^\mathsf T-G(x-u)I_2/2)\|_p
            &\le C_p a_r^2 (L/r)^{\delta_1},
              \qquad\delta_1>0 .
 \end{aligned}                                                       \tag{3}
$$
同样适用于 $m_t$ 及 $m_t^T$。$I_2$ 表二阶单位矩阵。

取 $\beta$ 满足 $q<\beta<3/2$，$\theta=\min(\delta_1,3/2-\beta)>0$。写
$$
        K_u=\tfrac12 \sum_x c_x G(x-u)\,I_2 .
$$
由正规变化及 $2\beta<3$，
$$
    \left(\sum_{u\in Q_{2L}} |K_u|^2\right)^{1/2}
       \le C L^{3/2}a_r^2(r/L)^\beta .                              \tag{4}
$$
先沿 $x$ 取三角，核 $G(x-u)\le C a_r^2(r/(1+|x-u|))^\beta$ 即可。

## 先对高阶消矩的单份预测估计

记 $\sigma_*=L/r$。在 $t=0$，因 $Q_L$ 中尚无报告，先给定 $\partial Q_L$，用[完整外部的高阶格差](../channel/mesoscopic.md#完整真角外部的任意阶)及[消矩展开 (4)](point.md#单点计算)可得
$$
         \|m_0^Z D\|_p\le C_{k,p} a_L(h/L)^k
                         \le C_{k,p}a_r \sigma_*^{3/2+\theta}.      \tag{5}
$$
最后一步只需 $k(1-\lambda)>\lambda(3/2+\theta+\beta/2)$，因为 $a_L/a_r\le C (r/L)^{\beta/2}$。$\lambda$ 在末节固定。

用 $C_t^Z(D,s)$ 表给定 $\mathcal F_t,Z$ 后 $D$ 与全部格点信号的协方差矩阵。按[高斯后验鞅](../isolation/volume.md)在这份资料下，
$$
    d(m_t^Z D)= b C_t^Z(D,s) A_*^\mathsf T dW_t^Z,\qquad
    dW_t^Z=dY_*(t)-b A_*m_t^Z s\,dt .
$$
此处 $W_t^Z$ 是相应信息流中的标准 Brownian 运动。公式也可在任一初始条件律下直接对
$\exp(b\,Y_*(t)\cdot A_*s-t b^2|A_*s|^2/2)$ 的归一积分用 Itô 公式得到。

由 (3)、$\sum|c_x|\le C_1$ 和 Hölder，$\|C_t^Z(D,s_u)-K_u\|_p\le C_p a_r^2$。对全部 $u\in Q_{2L}$ 求平方和开方，按 (4) 的量级上盖。故由 Burkholder 不等式和算子范数，
$$
       \|m_t^Z D\|_p\le C_p\big(a_r\sigma_*^{3/2+\theta}
                   +b L^{3/2}a_r^2 \sigma_*^{-\beta}\big)
               \le C'_p a_r\sigma_*^\theta .                        \tag{6}
$$
这里先做 $p\ge2$，随后可降低阶数。该式同样传给 $m_t,m_t^T$。这一步仍支付了 (4) 中的无场二点。

## 在同一份报告上相减

以 $C_t,C_t^T$ 表另外两份预测中的协方差。对每枚 $u\in Q_{2L}$，
$$
 C_t^T(D,s_u)-C_t(D,s_u)=
      \Delta_t(D s_u^\mathsf T-K_u)
           -(m_t^T D)(\Delta_t s_u)^\mathsf T
           -(\Delta_t D)(m_t s_u)^\mathsf T.
$$
因此按 (3)、(6) 及 (2)，有
$$
  \|C_t^T(D,s_u)-C_t(D,s_u)\|_2
           \le C_\epsilon a_r^2 \sigma_*^\theta J^{(1-\epsilon)/2}.
                                                                    \tag{7}
$$
首项中 $K_u$ 在两个条件均值下相同。第二、三项只需一次 (6) 的小量。

在给定 $T$ 的信息流下把两式相减，因 $dW_t=dW_t^T+b A_*\Delta_t s\,dt$，有
$$
 d\Delta_t D =
   b(C_t^T(D,s)-C_t(D,s))A_*^\mathsf T dW_t^T
        -b^2 C_t(D,s)A_*^\mathsf T A_* \Delta_t s\,dt .
$$
随机积分按 (7) 和等距，在二阶至多付
$C_\epsilon b L^{3/2}a_r^2 \sigma_*^\theta J^{(1-\epsilon)/2}$。
漂移按 (4) 和 (3) 先对 $C_t(D,s)$ 的 $Q_{2L}$ 部分取平方和范数。另一因子对 $Q_{2L}$ 各点用 (2)。对两项用 Hölder，再用 $A_*$ 的算子范数，故漂移积分的二阶费用至多
$$
    C_\epsilon b^2 L^3 a_r^3 \sigma_*^{-\beta} J^{(1-\epsilon)/2}
       = C_\epsilon a_r \sigma_*^{3-\beta} J^{(1-\epsilon)/2}.
$$
由 $3-\beta\ge3/2+\theta$，两项与按 (5)、(2) 的初始项合计不超过
$C_\epsilon a_r \sigma_*^{3/2+\theta} J^{(1-\epsilon)/2}$。
先取 $\lambda<1$ 充分接近一使 $2\lambda(3/2+\theta)>3$，再按 (5) 选 $k$，就得到 (1)。当 $h/r$ 只在固定小常数以上时，直接用 (3) 的单根界及 (2)。不保留 $J$ 时以全部固定阶矩和 Burkholder 代替 (2) 与二阶等距，即得高矩版。

## 从逐点高斯换成每格固定秩

取在边长 $O(R)$ 内的一批互不相交的格立方体 $C$，每边 $h$ 个点，$R\ge r$。$T$ 是距所有格子至少 $5r$ 的任意真场资料。每个格点读
$$
                         Y_x=b s_x+\xi_x .
$$
在每只格内、每色单独投到总次数低于 $k$ 的位置多项式的张成，记全体正交投影为 $\Pi$。则
$$
 \boxed{\quad
   0\le I(T:Y)-I(T:\Pi Y)
             \le C(R/r)^3(h/r)^{3+\delta} .
 \quad}                                                             \tag{8}
$$
确实保留低阶报告后，将正交补的信号逐渐从零升到全强度。按[互信息的平方响应](../tilt/information.md#整个终端的平方信息)，(8) 左端等于
$$
  \frac{b^2}2\int_0^1 E\|(1-\Pi)(E[s\mid T,Y(t)]-E[s\mid Y(t)])\|_2^2\,dt ,
$$
其中 $Y(t)$ 读低阶全部、正交补乘 $\sqrt t$ 后加标准噪声。每一时刻的矩阵都满足 (1) 的范围，同一套 $k$ 即可。每枚输出坐标对应的 $(1-\Pi)$ 行既消去所需多项式，又有一致的一阶权界。后者可在格单位中用按均匀概率的有限维多项式 Gram 矩阵，极限正定，故 $\Pi$ 的各条目 $O_k(h^{-3})$；有限多个小 $h$ 直接放大常数。逐坐标按 (1) 以一代 $J$，共有 $O(R^3)$ 个坐标，$b^2 a_r^2=r^{-3}$，即得 (8)。

取 $D_2<d<3/2$，$r=\lfloor R^{(3-d)/(3-q)}\rfloor$，则 $b^2=R^{d-3+o(1)}$。选 $\epsilon_0\in(0,\delta/(3+\delta))$ 以及
$$
                     h=\lfloor r(r/R)^{1-\epsilon_0}\rfloor .
$$
此时 $h$ 按大于 $1/2$ 的幂增长。用边长 $h$ 的格覆盖 $Q_{3R}\setminus Q_{2R}$，只保留与该壳相交的格。令 $P,Q$ 为 $Q_R$ 内及 $Q_{4R}$ 外的全部真角。逐点高斯表给[原格屏蔽](../fractal/screen.md#真角高斯与混合表)。按 (8) 对 $P,Q,(P,Q)$ 各用一次，从而
$$
           I(P:Q\mid \Pi Y)\le C R^{-c},\qquad
      \operatorname{rank}\Pi\le C(R/r)^{6-3\epsilon_0}.
$$
这里 $c>0$。报告已经只用格距增长的大磁窗，窗支撑边长相对自然半径 $r$ 仍按幂缩小。没有在自然半径左右给出固定秩足够的结论。
