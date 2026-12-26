# 四份加权记录的方向次序与累计位移

**研究推导，待复核。** 在[四份记录](split.md)之间，两次转动分别给一种条件随机序。用对数比坐标可以直接把亲和衰减换成两张符号图的重叠和下界。即使只计根附近小片区域以外的项，该下界仍然成立。

## 四个转动公式

沿用[实轴图](cross.md#实场)，固定第一层记录 $x_A$ 和根 $a=(i,j)$，$m_a>0$。以下 $\mathbb E$ 表给定 $x_A$ 后按最优场倾斜的绝对坐标平均。第一组顶点 $r$ 包括原点、中央和叶，单位角分量写作 $x_r,y_r$，即实际坐标除以相应的平面模长。第二组顶点 $r$ 只含原点，令
$$
        t_r=T_r/\sqrt{T_r^2+C_r^2},\qquad
        c_r=C_r/\sqrt{T_r^2+C_r^2}.
$$
本页小写 $c_r$ 不表示角耦合。取方向坐标
$$
    u_r=\log(x_r^2/y_r^2),\qquad w_r=\log(t_r^2/c_r^2).
$$
第二组保留 $T,C$ 两轴外的绝对坐标，连同 $x_A$ 就确定全部模长。记 $\rho_{P_i,Q_r}$ 为给定所有绝对坐标后 $P_i,Q_r$ 两个符号的乘积均值，在本页中均取同一张符号图的两个顶点。辅助顶点上的 $X,Y$ 也按上述实轴取符号。

对第一组顶点置
$$
 \begin{aligned}
     A_a(r)&=2\frac{|Y_i T_j|}{|x_r y_r|}
                  \rho_{Y_i,Y_r}\rho_{T_j,X_r},\\
     A'_a(r)&=2\sum_{kl}h_{kl}\frac{|Y_i X_k C_j C_l|}{|x_r y_r|}
                  \rho_{Y_i,Y_r}\rho_{X_k,X_r}\rho_{C_j,C_l}.
 \end{aligned}
$$
对第二组顶点置
$$
 \begin{aligned}
     B_a(r)&=2\frac{|X_i C_j|}{|t_r c_r|}
                  \rho_{X_i,T_r}\rho_{C_j,C_r},\\
     B'_a(r)&=2\sum_{kl}h_{kl}\frac{|Y_i Y_k C_j T_l|}{|t_r c_r|}
                  \rho_{Y_i,Y_k}\rho_{C_j,C_r}\rho_{T_l,T_r}.
 \end{aligned}
$$
它们逐项非负。对所读绝对坐标的光滑有界测试 $f$，先要求在每个对数坐标的两端都已截平，则
$$
 \begin{aligned}
     \mathbb E[(M_a-U_a)f]&=\sum_r\mathbb E[A_a(r)\partial_{u_r}f],
    &\mathbb E[(V_a-W_a)f]&=\sum_r\mathbb E[A'_a(r)\partial_{u_r}f],\\
     \mathbb E[(M_a-V_a)f]&=\sum_r\mathbb E[B_a(r)\partial_{w_r}f],
    &\mathbb E[(U_a-W_a)f]&=\sum_r\mathbb E[B'_a(r)\partial_{w_r}f].
 \end{aligned}                                                       \tag{1}
$$
事实上对 $Y_i T_j f$ 用第一组转动时，$\dot u_r=-2/(x_r y_r)$，故命中 $f$ 的项移到右边，按三个独立符号图取条件平均恰给 $A_a$。对 $\sum h_{kl} Y_i X_k C_j C_l f$ 用同一转动给 $A'_a$。第二组 $\dot w_r=-2/(t_r c_r)$，对 $X_i C_j f$ 及 $\sum h_{kl}Y_iY_k C_j T_l f$ 分别转动即得末两式。其余项按[四种读数 (2)](cross.md#四种条件读数)合并。允许再乘任意不涉及正在转动的一组方向的有界函数。

因而第一行的左侧对逐个 $u$ 不减的测试非负，第二行对逐个 $w$ 不减的测试非负。对一般有界连续的这类测试先截断各坐标再光滑逼近，保持单调，左侧收敛即可。这给出了给定另一组全部记录时的随机序。用导数从零到一递增的截平近似逼近单坐标函数 $u_r$ 或 $w_r$，由左侧可积和右侧非负性，得到
$$
   \mathbb E A_a(r)=\mathbb E A'_a(r)
                       =\mathbb E[(M_a-U_a)u_r],
   \qquad
   \mathbb E B_a(r)=\mathbb E B'_a(r)
                       =\mathbb E[(M_a-V_a)w_r].                    \tag{2}
$$
两对均值相同还用了[交叉的边缘恒等式](split.md#四份记录)。固定图及给定的 $x_A$ 上，所有耦合有界，四个读数有界，各对数在角 Haar 律下可积，故这里的极限成立。

## 方向位移控制相对熵

记
$$
     J_a(x_A)=\frac1{m_a}
                \left(\sum_r\mathbb E A_a(r)+\sum_r\mathbb E B_a(r)\right).
$$
对 $P=P_M,Q=P_W$ 或 $P=P_U,Q=P_V$，写 $P^a,Q^a$ 为给定 $(a,x_A)$ 的两份律。存在只依赖格点度数和 $N$ 的常数 $C$ 使
$$
       D(P^a\Vert Q^a)+D(Q^a\Vert P^a)\le C J_a(x_A).              \tag{3}
$$

确实，四个非负读数在开方向区间内严格正。方向固定后所有正耦合的符号图连通关系不依赖方向；$m_a>0$ 及[同均值](cross.md#四种条件读数)排除恒零。对数似然比为 $f=\log(M_a/W_a)$ 或 $f=\log(U_a/V_a)$。所有 $u_r,w_r$ 单坐标偏导的绝对值至多 $C$，无须支链的强耦合上界。因为 $|\partial_{u_r}\log|x_r||,|\partial_{u_r}\log|y_r||$ 至多 $1/2$，第二组同样，固定 $x_A$ 后 $h$ 不变。每处只改有界多条符号边，其 $\tanh$ 权对数导数至多为相应键强对数导数的绝对值。高温分子分母均是非负权和，每个单项式每边至多一次，故对每份相关都有该上界。无关的恒零项可删。每个读数是至多三份相关的乘积的非负加权和，同一偏导界仍成立。

第一对用 $M-W=(M-U)+(U-W)$，第二对用 $U-V=(U-M)+(M-V)$。在 (1) 中取上述 $f$，再用 (2) 和偏导界，除以 $m_a$ 即得 (3)。可先把每个对数坐标截平，截平函数的导数在 $[0,1]$ 内，并减去所有方向坐标为零时的 $f$ 值。该值只依赖不参与转动的资料，在两律中边缘相同，减去后测试由 $C(\sum|u_r|+\sum|w_r|)$ 支配。以此取极限也给未截断的对称相对熵，因为给定这些资料时两律已各自归一。

## 必要的方向位移

按[小熵序列](split.md#小熵序列的必要条件)取体极限及其后的参数序列，特别有
$p_*\ge c d_*^\kappa$，$0<\kappa<e<e_*$。令 $L=\log(1/d_*)$。则
$$
 \boxed{\qquad
    \liminf_n\frac1{np}\mathbb E_\nu
                  \sum_a m_a^2 J_a(x_A)
                      \ \ge\ c_{N}(e-\kappa)L-O(1).
         \qquad}                                                    \tag{4}
$$
事实上把 (3) 按共同的 $(a,x_A)$ 边缘积分。相对熵至少为负二倍对数亲和度，这是 Jensen 不等式。因此由[亲和上界 (1)](split.md#四份记录)及四次谐波体压强即得 (4)。这里没有对叶时刻的额外限制。每个根和每个位置的位移还有[开路的去重访问表示](range.md#逐点公式)，从而 (4) 左侧删掉任意 $o(L)$ 个位置最多损失 $o(L)$。
