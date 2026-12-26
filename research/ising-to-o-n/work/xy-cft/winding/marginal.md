# 边与点同时衰减时，给定任意桥之后的单点余量

**研究推导，待复核。** 有限零场铁磁 XY，初始平方半径 $0<r_i\le1$。边 $e$ 从 $J_e$ 连续减到 $b_eJ_e$，$0\le b_e\le1$。与此同时在点上给出确定的非负实际时间剂量 $v_i$。各边强度和累计剂量可按任意确定的分段光滑单调次序变化。边强下降 $-dJ_{ij}$ 时以测度 $(-dJ_{ij})\Pi^q_{ij}$ 删一条普通桥；点剂量增加 $dv_i$ 时以 $dv_i\Pi^q_{ii}$ 删除根闭迹。$\Pi$ 始终包含端点半径，$q$ 为当前平方半径，末态记为 $q_*$。记 $B=\max_i\sum_j J_{ij}$。

## 先读一批桥

给出任意一组指定配对的普通桥 $\Gamma$，$T$ 是它们的合计实际时间，$n_e$ 是逐边合计经过次数。记
$$
                  d\widetilde\Pi_r(\Gamma)=
                           e^{-v\cdot T}\prod_e b_e^{n_e}\,d\Pi_r(\Gamma)
$$
为初图上的加权路径测度，$0^0=1$。规定 $\widetilde q_*$ 为从 $r-T$ 出发执行同样衰减所得的末表。则对任意非负可测读数 $H$，
$$
 \boxed{\quad
       \mathbb E_r\int H(\Gamma,q_*)\,d\Pi^{\rm end}_{q_*}(\Gamma)
       =\int \mathbb E_{r-T}\,H(\Gamma,T+\widetilde q_*)
                                                   \,d\widetilde\Pi_r(\Gamma).
       \quad}                                                      \tag{1}
$$
纯点剂量时的顺序交换见[实际删圈 (6)](../../non-gaussianity/saturation/loop/process.md#有普通桥时末图的平方仍可用磁场逼近)，纯边情形不读末表时见[边计数](occupation.md#所有普通桥的边计数)。

证明对 $H$ 先取桥读数乘上末表扣去桥后的一份有界读数 $\Phi$。对当前图写
$$
       (\mathcal B\Phi)(q)=\int H_0(\Gamma)\Phi(q-T)\,d\Pi_q(\Gamma),
$$
$\mathcal A_{ij}$ 为试删一条 $i\to j$ 桥的生成元，不含强度系数。对应边权 $J_e$ 的导数满足
$$
     (\mathcal A_{ij}-\partial_{J_e})\mathcal B\Phi
          =\mathcal B\mathcal A_{ij}\Phi
                -\int \frac{n_e}{J_e} H_0(\Gamma)\Phi(q-T)\,d\Pi_q .
$$
确实双桥次序可换，生成元中离开项的两份总质量之差恰由真空比的导数抵消，其余只留经过边的次数。点剂量满足
$$
       \mathcal A_{ii}\mathcal B\Phi
           =\mathcal B\mathcal A_{ii}\Phi
                 -\int T_i H_0(\Gamma)\Phi(q-T)\,d\Pi_q ,
$$
因为离开项是 $q_i$。沿衰减将 $\Phi$ 换成剩余时段的转移期望，把桥权再乘上余下的全部边比及点剂量因子，即得抵消。固定图总速率有界，可先限桥长并使边比严格正，按绝对收敛及有限跳过程取极限；退到零的边也可在终点只保留未使用该边的串。由单调类得到 (1)。

## 任意一处的精确尾

固定 $y$。在初图的有向真空中拆开 $y$，其它点配对，把每条从 $y$ 出发、中间不再到 $y$ 的回线记作 $\sigma$。保留其它顶点的局部时间分配。独立给这些回线作标记，未标出的概率各为
$$
             e^{-\sum_{i\ne y} v_i T_i(\sigma)}
                          \prod_e b_e^{n_e(\sigma)} .
$$
这里特意把 **$y$ 自己的剂量** 留在外面。令 $m$ 为标出回线的数目。则
$$
 \boxed{\qquad
     \Pr_r\{q_{*,y}/r_y>s\}=e^{-v_y r_y s}
                  \mathbb E_{\rm vac}(1-s)^m\qquad(0\le s<1).
       \qquad}                                                     \tag{2}
$$
即给定 $m$ 作混合，取独立的 $\operatorname{Beta}(1,m)$ 变量和率 $v_y r_y$ 的指数变量二者较小。$m=0$ 时前者取一，零率时后者取无穷。

为证，在 $y$ 上给出 $k\ge1$ 对根标签，对全部配对求和，在 (1) 中取桥读数一，得到 $\mathbb E_r(q_{*,y}/r_y)^k$。与[硬割边的拆点](occupation.md#拆开一次根点)相同，给定在 $y$ 外的配对、时间和标记，把 $k$ 对标签视为 $k$ 个新符号，同 $d$ 根回线一起取均匀排列。其它点的时间分配未受到影响。除 $y$ 点剂量以外的衰减要求新符号所在各圈都不用标出回线。概率为 $k!m!/(k+m)!$。

条件于此，令 $l$ 为同新符号共圈的旧回线数。先只排 $k+m$ 个符号，再插入 $d-m$ 根未标回线。在已插入 $j$ 根且其中 $l_j$ 根同新符号共圈时，下一根加入这些圈的概率为
$$
                         \frac{k+l_j}{k+m+1+j}.
$$
分母含新增单独一圈的选择。因此 $l$ 服从参数 $d-m,k,m+1$ 的 Beta 二项混合，即可先抽 $s\sim\operatorname{Beta}(k,m+1)$，再抽 $\operatorname{Bin}(d-m,s)$。

给定这些选择，$y$ 上所有被选桥的总时间占比由[局部时间单纯形](../../non-gaussianity/plateau/transfer.md)服从 $\operatorname{Beta}(k+l,1+d-l)$。因为共 $k+d$ 次配对，另有一份未用量，各份的 Dirichlet 参数都是一，选中了 $k+l$ 份。这正是上述二项混合中给定 $l$ 后 $s$ 的条件律。故只给定避开标记时，占比的分布为 $\operatorname{Beta}(k,m+1)$。加回 $y$ 处的剂量，
$$
    \mathbb E_r(q_{*,y}/r_y)^k
        =\mathbb E_{\rm vac}\int_0^1 k s^{k-1}
                                e^{-v_y r_y s}(1-s)^m\,ds .
$$
对 $[0,1]$ 上的分布，全体矩确定分布，这就是 (2)。

## 取局部下界可以保留全部桥读数

因为 $\mathbb E m\le \mathbb E d\le B$，由 (2) 有
$$
             \Pr_r(q_{*,y}<a r_y)
                         \le a(B+v_y r_y)\qquad(0<a<1).
$$
对 (1) 中的给定 $\Gamma$，总有
$$
  \boxed{\quad
  \Pr_{r-T}\{T_y+\widetilde q_{*,y}<a r_y\}
                              \le a(B+v_y r_y).
       \quad}                                                      \tag{3}
$$
确实 $T_y\ge a r_y$ 时左边为零，其余情形
$(a r_y-T_y)/(r_y-T_y)\le a$。故可在桥读数中任意筛选，再选有限个点，只要这些点的 $\sum_y(B+v_y r_y)$ 有固定上界，就可在相同联合测度内将各点末态限制到固定相对下界而保留固定比例。允许这些点依赖已读桥。并集估计不假设不同位置的余量独立。

例如[反向接合的局部余量](local.md#只在本点的星形要求下界)可直接在每个固定参数 $t\in[1/2,1]$ 给出
$$
     \mathbb E L_{is}^{q(t)}(f(t))
                   \ge c\sum_y a_y^2\,\mathbb E U_{is}(y).
$$
在该文的局部不等式 (2) 中，$|f_y(t)|\ge a_y$，每个 $U_{is}(y)$ 是两根指定配对普通桥读数的两倍。在各自的桥上用 (3) 及该点邻域的并界即可。即使只挑少数割边也不必支付该点全部触割概率。
