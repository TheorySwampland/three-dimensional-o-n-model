# 具有真实保护壳时的原格增读得分

**条件原格定理，研究推导待复核。** 用[正平稳光滑精度表](height.md)的 W、H、格距 $R^{-1}$ 和两种参数范围。取支于 $Q_{M^A R}$ 的逐点报告，$A\ge1$ 固定，第一轮至少读遍
$$
                       Q_{MR}\setminus Q_{MR/1024}.
$$
其它位置可以不读，或按同样计划给出。允许另有任意预定精度的独立白报告，每点附加总精度至多 $C/\chi_R$。在两端也可用较高的 $M^A/\chi_R$，即 $Q_{MR/1024}$ 内与 $Q_{MR}^c$。支撑及附加精度事前给定，附加精度不使用随机高度。各格盒取最大范数，格长取整。第一种范围的下界对数幂允许随所用的矩阶和误差幂增大。

在同一份报告中取四张子表。$\mathcal Y$ 是给定表，$\mathcal Y^0$ 是它删去 $Q_{MR}$ 外任意预定部分后的表。$\mathcal E$ 是尚未读出的内区 $Q_{MR/1024}$ 报告，可以包含第一轮在此处的全部读数，也可重复读取，仍受上述总精度界。写
$$
 \begin{aligned}
     A_{\mathcal D}
        &=S_{\mathcal D}(\mathcal Y,\mathcal E)-S_{\mathcal D}(\mathcal Y)\\
        &\qquad -S_{\mathcal D}(\mathcal Y^0,\mathcal E)
                                      +S_{\mathcal D}(\mathcal Y^0).
 \end{aligned}
$$
得分对实际逐点信号同时作[中心格差运动](lattice.md)，即 $X_i\mapsto X_i+t\mathcal D X_i$，$\mathcal D=v_i\cdot\nabla_R+c_i$，$X_i=s_i/a_R$。$v,c$ 的上确界及按物理距离计算的 Lipschitz 常数至多 $M^A$，允许使用事前计划。系数在四表上必须相同。所有表共同保留公开计划，微分只对高斯输出坐标，不动计划。

## 增量和空间二阶梯度

对任意固定 $k\ge0$、$2\le p<\infty$ 及 $J>0$，
$$
  \boxed{\qquad
       \left\|\,\|D_Y^k A_{\mathcal D}\|_{\rm HS}\right\|_p
                            \le C_{A,k,p,J} M^{-J} .
       \qquad}                                                       \tag{1}
$$
范数包括计划平均。$k=0$ 包含整张内表同时加回的一次差，不用逐点累积。

特别取 $\mathcal E$ 为内区第一轮全表，记
$$
      T_{\mathcal H}(i)
       =\left.\partial_t E_t[X_i+t\mathcal D X_i\mid\mathcal H]\right|_0
$$
为给定报告值时的同步导数。则
$$
 \boxed{\qquad
     \left\|\,\|T_{\mathcal Y,\mathcal E}
                -T_{\mathcal Y^0,\mathcal E}\|_{\ell^2(Q_{MR/1024},dm)}
                              \right\|_p
                            \le C_{A,p,J} M^{-J}.
        \qquad}                                                      \tag{2}
$$
$dm=R^{-3}$。同样可对差取任意固定阶数据导数再用 Hilbert 范数。这里保留的是原格空间二阶和，不逐点损失 $R^{3/2}$。确实对 $\mathcal E$ 的第 $i$ 个标准报告坐标求导，得分的该方向导数就是 $a_R\sqrt{\lambda b(i/R)/\chi_R}$ 乘相应的 $T$，由高斯密度一次求导。该因子与 $R^{-3/2}$ 一致可比。另两项与 $\mathcal E$ 无关，故 (2) 由 (1) 直接给出。

## 真角之间只比较局部量

若 $\mathcal F$ 是当前报告，$P,Q$ 为两端真角，$I(P:Q\mid\mathcal F)\le\delta$，$V$ 是 $(P,\mathcal F)$ 的函数。则 $p\ge2$ 时
$$
       \|E[V\mid\mathcal F,Q]-E[V\mid\mathcal F]\|_p
                        \le C_p\|V\|_{2p}\delta^{1/(2p)} .           \tag{3}
$$
给定 $\mathcal F,Q$，把 $P$ 的条件分布与只给 $\mathcal F$ 时相比。对概率差用 Hölder，$p$ 次幂至多为两分布下的 $|V|^p$ 积分之和乘变差质量的 $p-1$ 次幂。对联合样本用 Cauchy，再用变差质量至多二及 Pinsker 的二次界即得 (3)。$Q$ 换成它和独立噪声生成的报告也可，或互换两端。计划始终算入 $\mathcal F$。

以物理坐标记格点。取 $\rho$ 在 $Q_{M/32}$ 等于一，支在 $Q_{M/16}$，Lipschitz 常数至多 $C/M$。分运动为
$$
       \mathcal D_{\rm 内}=\rho\mathcal D,\qquad
       \mathcal D_{\rm 外}=(1-\rho)\mathcal D .
$$
取 $h=M^{-B}$，$B>0$ 足够大。由[只平滑被微分信号 (1)](shrink.md)，四表上两种得分都可在任一预定 $M^{-J_1}$ 的 $L^p$ 误差内写为 $E[H_h\mid\text{本表}]$，且 $\|H_h\|_{2p}\le C M^{C_B}$。全局算子上界只付 $M$ 的幂，包括重复报告并在两端增大精度。$B$ 依 $A,p,J_1$ 选，不依 $R$。在两种参数范围内，$h+1/R=o(M)$ 足够保证格差所用的位置余量。

* 内运动先比较有、无远记录。$\mathcal E$ 暂时给定或暂时不给都可。两表中的 $H_h$ 是同一个量，只用 $Q_{MR/8}$ 中真角和小表即可计算。确实在运动支撑上，知道真角和相应读数就知道噪声。用[同一张计划的分隔 (1)](height.md#结论)，内端半径取 $MR/8$，外端半径 $MR/2$，小表已含所需的整个中间壳。远记录是外端的私有处理，故 (3) 给任意预定小量。
* 外运动先比较有、无 $\mathcal E$。远记录暂时删去或保留都可。此时 $H_h$ 在加读前后相同，只用不含 $\mathcal E$ 的表和 $Q_{MR/64}$ 外真角。用同一分隔，内端半径取 $MR/512$，外端半径取 $MR/128$。壳仍全部已读，再用 (3) 即可。

每次使用的分隔幂都能在确定 $B$ 后再选，两端的额外高精度读数均由各自真角私有生成。因子八及五百一十二取整造成的误差可直接由上述支撑间隙吸收。这证明 (1) 的标量版本。最后用[标量比较的插值 (3)](shrink.md#从标量比较保留任意固定阶)，先取足够高的标量误差幂即得所有固定阶。

在第一种范围可以取 $v$ 为常速度，$c=0$，直接用[整表平移 (1)](slide.md)得每项 $C_p M^{C_p}R^{-\beta}$。若 $M$ 为固定对数幂，这逐项已小于 $M$ 的任意负幂。对伸缩或转动，(1) 仍给同一运动的四项差，未给逐项原格幂降。这里要求已读中间壳，故不能把空表开始的任意顺序都当作本页的增读。
