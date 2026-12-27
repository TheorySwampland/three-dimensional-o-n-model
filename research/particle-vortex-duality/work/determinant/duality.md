# 两个有序模型的真实大荷和长波流

**研究定理，推导待复核。** 在固定有序温度的三维余弦 XY 和有正定标单位荷平台的原齐次 GG 之间，给出一项有序侧的对应。使用每个模型自己的**真实单点振幅**和同一个整数荷单位。先取大荷，再取更长的观测尺度。所比较的是未归一正测度的大偏差、实窗压强及其倾斜。没有将有限间隔的核或临界标度极限等同。

## 两侧的单位

* **XY。** 固定格距一，三维最近邻余弦，零场自由耗尽，最大磁化 $m_\beta>0$。取整数角角色 $e^{in\theta_x}$，以正边界态的单点期望 $a_n^{\rm X}$ 为振幅，亦为[二点远距平台的平方根](island.md#固定有序温度的真实大荷振幅)。$X$ 是实际 Fourier 整数净流，以净出量为正。使用[有接触项的扭转字典](../lattice/cosine.md)，保留了重叠测试。记 $\sigma_{\rm X}=\rho_\beta$ 为[自旋刚度](xy.md#方向和二次系数)。
* **GG。** 取[原处方及单侧真空](packet.md#结论)，$\epsilon=d5^{-N}$，$t_N\to t$ 为物理质量平方平移。$X=J_N$ 是真实磁通 $*F_{\rm gauge}/(2\pi)$，整数外荷只改最细面整数的散度。用[逐点乘子](absolute.md#结论) $\mathcal Z_{n,N}$ 和相应的单点振幅 $A_{n,N}$。要求 $\liminf_N A_{1,N}>0$。令 $\sigma_{\rm G}=e^2 w_{t+}/(4\pi^2)$，$w_{t+}$ 是物理质量 $t$ **右侧**真空的 Maxwell 留数。

两份刚度都严格正。GG 条件在 $a_1(t\pm)>0$ 的连续有序端点实现列上成立，例如全部充分大的固定 $t$。即使真空从左侧实现，长波大偏差用的仍是[连续恒源 Hessian](../guard/equality.md#结论)给出的 $w_{t+}$。这里没有假定它和左侧留数相同。

取有限个互异点 $z_i$，整数 $n_i=n_i(L)$，$n_i/L^2\to b_i\ne0$。先要求每张表中性，$\sum_i n_i=0$。置
$$
      \lambda=\frac{\sigma_{\rm X}}{\sigma_{\rm G}},\qquad
      T_{\rm X}=T,\quad T_{\rm G}=\lambda T,\quad
      s=L^3/T .
$$
在模型 $a\in\{\mathrm X,\mathrm G\}$ 上，单个 $n_i$ 只放一处，物理坐标满足 $x_i/(L T_a)\to z_i$。用各自正向边的真实线积分，令
$$
    V_a(F)=\frac1{T_a L^3}\,
                      X(F(\,\cdot\,/(L T_a))).
$$
以 $[q;\cdot]$ 表[XY 的带荷正测度](flow.md#结论)，$z_N(q)$ 表 GG 的裸配分比。定义有限测度
$$
 \begin{aligned}
      \Xi^{\rm X}&=\frac{[q;\ V_{\rm X}\in\cdot\ ]}
                                     {\prod_i a_{n_i}^{\rm X}},\\
      \Xi^{\rm G}&=
        z_N(q)\left(\prod_i\frac{\mathcal Z_{n_i,N}}{A_{n_i,N}}\right)
                                  \operatorname{Law}_{q}(V_{\rm G}).
 \end{aligned}                                                       \tag{1}
$$
两边先各取热力学极限。固定 $T$，自旋侧送 $L\to\infty$，规范侧送 $N,L\to\infty$，二者相对速度任意。最后才送 $T\to\infty$。

## 对应

令
$$
    \rho=\sum_i b_i\delta_{z_i},\qquad
    U(y)=\sum_i\frac{b_i(y-z_i)}{4\pi|y-z_i|^3},\qquad
    P_\rho=\sum_{i<j}\frac{b_i b_j}{4\pi|z_i-z_j|}.
$$
在强缓增分布空间，定义
$$
     I(v)=\frac1{\sigma_{\rm X}}
                  \left(P_\rho+\tfrac12\|v-U\|_2^2\right)
        \quad (v-U\in L^2,\ \operatorname{div}v=\rho),
$$
其余为无穷。两侧 $a$ 均有相同的公式
$$
 \boxed{\begin{aligned}
       \lim^a s^{-1}\log\int e^{s v(F)}\,d\Xi^a
            &=U(F)+\tfrac12\sigma_{\rm X}\|P_{\rm tr}F\|_2^2
                                             -P_\rho/\sigma_{\rm X},\\
       \limsup^a s^{-1}\log\Xi^a(K)&\le-\inf_K I,\\
       \liminf^a s^{-1}\log\Xi^a(O)&\ge-\inf_O I .
 \end{aligned}}                                                      \tag{2}
$$
$F$ 为任意实 Schwartz 一形式，$K$ 闭，$O$ 开，$P_{\rm tr}$ 为无散正交投影。上、下极限按 (1) 以后的内外次序取。两份倾斜并按本身质量归一后有同一好率
$$
        \frac{1}{2\sigma_{\rm X}}\|v-U-\sigma_{\rm X}P_{\rm tr}F\|_2^2
$$
及同一唯一指数集中场 $U+\sigma_{\rm X}P_{\rm tr}F$。特别 $F=0$ 保留**实际单点振幅**归一后的完整交叉项。

**证明。** 在 XY 侧，由[真实振幅 (4)](island.md#固定有序温度的真实大荷振幅)，每个固定 $T$ 有
$$
             -\sum_i\log a_{n_i}^{\rm X}
                       =L^3\sum_i\psi_\beta(b_i)+o(L^3).
$$
故[有序大荷的二次极限](goldstone.md#真实净流)中使用的指数乘子可换成 (1) 的真实振幅倒数，误差除以 $s$ 在内极限消失。按该页 (1)–(2) 即得 (2) 的 XY 部分。

在 GG 侧，由[开孔与真实壳交换 (1)](../wallfield/join.md#结论)及[大荷振幅 (5)](isolated.md#单簇大荷)，每个固定 $T$ 有
$$
             -\sum_i\log A_{n_i,N}
                        =L^3\sum_i\Psi_t(b_i)+o(L^3).
$$
由[绝对大荷及真磁通](absolute.md#结论)，暂用速度 $s_{\rm G}=L^3/T_{\rm G}$，把第一重坐标场 $V$ 改写成 $v(y)=T_{\rm G}^2 V(T_{\rm G}y)$。固定 $T_{\rm G}$ 时 (1) 的费用为
$$
        T_{\rm G}\left[
           \mathcal E_{\rho^{T_{\rm G}},t}(V)-\sum_i\Psi_t(b_i)\right],
               \qquad \rho^\tau=\sum_i b_i\delta_{\tau z_i}.
$$
按[单团交叉费用 (1)–(2)](interaction.md#结论)及[逐点费用的读法](interaction.md#逐点费用的读法)，该费用有等紧变分极限 $(P_\rho+\|v-U\|_2^2/2)/\sigma_{\rm G}$，亦可用[多点正留数公式](../dilution/residue.md#结论)和[径向常数换算 (1)](amplitude.md#单荷常数与壳费用)。
改用速度 $s=\lambda s_{\rm G}$，即将费用除以 $\lambda$，恰为 $I$。固定实倾斜相应在原速度取 $\lambda F$。这些变分极限均允许固定倾斜，故开集用恢复场、闭集用共同紧性，压强取极值，得到 (2)。实偏置的集合结论也可直接在每个固定 $T$ 先作倾斜。若使用一般正长度比 $\lambda'$，同一计算会留下 $\lambda'\sigma_{\rm G}$。取一枚非零无散实测试，即知两份归一压强吻合所需的长度比唯一。

在规范侧也可每个固定整数表先取[有序的连续端点](../match/phase.md#点荷的有序判据)，再送 $L$，振幅换成 $a_{n_i}(t\pm)$。沿该实现列先固定 $L$ 再去格距，以连续分离读数和真平台收敛选取对角列，结论不变。

## 给定整体角后的非中性实验

(2) 对任意整数表仍成立，条件是两边同时采用以下零整体角的读法。此时允许 $\sum_i b_i\ne0$，也允许宏观中性而 $\sum_i n_i$ 每次不为零。无选相的旋转不变态中非中性角矩为零，此处另行给出的是正的选相实验。

* GG 侧使用[单独一簇的正测度](isolated.md#固定层的操作)，即 (1) 的分子改为 $\mathcal A_N(q)\operatorname{Law}_{N,q,\infty}(V_{\rm G})$。这是在每个固定层将补偿荷送到无穷远后的极限。分母仍是 $\prod_i A_{n_i,N}$。由[单簇大荷式 (4)](isolated.md#单簇大荷)，上述固定 $T$ 的绝对费用不变。非中性的远处代价按[互离团 (2)](interaction.md#结论)即得，未在有限周期图上放非中性源。
* XY 侧将角词和扭转乘子在角零的正边界态中求期望。具体对有限边表上的有界函数 $H$，
    $$
      [q;H]^+
          =\mathbb E^+\!\left[e^{i\sum q(x)\theta_x}\,T H\right],
    $$
    $T H$ 为[有限格角积分的逆式 (2)](../lattice/cosine.md#局部可观测量的双向变换)。这里 $T H$ 的 $T$ 只表示该逆式。分母仍为各自振幅之积。

说明后一个实验确为正律且有相应固定 $T$ 大偏差。取 $l=\sum_x q(x)$。在每一份固定格表上，由[中性矩的正边界表示与混合](../../../ising-to-o-n/work/continuity/state.md#平移不变-gibbs-态)，
$$
           [q;H]^+
               =\lim_{|y|\to\infty}
                        \frac{[q-l\delta_y;H]}{a_l^{\rm X}}.        \tag{3}
$$
$T H$ 是局部有界中性角词的连续极限。右边非负于 $H\ge0$，对有限边的总质量尾控制来自[真实角积分的指数界 (5)](flow.md#局部压强上界)，每次先固定 $l$。故给出相容的正测度。其总质量严格正。确实取任一固定站 $o$，写 $q-l\delta_y=(q-l\delta_o)+l(\delta_o-\delta_y)$。由[定向数的内积 (2)](../thermal/character.md#保留全部约束作内积)，和表的裸角期望至少是两份角期望各自平方的乘积。前一份固定中性表在任一能容纳连路的有限自由盒已严格正，按[增边序 (1)](../thermal/character.md#保留单个扇区增边)传给全格。后一份有正平台。

对每个固定 $T$，在 (3) 选 $|y|/L\to\infty$ 使所需的有限批读数以任意给定精度传给选相表。按[远距簇 (1)](island.md#场和配分)对两簇应用，投影到原点表所在的簇。另一簇的最小值为 $\psi_\beta(-\sum b_i)$，即使 $l/L^2\to0$ 也成立。除以 $a_l^{\rm X}$ 按[振幅极限](island.md#固定有序温度的真实大荷振幅)恰好消去该值，若 $l$ 有界则直接用其有限正值。故固定 $T$ 时原簇的未归一率仍为 $\int A(v)$，散度按给定表。

更明确地，有限批坐标的开下界可先取开集内部的闭球，再按 (3) 将有限位置的球质量取到不超过选相开集质量加 $e^{-L^4}$，应用远表球内开下界。紧支指数矩可直接选相对误差趋零。相应闭上界和指数紧性只需把[远窗估计](flow.md#局部压强上界)通过 (3) 传递，$L^{-3}\log a_l^{\rm X}$ 有共同界。也可直接在选相角积分逐边取模得到该页 (5)。这样按[强拓扑与实倾斜](../failure/tail.md#从有限坐标到好率)完成传递，步骤和[规范侧反荷极限](isolated.md#单簇大荷)相同。最后用[允许非中性的二次极限 (1)](goldstone.md#结论)，即得两侧选相版 (2)。
