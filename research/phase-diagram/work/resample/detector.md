# 无磁化点的真实高斯记录与冻结临界点

研究推导，待复核。三维最近邻，取 $m_*(b)=0$，$N\ge2$，$\pi_b$ 为平移不变零场态。写 $s_i=(X_i,u_i)$。按[纵轴高斯记录](../../../ising-to-o-n/work/phase-diagram/signal.md#一条件核)取独立边噪声
$$
 G_{ij}=u_i+u_j+b^{-1/2}\xi_{ij},\qquad
 \xi_{ij}\sim\mathcal N(0,I_{N-1}),\qquad
 a_i=\left|\sum_{j\sim i}G_{ij}\right|.
$$
$\eta_b$ 为整张 $a$ 表的律。冻结此表，在逆温 $t>0$ 的标量图中令 $S_i=\sqrt t\,X_i$，单点先验为[垂直场投影](moment.md) $\mu_{\sqrt t,t a_i}$，相互作用为
$$
        \sum_{ij} S_i S_j+3\sum_i S_i^2.
$$
外正边界取 $S_j=\sqrt t$。在 $t=b$，这确实是给定高斯表后的条件规格。完全平方的证明也适用 $N=2$。令 $M_i^{a,+}(B,t)$ 为有限盒的正边界 $S_i$ 均值，$M_i^{a,+}(t)$ 为正极限，$C_{ij}^a(B,t)$ 为自由盒零场 $S_i S_j$ 期望。记 $r_i=|X_i|$，$m_i^{r,+}(w)$、$G_{ij}^r(B,w)$ 为给定全表 $r$ 后用 $w r_i r_j$ 读出的符号图全格正边界磁化、有限自由单位符号二点。

## 结论

有 $c>0$，对所有充分小的 $\delta>0$，
$$
 \boxed{\begin{aligned}
      \mathbb E_{\eta_b} M_i^{a,+}(b+\delta)
             &\ge\sqrt b\,\pi_b[r_i m_i^{r,+}(b+c\delta)],\\
      \mathbb E_{\eta_b} C_{ij}^a(B,b-\delta)
             &\le b\,\pi_b[r_i r_j G_{ij}^r(B,b-c\delta)] .
 \end{aligned}}                                                       \tag{1}
$$
第二行的 $B$ 为任意有限盒。常数不依赖盒子、测点或 $\delta$。虽然高斯记录无界，温差只损失固定倍数。

因此在 $N=3$，
$$
 \begin{aligned}
    b\in\mathcal D_3:\qquad
        &\mathbb E_{\eta_b} M_0^{a,+}(b+\delta)\ge c\delta^A,\\
        &\mathbb E_{\eta_b} M_0^{a,+}(Q_R,b-\delta)
                                \le C e^{-c\delta^{A'} R}.
 \end{aligned}                                                       \tag{2}
$$
第二行不要求 $b\in\mathcal D_3$。当 $b\in\mathcal D_3$ 时，几乎每张记录上标量图的自发磁化临界逆温恰为 $b$，在 $b$ 仍无磁化。其自由二点在 $t<b$ 有正指数质量，在 $t=b$ 的记录平均磁化率无穷。这里固定的是 $a$，因而单点先验中的场 $t a_i$ 随 $t$ 一起改动。与[原有序点的正交记录](../../../ising-to-o-n/work/phase-diagram/freeze.md)相比，(2) 从真实无磁化发散点出发，未用旧的有序方向。

## 记录较小时的逐点增益

对固定非负 $a$ 置
$$
     q(t,a)=t V_N(t a),\qquad
     m_N(v)=(\log\Phi_N)'(v),\qquad
     \gamma_N(v)=v m_N'(v)/m_N(v),\quad\gamma_N(0)=1 .
$$
因为 $q=m_N(t a)/a$（在 $a=0$ 取连续值），
$$
              \partial_{\log t}\log q(t,a)=\gamma_N(t a)>0 .
$$
由[单点比较](moment.md#结论)，在其它作用关于 $S$ 具有非负系数时，只需比较每点支撑上端 $\sqrt t$ 和方差 $q(t,a)$ 即可比较所有单项式。这里及下文可有 $3S_i^2$ 项；在双副本证明中这样的项直接给和差变量的平方和。

固定充分大的 $M$。取 $\sigma=\pm1$，$t=b+\sigma\delta$，令
$$
      d=c_M\delta,\qquad
      w_i=b\exp(\sigma d\,\mathbf1_{a_i\le M}) .
$$
在温度 $b$ 的记录上造中间核，单点先验改为 $\mu_{\sqrt{w_i},b a_i}$，所有作用仍用缩放后的 $S_i$ 书写。若 $\sigma=1$，中间核的支撑及方差均不超过目标 $t$ 核；若 $\sigma=-1$，二者均不低于目标核。事实上当 $a_i>M$ 时仅用单调性，其余用 $\gamma_N$ 在紧区间上的正下界，选 $c_M>0$ 充分小即可。

同一公式给[高斯平面比较 (2)](../disorder/rank-two.md#图和缩放)中的一个改进。对由[两轴比较](disk.md#结论)允许的复单项式实部以及这些单项式的非负系数和作为作用及测试，即半径次数不小于相应荷数绝对值且奇偶相配，$N\ge3$ 时有
$$
         0\le\gamma_N(t_i a_i)D_i^0\langle F\rangle
                         \le D_i\langle F\rangle
                         \le D_i^0\langle F\rangle .                 \tag{3}
$$
$D_i$ 改动 $\log t_i$，$D_i^0$ 则固定 $t_i a_i$ 改动 $\log t_i$。中间一侧是保持方差的无穷小步，另一侧由降低垂直场。双角证明允许上述多项式作用，因为两份作用之和对余弦对只给偶次 $W$，对带负号的正弦对只给奇次 $W$。取无相互作用的单点模长平方即在中间一侧取等。由[单球面坐标的场方差](../disorder/rank-two.md#两维投影的上尾)，$\gamma_N(v)\asymp_N(1+v)^{-1}$，特别三分量也有这个幂界。标量图相同的精确比较在 $N\ge2$ 均成立。

## 用独立边标记支付稀少的大记录

以下只用有限符号图，给定任意 $0\le r_i\le1$。在临近各点的底格边上放独立参数 $p$ 的标记。记 $b_i$ 为所有碰到 $i$ 的标记都为零的指示量。边强取
$$
          J_{ij}=b r_i r_j \exp[\sigma d(b_i+b_j)/2].
$$
若有指定的外正号，可令外点 $b_j=0$，外振幅一。自由图可以含任意固定非负场。对任一符号单项式，记平均过标记的期望为 $L(d,p)$。有与底图大小和振幅无关的 $p_0>0$，当 $0\le d\le1$，$0\le p\le p_0$ 时，
$$
              \sigma[L(d,p)-L(d/2,0)]\ge0 .                          \tag{4}
$$
$p_0$ 可依赖 $b$。

为证，固定标记，记 $I_e=J_e\partial_{J_e}\langle F\rangle\ge0$，外号边可接至同一鬼点。改变一个标记或把一个点的入射标记都清零后，任一 $I_e$ 与原值在常数倍内可比。理由见[局部符号比较](../axis/comparison.md#标量比较)。具体地，将协方差乘回配分平方，按双副本中的和差符号支撑分组。固定支撑后，变动的每条作用边用奇偶展开，贡献为 $1,\cosh(2J)$ 或 $\sinh(2J)$，系数非负。参与改变的边数有固定上界，边强只改有界倍数，原为零的仍为零，配分比也一致有界。外场可用各条单独的场边作同样处理。

因而对 $p\le1/2$，若 $i$ 为内点，有 $\mathbb E[b_i I_e]\ge c\mathbb E I_e$。对数强度微分给
$$
      \sigma\partial_d L\ge c\sum_e\mathbb E I_e,\qquad
      |\partial_p L|\le C d\sum_e\mathbb E I_e .
$$
第二式逐个标记作差。每次只改其两端所接的有限条边，各自对数改变至多 $d$，沿这段积分后仍由上述局部比较控制。每条作用边只对应有界多个标记。沿 $p$ 从零到 $p_0$ 令 $d$ 的当前值从 $d/2$ 按 $\exp(C'p)$ 放大，取 $C'$ 充分大，$p_0$ 充分小使终点不超过 $d$，得 (4)。

在实际记录中 $a_i\le12+b^{-1/2}\sum_{j\sim i}|\xi_{ij}|$。标记 $|\xi_{ij}|>(M-12)\sqrt b/6$ 的边，可令 $p\le p_0$，且 $\mathbf1_{a_i\le M}\ge b_i$。取好这个固定的 $M$ 后才选 $c_M$。各标记独立于所有真实自旋。

## 中间核与原记录

先取 $t=b-\delta$，取盒内自由图。中间核按支撑和方差比较支配目标核的单项矩。对中间核补读 $r_i=|X_i|$，其密度相对各点的独立振幅先验由下列两项给出，
$$
       \exp\left(3\sum_i w_i r_i^2\right)
          Z_{\rm Ising}\big((\sqrt{w_i w_j}\,r_i r_j)_{ij}\big).
$$
这里的独立振幅先验只读 $b a_i$，与 $w_i$ 无关。此振幅律被相应的 $w_i=b$ 自由图支配，因为两者都有格条件，且增强后的密度比逐点递增。再把自由图扩充到原周期的同温条件图，只会继续增大振幅，按 Ising Griffiths 比较配分对各振幅的对数导数即可。在这一较大的表上算中间边强的符号二点，连同振幅因子也是递增的。故先在有限周期得到
$$
     \mathbb E C_{ij}^a(B,t)
         \le b\,\mathbb E\big[r_i r_j
                             G_{ij}^r(B,(w_l)_l)\big],
$$
右边的记录为真实的 $r,\xi$，边强系数用 $\sqrt{w_lw_k}$。把 $\mathbf1_{a_i\le M}$ 降到 $b_i$ 再用 (4)，即得 (1) 第二行，送周期到全格用局部收敛。这条比较只用各自在同一图上的条件抽样，没有在耦合不同振幅后保留原来的噪声独立性。

现在取 $t=b+\delta$，在 $B$ 用正边界。中间核的外部 $S_j$ 取 $\sqrt b$，于是目标正边界的单项矩更大。中间振幅律又支配同温 $w_i=b$ 的正边界振幅律，后者支配在真实周期内给定盒外自旋后的条件振幅律。最后一步见[混号外场相对于最大场的密度比](../../../ising-to-o-n/work/phase-diagram/freeze.md#二从标量模型恢复纵磁化)，$N=2$ 也完全相同，因为只用符号图比较。于是中间核的单点均值至少为
$$
       \sqrt b\,\mathbb E\left[
          r_i m_i^{r,+}(B,(w_l)_l)\ \middle|\ \text{高斯记录}
                              \right],
$$
右边符号正外界的振幅为一。放小良点集再用 (4)，内边的统一系数是 $b e^{d/2}$，外边系数是 $b e^{d/4}$。都可再降到 $b+c\delta$，且外振幅可降到真实值。先取原记录平均并送周期到全格，再取 $B$ 穷竭，就有 (1) 第一行。

## 三分量的两侧和端点

由[强侧有序 (1)](order.md#结论)、[弱侧衰减 (1)](decay.md#结论)即得 (2)。对弱侧正边界的传递使用[垂直场下的 GHS](../disorder/tangle.md#模型与结论)，
$$
           M_0^{a,+}(Q_R,t)\le
              \sqrt t\sum_{i\in Q_R} n_i^{\rm out} C_{0i}^a(Q_R,t)
$$
其中 $n_i^{\rm out}$ 为出盒键数。求和产生的 $O(R^2)$ 因子通过把指数中的幂增大一即可吸收，小半径另用单点有界性。更精确地，当 $R\le\delta^{-A-1}$ 时用单点界，$R>\delta^{-A-1}$ 时由 $R^2 e^{-c\delta^A R}\le C e^{-c'\delta^A R}$。

在 $t=b$，原态给定记录的正极限均值为零。简述证明。在 $Q_R$ 内只将真实外界换成正标量外界，给定记录和外自旋后的对数密度改动至多 $CR^2$。对 $S$ 的盒和加场 $h>0$，先在此正边界核上用 Jensen，再平均记录并用真实态的[逐点棋盘增压 (3)](../sampling/sparse.md#在指定位置加场)，得
$$
     h\mathbb E_{\eta_b}\sum_{i\in Q_R}M_i^{a,+}(Q_R,b)
                      \le CR^2+C h^{1+\alpha}|Q_R|.
$$
内点的正边界均值支配全格正极限，取平均再依次送 $R\to\infty,h\downarrow0$ 即得。由标量 FKG，正负极限相同且条件态唯一，故 $\mathbb E_{\eta_b} C^a_{ij}(b)=b\pi_b(X_i X_j)$。若 $b\in\mathcal D_3$，求和发散。

最后 $\eta_b$ 是遍历律，由无磁化平移不变态的唯一性及[独立边噪声的加入](../../../ising-to-o-n/work/phase-diagram/freeze.md#二从标量模型恢复纵磁化)可知。连通图中若一处正极限磁化正，则邻点也正。例如在有序耦合的正负极限中，对邻点条件均值使用接触场的严格递增性，正的均值差会沿每条正边传递。故由 (2) 及遍历性，$t>b$ 时几乎每张表有序。弱侧由 Markov 和 Borel–Cantelli 得到几乎处处的正指数质量。支撑和方差比较对已固定记录给出单项矩随 $t$ 单调，在正有理数的可数交后即可同时读所有严格两侧的温度。
