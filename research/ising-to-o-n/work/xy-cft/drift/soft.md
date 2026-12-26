# 任意路径筛选下的时间杀死与剩余图

**研究推导，待复核。** 先取有限无自环零场铁磁 XY 图。沿用[根闭迹衰减](../../non-gaussianity/interior/damping.md)，仅把状态换为平方半径 $q=p^2$。边强为 $p_iJ_{ij}p_j$，每枚外腿另乘所在点的 $p_i$。记 $\Pi^q$ 为指定配对的一组普通开迹 $\Gamma$ 的联合测度，$T=T(\Gamma)$ 为其逐点消耗的总**实际时间**，$0\le T_i\le q_i$。一条 $x\to y$ 普通桥用 $\Pi^q_{xy}$，质量 $F^q_{xy}=p_xp_yG^{pJp}_{xy}$。特别 $F^q_{xx}=q_x$。

## 先取路径或先取环境

给定 $V_i\ge0$，以 $V_i q_i$ 为速率在 $i$ 取普通根闭迹 $\sigma$，状态减去 $T(\sigma)$。记所得 Markov 过程为 $q(t)$，$\mathbb E_q$ 表其初态为 $q$。任意非负可测 $B$ 有恒等式
$$
\boxed{\quad
 \mathbb E_q\!\int B(\Gamma,q(t))\,d\Pi^{q(t)}(\Gamma)
 =\int e^{-t V\cdot T}
       \mathbb E_{q-T} B(\Gamma,T+q(t))\, d\Pi^q(\Gamma) .
 \quad}                                                            \tag{1}
$$
所以按任意路径筛选偏置环境，等价于先按实际时间衰减来取路径，再从整条路径的余图启动根闭迹过程，最后把该路径的消耗加回。即便所取事件的未归一权重很小，(1) 也不损失与该权重有关的常数。

证明时先取有界可测函数。对 $b(\Gamma,r)$ 写
$$
      P b(q)=\int b(\Gamma,q-T)\,d\Pi^q .
$$
记 $\mathcal A$ 为根闭迹过程的生成元。其正项在 $i$ 的积分为 $V_i\int P b(q-T(\sigma))\,d\Pi^q_{ii}(\sigma)$。按[实际时间的共同密度](../../os/vector/suffix.md#时间密度)交换 $\Gamma,\sigma$，它等于
$$
    \int V_i\int b(\Gamma,q-T-T(\sigma))
                  \,d\Pi_{ii}^{q-T}(\sigma)\,d\Pi^q(\Gamma).
$$
负项在 $i$ 是 $-V_i q_i P b(q)$。于是
$$
             \mathcal A P b
                  =P\big[(\mathcal A_r - V\cdot T)b\big].
$$
其中 $\mathcal A_r$ 仅作用在余量 $r$。有限图生成元和 $V\cdot T$ 都有界，且后两算子交换。按级数取指数，令 $b(\Gamma,r)=B(\Gamma,T+r)$ 即得 (1)。一般非负函数用截断。

## 偏置后的逐点损失

现在图为三维最近邻临界自由 XY 的任意有限子图，允许逐边任意削弱，$0\le q\le1$。全格自由二点用 $G$，真二荷二点为 $K(x)=\langle z_0^2\bar z_x^2\rangle$。取整数 $R\ge3$，令
$$
             \lambda_R=\log^2 R/R,\qquad 0\le V_i\le\lambda_R.
$$
有与图、$V,q$ 无关的 $\delta>0$ 使每个非负路径读数 $A$ 都满足
$$
\boxed{\quad
 \mathbb E_q\!\left[(q_w-q_w(1))\int A\,d\Pi^{q(1)}\right]
 \le C R^{-\delta}\,
     \mathbb E_q\!\int A\,d\Pi^{q(1)}\qquad(\text{任意 }w).
 \quad}                                                            \tag{2}
$$
亦可把 $w$ 换成一个由路径决定的位置。特别地，读数可同时指定桥的端点、局部访问次序、若干时间标记和盒内限制。

事实上，由 (1) 只需对任意初态 $r$ 估计 $\mathbb E_r[r_w-q_w(1)]$。按[衰减恒等式 (3)](../../non-gaussianity/interior/damping.md#二点和一访)，它等于
$$
    \int(1-e^{-V\cdot T(\sigma)})\,d\Pi^r_{ww}(\sigma).
$$
任意点 $u$ 的访问质量至多为 $K(u-w)$，用[普通访问](../../switch/visit/ordinary.md)及 Ginibre。若根闭迹出 $w+Q_R$，取盒面并界。否则用 $T_u\le\mathbf1_{\{u\text{ 被访问}\}}$。得到上界
$$
       \lambda_R \sum_{u\in Q_R} K(u)
                      + \sum_{u\in \partial Q_R} K(u) .
$$
由[全方向幂降 (1)](cone.md)及红外界有 $K(u)\lesssim (1+|u|)^{-2-\epsilon}$，可取 $0<\epsilon<1$。故上式为 $O(R^{-\epsilon}\log^2 R)$，证毕。由同一证明，在给定路径后任取至多 $R^{\delta/2}$ 个点，它们处的总平方半径损失的偏置均值至多为 $O(R^{-\delta/2})$。

## 穿过厚带

设 $q=1$，度数和边强有固定上界，$V$ 在一条厚度 $l$ 的整格带上等于 $\lambda_R$。单条普通桥在路径筛选中一旦必须跨越该带，权重乘 $e^{-V\cdot T}$ 后的总质量至多为未衰减时的 $\exp(-c\lambda_R l)$ 倍。这里的筛选只读步列。

确实，给定步列后，点 $u$ 被访 $n\ge1$ 次的实际时间和 $s=T_u$，条件于其它所有点时间的密度正比于
$$
             s^{n-1} Z(J^{\sqrt{1-T}}),\qquad 0<s<1 .
$$
改变单点 $s$，配分函数的最大最小比至多 $\exp(2\sum_v J_{uv})$。所以条件于其余各点时间后，$s\ge1/2$ 的概率仍有固定正下界。取带内步列经过的至少 $l$ 个不同点，逐点条件化积分，即得所述界。$l\ge\eta R$ 时它比 $R$ 的任意负幂还小。
