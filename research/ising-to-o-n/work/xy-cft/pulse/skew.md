# 四维体积的后验三阶矩检验

**条件定理，研究推导待复核。** 三维自由 XY 在 $\beta_\chi$，假设 W。由[实际外幂分段伸长](../sampling/transfer.md)、[高频累积量](../sampling/continuum.md)及[抵消二次漂移](../isolation/third.md)，把非共形要求的上尾转成只看三阶中心矩的检验。只需一份完整齐次白报告。计算中保留四维帧内迹平方和平方迹之差。有限表的计算还允许只用沿传播得到的帧。

## 量与结论

在 $[-L,L]^3$ 上取固定振幅 $a>0$。用[完整白表](../sampling/continuum.md#结论)的创新实验 $Y_t=tS+B_t$，$0\le t\le1$，$S(g)=a\Phi(g)$。索引空间为 $\mathcal H=L^2([-L,L]^3;\mathbb R^2)$。记 $C=C_t$ 为信号后验协方差，$T=T_t$ 为三阶中心矩张量，$T_i$ 表将它的一槽与正交基第 $i$ 项收缩所得的自伴算子。二者均取 Hilbert–Schmidt 实现。固定任意 $b\ge0$，置
$$
           \rho=(t+L^{-b})^{-1},\qquad
           G=C+\rho I,\qquad N_i=T_i G^{-1}.
$$
对秩四正交投影 $P$ 及任意固定 $p>1$，令
$$
 \begin{aligned}
    \xi_p(P)
       &=\tfrac12\sum_i\left(
           \|(I-P)N_iP\|_{\rm HS}^2
           -\operatorname{Tr}[(P N_i P)^2]+p(\operatorname{Tr}P N_i)^2\right),\\
    \Xi_p&=\sup_{\operatorname{rank}P=4}\xi_p(P),\\
    D&=G^{-1}\left(\sum_i T_i^2\right)G^{-1}.
 \end{aligned}                                                       \tag{1}
$$
平方迹项保留真实的矩阵平方，因为 $N_i$ 未必对称。求和不依赖正交基。$\Xi_p$ 可用可数稠密组取上确界而可测，$\sum\|N_i\|_{\rm HS}^2$ 有限。

若不共形，任给 $\epsilon>0$，对所有充分大的 $L$ 和 $\log L\ll u\ll L$ 有
$$
 \boxed{\quad
     \Pr\left\{\int_0^1\Xi_p(t)\,dt
                    \ge (1-1/p-\epsilon)u\right\}
                              \ge e^{-(1+\epsilon)u}.
       \quad}                                                       \tag{2}
$$
这里的量词是沿任何 $u=u_L$ 满足 $(\log L)/u\to0,\ u/L\to0$ 的列。因而只要有某列 $v$ 在此范围内，某个固定 $p>1$ 及 $\delta>0$ 使
$$
            \Pr\left\{\int_0^1\Xi_p\,dt\ge v\right\}
                                  \le e^{-(p/(p-1)+\delta)v},
$$
就得到磁场共形。这个判据仍需尾上界。

较粗而只含一个正算子的推论是，若不共形，对任意 $\delta>0$，
$$
 \boxed{\quad
     \Pr\left\{\int_0^1\|D_t\|_{\rm op}\,dt\ge v\right\}
                  \ge \exp\{-(14+8\sqrt3+\delta)v\}
                       \qquad(\log L\ll v\ll L).
       \quad}                                                       \tag{3}
$$
可用任一个固定 $b$，包括 $b=3$。因而在任一这样的列取得严格超过 $14+8\sqrt3$ 的指数率便足够。先前[后三阶矩充分条件 (1)](../isolation/third.md#一项可测量的量)对桥平均要求高阶指数矩。本页只在一个幅度的实际路径上检验，不取预先给定的每个时刻之后的最坏条件律。

## 任意有限高斯表上的体积

先在 $n$ 维真实表上计算，$n\ge4$。隐信号有足够高的固定矩，如有全部固定阶矩即够。令 $W$ 为创新布朗运动，$J_{s,t}$ 为初值微分，
$$
     dC=-C^2\,dt+\sum_i T_i\,dW_i,\qquad
                     \partial_t J_{s,t}= C_t J_{s,t},\quad J_{s,s}=I .
$$
第一式是[累积量方程 (4)](../sampling/continuum.md#同时增读与累积量)的二阶。任固定秩四正交标架 $E:\mathbb R^4\to\mathbb R^n$，在从 $s$ 起的一段上置 $H_t=G_t J_{s,t}E$，令 $P_t$ 是 $H_t$ 的列空间的正交投影。因 $\rho'=-\rho^2$，
$$
         dH_t=A_t H_t\,dt+\sum_i N_i H_t\,dW_i,\qquad
               A=\rho(C-\rho I)G^{-1},\qquad \|A\|\le\rho .        \tag{4}
$$
可从停时 $s$ 起重新计算。$G$ 严格正，$J$ 可逆，各时刻 $H$ 满列秩。

令 $V(H)=\sqrt{\det H^\mathsf T H}$，$g_i=\operatorname{Tr}P N_i$。有精确等式
$$
      d\log V(H)=\left(\operatorname{Tr}P A+
                 \xi_p(P)-\tfrac p2\sum_i g_i^2\right)\,dt+
                                                \sum_i g_i\,dW_i .
                                                                    \tag{5}
$$
核对 Itô 项。置 $R=H(H^{\mathsf T}H)^{-1/2}$，则 $P=RR^{\mathsf T}$。对 $\tfrac12\log\det H^{\mathsf T}H$ 用一、二阶矩阵微分，每个 $N_i$ 的漂移贡献为
$$
       \tfrac12\|N_iR\|_{\rm HS}^2
             -\tfrac14\|R^{\mathsf T}(N_i+N_i^{\mathsf T})R\|_{\rm HS}^2
       =\tfrac12\left(\|(I-P)N_i P\|_{\rm HS}^2
                                  -\operatorname{Tr}[(P N_i P)^2]\right).
$$
这给 (5)。特别在 $p$ 下降到一时，帧内若只有一条秩一的变化，则这条变化的迹平方与平方迹恰好相同。另有的横向部分仍计入。

在任意一段 $[s,t]$ 上积分 (5)。因为 $G_t\ge\tfrac12 I$，
$$
 \begin{aligned}
     \log V(J_{s,t}E)
          &\le 4\log2+4\log^+\|G_s\|
                 +4\int_s^t\rho_v\,dv+\int_s^t\xi_p(P_v)\,dv\\
          &\quad+\int_s^t g\cdot dW
                                      -\tfrac p2\int_s^t|g|^2dv .
 \end{aligned}                                                       \tag{6}
$$
$\int_0^1\rho_vdv=\log(1+L^b)$。最后一行乘 $p$ 后取指数是非负局部鞅，从而期望至多一。下段在错误率上只用这一个指数的斜率 $p$，不对高阶行列式分别使用 Hölder。

## 不计环境维数的分段估计

沿用[时段的定义](../sampling/partition.md#必要尾)，记
$$
 h_4(s,t)=\log\|\mathop{\bigwedge}\nolimits^4 J_{s,t}\|,\qquad
 Z_{4,M}=\max_{0=t_0\le\cdots\le t_M=1}\min_j h_4(t_{j-1},t_j).
$$
以下允许把 $\Xi_p$ 的上确界扩至秩至多四，暂以 $\Xi_p^+$ 记之。令 $0=\tau_0\le\cdots\le\tau_M=1$ 为任意停时分割。对任意固定 $1<\alpha<p$ 有
$$
  \boxed{\quad
    E\exp\left(\alpha \sum_{j=1}^M h_4(\tau_{j-1},\tau_j)
                     -\alpha\int_0^1\Xi_p^+\,dt\right)
                       \le C_{\alpha,p,M} L^{B_{\alpha,p,M}} .
       \quad}                                                       \tag{7}
$$
所用有限表只需各固定阶的 $\sup_t\|C_t\|_{\rm HS}$ 矩至多是 $L$ 的固定幂。常数不含维数。证明只从每段的传播中选至多四次插入，其余恒等方向无需选坐标。式 (4)–(6) 对任意不超过四列的活动框架成立，只在 $\xi_p$ 中使用实际列空间的投影。

固定一段 $[s,t]$，写
$$
          J_{s,t}=I+K,\qquad K=\int_s^t J_{q,t} C_q\,dq .
$$
由右端对段起点的微分可见。将四次外幂展开，或在四重张量积上先作反对称投影，有
$$
           \|\mathop{\bigwedge}\nolimits^4 J_{s,t}\|
             \le C\sum_{r=0}^4\|\mathop{\bigwedge}\nolimits^r K\|.
$$
这里 $r$ 个 $K$ 所在的槽已经反对称，恒等槽不增加范数。对固定 $q_1,\ldots,q_r\in[s,t]$ 定义多线性映射
$$
     \mathcal T(v_1,\ldots,v_r)=
                       \bigwedge_{i=1}^r J_{q_i,t} C_{q_i}v_i .
$$
其 Hilbert–Schmidt 范数在该立方上积分，至多再乘只依赖 $r$ 的常数，即上盖 $\|\bigwedge^r K\|$。取相互独立且独立于全部观测的标准高斯向量 $Z_i$，逐路径有
$$
       \|\mathcal T\|_{\rm HS}^2=E_Z|\mathcal T(Z_1,\ldots,Z_r)|^2,
       \qquad \|\mathcal T\|_{\rm HS}\le C_r E_Z|\mathcal T(Z_1,\ldots,Z_r)|.
$$
第一式按每槽配对。第四矩至多为 $3^r$ 乘第二矩的平方，因为多线性映射逐次固定其它槽后是 Hilbert 空间值的线性高斯，逐次用第四矩界和 Minkowski 即得。插值得第二式。$r=0$ 的体积取一。

把这个上盖在 $M$ 段相乘，分段各用新的 $Z_i$。每个积分都可改在预先固定的 $[0,1]^r$，另乘该组 $q_i$ 全落在相应段内的指示。排成从早到晚的次序。在固定的插入时间组上，按以下办法估计各段的随机体积之积。

* 每段开始时清空活动列。在本段的选定时刻 $q$ 增加一列 $C_q Z$，保持此前各列不变。至段末各列按 $J$ 同时向前推进，体积恰为 $|\mathcal T|$。若某个指定时刻不在相应段内，积分项本就为零。执行时只需在该时刻按已知的停时状态决定是否插入，无须预知段末。选定时刻碰到端点的零测集合可略去。
* 对活动列左乘当前 $G$，用 (4)–(5)。新插入一列时，体积至多乘 $\|G_q C_q Z\|$。若插入后线性相关，末端体积为零，后续可将随机积分的系数置零。段末从 $G$ 倍的列还原至原列，至多付 $2^4$。空列时投影与随机积分都置零。
* 将各段所用的 $g$ 接起来，取左极限的可预测版本，以 $\mathcal M$ 表
$$
                   \int_0^1 g\cdot dW-\tfrac p2\int_0^1 |g|^2 dt .
$$
  即使把附加高斯全在起点给出，$E e^{p\mathcal M}\le1$。在插入指示成立时，体积之积乘 $\exp(-\int\Xi_p^+)$ 至多是
$$
           2^{4M}(1+L^b)^4 e^{\mathcal M}
                        \prod_{\text{插入}}\|G_q C_q Z\| .
$$
  每个插入因子的任意固定阶矩至多是 $L$ 的多项式，由给定路径以后用高斯向量的二阶范数及 $\|G_q C_q\|_{\rm HS}\le\|G_q\|\|C_q\|_{\rm HS}$ 得出。

因此该乘积的 $\alpha$ 阶范数至多是 $L$ 的固定幂，用 Hölder 分给 $e^{\mathcal M}$ 恰好 $p$ 阶，其余最多 $4M$ 个因子用充分大的固定阶。各积分域的体积至多一，对有限项用三角不等式即得 (7)。

## 放到一张完整白表

在有限光滑网格上，[各阶累积量 (3)](../sampling/continuum.md#同时增读与累积量)给所需的 $\sup_t\|C_t\|_{\rm HS}$ 矩。具体对 $C$ 的方程用 BDG，鞅项由三阶张量的平方时间积分开根上盖，漂移由 $\int\|C\|_{\rm HS}^2$ 上盖，初值用同一单时刻估计。$L$ 的幂可依赖阶数、$b$ 及振幅，不随网格改变。

若 $M Z_{4,M}\ge u$，则从零开始每次在本段首次达到 $u/M$ 时切断，可完成 $M$ 段。确实 $\|J_{s,t}^{-1}\|\le1$ 给出按区间包含的单调性。各切点是停时，尚未达到即把剩下的切点置一。末段总是延至一，故在目标事件上每段都有所需对数伸长。由 (7)，
$$
        \Pr\left\{M Z_{4,M}\ge u,\quad
                   \int_0^1\Xi_p^+\,dt\le u-w\right\}
                          \le C_{\alpha,p,M} L^{B_{\alpha,p,M}} e^{-\alpha w}.
                                                                    \tag{8}
$$

现把有限表张量按正交嵌入送到完整空间，外部补零。只需以下单向比较。对有限空间中的同一投影 $P$ 和两组张量，由 $\|G^{-1}\|\le2$，
$$
 \begin{aligned}
   \left(\sum_i\|N_i-N'_i\|_{\rm HS}^2\right)^{1/2}
      &\le 2\|T-T'\|_{\rm HS}
                    +4\|T'\|_{\rm HS}\|C-C'\|_{\rm HS},\\
       |\xi_p(P)-\xi'_p(P)|
      &\le C_p(\|T\|_{\rm HS}+\|T'\|_{\rm HS})
                  \left(\sum_i\|N_i-N'_i\|_{\rm HS}^2\right)^{1/2}.
 \end{aligned}
$$
[同一轨道上的投影 (6)–(7)](../sampling/continuum.md#在同一轨道上比较协方差)同时适用于二阶与三阶，因此有限表的 $\int\Xi_p^+$ 至多为完整表的 $\int\Xi_p^+$ 加趋零的概率误差。完整空间上还可将 $\Xi_p^+$ 换为 $\Xi_p$。给每个低秩投影补至四维，补入的方向可取弱收敛到零。因每个 $N_i$ 紧且 $\sum_i\|N_i\|_{\rm HS}^2<\infty$，这些分量在 (1) 中的所有作用都趋零，余下恰为原投影的值。

固定 $L,u,w$，按[外幂伸长的连续性 (6)](../sampling/partition.md#斜投影和连续性)，有限表的 $Z_{4,M}$ 依概率趋于完整表的同一量。故在 (8) 把 $u$ 略减、$w$ 减去双倍同样的余量，再送网格趋零及余量趋零，得到完整白表的 (8)，第二个事件用 $\Xi_p$。这里不需要把体积的随机积分本身传到柱布朗运动上。

给定充分小的 $\epsilon>0$，取 $1<\alpha<p$ 足够接近 $p$，再取 $\epsilon_0>0$ 充分小，使 $\alpha(1/p+\epsilon)>1+4\epsilon_0$、$4\epsilon_0<\epsilon$。由[实际伸长 (1)](../sampling/transfer.md#单段及多段)，先固定 $M$ 足够大使 $1/(4M)<\epsilon_0$，得在完整白表上
$$
             \Pr\{M Z_{4,M}\ge u\}
                                \ge e^{-(1+3\epsilon_0)u}
$$
于指定列的大 $L$。在 (8) 取 $w=(1/p+\epsilon)u$，利用 $\log L=o(u)$ 得 (2)。

## 一个正算子的简化

对 $B=P N_i P$ 在帧内作对称、反对称分解 $B=U+V$，
$$
 -\operatorname{Tr}(B^2)+p(\operatorname{Tr}B)^2
   \le (4p-1)\|U\|_{\rm HS}^2+\|V\|_{\rm HS}^2
   \le (4p-1)\|B\|_{\rm HS}^2 .
$$
因此 $\Xi_p\le (4p-1)\Lambda_4(D)/2\le 2(4p-1)\|D\|_{\rm op}$。用 (2) 后，起效的正算子指数率是
$$
              \frac{2p(4p-1)}{p-1}.
$$
取 $p=1+\sqrt3/2$ 得 $14+8\sqrt3$，留任意小余量即为 (3)。也可保留 $\Lambda_4(D)$，此时相应指数率除以四。结论计入的是任一所选幅度上**同一**真路径的上尾，并未在当前设计下给出排除此上尾的三阶矩控制。
