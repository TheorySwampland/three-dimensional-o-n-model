# 反对称 Gram 的重复使用与增大的中性窗

研究推导，待复核。直接使用[无序半径对的复指数 (4)](cross.md#无序半径对上的复指数)、[两块附加作用](../anisotropy/replica.md)、[单互补符号](../loading/sign.md)和[定表双荷乘积](../../../ising-to-o-n/work/infrared/charged.md#证明)。本页把[正窗峰值](anchor.md)中固定支撑的先后次序改为同一列上的两个尺度。关键是一个格步的行列式估计右端有两份响应，可用增倍标签多次回代。

## 两个反对称向量

三、四分量有限图，两块铁磁，允许有界单点易面。活动角为 $\theta$，$a_i=|P_i|^2$。令 $F$ 为活动非负类中的有界读数，即实部余弦词乘非负递增的逐点长度因子，或其非负线性组合。令
$$
      G_\zeta=E\cos(\zeta\cdot\theta),\qquad
      D_\zeta=\operatorname{Cov}(F,\cos(\zeta\cdot\theta))\ge0 .
$$
对任意整数荷表 $e,\zeta$ 均有
$$
        \boxed{\quad
        |D_{\zeta+e}G_\zeta-D_\zeta G_{\zeta+e}|^2
                             \le D_e D_{2\zeta+e} .\quad}           \tag{1}
$$
特别地，右端不用对任意大支撑先付局部换线费用。

证明时在第一份图加 $tF$，$t\ge0$，第二份不动，记 $G^t$ 为第一份。按[双角 Gram](cross.md#无序半径对上的复指数)取 $b=1$，写 $v(u)=e(u,1)-e(-u,1)$。第一份多出的单项式是活动半和与活动半差之和，故该 Gram 证明中每个新单项仍有同一符号，允许任意这样的 $F$。三分量的符号块照[单互补轴](../loading/sign.md)求和。对 $u,w$ 逐坐标奇偶相同，
$$
 \begin{aligned}
        \|v(u)\|^2&=2(G^t_u-G_u),\\
        \langle v(u),v(w)\rangle
           &=2\left(G^t_{(u+w)/2}G_{(u-w)/2}
                          -G^t_{(u-w)/2}G_{(u+w)/2}\right).
 \end{aligned}
$$
取 $u=e,\ w=2\zeta+e$ 作 Cauchy，再除以 $4t^2$ 令 $t\downarrow0$。这就是 (1)。各项仅为有限读数的期望，故可在任一周期局部极限上使用，无须扰动后另取极限。半径零处不连续的角词也可用单点条件密度界先截去再恢复。

## 沿格步递推

取三维最近邻盒 $Q_s$，$s\ge1$，假设其中每对点满足 $G_{i-j}\ge c(2+s)^{-2}$，下标 $i-j$ 这里表示两枚相反的单位荷。取 $F$ 如上且 $|F|\le1$，令
$$
      \delta=\max_{\text{盒内最近邻 }ij}D_{i-j},\qquad
      B_k=\max_{\substack{\sum\zeta=0,\ \|\zeta\|_1\le2k\\
                                   \operatorname{supp}\zeta\subset Q_s}}
                                           D_\zeta .
$$
对 $\delta>0$ 有
$$
        \boxed{\quad
             B_k\le C\delta\exp\!\left[
                   C k\sqrt{\log(2+s)\log(e/\delta)}\right],
                    \qquad k\ge1 .
                \quad}                                               \tag{2}
$$
$\delta=0$ 时 $B_k=0$。常数只读下界常数。若只要某个固定 $\epsilon>0$，也可直接用 $B_k\le C_{k,\epsilon}(2+s)^{C_{k,\epsilon}}\delta^{1-\epsilon}$。

确实，给定表后，由双荷乘积 $C(p+q)C(p-q)\ge C(p)^2 C(q)^2$，以及 $0\le C\le1$，得到 $C(p+q)\ge C(p)^2 C(q)^2$。各 $C$ 在表上非降，故求期望用格条件和 Jensen 仍有
$G_{p+q}\ge G_p^2 G_q^2$。分成 $k$ 对后补空对至不超过 $2k$ 的二次幂，按平衡二叉树恢复，给出
$$
                 G_\zeta\ge (2+s)^{-C k^2}.
$$
对局部极限先在周期取不等式再传极限即可。

从空荷到 $\zeta$ 逐对完成，每对沿一条盒内最短格路移动一枚单位荷。中间每张荷表仍在 $B_k$ 的范围。对 (1) 除以两处 $G$ 后取 $D/G$ 的逐步差，合计至多 $6ks$ 步，故
$$
              B_k\le (2+s)^{C k^2}\sqrt{\delta B_{2k+1}} .
$$
这已给零值传播。迭代 $m$ 轮，所取荷数至多 $2^m(k+1)$，最后只用 $B\le1$，得
$$
              B_k\le \delta^{1-2^{-m}} (2+s)^{C k^2 2^m}.
$$
取 $2^m$ 在 $\sqrt{\log(e/\delta)/\log(2+s)}/k$ 的两倍内。当此值小于一时直接用 $B_k\le1$，即得 (2)。

## 带回读数的实际长度

在本文两块模型上设场及本点入射总强度有固定上界，活动平方先验为相应 Beta 律。记 $d_i(F)=\operatorname{Cov}(F,a_i)$。对普通活动点积有
$$
      0\le\operatorname{Cov}(F,P_x\cdot P_y)
                \le D_{x-y}+C(d_x(F)+d_y(F)).                       \tag{3}
$$
给定全表的角协方差非负，用 $r_xr_y\le1$。记 $g=E[F\mid a]$，
$w=E[\cos(\theta_x-\theta_y)\mid a]$。两者非负不减，$w\le1$，所以 $w+r_xr_y-w r_xr_y$ 不减，表上协方差由 $\operatorname{Cov}(g,w)+\operatorname{Cov}(g,r_xr_y)$ 支付。后项再以 $\operatorname{Cov}(g,r_x)+\operatorname{Cov}(g,r_y)$ 上估，各项由条件于一个 $a_i$ 的阈值比较至多为 $C d_i(F)$。这里阈值上、下区间内的 $a_i$ 条件均值相差有统一正底，故不需要平方根的导数有界。

设现在 $s=s_n,\ R=R_n$，$\log(2+s)=o(\log R)$。只假设在 $Q_s$ 里有
$$
         \max_i d_i(F)+\max_{ij\text{ 真边}}D_{i-j}
                        \le R^{-3+o(1)} b_R,\qquad
            R^{-C}\le b_R\le1 .
$$
由 (2)–(3) 得
$$
    \sup_{x,y\in Q_s}\operatorname{Cov}(F,P_x\cdot P_y)
                                      \le R^{-3+o(1)} b_R .           \tag{4}
$$
若 $\delta$ 特别小，先在递推中把它换成所给上界和一的较小者。这里的输入只须是[中性响应 (1)](budget.md)中一步范围的估计，三分量用[单轴版本](../loading/triple.md)。对固定数目 $k$ 的互离磁腿，$b_R$ 取正的实坐标乘积均值即可，任一平衡词均被其中的固定倍数支付。若势参数区间收缩而其倒数为 $R^{o(1)}$，在该区间按[固定位置积分](budget.md#固定位置积分)和 Markov 取参数，只多这样的次幂损失。

## 移动参数的正窗峰值

下面只给从尺度输入到峰值反证的蕴含，不把这些输入预设为已经对收缩参数区间成立。取一列真实模型及允许的格步数区间 $[s_n,T_n]$，$s_n\to\infty,\ \log s_n=o(\log T_n)$。允许先对两端留出固定幂次余量。假设：

* 允许区间中任意尺度列都具备[原模型强二阶记录 (3)–(4)](../relay/strong.md#保留整球记录)、[原格有限矩](../relay/power.md)、[磁场聚点与连续伸缩](../track/orbit.md)的输入，具体包括光滑正窗的起始矩与格差、有界多项式上确界、分离磁腿极限、$2\nu_*<3/2$ 的相对幂及普通配对。低于允许区间的尺度只需这些引用在所用尺度上的实际结论。
* 对 $\log s_n=o(\log l_n)$ 的允许尺度列和所有固定几何的互离外腿，每个固定次数的磁词有 (4) 的输入，其中 $R=l_n$，$b_R$ 为对应该次数的磁单位。球外距离和磁腿数的常数都先固定。

则对[正窗读数](anchor.md#先固定一对正窗再放大观测半径) $U_{s_n}$，$D_s(l)=\|\Pi_l U_s\|_2$，有
$$
    \boxed{\quad
       l_n^\rho D_{s_n}(l_n)\longrightarrow0\qquad
       (\rho<3,\ s_n\le l_n\le T_n,\ \log s_n=o(\log l_n)).
          \quad}                                                     \tag{5}
$$
若不然，取 $\max(0,\rho)<\rho'<3$，在 $[s_n,l_n]$ 选使 $t^{\rho'}D_s(t)$ 最大的整数 $t$。沿失败子列，最大值至少为 $c l_n^{\rho'-\rho}$。因原窗二阶有界，$\log t\gtrsim\log l_n$，故 $\log s_n=o(\log t)$，且 $s_n^{\rho'}=o(t^{\rho'}D_s(t))$。于是可对 $U_s/D_s(t)$ 在 $t$ 处使用强记录，单位球外预测的强极限是中心化、内部不变、范数一的球外磁变量。

与任意有限个互离外窗的磁词配对时，按内部群投影只需中性实部。由 (4)，求和再除以外腿单位只需 $t^{-3+o(1)}$，原来的正窗归一额外花 $O(1/g_s)\le C s^2=t^{o(1)}$。除以 $D_s(t)\gtrsim t^{-\rho'}$ 后均趋零。按[固定中性词的稠密性](anchor.md#固定中性词)，该极限须为零，矛盾。

若进一步具备[两端共形](../track/limit.md)、[共形首层](../flat/first.md)及[峰值反证](estuary.md)的其余输入，对允许尺度列的聚点族取闭的共形子族，假定有相同的统一首标量余量。选择正窗起始列 $s_n$ 使磁场趋于其中一点。若先取另一实现尺度列，可将它扩大任意充分慢的倍率以抽取共形端点，保持 $\log s_n=o(\log T_n)$。按[正窗 (2)](anchor.md#先固定一对正窗再放大观测半径)有固定倍率下的严格下界。故可直接将原文寻峰范围换为有限段 $s_n\le l\le T_n$。取同一 $\rho$ 如原文，(5) 使取到的 $N_n$ 必满足 $\log N_n=o(\log T_n)$，此前的记录条件不变，且 $N_n/s_n\to\infty$。原文的每个固定外倍率最终都留在取峰段，向外选择的 $2^{J_n}\le N_n$ 也留在其中，见[外端 (1)–(2)](berth.md)。伸缩向负方向只需在固定小倍率先送 $n$，再取慢对角，见[内端序列](anchor.md#内端序列)。因此[最后的同步与定号](estuary.md)不再要求对每个固定参数先有任意大的观测半径。

例如 $q_n\downarrow0$ 且 $\log(1/\mathcal M_n)$ 比 $q_n^{-1}$ 的每个固定次幂都大，允许的尺度列可取
$$
      \log R_n\gg q_n^{-D}\quad\text{对每个固定 }D,\qquad
      \log R_n=o\big((\log(1/\mathcal M_n))^\epsilon\big)
                                   \quad\text{对每个固定 }\epsilon>0 .
$$
第一式的比值要求趋无穷。这样的尺度列对任意固定正幂封闭，且可选出两列满足上述对数分离。此处只说明取峰处的量词，不表示原始定标和熵输入已经在这些尺度列上一致。
