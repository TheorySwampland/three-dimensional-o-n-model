# 大窗中的多平面电荷方向

取三维最近邻铁磁球面模型，任意固定有限整数 $N\ge2$、$\beta>0$。用[纵边中点转移](charge-wave.md#一在纵边中间作用) $K$，横截面为周期正方形 $\Lambda$，边长 $L$，面积 $A=L^2$。取任意 $1\le d\le\lfloor N/2\rfloor$ 个正交平面，以 $z_1,\ldots,z_d$ 为复坐标。令 $U(d)$ 同时作用于这些坐标。对 Hermite 矩阵 $H$，记 $J_D(H)$ 为在 $D\subset\Lambda$ 同时转动的自伴生成元，规范为 $H$ 对角时 $J_D(H)=\sum_{i\in D,a} H_{aa}Q_{a,i}$，其中 $z_a$ 的荷为一。取表示约定使一次谐波的基向量 $z_a$ 上生成元矩阵为 $H$，例如在多项式中代入 $z\mapsto \exp(\mathrm i tH^{\mathsf T})z$，并将共轭坐标同时变换。置 $T_D=J_D(I)$。

取 $Q_1+\cdots+Q_d=q$，$q>0$。设 $\mathcal V_q$ 是该扇区内 $K$ 的首空间。以下 $L\to\infty,\ q/A\to x>0$。所有窗均为轴平行格点正方形，允许重叠，位置和边长任意，唯一的尺寸要求是每个窗的边长趋于无穷。以下为研究证明，待复核。

## 结论

取非负整数 $q_i$，$\sum_i q_i=q$，$q_i/q\to p_i$，记相应的联合荷单位首态为 $\psi_{\mathbf q}$。用 $e,g$ 表示[固定密度能量和单平面增压](density-energy.md)。任选 $\mu\in\partial e(x)$，设
$$
         I_\mu=\{y:e(y)-\mu y+g(\mu)=0\}.
$$
它是包含 $x$ 的紧区间。任意固定数目的同时可测读数 $T_{D_j}/|D_j|$ 的联合律紧，任一极限 $(X_j)_j$ 逐坐标支于 $I_\mu$，均值为 $x$。对每一个这样的收敛子列及任意固定 Hermite 矩阵 $H_j$，
$$
 \boxed{\quad
  \left\langle\psi_{\mathbf q},
    \prod_j\exp\!\left(\mathrm i\,\frac{J_{D_j}(H_j)}{|D_j|}\right)
                                     \psi_{\mathbf q}\right\rangle
       \longrightarrow
    \mathbb E\exp\!\left(\mathrm i\sum_j X_j w^*H_j w\right) ,
 \qquad w_a=\sqrt{p_a}\,e^{\mathrm i\theta_a} .
 \quad}                                                              \tag{1}
$$
相位 $\theta_a$ 独立均匀，独立于 $(X_j)_j$。**全部窗共享同一个 $w$**，左边按给定次序相乘，窗之间不要求生成元对易。一个平面的负荷可先用该平面的反射将其换为正荷，同时共轭读数。

若 $g$ 在 $\mu$ 可微，则 $I_\mu=\{x\}$。这时 (1) 沿全列成立，还可在任意相邻因子之间插入
$$
                     (K/\lambda_q)^{n_j},\qquad n_j\ge0
$$
而保持同一极限。时间间隔可逐个任意依赖 $L$。例如 $p_1p_2>0$，$H$ 只在 $(1,2),(2,1)$ 处等于一，则各窗共同的极限读数为 $2x\sqrt{p_1p_2}\cos(\theta_2-\theta_1)$。它有非零方差，虽然每个窗的一次均值都为零。这里断言的是有界幺正插入的极限，未由此交换任意阶矩与极限。正荷密度是实质条件，不能直接令 $x=0$ 来判断临界磁场。

## 一　总荷空间

由[多平面首值](charge-sum.md#定理)及 $E_k$ 关于非负 $k$ 严格递增，总荷 $q$ 时首值为 $\lambda_q$，只能由各荷均非负的分配达到。每一分配的首向量单重。作为 $U(d)$ 表示，有
$$
                        \mathcal V_q\simeq\operatorname{Sym}^q\mathbb C^d .
                                                                         \tag{2}
$$
确实取任一固定位置上的全纯 $q$ 次齐次多项式乘原转移的真空向量，投影到 $\lambda_q$ 的本征空间，再用[两种转移间的同构](charge-wave.md#一在纵边中间作用)。每个单项式的像非零，由[角指标平移的严格正性](charge-sum.md#双点单项式)。这些像给出所有一维权空间，所以是同构。不可约性直接由对角幺正群先抽出任一单项式，再用 $z_i\partial_{z_j}$ 在不同单项式间移动得到。归一化后同构可取幺正，因为其伴随乘自身与群作用对易。

任意有界函数只要只读各 $T_{D_j}$，就与全局 $U(d)$ 对易。因此压到 $\mathcal V_q$ 后为标量。特别在本页研究的整个首空间，窗口总荷的联合律完全相同。以下计算这个律时只用所有荷放在第一平面的首态 $\psi$。

## 二　标量密度的可能极限

对任一横截面矩形 $B$，记其自由侧壁的转移为 $K_B$，真空首值 $\lambda_{B,0}$，第 $j$ 荷能量 $E_B(j)$，增压 $g_B$ 除以面积。置
$$
                         H_B=-\log(K_B/\lambda_{B,0}).
$$
横切删去 $b$ 条边所得转移为 $\widetilde K$。在纵边中点的约定下，$e^{-\beta b}\widetilde K\le K\le e^{\beta b}\widetilde K$ 为二次型序。用正算子对数的单调性并比较两份真空首值，就有归一化对数能量相差至多 $2\beta b$。可先各加一个正标量再用对数的预解式表示，随后令正标量趋零。因此允许零是谱聚点。

对每个矩形，$H_B$ 与 $T_B$ 对易，由 (2) 或荷合并有
$$
        H_B-\mu T_B+|B|g_B(\mu)
           \ \ge\ E_B(T_B)-\mu T_B+|B|g_B(\mu)\ \ge0 .                \tag{3}
$$
又有 $|B|\,|g_B(\mu)-g(\mu)|\le C_\beta|\partial B|$，边界按周长计。按[截面拼接](density-energy.md#一扇区和横截面的拼接)取矩形两边长公倍数的大正方形平铺即可。

设所读方窗边长 $l$，尽量排入完整的 $l$ 方块，余部切成至多两个矩形。所有矩形总周长及删边数均为 $O(A/l)$，完整方块占比至少 $1/4$。将 (3) 在所有矩形上相加，左边在 $\psi$ 上的期望至多为
$$
                  E_q-\mu q+A g(\mu)+C_\beta A/l=o(A).
$$
因 $\mu\in\partial e(x)$ 和固定密度极限，末步成立。各完整块在平移不变的 $\psi$ 中同律，因此对任意位置的 $D$，
$$
    \frac1{|D|}\left\langle E_D(T_D)-\mu T_D+|D|g_D(\mu)\right\rangle
                                        \longrightarrow0 .           \tag{4}
$$
除以面积后，被积函数关于 $y=T_D/|D|$ 在紧集上一致趋于 $e(y)-\mu y+g(\mu)$，只须在有界 $y$ 列上取收敛子列并用[固定密度定理 (1)](density-energy.md#结论)。它还具有一致的超线性下界，由同文 (4) 的单步估计。由此得紧性、支撑和一阶一致可积。均值由平移不变性恰为 $q/A$。这也给有限个窗的联合结论。

## 三　把方向读数移到全层

写 $J(H)=J_\Lambda(H)$，取 $d^2$ 个关于迹内积正交归一的 Hermite 矩阵 $H_b$。对一个窗 $D$ 设 $V=|D|$，
$$
          \Pi_D=\mathbf1_{\{|T_D|\le M V\}},\qquad
          B_b=\frac{J_D(H_b)}V-\frac{T_D}V\frac{J(H_b)}q .
$$
这里 $M$ 为大于 $\max_{I_\mu}|y|+1$ 的固定数。$T_D$ 与所有局部及全局 $U(d)$ 作用对易。以下有一致估计
$$
            \boxed{\quad
               \sup_{\substack{v\in\mathcal V_q\\ \|v\|=1}}
                         \sum_b\|\Pi_D B_b v\|^2\le C_{x,M}/V .
                    \quad}                                          \tag{5}
$$
充分大 $L$ 时成立，常数也可依赖 $\beta,N$。左侧的二次型与全部全层 $U(d)$ 作用对易，因为共轭保持 Hermite 矩阵的迹内积，故按 (2) 只需在 $\psi$ 上估计。

具体地，写 $H_{11}=h$。在 $\psi$ 中
$$
      \left\|(J_D(H)-h T_D)\psi\right\|^2\le C_x V
                    \qquad(\operatorname{Tr}H^2=1).                 \tag{6}
$$
与第一平面相混的生成元是[升降旋转](charge-wave.md#二两个精确的和式)的固定线性组合，取 $f=\mathbf1_D$。升荷项的谱差至少为 $d_{q+1}+d_{q+2}$，其中 $d_i=E_i-E_{i-1}$，降荷项再用该文 (2)。由 $d_{q+1}\ge E_q/q\ge c_x>0$，两者平方范数均至多为 $C_x V$。只在余轴间的任一个坐标旋转则保持第一荷，且关于其中一条余轴反射为奇，故由[奇空间首值](charge-face.md#奇扇区的首值)有谱差至少 $d_{q+1}$。对该旋转用同一双重交换子计算，平方范数至多为 $C_x\mathcal E(\mathbf1_D)$。减去 $h T_D$ 正好去掉第一平面的对角项，故得 (6)。$d=1$ 时差恒为零。

再对全层使用 (6)，得 $\|(J(H)/q-h)\psi\|\le C_x/\sqrt A$。在 $\Pi_D$ 上 $|T_D|/V\le M$，故有 (5)。不需要窗口总荷的二阶矩趋于常数。

因 (4) 给出 $\|(1-\Pi_D)v\|=o(1)$ 在首空间单位球上一致成立，结合 (5)，对每个固定 $H$ 有
$$
     \sup_{v\in\mathcal V_q,\ \|v\|=1}
      \left\|\left(e^{\mathrm i J_D(H)/V}
                -e^{\mathrm i (T_D/V) J(H)/q}\right)v\right\|=o(1).    \tag{7}
$$
事实上 $J(H)$ 与 $J_D(H)$ 对易，故同一式的两个自伴指数生成元强对易，截断内直接用 $|e^{\mathrm it}-e^{\mathrm is}|\le |t-s|$ 即可。

## 四　同一个方向出现在每个窗

(7) 还可用在已经施过其它窗的第二种指数的向量上。事实上 $\Pi_D$ 和 $\sum_b B_b^*\Pi_D B_b$ 的二次型都与所有窗口总荷及全层 $U(d)$ 对易，故与那些指数对易。它们在每点有限球谐截断上就有这些对称性，截断投影与各生成元对易，去截断即可。因此从右向左依次替换 (1) 左边的每个指数，误差仍为 $o(1)$。

对替换后的乘积，给定全部 $T_{D_j}/|D_j|=y_j$，各因子成为全层作用。联合谱投影在首空间的压缩为标量，且这些全层作用保持首空间，故只需对窗口总荷的普通概率分布平均以下矩阵元，
$$
              \left\langle\mathbf q\left|
                   \prod_j e^{\mathrm i y_j J(H_j)/q}
                       \right|\mathbf q\right\rangle
       \qquad\text{在 }\operatorname{Sym}^q\mathbb C^d\text{ 中}.
$$
这里 $|\mathbf q\rangle$ 是按各基向量出现 $q_i$ 次全对称化的单位张量。$J(H)/q$ 在此空间就是 $q$ 个槽中单槽 $H$ 的平均。固定阶矩展开中，有槽重合的部分为 $O(1/q)$，因每个矩阵的范数固定。保留下来的 $k$ 个不同槽的约化密度矩阵为
$$
       \sum_{\sum n_i=k}
            \frac{\prod_i\binom{q_i}{n_i}}{\binom q k}
                    |\mathbf n\rangle\langle\mathbf n| .
$$
这是按前 $k$ 槽出现的各个次数将对称张量正交分组。系数趋于多项分布，故矩阵趋于 $\mathbb E_\theta|w^{\otimes k}\rangle\langle w^{\otimes k}|$，独立相位恰消去不同次数的交叉项。由 $\|J(H)/q\|\le\|H\|$，可逐项读指数级数，在有界 $y$ 上一致。再用第二节紧性和弱收敛，得到 (1)。

当 $I_\mu=\{x\}$ 时，(7) 中第二个指数可直接将 $T_D/V$ 换成 $x$，在首空间单位球上误差一致趋零。只须先限于 $|T_D/V-x|\le\epsilon$，再由 (4) 处理补集。这些新指数保持首空间。$K/\lambda_q$ 在总荷 $q$ 空间上为正压缩，在首空间为单位，故依次替换时任何给定的时间间隔都不会增大误差。至此证明含时间的断言。

即使 $I_\mu$ 不是单点，取 $D=\Lambda$ 时 $T_D/A=q/A$ 仍确定，整层版本也允许任意时间。对局部窗尚未证明一般 $x$ 的可能区间恒为单点。
