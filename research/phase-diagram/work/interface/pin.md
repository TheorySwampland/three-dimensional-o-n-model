# 用同一场强的内盒与全格比较轴向磁化

**研究推导，待复核。** 三维最近邻单位球面铁磁，固定 $N\ge3$、$\beta>0$，零场 $m_*=0$，$\pi$ 为唯一平移不变 Gibbs 态。采用[正场记号](../../../ising-to-o-n/work/uniform-phase-diagram/boundary/gap.md)。齐次场 $hX$ 的平移不变态为 $\pi_h$，$Y\perp X$，且
$$
 \begin{gathered}
 K_h(x)=\pi_h(Y_0Y_x),\qquad M(h)=\pi_h(X_0),\quad
 \chi(h)=\sum_x K_h(x)=M(h)/h,\\
 \xi(h)^2=\frac1{6\chi(h)}\sum_x |x|^2 K_h(x),\quad
 \rho(h)=hM(h)\xi(h)^2,\quad T(h)=(\chi(h)\xi(h)^2)^{1/3},
 \quad Q(h)=hM(h)\xi(h)^3 .
 \end{gathered}
$$
以下均取 $0<h\le1$。比较只用[正场切面尾界 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/center/scale.md#从二阶矩选一张切面)
$$
       \sum_x(1+|x|_\infty)^2 e^{c|x|_\infty/T(h)}K_h(x)
                    \le C\chi(h)\xi(h)^2 .                            \tag{1}
$$
特别 $\xi\ge c>0$、$\xi\le C T$。后式由足够大的常数倍 $T$ 外只含至多一半二阶矩即得。

## 结论

取任意零场 Gibbs 态 $\mu$，允许非纯、没有平移周期。固定一根单位轴 $X$，记 $\mu_{p,a}$ 为在 $\mu$ 中将各边强乘 $p_i p_j$，再加 $\sum_i a_i p_i X_i$ 后的局部指数重权，其中 $0<p_i\le1$、$a_i\ge0$，$1-p,a$ 支撑有限。假设同一根轴上有
$$
 \boxed{\qquad
      \mu_{p,0}(X_iX_j)\ge0,\qquad
      \mu_{p,a}(X_i)\ge0
                    \quad(\text{所有 }p,a,i,j).
 \qquad}                                                             \tag{2}
$$

以下任意一项均足以推出 $\mu=\pi$。
$$
     \liminf_{h\downarrow0} M(h)\rho(h)T(h)=0,                         \tag{3}
$$
$$
     \rho(h)=o(h^{10/29})\quad(h\downarrow0).                          \tag{4}
$$
具体地，$\liminf_{h\downarrow0} h Q(h)^{22}=0$ 已蕴含 (3)，特别只要 $Q$ 在**任意一列**趋零场上有界就够。全列 $Q(h)=o(h^{-2/29})$ 蕴含 (4)。这些条件都未在临界点证明。

[一根轴可逼近的态](../../../ising-to-o-n/work/uniform-phase-diagram/boundary/axis.md#一根轴下的可逼近态)满足 (2)。在有限图给定其余坐标后，轴向符号是非负场的铁磁 Ising，有限内窗重权传入极限即得。因此 (3) 或 (4) 也给出一轴逼近态唯一、普通自由盒固定中心收敛及[同一半球与异号无穷簇结论](../../../ising-to-o-n/work/uniform-phase-diagram/boundary/interface.md)。相比[原两次正场检验](../../../ising-to-o-n/work/uniform-phase-diagram/center/scale.md)与[负响应检验](../../../ising-to-o-n/work/uniform-phase-diagram/boundary/polarity.md)，本页对 (2) 不加纯性要求，(3) 不要求好场强成对出现。仍需另证任意异态可排除，特别是 (2) 在每根轴上都失效的情形。

## 不同边界下比较两个磁化

对有限支撑非负场 $a$，记 $m_a(i)=\mu_{1,a}(X_i)$，$H_a(i,j)$ 为这份背景上的[全格标记核](../../../ising-to-o-n/work/uniform-phase-diagram/boundary/escape.md#每个有限割上的比较)。具体说，对每条从 $i$ 到 $j$ 的有限路径，走步数 $l$，各点访问次数 $v_x$ 计首尾。在路径上取变量 $q_x\in[0,1]$、$p_x=\sqrt{q_x}$，其它点取 $p_x=1$，用权
$$
 \beta^l \frac{Z_a(p)}{Z_a(1)}
 \prod_{x:v_x>0}\frac{q_x^{N/2-1}(1-q_x)^{v_x-1}}{2^{v_x}(v_x-1)!}\,dq_x ,
 \qquad Z_a(p)=\mu\exp\!\left[
  \beta\sum_{xy}(p_xp_y-1)s_x\cdot s_y+\sum_x a_x p_x X_x\right].
$$
每条边只计一次。所有路径积分相加即 $H_a(i,j)$，按反向路径得对称性。由[一枚活动标号 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/boundary/polarity.md#一枚活动标号)，假设 (2) 给出
$$
       H_0(i,j)\le\mu(X_i X_j),\qquad
       \sum_i a_i H_a(i,j)\le m_a(j)\le1 .                           \tag{5}
$$
这一步先用有限次球面积分，只舍去符号由 (2) 控制的余项。没有使用纯态协方差界。

只要 $a_i>0$，就有
$$
    |m_a(i)-M(h)|\le
       \sum_j |a_j-h|\sqrt{H_a(i,j)K_h(j-i)}.                         \tag{6}
$$
事实上，在 $\mu_{1,a},\pi_h$ 各给定一个大盒外的真实自旋。内区两场之差至多为 $|a_j-h|$ 加上 $2\beta$ 乘外邻数。应用[逐路径两实场比较 (5)](../../../ising-to-o-n/work/uniform-phase-diagram/boundary/walk.md#每个到访点的削弱参数)后，对外自旋平均再用 Cauchy，有限路径权中的条件配分比就成为全格重权比。$\pi_h$ 的全格标记核逐点至多为 $K_h$，先在周期盒留有限多条路再传极限即可。由 (5)，$H_a(i,j)\le1/a_i$，所以 (1) 保证边界项趋零。给定外自旋的这一步不涉及对 $\mu$ 的逼近假设。

## 同一场强下的递推

对任意平移的 $A=Q_R$，写 $S_R=\sum_{i\in A}X_i$，整数 $R\ge1$。以下把 $h$ 固定，公式中的 $\xi,T,M$ 均读这个场，记
$$
     P_R(h)=\log\mu(e^{h S_R}),\qquad
     A_h(R)=\sum_{i\in A}m_{h\mathbf1_A}(i)=P_R'(h),\qquad
     L=\xi\sqrt{T}.
$$
这里 $L$ 只表示所写的乘积。所有扩大盒取同一中心。将证
$$
 \boxed{\qquad
     0\le A_h(R)\le C M\big(R^3+R^{3/2}L\big).
 \qquad}                                                             \tag{7}
$$

取 $a=h\mathbf1_A$，(6) 对 $i\in A$ 求和。在同一 $j$ 处用 Cauchy，第一份核使用 (5)，得到
$$
     A_h(R)\le |A|M+\sum_{j\notin A}\sqrt{m_a(j)F_j},
       \qquad F_j=h\sum_{i\in A} K_h(j-i).                            \tag{8}
$$
现在对任意 $D>R$，在 $Q_D\setminus A$ 的场强从零增至 $h$，由凸性
$$
   h\sum_{j\in Q_D\setminus A}m_a(j)
          \le P_D(h)-P_R(h)\le h A_h(D).
$$
末步由 $P_R(h)\ge0$ 和 $P_D(0)=0$。特别对环带的第一份磁化求和，可以用**同一原态、同一场强**下更大的盒控制，不需要逐点磁化的外场单调性。

令
$$
         C_h^*=\sup_{R\ge1}\frac{A_h(R)}
                                {M(R^3+R^{3/2}L)}.
$$
固定 $h$ 此量有限，因为 $M>0$。在 $Q_{2R}\setminus A$ 上，$\sum F_j\le |A|M$，故 (8) 的这部分至多
$$
         C\sqrt{C_h^*}\, M (R^3+R^{9/4}\sqrt L)
            \le C'\sqrt{C_h^*}\, M (R^3+R^{3/2}L).
$$
在 $Q_{2D}\setminus Q_D$ 上，$D=2^k R,\ k\ge1$，用 (1) 及总质量得
$$
   \sum F_j\le C M R^3\min(1,\xi^2/D^2)e^{-cD/T}.
$$
当 $D\le\xi$，可由 $\xi\le C T$ 将指数吸收为常数。于是外环合计至多为
$$
 C\sqrt{C_h^*}\, M R^{3/2}
   \sum_D (D^{3/2}+D^{3/4}\sqrt L)\min(1,\xi/D)e^{-cD/(2T)}
       \le C'\sqrt{C_h^*}\, M R^{3/2}
                           (\xi\sqrt T+\xi^{3/4}\sqrt L).
$$
最后只是在 $D=\xi$ 前后分开求几何和。因 $\xi^{3/2}\le C L$，最右括号为 $O(L)$。代回 (8)，得到 $C_h^*\le C(1+\sqrt{C_h^*})$，即 (7)。

## 零场磁窗

由 $\mu(S_R)\ge0$，有 $\mu|S_R|\le2\mu[(S_R)_+]$。置 $a=h A_h(R)$，$0\le P_R(h)\le a$。当 $a\ge1$ 时，Jensen 给
$$
         h\mu[(S_R)_+]\le\log(1+e^{P_R(h)})\le C a .
$$
当 $a<1$ 时用 $e^x\ge1+x+(x_+)^2/2$，得
$$
         h^2\mu[(S_R)_+^2]\le2(e^a-1)\le C a .
$$
因此对每个固定点 $i$，由 (5)、(7) 得
$$
 \boxed{\begin{aligned}
   \sum_{j\in Q_R} H_0(i,j)
      &\le \mu|S_R|\le C\left[A_h(R)+\sqrt{A_h(R)/h}\right]\\
      &\le C\left[M(R^3+R^{3/2}L)
              +\sqrt\chi\,(R^{3/2}+R^{3/4}\sqrt L)\right].
 \end{aligned}}                                                      \tag{9}
$$
此处没有将 $H_0$ 当作平移不变核。

## 一列场强即够的条件

若 $\mu\ne\pi$，由[共同路径比较 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/boundary/escape.md#每个有限割上的比较)，存在固定点 $i$ 及 $c_\mu>0$，对任意充分小的 $h$ 均有
$$
        c_\mu\le h\sum_j\sqrt{H_0(i,j) K_h(j-i)}.                     \tag{10}
$$
该比较先以固定局部实场区别两态，移除这项实场时只付固定有界因子。将 (9) 用于以 $i$ 为中心的盒，对 $|j-i|_\infty$ 的二进环作 Cauchy。在尺度 $R$ 上，$K_h$ 的和至多 $C\chi\min(1,\xi^2/R^2)e^{-cR/T}$，最内的固定盒可调整常数。对 $d=3/2,3/4,3/8$，
$$
 \sum_{R=1,2,4,\ldots}R^d\min(1,\xi/R)e^{-cR/(2T)}
     \le C\begin{cases}
           L,&d=3/2,\\
           \xi^d,&d=3/4,3/8.
           \end{cases}
$$
用 $\xi^{3/2}\le C L$，(9) 的四项于是给出
$$
   c_\mu\le C h\sqrt\chi
          \left[\sqrt M\,L+\chi^{1/4}\sqrt L\right],\qquad
   c_\mu^2\le C\left[M\rho T+M\sqrt{\rho T}\right].
$$
后一不等式用了 $\rho=h^2\chi\xi^2$。第二项至多为 $\sqrt{M\rho T}$，因 $M\le1$。沿 (3) 得矛盾。

## 全列幂界

现假设 (4)。令 $\alpha=24/29$，由[正场最大相关界的推论 (6)](../../../ising-to-o-n/work/uniform-phase-diagram/center/scale.md#两个幂次)的 $\rho\ge c h^2\chi^2$，有
$$
     \chi(h)=o(h^{-\alpha}),\qquad M(h)=o(h^{1-\alpha}),\qquad
     T(h)=o(h^{-2\alpha/3}),\qquad
     M(h)L(h)=\sqrt{M(h)\rho(h)T(h)/h}=o(h^{1-11\alpha/6}).
$$
在 (9) 中取 $h=R^{-9/(5\alpha)}$。两主项同阶，且 $h^{-1}\le R^\kappa$，其中
$$
       \kappa=3-\frac{9(1-\alpha)}{5\alpha}=\frac{21}{8}.
$$
于是 $\sum_{Q_R}H_0(i,j)=o(R^\kappa)$。回到 (10)，对当前比较场 $h$ 用 (1) 及 Cauchy 得
$$
 c_\mu^2\le C\rho(h)\sum_{j}
      \frac{e^{-c|j-i|_\infty/T(h)}}{(1+|j-i|_\infty)^2}H_0(i,j)
    \le C'\rho(h)(1+T(h)^{\kappa-2}).
$$
因 $2-2\alpha-2\alpha(\kappa-2)/3=0$，右侧趋零，仍矛盾。

最后由 $Q\ge c h^2\chi^{5/2}$ 及 $\rho=Q^{2/3}(hM)^{1/3}$，得
$$
       M\le C h^{1/5} Q^{2/5},\qquad
       \rho\le C h^{2/5}Q^{4/5},\qquad
       M\rho T\le C h^{1/15}Q^{22/15}.
$$
这给出 (3)、(4) 后所说的两个 $Q$ 版本。也可直接用 $M\le C\sqrt\rho$，可知 $\liminf_{h\downarrow0}h^{-4/11}\rho(h)=0$ 蕴含 (3)。
