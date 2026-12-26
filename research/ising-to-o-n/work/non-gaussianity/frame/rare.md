# 在真实双臂质量的单位下消去远端磁化

**研究推导，待复核。** 两条从任意弱外腿接到同一磁窗的桥，可能在同表上远少于各自磁质量的乘积。本页在[正交磁源拼接](../arrival/orthogonal.md)中加一个趋于给定值的纵向场，令一枚外腿的均值在**每张有限图**上等于零。于是可直接用双臂的真实质量定标。允许两枚外腿重合，允许极限磁核有多种质量。下文只谈接入后的磁矩，不从中推断外端互连的桥在内区有正占时。

## 接口

取零场有限铁磁单位球面图列，固定整数 $N\ge3$。实色乘 $\sqrt2$，记前三色为 $X,Y,Z$，$z=(X+\mathrm iY)/\sqrt2$，$V(f,g)=\langle X_f X_g\rangle$。非负窗 $w,w'$ 每张图可变。内窗取实光滑紧支函数，格点权随图线性、保序地给出。对任何固定有限表可改用较大的非负窗覆盖。假定内窗上原图全部磁矩趋于独立各色的中心高斯矩，单色协方差记为 $G$，非零非负内窗的极限方差严格正。记
$$
        L(f)=\int f,\qquad
        M(f,g)=\langle z_w z_{w'}\bar z_f\bar z_g\rangle/2 .
$$
假定有正数 $\lambda,\lambda',m$ 随图而变，使任意固定内窗都满足
$$
  \boxed{\quad
        \frac{V(w,f)}{\lambda}\to L(f),\qquad
        \frac{V(w',f)}{\lambda'}\to L(f),\qquad
        \frac{M(f,g)}{m}\to L(f)L(g).
         \quad}                                                     \tag{1}
$$
并假定有内窗 $u_n$ 使 $L(u_n)=1$ 而 $G(u_n,u_n)\to0$。在三维宽纪录的 Yukawa 混合中可取扩大的光滑概率窗。**不要求 $m/(\lambda\lambda')$ 有正底。**

取[同表指定配对](../traceaxis/active.md#普通链的绝对时间) $P$，含从 $w,w'$ 分别到非负内窗的两条桥，另加任意固定条两端都在非负内窗的普通桥。读完全部桥后剩余平方半径为 $q$。则任意固定内窗磁多项式 $F$ 和 $1\le p<\infty$ 都有
$$
 \boxed{\qquad
     \frac1m\int|\langle F\rangle_q-\mathbb E_G F|^p\,d\Pi_P
                                \longrightarrow0 .
       \qquad}                                                       \tag{2}
$$
剩余图的每枚磁端都带真实剩余半径。若两臂同到 $f$，不加普通桥，则 $\|\Pi_P\|=M(f,f)$，所以 (2) 给出按真实质量归一后的结论。若 $w=w'$，不同内窗也有精确质量 $M(f,g)$。

## 先保留两枚弱腿再付普通窗

对任意对称无迹实矩阵 $T$，写 $\mathbf X$ 为全色实腿，对各色各给实内窗 $H_a$，令 $\mathbf X(H)=\sum_a X^a(H_a)$。有局部一致的整函数极限
$$
 \frac{\langle\mathbf X_w^{\mathsf T}T\mathbf X_{w'}e^{\mathbf X(H)}\rangle}
                {m}
       \longrightarrow
    \left(\sum_{a,b}T_{ab}L(H_a)L(H_b)\right)
                       \exp\left(\frac12\sum_a G(H_a,H_a)\right).
                                                                    \tag{3}
$$
要点是[无迹源次数 (5)](../arrival/square.md#两枚同号腿的磁源次数)中每个固定配对的上界可换成真正的 $M$。取 $\xi=e_1+\mathrm i e$，$e$ 为正交于第一色的实单位向量，先证 $T=\xi\xi^{\mathsf T}$，再取实线性组合和实虚部。两外腿不能相接。支配全部源时取非负的同一个实窗 $f$，令
$$
       P_k=((w,f),(w',f),(f,f)^{k-2}),\qquad
       \pi_k=\Pi_{P_k}/m\quad(k\ge2).
$$
全是指定配法，因此
$$
 \|\Pi_{P_k}\|
     =\frac{\langle z_w z_{w'} z_f^{\,k-2}\bar z_f^k\rangle}{k!}
     \le M(f,f)V(f,f)^{k-2}.                                       \tag{4}
$$
用[固定负源的同号 Rayleigh](../traceaxis/exchange.md#全部负腿取真实终点窗)，**先**在 $z_w,z_{w'}$ 求导，保留这两枚，再逐个用未求导时的 $V(f,f)$ 上控其余每个导数比。每枚外腿各与源中的一枚配对，其余源彼此配对，故 (4) 给 (3) 左侧的一致整函数上界。选第一色为正、横轴为纯虚且虚部逐点受第一色严格控制的实开锥，在这根射线上按[有限磁阶](../insert/phase.md#同一纵轴和多种横向零向量)逐次插入两枚外腿。每步的归一在射线参数一处完成。(4) 控制最后所乘的总量，若该量除以 $m$ 趋零则极限为零，否则去掉高斯指数后次数至多二。没有常数与一次项，二次项由 (1) 的两种接法给出。沿有限多窗用极化离开开锥，必要时先补一个正包络窗，得到 (3)。同法单弱端有
$$
           \langle X_w e^{X(H)}\rangle/\lambda
                     \longrightarrow L(H)e^{G(H,H)/2}.
                                                                    \tag{5}
$$

以下在同窗 $f$ 取 $V(f,f)=1$，固定窗可再乘一个收敛到正常数的因子做到。记 $a=L(f)>0$，则
$$
        \int \langle e^{X(H)}\rangle_q\,d\pi_k
                            \longrightarrow a^2 e^{G(H,H)/2}.       \tag{6}
$$
用 (3) 的 $X_wY_{w'}+Y_wX_{w'}$，另给 $X(f)^{2k-3}Y(f)e^{Z(H)}$。两外端只能各接一枚内端，除 $2(2k-3)!!$ 后即得 (6)，所有 $Z$ 腿在余图。同样
$$
       \int\langle X(f)^{2j}\rangle_q\,d\pi_k
                    =(2j-1)!!\,\|\pi_{k+j}\|\le C_f(2j-1)!! .
                                                                    \tag{7}
$$
最后用 (4)。所以当 $|H|\le C f$，(6) 还可加系数小于一的 $\tfrac12 X(f)^2$ 倾斜，允许任意固定次磁微分，且支配独立于 $k$。

## 使一枚远端在加边以后严格居中

取有号内窗 $l$，$|l|\le C f$，只要求 $L(l)=0$，写 $c=G(l,f)$。用固定 $0<t\le1,\ 0<\delta\le1/4$。加单色长边，令实际权为
$$
       \exp\{t X(l)+b X(f)+\delta X(f)^2/2\}.
$$
以 $M_q(b)$ 表该权在余图的均值，$J_0$ 表在初图的均值，$J_k=\int M_q\,d\pi_k$。撇号只微分 $b$。分别有 $J_0\to Z_0,\ J_k\to a^2 Z_0$，其中
$$
       Z_0(b)=(1-\delta)^{-1/2}
          \exp\left\{\frac{t^2}{2}(G(l,l)-c^2)
                       +\frac{(b+tc)^2}{2(1-\delta)}\right\}.
$$
在未归一权中把 $b$ 换成 $b+s$，以方差 $\delta$ 的中心实高斯 $s$ 平均，即可去掉长边。用 (5) 后，在按带场长边图的**概率**下有
$$
     \lambda^{-1}\langle X_w\rangle_{t,b,\delta}
       \longrightarrow a\left(b+\frac{\delta(b+tc)}{1-\delta}\right)
       =a\,\frac{b+\delta tc}{1-\delta} .
$$
支配来自单弱腿的同窗系数界，按 $(C t+|b+s|)f$ 计。极限有变号零点，所以每张充分靠后的图可选
$$
           b=b_R\to-\delta tc,\qquad
                       \langle X_w\rangle_{t,b,\delta}=0            \tag{8}
$$
严格成立。只须在零点两侧紧区间用连续性。此处 $R$ 仅作图指标。以下总在 (8) 处取值。

用 $A(w,w')$ 表第一色两外腿直接相连的权，允许走新长边。由[单色长边的拼接](../arrival/join.md#同窗及协方差差额)得
$$
 \begin{aligned}
 0\le\frac{A(w,w')-\operatorname{Cov}_{t,b,\delta}(X_w,X_{w'})}{m}
       =\frac{\sum_{j\ge1}\delta^j J_{j+1}}{J_0}
                  -\frac{\langle X_w X_{w'}-Y_w Y_{w'}\rangle_{t,b,\delta}}m
             \longrightarrow 0 .
 \end{aligned}                                                       \tag{9}
$$
事实上第一项趋于 $a^2\delta/(1-\delta)$。在第二项用 (3) 和刚才的 $s$ 平均，极限是 $a^2$ 乘 $b+s$ 在按高斯配分重权后的二阶矩。该量的均值趋零，方差趋于 $\delta/(1-\delta)$。支配用 (4) 和 $C(Ct+|b+s|)^2 e^{(Ct+|b+s|)^2/2}$。本来还有两外腿均值乘积除以 $m$，由 (8) 此项逐图为零。若只使它各自除以单腿单位后趋零，就会丢失所需精度。

## 反向配方与末图

沿用[余路在两头之间](../arrival/join.md#把剩余路放在两头之间)及[有号场下的反向估计 (3)](../arrival/orthogonal.md#在拼接方向反向估计)。对固定 $k\ge2$ 和有界连续的逐图定心 $e(q)$，
$$
     \sum_{j\ge1}\delta^{j-1}J_{k+j}
           \le\int \big(M_q''-2e(q)M'_q+e(q)^2M_q\big)\,d\pi_k+o(1).
                                                                    \tag{10}
$$
说明此处所需的相对精度。全槽余量是 (9) 的分子，非负的路项按 $k-1$ 枚长边及插入余路后的 $k$ 枚长边分别保留，付固定的 $\delta$ 幂。两次余量均为 $o(m)$。其余微分范数以 $(Ct+|b|)f$ 的正场和两次、四次 $f$ 导数上控，在原图配分单位下都是 $O(m)$，由 (7)。因此配方时的 Cauchy 误差仍为 $o(m)$。对每张图先取槽数极限，$m$ 再小也固定为正。其余槽数至真实半径及各项还原照所引证明。

取 $e(q)=tc+\max(-1,\min(1,M'_q/M_q-tc))$。(10) 左边与 $J_k''-2tc J_k'+(tc)^2 J_k$ 极限相同，都是 $a^2 Z_0(-\delta tc)/(1-\delta)$，因为 $(\log Z_0)'$ 在极限位置等于 $tc$。于是
$$
          \int M_q \min\big\{|M'_q/M_q-tc|^2,\,
                              |M'_q/M_q-tc|\big\}\,d\pi_k\to0 .
$$
故 $\int|M'_q-tc M_q|\,d\pi_k\to0$。先固定 $t=\delta$ 取极限，再令其趋零。由 (7) 及 $b_R=-t^2 c+o_R(1)$，$M'_q/t$ 与 $V_q(f,l)$、$M_q$ 与一的平均绝对误差均为 $O(t)+o_R(1)$。确实在指数展开中，第一式的非零项至少含一次线性场，一阶项里 $b_R/t$ 付 $O(t)$，每个二次场再付 $O(t)$。得到
$$
      \int |V_q(f,l)-G(f,l)|\,d\pi_k\longrightarrow0
                         \qquad(L(l)=0,\ |l|\le C f).               \tag{11}
$$

把原表的同窗记作 $f_0$。按 (7) 以及放大同窗后的未归一支配，$V_q$ 在任意可数窗族上有联合聚点 $V_*$，固定阶矩一致可积。由 (6) 有 $\mathbb E V_*=G$，这里按 $\|\pi_k[f_0]\|$ 归一。任取一张内窗 $g$ 和零积分内窗 $l$，选一个非负包络 $f$ 使 $f$ 与 $f+g$ 都盖住 $f_0,|l|$。分别对两个包络用 (11)，将两式改在同一较小的 $\pi_k[f_0]$ 上再相减，得 $V_*(g,l)=G(g,l)$。由对称性 $V_*=G+B L\otimes L$。将 $u_n$ 加入可数表，半正定性给 $B\ge0$，均值又给 $B=0$。

最后同窗表加任意固定批内桥时，也可用上面的放大支配，故逐次撤掉最后一条内桥，把其二点换成 $G$，绝对误差积分趋零。对称轴方向的四点质量及 $V_q(f,f)^2$ 均恢复，末图的非负磁四阶亏损趋零。用单窗根乘积及非负窗极化，或直接对末图指定配对从最后一条反向条件化，恢复全部磁多项式。高阶绝对矩由 (7) 和条件 Jensen 支付。所得即 (2)。
