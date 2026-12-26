# 层网络的极点压强

**研究推导，待复核。** 用[层与空间](layer.md#层和空间)的全部假设及符号，特别每条边的空间收缩逐项非负且双向保持 $v$，层权 $A$ 不可约、对称、非负、对角零、主特征值一。层数 $m\ge2$ 固定。以下证明[层压强公式 (1)](layer.md#压强)。任意两个不同层的单轴缩放读数写作 $X_i^b,X_j^b$，空间位置用 $x,y$。先用 $U_+$ 作补偿，改回 $U$ 后处理终端。在这两次比较中用到的都是实际铁磁图。

## 内部区间及补偿图

先证当 $q\to1,\ s=1-q\gg\tau$ 时
$$
 \boxed{\qquad
    \eta^N\mathbb E e^{qW+sU_+}
       \ \longrightarrow\ D_0(1)D_1(1) I_a,\qquad
    \eta^N\mathbb E e^{U+q B}
       \ \longrightarrow\ D_0(1)D_1(1) I_a .
         \qquad}                                                   \tag{1}
$$
这里 $\gg$ 表比值趋于无穷。先对第一式取任意一列有上界的水平 $q_*$，即
$$
      q_*\to1,\qquad (1-q_*)/\tau\to\infty,\qquad
                   \eta^N\mathbb E e^{q_*W+(1-q_*)U_+}\le C_* .
$$
由 $q$ 的对数凸性和[主模积分 (2)](layer.md#只给主模耦合)中 $q=0$ 的上界，在整个 $0\le q\le q_*$ 有统一上界。用[补偿图](layer.md#补偿场及矩估计) $Q_{q,h}$，$u=\eta h$，$h$ 沿第一轴，$\epsilon=\eta/\sqrt s$，
$$
     r=s+\epsilon,\qquad X_i=\sqrt s(Y_i-v a_i h),\qquad
      V=\sum_i a_i v^{\mathsf T}X_i=\sqrt s(\bar M-h).
$$

对 $1/2\le q\le q_*$ 有
$$
         0<c_L\le j_q(u)\le C_L\quad(|u|\le L),\qquad
                 j_q(u)\le C e^{-c|u|^2}\quad(u\in\mathbb R^N).
                                                                    \tag{2}
$$
先证下界。在 $J_q(h)$ 中把 $q|\bar M|^2/2$ 作高斯积分，保留 $q(U-U_+)$ 和 $qB$。完成平方，将非主两项之外的所有实源并到每层，得到
$$
  J_q(h)=(2\pi q)^{-N/2}
     \int e^{-s|y-h|^2/(2q)}
           \prod_i l_R(a_i y)\,
               \mathbb E_{a y}\exp\{q(U-U_++B)\}\,dy ,              \tag{3}
$$
其中各层分别用 $a_i y$ 场，彼此独立。限在 $|y-h|\le1/\sqrt s$。该区内所有 $l_R(a_i y)$ 有统一正底。$M_i-a_i y$ 和 $B$ 一致紧，由[强场重叠 (3)](layer.md#只给主模耦合)证明中的独立层步骤。由于 $U-U_+$ 只读层向量 $a$ 的正交补，可将末两项限制在固定界内同时保留至少一半概率，得出下界。[式 (4)](layer.md#补偿场及矩估计)给积分上界。$\log j_q$ 对平方半径凹，结合下界，故紧区间上有界且全空间有高斯尾，按[同一弦斜率论证](../duplicate/cycle.md#传到压强)即可。

还可在 (3) 给定一层 $i$ 和一根非负列 $w$，加上
$$
   |X_{i,w}-(v^{\mathsf T}w) a_i V|
                              \le C_L\sqrt{s\,w^{\mathsf T}K w} .
                                                                    \tag{4}
$$
这里 $X_{i,w}=w^{\mathsf T}X_i$。这是[主模积分的小值事件](center.md#真竖边图上的小值事件)的逐层应用，因为 $|a_i y|\eta\le L+1$，$v^{\mathsf T}w\le\sqrt{w^{\mathsf T}K w}$。在区域内 $v a_i y$ 的贡献正好消去。因此 (4) 在 $Q_{q,h}$ 中有统一正概率。对任意给定的有号单位列 $w\perp v$，亦可将 $|X_{i,w}|$ 限在 $C_L\sqrt s$ 内，拆正负部即可。

## 补偿图的协方差

由[层主窗的根乘积](layer.md#在任一有界压强水平上还原层主窗)及 (2)，$V$ 的均值为 $O_L(\epsilon)$，协方差为 $I_N+O_L(\epsilon^2)$，各固定 $k\ge3$ 阶累积量为 $O_{k,L}(\epsilon^k)$。上界对任意给定紧集内的 $u$ 一致。对横轴 $b\ge2$，在 (4) 用[有号窗的小值引理 (2)](center.md#非负磁窗减去近高斯的磁窗)，以 $(v^{\mathsf T}w)a_i$ 归一。于是对非负列
$$
        \operatorname{Var}_{Q_{q,h}}
                   (X_{i,w}^b-(v^{\mathsf T}w)a_i V^b)
           \lesssim_L s\, w^{\mathsf T}K w+
                                          \epsilon(v^{\mathsf T}w)^2 .
                                                                    \tag{5}
$$
纵向中心协方差按半正定序由横向二点上控，由[纵横差](../larger/transverse.md#第三阶符号的微分式)。故 (5) 对第一轴也成立。与 (4) 的正概率合用，左端可换成二次矩。特别是
$$
   \|\mathbb E_{Q_{q,h}} X_i\|_{\rm F}^2\lesssim_L r ,
      \qquad \mathbb E_{Q_{q,h}}|v^{\mathsf T}X_i-a_i V|^2
                                                  \lesssim_L r ,
                                                                    \tag{6}
$$
用单位列的正负部和 $\mathbb E V=O_L(\epsilon)$。每层横向二点矩阵 $T_i$ 仍是非负列外积的正积分，因为整个图上的横轴符号是铁磁 Ising。由 (5) 及[有号投影的平方和步骤](center.md#从有号偏差到平方和)，
$$
              \|T_i\|_{\rm F}\lesssim_L1,\qquad
                        \|P T_i P\|_{\rm F}\lesssim_L\sqrt r .
                                                                    \tag{7}
$$
只需用 (5) 的 $w=v$ 将公共模式 $a_i V$ 换为本层 $v^{\mathsf T}X_i$。其他层与它的交叉块二范数亦有界，由协方差的半正定性。

以下限 $q_*-q\ge\vartheta s$，$\vartheta>0$ 固定，充分接近一。由
$$
       \mathbb E_{Q_{q,h}} e^{b Z}=J_{q+b s}(h)/J_q(h)
$$
及 (2)，$Z$ 有一致小指数矩，$|b|\le\min(\vartheta,1/4)$。此外对各层和任一根轴，单独取该层所有邻层的相应重叠之和，也有一致小指数矩。说明这里不能仅从总量有界推出各项。各层间每一条边的横轴一阶迹项非负，由同号簇即可知。令 $m_i=\mathbb E X_i$，纵向的中心协方差绝对值逐项由横向二点上控，且纵向均值项合计只付 $O_L(r)$。有 $N-1$ 根横轴，故
$$
        (N-2)\sum_{i<j} A_{ij}\,
               \mathbb E_{Q_{q,h}}\langle X_i^2,L_{ij} X_j^2\rangle
                    \le \mathbb E_{Q_{q,h}} Z+O_L(r) \lesssim 1 .
                                                                    \tag{8}
$$
上标 $2$ 为第二轴。因此每一条正权边都可用[空间收缩矩界 (5)](layer.md#补偿场及矩估计)及 (6)–(7)，得到一致小指数矩。边数有限且 $A$ 固定。

## 适用于每条层边的小胞估计

令 $F$ 为边长 $\delta R$ 的[正磁胞投影](cell.md#低空间模式与一层内部的符号簇)，单点时按该文处理，$D=I-F$。对每一条层边 $ij$ 和任一横轴 $b$，有某个 $c>0$ 使在 $\delta=r^\theta$、$\theta>0$ 充分小时，
$$
      \mathbb E_{Q_{q,h}}
               |\langle X_i^b,D L_{ij} X_j^b\rangle|
                                          \lesssim r^c .           \tag{9}
$$

给出从两层转用时的全部边界条件。在第 $j$ 层抽横轴内部 FK，列 $w_C=|X_j^b|\mathbf1_C$，簇号 $\sigma_C$。取
$$
       g_C=L_{ij} w_C,\quad a_C=v^{\mathsf T}g_C=v^{\mathsf T}w_C,
 \qquad t_C=\tanh\left(\frac q s
                     \sum_l A_{lj}\langle X_l^b,L_{lj} w_C\rangle\right).
$$
所有其它层、该层非符号资料和内部开边给定后，各簇号独立，均值 $t_C$。由 $x\tanh x\ge\tanh^2 x$ 及 (8)，
$\mathbb E\sum t_C^2\lesssim 1/s$。抽样的独立参考律用各层分别加 $a_i h$ 的实场，换回 $Q_{q,h}$ 时密度至多 $C_L e^{q Z/s}$，用 (2) 及 $\prod_i l_R(a_i h)\le1$。因此[增长阶数的换律 (6)](aggregate.md#从独立层换回真竖边图)和[大簇的参考比较](../duplicate/weight.md#参考律中的符号)都适用。第一步仍是在第 $i$ 层的参考律中估计任意依赖第 $j$ 层和独立种子的窗。参考律下第 $j$ 层的内部簇号仍为独立公正符号。

还需说明 $g_C$ 代替 $w_C$ 后的所有空间估计。记 $B$ 为边长 $O(tR)$ 的任一盒，$v_B=v\mathbf1_B$，$1/R\le t\le1$，则 $d=L_{ij}^{\mathsf T}v_B$ 满足
$$
       0\le d\le v,\qquad v^{\mathsf T}d\lesssim t^3,\qquad
                   K(d,d)\lesssim t^{6-\rho}.                      \tag{9a}
$$
末项按距每个位置至多 $tR$ 的部分用 $d\le v$ 和零场核逐距上界，较远的部分用总质量。这与原来 $v_B$ 的三条界相同。

* 对 $a_C\ge s$ 的大簇，任取由第 $j$ 层资料选取的 $0\le w\le\sum_{a_C\ge s}g_C$。由[非负列包络 (3)](../duplicate/weight.md#自选列的包络)作用在 $d$ 上，得到 $\|v_B^{\mathsf T}w\|_p\lesssim_p t^{3-\rho/2}$，其中 $p$ 为任意固定阶。该文 (4)–(6) 只需这一组盒界，故按该文末节将 $\sum\sigma_C g_C$ 的正负部代入，得到 (9) 的大簇部分。
* 对小簇，以 $g_C$ 为列。$v_B^{\mathsf T}g_C=d^{\mathsf T}w_C$，故[小簇算子上界 (3)](../duplicate/shell.md#盒质量与算子范数)的行和计算由 (9a) 保留。对该文的迹上界，在整张图上再开 FK 边，内部簇的加权平方和由全图同层合并后的平方和上控。用 $d$ 作窗，$d^{\mathsf T}X_j^b$ 的二阶矩按 (5) 至多 $C(t^6+s t^{6-\rho})$，高矩由非负窗的次高斯界给出。因此该文 (6) 也保留。后续初图的核比较均在第 $i$ 层参考实场 $a_i h$ 下进行，除所证的盒质量和迹以外没有对所抽列的位置限制。所以[小簇两张矩阵](../duplicate/shell.md#结论)对 $g_C$ 都成立，继而[集体矩 (1)](aggregate.md#结论)给
  $$
        \mathbb E \sum_{a_C<s}|\langle X_i^b,Dg_C\rangle|^2
                                                        \lesssim s r^c.
  $$
  对 $\sum_C\sigma_C\langle X_i^b,Dg_C\rangle$ 用条件均值和条件方差，按[簇号还原](terminal.md#回到两层重叠)的 Cauchy，缩小 $c$ 即得 (9)。

## 走到内部水平

对 $F-vv^{\mathsf T}$ 部分，按 (5)–(6) 对任意有号单位列的正交投影取二阶矩，费用为 $O_L(r)$。第二层上的列换成 $L_{ij}^{\mathsf T}$ 作用后仍与 $v$ 正交且二范数至多一。故每条边的这部分总费用为 $O_L(r\delta^{-3})$。由 (9) 得每条横轴边的非主重叠均值为 $O(r^c)$。纵轴部分用实际协方差的逐项上界，因为 $L_{ij}$ 逐项非负。两种轴上要减去的主模积均为 $a_i a_j+O_L(\sqrt r)$，由 (6) 及 $V$ 的前两矩即知，均值的偏移项按 (6) 控制。于是
$$
                s\,\mathbb E_{Q_{q,h}} B\lesssim_{L,\vartheta} r^c .
$$
还可在左边放入 $|B|$。确实 $\mathbb E_{Q_{q,h}}e^{-qB}\lesssim_L1$。回到 (3) 去掉 $qB$，因层矩阵在 $a^\perp$ 上的特征值严格小于一，余下积分至多 $C s^{-N/2}$。具体地，在任意 $y$ 下再次线性化 $q(U-U_+)$ 的正特征值，负项舍去。所加层窗与 $a$ 正交，新的高斯因子只使相应方差变为 $(1-q\theta_j)^{-1}$，所有单层根因子均至多一，如[只给主模耦合](layer.md#只给主模耦合)。故 $s B$ 负部一次矩至多 $Cs$。

由 $V$ 的均值、方差及层模式差 (6)，
$$
       s\,\partial_q\log j_q(u)
         =\mathbb E_{Q_{q,h}}Z-N/2=O_{L,\vartheta}(r^c).
$$
把此式从 $q=1-b$ 积分至 $q_1=1-(1-q_*)/(1-\vartheta)$。误差至多
$C_{L,\vartheta}(b^c+(\tau/(1-q_*))^{c/2})$。用[固定次临界公式 (6)](layer.md#固定次临界系数)，先送格距再令 $b\downarrow0$，得
$$
       j_{q_1}(u)\longrightarrow D_0(1)D_1(1)
                                         \prod_i\mathcal L(a_i u).
$$

在 $q_1$，$sB\to0$ 于一次均值，$V$ 趋于标准高斯，$Z$ 趋于标准 $N$ 维高斯的平方长度的一半。并且在 $q_1$ 的极限上界中，(7) 里的全阵二范数可用只依赖 $m$ 的常数，因余模式消失，主模式为 $a_i V$ 加二次均值小量。各条层边的横向一阶迹收敛至 $a_i a_j$，由 (9) 及低模估计即得。因此按[层重叠矩界 (5)](layer.md#补偿场及矩估计)，$Z$ 的小指数矩半径可取只依赖 $A,m,N$ 和 $v$ 上下界之比的正数，不随固定的 $\vartheta$ 变。选 $\vartheta$ 小于此半径，乘 $e^{\vartheta Z}$ 把参数移至 $q_*$。均值极限 $(1-\vartheta)^{-N/2}$ 正好由归一幂抵消，故 $j_{q_*}$ 也有上式的极限。由该指数矩及高阶界还可在 $q_*$ 得到各层主模式差的二次均值及中心均值都趋零。

故 (2) 和[主模积分 (4)](layer.md#补偿场及矩估计)给 $q_*$ 处 (1) 第一式。这里任意序列 $q_*$ 的有界水平限制可自动去掉。若有发散子列，从任何固定次临界值往右，先取超过预测值一个固定常数的水平，该列仍满足 $(1-q_*)/\tau\to\infty$，与已证结论矛盾。若在固定次临界部分有较大的压强，选择阈值大于该处全部极限上界即可。

最后用[还原层主窗 (7)](layer.md#在任一有界压强水平上还原层主窗)。三个条件分别来自 (2)、$h=0$ 时的 (6) 和 $V$ 方差、各紧集上 $V$ 的均值及 (6)。因此在还原 $q_*W+(1-q_*)U$ 时可插入原来层空间的差模式项 $e^{s(U-U_+)}$。因该项趋于一且有 (7) 所给的一致可积性，得 (1) 第二式。

## 假设出现终端超额

以下用实际的
$$
     \mathbb Q\propto e^{U+qB},\qquad
       X_i=\eta Y_i,\quad V_i=v^{\mathsf T}X_i,
       \qquad J_{ij}=q L_{ij}+(1-q) v v^{\mathsf T}
$$
并用 $J_{ij}$ 作为层边的空间块。$Q_{q,h}$ 的补偿场在此不用。按[只给主模时的重叠 (3)](layer.md#只给主模耦合)，在 $q=1$ 截断 $e^B$ 再放开给出预测的压强下界。因此若压强失配，必能沿子列选取 $q\to1$ 满足
$$
       \eta^N \mathbb E e^{U+qB}
                      =(1+\alpha)D_0(1)D_1(1)I_a
$$
对任意充分小的固定 $\alpha>0$，因为 $q=0$ 的极限至多为预测值。后一点由 $\mathbb E B_\infty=0$ 及 Jensen。这里未假设压强对 $q$ 单调。

取超额 $\alpha$ 充分小。与[两层的超额水平](../largefield/level.md#小的例外概率给全图的指数矩)一样，
$$
 \begin{gathered}
    \mathbb E_{\mathbb Q}\exp\{c(\sum_i |V_i|^2+|\tau W|)\}\lesssim1,\\
   \mathbb E_{\mathbb Q}|X_{i,w}^b|^2
       \lesssim (v^{\mathsf T}w)^2+\tau K(w,w)
                             \qquad(w\ge0).                        \tag{10}
 \end{gathered}
$$
给出具体转换。取 $L_0$ 固定充分大，由 (3) 所引的 $U$ 倾斜极限及 $\mathbb E e^{B_\infty}=D_1(1)$，$\mathbb Q\{B\le L_0\}\ge1-2\alpha$ 最终成立，且在这里 $\mathbb Q$ 相对 $U$ 倾斜律有固定密度上界。后者在[主模积分](layer.md#只给主模耦合)中可先把各正特征值的高斯参数限制到紧集。于是 $X_{i,w}^b$ 除以第二行右端的平方根后紧。具体各层场 $y$ 满足 $\eta|y|$ 有界，非负弱窗的均值至多 $|y|v^{\mathsf T}w$，方差至多 $C K(w,w)$。在同一限制上，任意两张独立图之间两层对应轴的内积 $\langle X_i^b,\widetilde X_i^b\rangle$ 紧，及内部各边的 $\langle X_i^b,L_{ij} X_j^b\rangle$ 紧，用[强场中心重叠](layer.md#只给主模耦合)及主模紧性即可。以上密度上界、紧区间及各紧性常数可依赖 $\alpha$。

在 $\mathbb Q$ 自身的图上，非负窗由单轴四阶界控制超过半个标准差的概率有数值正底，故第二行成立。对两张独立图的内积，二阶矩恰是单层单轴协方差的二范数平方，四阶矩由[独立图重叠](layer.md#补偿场及矩估计)上控于该范数的四次方乘数值常数。取 $\alpha$ 小，由相同的概率比较得全部层的二点二范数有界，联合阵亦然。再对每条正权边本身，期望是 [层重叠矩界 (5)](layer.md#补偿场及矩估计)中的对角和，非负。其二次均值范数至多是固定倍数乘以该期望加一。若期望发散，以 Cauchy 得到超过其一半的概率有固定正底，仍与紧性矛盾。于是 [层重叠矩界 (5)](layer.md#补偿场及矩估计)给 $\tau W$ 的指数矩。主磁窗各层用第二行配合次高斯即得 (10)。

## 终端高模

对每条正权边 $ij$、任一轴 $b$，此时先取 $0<\delta<1$ 固定，仍按 (9) 选 $F,D$。有
$$
          \lim_{\delta\downarrow0}\limsup_R
               \mathbb E_{\mathbb Q}
                    |\langle X_i^b,D L_{ij} X_j^b\rangle|=0 .      \tag{11}
$$
具体地，对第 $j$ 层仍取内部 FK 簇 $w_C$、转移后的非负列 $g_C=L_{ij}w_C$ 及未变的质量 $a_C$。簇号的条件均值改为
$$
             \tanh\left(\tau^{-1}\sum_l A_{lj}
                                  \langle X_l^b,J_{lj}w_C\rangle\right) .
$$
因此其平方和的期望由 (10) 及每边迹上界控制到 $O(1/\tau)$。恢复 $\mathbb Q$ 的密度时，用 $e^{U+qB}$，分母由 Jensen 至少一，$\tau(U+qB)$ 的小指数矩由 (10) 控制。这是[终端高模](terminal.md)使用的两项条件。

[终端的内部簇矩阵](../duplicate/end.md#结论)的包络及两张小簇矩阵仍适用于 $g_C$。事实上其 (6) 用本页 (10) 第二行，其 (7) 在起始层独立时照旧由公正簇号与初图次高斯给出。零场空间盒 $B$ 的投影权换成 $d=L_{ij}^{\mathsf T}v_B$ 后，前面的 (9a) 盒质量界在每一尺度仍成立。因而该文 (8) 转给 $g_C$，小簇处的行和及迹同本页 (9) 的证明，只需把 $s$ 换成 $\tau$。这些是全部空间输入。于是该文大簇界及[小簇极点阶数](terminal.md#所有小簇一起积分)给出 (11)。

## 终端低模

在空间上取 $G$ 为正交投影，其像是 $F$ 的像与所有 $L_{ij}$ 作用于该像所得空间的和。包含 $v$，固定 $\delta$ 时秩有界。用[相对熵和谱隙](../onset/entropy.md#不限场形的单层估计)的单层测试在各层同时作，有常数 $c>0$ 使
$$
  \begin{aligned}
  \tau\,\operatorname{Ent}(\mathbb Q\mid\mathbb P^{\otimes m})
    &\ge \tfrac12\mathbb E_{\mathbb Q}
       \sum_i\big(|V_i|^2+(1+c)\|G P X_i\|^2\big)-o_\delta(1).
  \end{aligned}                                                     \tag{12}
$$
$\mathbb P$ 为单层初图。说明可用所引的有限网步骤。每层上任意实空间单位列的各轴 $X_i$ 投影有统一次高斯界，因 (10) 第二行的非负窗版本与正负拆分。固定 $\delta$ 时 $\|G X_i\|^2$ 遂一致可积。用各层 $\operatorname{ran}G$ 内的固定细网，取单层有号实场上界的对偶下界，再用原层独立和 Jensen 即得。此处 $o_\delta(1)$ 指每个固定 $\delta$ 先取格距极限。

反向按真图的密度及分母至少一，
$$
 \begin{aligned}
  \tau\,\operatorname{Ent}(\mathbb Q\mid\mathbb P^{\otimes m})
  &\le \mathbb E_{\mathbb Q}\tau(U+qB)\\
  &\le\tfrac12\mathbb E_{\mathbb Q}
               \sum_i\big(|V_i|^2+q\|G P X_i\|^2\big)
     +\tfrac q2\sum_{ij} A_{ij}
                   \mathbb E_{\mathbb Q}\langle X_i,D L_{ij} X_j\rangle .
 \end{aligned}                                                     \tag{13}
$$
确实 $U$ 用 $\|A\|\le1$。$B$ 在左端插入 $F$ 的部分是直和上 $(F P X)^{\mathsf T}\mathcal A(G P X)/2$，因为右侧中间列落在 $L_{ji}\operatorname{ran} F$ 的正交补时不起作用。故该部分至多 $\|G P X\|^2/2$。另一部分直接给最后一项。结合 (11)–(13) 得 $\tau\mathbb E_{\mathbb Q}B\to0$。这里反向的下界也成立，因 $\log\mathbb E e^{U+qB}$ 凸，在 $q$ 处导数的下界由到零点的弦斜率给出，乘 $\tau$ 后极限为零，使用 (2) 所引的主模公式及所取超额水平。

于是可取 $q'=q-C_R\tau$，$C_R\to\infty$ 充分慢，$q'\to1$ 且 $C_R\tau\mathbb E_{\mathbb Q} B\to0$。Jensen 给
$$
        \frac{\mathbb E e^{U+q'B}}{\mathbb E e^{U+qB}}
           \ge\exp\{-C_R\tau\mathbb E_{\mathbb Q} B\}\to1 .
$$
与 (1) 第二式及所取固定超额矛盾。故[层网络压强](layer.md#压强)成立。该结果是 W 和可积二荷纪录的推论，尚未排除 W。
