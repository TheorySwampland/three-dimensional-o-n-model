# 有序侧任意带号源的流律与裸配分比

**研究定理，推导待复核。** 比较有序原格 XY 与正 Maxwell 留数的齐次 GG。这里每份实际实验可以使用面积阶数目的正负单位荷，无须限制同一团内的密度。除了[单点振幅归一](duality.md)以外，还可以完全用中性实际配分的比值读出同一 Coulomb 交叉项。后者不要求规范侧有单极平台。

## 两份实际归一律

在 XY 取三维最近邻余弦，固定格距一，固定逆温度 $\beta$，最大磁化 $m_\beta>0$，零场自由耗尽。$X$ 为[实际 Fourier 整数净流](flow.md#结论)。在 GG 取[原齐次模型](../localcost/limit.md#结论)，$\epsilon=d5^{-N}$，物理质量平方平移 $t_N\to t$，$X$ 为真实磁通 $*F_{\rm gauge}/(2\pi)$。每层先取任一无偏正方偶周期热力学聚点。令
$$
    \sigma_{\rm X}=\rho_\beta,\qquad
    \sigma_{\rm G}=\frac{e^2}{4\pi^2}w_{t+},\qquad
    \lambda=\frac{\sigma_{\rm X}}{\sigma_{\rm G}},\qquad
    T_{\rm X}=T,\qquad T_{\rm G}=\lambda T,\qquad s=L^3/T .
$$
自旋刚度按[三向恒源](xy.md#方向和二次系数)。假设 $w_{t+}>0$，取[右侧的留数](../guard/equality.md#结论)。下面 $a\in\{\mathrm X,\mathrm G\}$。用各自物理坐标 $x$，单位荷均为整数一。对有限整数格表 $q$ 置
$$
    \nu^a_{L,T}=L^{-2}\sum_x q(x)\,\delta_{x/(T_a L)},
    \qquad V_a(F)=\frac{1}{T_aL^3} X(F(\,\cdot\,/(T_aL))) .
$$
GG 记号中略去 $N$。$X$ 与一形式按每条边的线积分配对。两边均要求
$$
   \sum_x q(x)=0,\qquad \sum_x|q(x)|\le M L^2 ,
$$
且各归一坐标 $x/(T_a L)$ 在共同紧集中。设 $\nu^a_{L,T}$ 按[逐次弱星的读法](../localcost/critical.md#两边实验)都趋于 $\nu$，即每份连续窗 $f$ 满足
$$
      \lim_{T\to\infty}\limsup_{\rm in}
                        |\nu^a_{L,T}(f)-\nu(f)|=0.
$$
$\rm in$ 为热力学后固定 $T$ 的内极限，XY 送 $L\to\infty$，GG 送 $N,L\to\infty$ 任意联动。两侧的格表不需相同。令 $z_{\rm X}(q)=[q;1]$ 为实际角期望，$z_{\rm G}(q)=z_N(q)$ 为裸配分比。令 $\mathbb P^a_q$ 为带荷权除以自己的 $z_a(q)$ 后的 $V_a$ 概率。

写 $U_\nu=x/(4\pi|x|^3)*\nu$，$P_{\rm tr}$ 为无散正交投影，定义
$$
 \begin{aligned}
     I_\nu(v)&=\frac{\|v-U_\nu\|_2^2}{2\sigma_{\rm X}}
       &&(v-U_\nu\in L^2,\ \operatorname{div}v=\nu),\\
     \Lambda_\nu(F)&=U_\nu(F)
                         +\tfrac{\sigma_{\rm X}}2\|P_{\rm tr}F\|_2^2 .
 \end{aligned}
$$
其它场的费用为无穷。对两侧相同地有
$$
 \boxed{\begin{aligned}
     \lim s^{-1}\log\int e^{s v(F)}\,d\mathbb P^a_q(v)
                 &=\Lambda_\nu(F),\\
     \limsup s^{-1}\log\mathbb P^a_q(K)
                 &\le-\inf_K I_\nu,\\
     \liminf s^{-1}\log\mathbb P^a_q(O)
                 &\ge-\inf_O I_\nu .
 \end{aligned}}                                                     \tag{1}
$$
在强缓增分布空间取闭集 $K$ 和开集 $O$，$F$ 为实 Schwartz 一形式。所有极限按上述次序取。实窗倾斜后归一的好率为 $I_\nu(v)-v(F)+\Lambda_\nu(F)$。

**证明。** 固定 $T$，抽取任意共同内聚点 $\nu_T^a$。以 $\tau=T_a$，$s_a=L^3/\tau$，第一重坐标场写成 $V(y)=\tau^{-2}v(y/\tau)$。XY 由[真流费用 (1)](flow.md#结论)，在速度 $s_a$ 下费用为
$$
    \int A_\tau(v)-d_\tau(\nu_T^{\rm X}),\qquad
              \operatorname{div}v=\nu_T^{\rm X},
$$
其中 $A_\tau$ 为[自旋侧缩放](source.md#结论)。GG 由[整表的大偏差 (3)](../localcost/limit.md#结论)，归一后乘子完全消失。按[第一重坐标换算](decompose.md#回到第一重坐标)，在速度 $s_a$ 下费用为 $\mathcal G_{\tau,\nu_T^{\rm G}}$。当 $T\to\infty$ 时任意选择的内聚点都趋于 $\nu$。由[任意带号源的自旋极限 (1)](source.md#结论)及[规范极限 (1)](decompose.md#归一和结论)，两边以各自的速度都有等紧变分极限 $\|v-U_\nu\|_2^2/(2\sigma_a)$，散度为 $\nu$，也可减去任意固定实窗。换成 $s=(\tau/T)s_a$ 时费用除以 $\tau/T$，实倾斜在原速度使用 $(\tau/T)F$。即得共同的 $I_\nu$ 和 $\Lambda_\nu$。内极限若不唯一，可分别对实现上、下极限的列抽取聚点。闭集用共同紧性及变分下界，开集用恢复列，压强用倾斜极小值，故 (1) 成立。

## 实际中性配分的比值

采用[同一格表的复制](../localcost/balance.md#同一格表)。固定有限种类型 $i$，在每侧每次取样前为每种类型选一张格表，可以非中性。每张表在上述坐标和总变差条件下逐次弱星趋于 $\mu_i$，支撑在共同紧集 $K_i$ 的趋零邻域内。实验 $j$ 的表 $q_j$ 由这些类型的格表逐团照抄，每次出现 $k$ 允许正负号 $s_{jk}$、整格平移和格正交变换。所用等距映射在宏观坐标下逐次趋于 $M_{jk}$。同一实验的各 $M_{jk}K_{i(j,k)}$ 互离，出现次数固定，每份实验在格上精确中性。两侧共用上述极限数据。给定实权 $c_j$ 满足
$$
                  \sum_j c_j\,\#\{k:i(j,k)=i\}=0
                                           \qquad(\text{各 }i).
$$
计次数不加符号。置
$$
 \begin{aligned}
    \nu_{jk}&=s_{jk}(M_{jk})_\#\mu_{i(j,k)},\qquad
                            \nu_j=\sum_k \nu_{jk},\\
    P_j&=\sum_{k<l}\iint \frac{d\nu_{jk}(x)\,d\nu_{jl}(y)}
                                                {4\pi|x-y|},\\
    D&=\frac1{\sigma_{\rm X}}\sum_j c_j P_j,\qquad
    \Xi^a=\left(\prod_j z_a(q_j)^{c_j}\right)\mathbb P^a_{q_0}.
 \end{aligned}
$$
$0$ 是其中任选一份。所有实数幂都仅作用于正配分比。则
$$
 \boxed{\qquad
             \lim s^{-1}\sum_j c_j\log z_a(q_j)=-D .
       \qquad}                                                      \tag{2}
$$
相应地 (1) 中将 $\mathbb P_q^a$ 换为 $\Xi^a$，费用换为 $I_{\nu_0}+D$，实窗压强换为 $\Lambda_{\nu_0}-D$。若每份 $z_a(q_j)$ 都另加窗 $F_j$，则 (2) 右端另加 $\sum_j c_j\Lambda_{\nu_j}(F_j)$。格上的逐点乘子只要依赖 $|q(x)|$，便由次数条件在有限表精确相消。

**自旋侧。** 每个固定 $T$ 抽取各团内聚点，记为 $\nu_{jk,T}$，总表为 $\nu_{j,T}$。由[原格真流 (2)](flow.md#结论)，
$$
   \lim_{\rm in}-s_{\rm X}^{-1}\sum_j c_j\log z_{\rm X}(q_j)
         =\sum_j c_j\Big[d_T(\nu_{j,T})-\sum_k d_T(\nu_{jk,T})\Big].
$$
减项由次数条件总和为零，因 $A_T$ 有坐标置换及反射对称性。由[互离带号团 (1)](separate.md#结论)即得 (2)。支撑紧集在取 $T$ 充分大后可固定略加宽，保证每份实验中的分离。

**规范侧。** 仍记 $\tau=T_{\rm G}$。使用[裸配分的固定放大因子式 (2)](../localcost/ratio.md#规范侧)，这里只用到该式证明中小源假设以前的步骤。写 $C=e^2/(4\pi^2)$、$\ell=\eta(3/2)/\sqrt{4\pi}$、$U_j=U_{\nu_{j,T}}$、$U_{jk}=U_{\nu_{jk,T}}$。内聚点满足
$$
       \lim_{\rm in}-s_{\rm G}^{-1}\sum_j c_j\log z_{\rm G}(q_j)
          =\sum_j c_j\tau m_j+\frac{P_2}{2C}+\ell\tau P_{3/2} .     \tag{3}
$$
$m_j$ 为第一重坐标源 $(x\mapsto \tau x)_\#\nu_{j,T}$ 的[整表费用 (2)](../localcost/limit.md#结论)的最小值。$P_p$ 采用[空间差 (2)](../localcost/balance.md#配置)，即
$$
        P_p=\sum_j c_j\int\Big[|U_j|^p-\sum_k\chi_{jk}|U_{jk}|^p\Big].
$$
$\chi_{jk}$ 是按同一类型搬运的光滑切口，支撑在同份实验中互离，各在本团紧集旁恒一。以 $A_\tau,J_\tau,c_{\tau,\nu}$ 表[规范侧的费用](decompose.md#归一和结论)。按坐标换算，
$$
       \tau m_j=c_{\tau,\nu_{j,T}}
                  +\int [J_\tau(U_j)-\ell\tau|U_j|^{3/2}].
$$
保持括号整体。在每份这样的积分里减去
$$
             \sum_k\chi_{jk}[J_\tau(U_{jk})-\ell\tau|U_{jk}|^{3/2}].
$$
因[大密度余项](../localcost/measure.md#费用)和紧支切口，每一减项可积，即便单独的团不满足中性。按次数总和为零。此时三半次差与 (3) 抵消，平方差与 $J_\tau$ 合为 $A_\tau$。得到
$$
       \sum_j c_j\left\{c_{\tau,\nu_{j,T}}+
            \int\left[A_\tau(U_j)-\sum_k\chi_{jk}A_\tau(U_{jk})\right]\right\}.
$$
现在才能把各切口换成恒一。因为 $A_\tau(z)\le |z|^2/(2\sigma_{\rm G})$，每个 $(1-\chi_{jk})A_\tau(U_{jk})$ 单独可积，按类型相消。再以同一理由减去 $\sum_j c_j\sum_k c_{\tau,\nu_{jk,T}}$。所得正是[互离团交叉项](interaction.md#结论)的 $\sum_j c_j\mathcal D_{\tau,j}$。送 $T$ 得 $\sum_j c_jP_j/\sigma_{\rm G}$，再除以 $\lambda$ 得 (2)。以上没有把无穷大的 Coulomb 自能或三半次单团积分相减。

## 单位荷实现和一个数值

对任意给定的紧支模板 $\mu_i$，只要每份极限实验中性，且 $M_{jk}$ 的线性部分是格正交变换，就可在两边全部用**互异位置的单位荷**实现 (2)。这允许任一 $\mu_i$ 有原子。令 $B_{ji}=\sum_{k:i(j,k)=i}s_{jk}$，类型总荷向量 $b_i=\mu_i(\mathbb R^3)$ 满足 $B b=0$。按[整数核取整](../localcost/ratio.md#临界-xy-的相同相互作用)，取 $B l_L=0$ 的整数向量 $l_L=L^2 b+O(1)$。可对空类型另加坐标为零的方程。每侧固定 $T$，在宏观坐标以边长 $L^{-1/4}$ 的半开格分割支撑盒。各小格的 $L^2$ 倍净荷先取整，再把误差分配至有支撑的小格，使各类型总荷恰为 $l_L$。每格调整至多固定常数。只有 $O(L^{3/4})$ 个小格，故不改变弱极限和总变差界。每个小格有至少 $c_T L^{9/4}$ 个物理格位，足以在其中分开放置至多 $O(L^2)$ 个同号单位荷。平移用最近格向量。各团之间的正分离度保证这些复制不重合。若某 $\mu_i$ 为零而要求在此团保留任意多枚抵消荷，也可在支撑紧集旁放相邻位置正负对，总数仍取 $O(L^2)$。

例如中性主表的各团分别缩到 $x_i$，净荷为 $b_i$。每团另和一份反号副本组成参考表，使两份中心的宏观距离为 $r_i>0$。主表权一，参考表各权 $-1/2$，则
$$
        D=\frac1{4\pi\sigma_{\rm X}}
                     \left[\sum_{i<j}\frac{b_i b_j}{|x_i-x_j|}
                               +\sum_i\frac{b_i^2}{2r_i}\right].
$$
故参考距离取一仍有确定贡献。若再送全部 $r_i\to\infty$，仅余主表的交叉项。此最后一步是依次取极限。

## 用每团独立的选相期望

另给一种不用反号参考表的读法。GG 此处改用[单侧真空及单位荷平台条件](duality.md#两侧的单位)。不再要求总表中性。给定互离紧集 $K_i$ 及各自支撑的极限 $\mu_i$。以 $Q=\sum_i Q_i$ 表每次的表，要求每团 $Q_i$ 在各自 $T_aL$ 坐标下逐次趋于 $\mu_i$，仍用共同紧支、总变差有界和相同的 $L^2$ 归一。各团支撑位于 $K_i$ 的趋零邻域。对 GG 再要求每个固定 $T$ 只有固定有限枚点，内极限坐标互异，且各整数荷除以 $L^2$ 后有非零极限。点数可以随 $T$ 无界增长。令
$$
         Z^+_{\rm X}(Q)=[Q;1]^+,\qquad
         Z^+_{\rm G}(Q)=\mathcal A_N(Q),\qquad
         \Xi^a=\frac{Z_a^+(Q)}{\prod_i Z_a^+(Q_i)}
                                       \mathbb P^a_{Q,\infty}.
$$
$\mathbb P^a_{Q,\infty}$ 是[零整体角实验](duality.md#给定整体角后的非中性实验)中按自身归一的 $V_a$ 概率。GG 逐点乘子在比值中消去。记 $\nu=\sum_i\mu_i$，
$$
               D=\frac{1}{\sigma_{\rm X}}
                          \sum_{i<j}\iint
                     \frac{d\mu_i(x)\,d\mu_j(y)}{4\pi|x-y|}.
$$
则 (1) 对 $\Xi^a$ 成立，费用为 $I_\nu+D$，实压强为 $\Lambda_\nu-D$。

事实上 XY 固定 $T$ 时用[相距任意远的两簇 (1)](island.md#场和配分)，将另一簇取为反向总荷，按[选相反荷式 (3)](duality.md#给定整体角后的非中性实验)逐格传递。该传递只用总变差和支撑界，所以原簇的点数可随 $L$ 任意变化。按 $s_{\rm X}$ 的费用正是 $\int A_T(v)-\sum_i d_T(\nu_{i,T})$，用[交叉式 (2)](separate.md#结论)。GG 固定 $T$ 时用[选相单簇式 (4)](isolated.md#单簇大荷)，由[逐点费用的读法](interaction.md#逐点费用的读法)，按 $s_{\rm G}$ 的费用正是 $\mathcal G_{\tau,\nu_T}+\mathcal D_\tau$。由[交叉式 (2)](interaction.md#结论)并改回 $s$ 即得。给定一般 $\mu_i$ 时，可先在每个固定 $T$ 把小格中的净荷集中到一点，去零，再取内极限，最后让小格边长随 $T$ 趋零。这里的 GG 选相版仍有固定 $T$ 的点数条件，前两节的中性结论没有此限制。
