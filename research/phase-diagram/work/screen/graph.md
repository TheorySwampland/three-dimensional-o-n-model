# 三、四分量加任意固定被动场时的活动相界

**研究证明候选，待复核。** 三维最近邻，$N=3,4$，用[活动平面](../track/cut.md)参数
$$
        \gamma\ge\kappa>0,\qquad u,h\ge0 .
$$
$P=(X,Y)$ 的点积键强为 $\gamma$，余块 $Q$ 的键强为 $\kappa$，单点为 $u|P|^2+hZ$，$Z$ 为余块第一轴。记 $S$ 为活动场零时偶周期 $X$ 磁化率的上确界，$\mathcal M$ 为体压强对活动场 $tX$ 在零的右导数。则
$$
 \boxed{\begin{aligned}
   A_h(\kappa,u)
       &:=\inf\{\gamma\ge\kappa:\mathcal M(\gamma,\kappa,u,h)>0\}\\
       &=\min\{\gamma\ge\kappa:S(\gamma,\kappa,u,h)=\infty\}
                                               <\infty ,\\
   S=\infty &\ \Longleftrightarrow\ \gamma\ge A_h(\kappa,u),\\
   \mathcal M>0&\ \Longleftrightarrow\
       \gamma>A_h(\kappa,u)\quad\text{或}\quad
       [\gamma=\kappa,\ \mathcal M(\kappa,\kappa,u,h)>0].
 \end{aligned}}                                                     \tag{1}
$$
当 $h>0,\ u=0$ 时 $A_h>\kappa$，故最后一式无等强端的例外。严格高于 $\kappa$ 的相界上活动磁化为零，平移不变 Gibbs 态唯一，偶周期活动磁化率沿全列趋于无穷。低于相界时全部 Gibbs 态唯一，并有[确定性边界的指数收敛](../track/all.md)。本页没有由平移不变态唯一推出任意临界 Gibbs 态唯一。

## 沿各参数的严格性

任一基点发散，等价于沿以下任意一种方向作每个充分小正改动即有活动自发磁化。

* 增大 $\gamma$。
* 增大 $u$。
* 减小 $\kappa$。
* 在 $h>0$ 时减小 $h$。

$h=0$ 的前三个断言见[零被动场阈值](../track/boundary.md)。设 $h>0$ 且 $S=\infty$。固定任意 $s>0$，取 $J=\gamma+s/2$。周期活动角二点随活动键不减，故 $(J,\kappa,u,h)$ 仍发散且 $J>\kappa$。由[单点势开段反证](orbit.md)，每个 $v>u$ 都有 $\mathcal M(J,\kappa,v,h)>0$。再由[活动键与单点势比较](../stream/graph.md#不再需要预留场深度)，取 $v-u$ 足够小，得 $\mathcal M(\gamma+s,\kappa,u,h)>0$。从活动增键移至后两种易面方向用同一个双侧比较，允许原基点在 $\gamma=\kappa$。若要减小被动场，有限周期上有
$$
        -\partial_h E[P_x\cdot P_y]\ge c h\,\partial_u E[P_x\cdot P_y]
$$
由[真实响应](../stream/cone.md#真响应)中被动单点的证明。故减场 $s$ 可以支付 $\frac c2[h^2-(h-s)^2]$ 的单点势。沿严格易面以[周期局部平方](../track/phase.md#周期极限)传递。唯一不满足严格易面的基点 $\gamma=\kappa,\ u=0,\ h>0$ 自身可和，因共同转动给 $S_L=E Z_0/h\le1/h$。可和基点有[可和邻域](../track/cut.md)，故反向亦成立。

上述每个方向在其允许范围内都有不减的磁化和不减的各周期活动磁化率。两块表序和角序直接给周期二点比较，以及给 $tX$ 时的 $X$ 一点比较，积分再取体压强右导数即得。可和处 $\mathcal M=0$ 用最强轴场的虚根上盖。因此活动发散区是有序区向左的闭包，内端磁化为零用[严格易面连续性](../track/phase.md)。这证明 (1) 的阈值关系，尚须说明有限性。

## 两端有实余量

在 $\kappa,u,h$ 的任意固定紧范围，充分大 $\gamma$ 上有统一活动有序。事实上在偶周期每点压强中限制所有自旋在一枚绕 $X$ 的固定小球冠内，再与活动键为零的压强比较。由凸性，$\gamma$ 处每点的三条正向活动键点积均值之和至少为 $3(1-\epsilon)-C_\epsilon/\gamma$，球冠可按 $\epsilon$ 先固定。故 $E|P_0|^2\ge1-\epsilon-C_\epsilon/\gamma$。非零模[红外界](../stream/transfer.md#用局部平方读出体磁化)的总费用至多 $C/\gamma$，常数不读单点权，因活动平移的平方配方只使用活动键。周期整体平均的模平方有正底，先送周期再用体压强割线或固定盒平方给 $\mathcal M>0$。

反之在 $\gamma,\kappa,u$ 有上界时，充分大 $h$ 一致可和。单点给定其余全部自旋，相对仅有 $hZ$ 的先验密度比在固定上下界之间，故 $E[|P_i|^2\mid s_{i^c}]\le C/h$，由一维球面坐标积分或单点 Ward。给定 $|X|$ 和其它分量，第一色号的开边率至多 $2\gamma |X_i X_j|$。对自避路逐个内部点使用上述单点估计，长 $l$ 路全开概率至多 $(2\gamma)^l(C/h)^{l-1}$。路径数至多 $6^l$，求和即得。

所以在固定 $\gamma,\kappa,u$ 时，非负被动场上的发散集为空或为 $[0,H]$，$H<\infty$。若 $H>0$，则 $0\le h<H$ 均有序，$h=H$ 无序，后一句由严格易面连续性。若只有零场发散，严格易面时一定零磁化，否则按连续性有正长度余量。等强零势端则仍允许各向同性自发磁化非零。

## 相界上的定量比较

两键取正紧段，$u,h$ 取非负紧段。由上述统一有限性，[双侧斜率](../stream/graph.md#相界)与[场方向的幂界](../stream/quartic.md)可以用于整个所取紧范围。特别对 $h_2\ge h_1$，
$$
 \begin{aligned}
      A_{h_2}(\kappa,u)-A_{h_1}(\kappa,u)
         &\le C x^{1/4}\log^{3/4}(e/x),\quad x=h_2-h_1\in(0,1],\\
      A_{h_2}(\kappa,u)&\ge
          A_{h_1}(\kappa,u)+c(h_2^2-h_1^2)
                    \qquad\text{若 } A_{h_1}(\kappa,u)>\kappa .
 \end{aligned}                                                       \tag{2}
$$
后一式沿减场回到 $h_1$ 时同时减少活动键，利用上面的单点支付及[真活动键总响应](../stream/graph.md#不再需要预留场深度)。若将碰到 $\kappa$，在碰到之前活动有序已经传到了 $\gamma<A_{h_1}$，矛盾。分段即可。$u=0$ 时第二行在 $h_1>0$ 总成立，送至零亦成立。在严格易面差或场强有固定正底时，第一行可换成 $C x$。

对原各向同性集合，所得到的是
$$
                 \mathcal D_N=\{\kappa:A_0(\kappa,0)=\kappa\}.
$$
相界关于活动和被动两键的响应比较没有判定 $A_0(\kappa,0)-\kappa$ 离开零的方向。在接触集内，除非另有 $A_h-\kappa=O(h)$ 等信息，仍不能判定各向同性自发磁化为正。
