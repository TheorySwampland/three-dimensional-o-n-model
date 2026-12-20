# 从整面旋转到起伏截面的局部配对

采用[整面转角导数](../orbit-score.md#结论)的记号。固定支在左开半空间的光滑紧支空间向量场 $u$，
$$
     f=-\operatorname{div}u,\qquad F_R=Z_R(u),\qquad
     H_0=\mathsf P F_R,\qquad
     \delta=\rho-m^2/A,\qquad \ell(b)=\delta\int b(0,x')\mathcal P f(x')\,dx' .
$$
$T_n=\{i:i_1\ge n\}$，$H_n=\nu(F_R\mid s_{T_n})$，$n\ge0$。由整面拼接，$n=0$ 的两个定义相同。

对 $0<\epsilon<1/4$，以下选取 $T_{\lceil\epsilon R\rceil}\subset S\subset T_0$ 的随机观察集，独立于自旋。置
$$
     H_R^\epsilon=\mathbb E_{\rm cut}\nu(F_R\mid s_S),\qquad
     G_R^\epsilon=\lambda_t H_R^\epsilon,\qquad
     \Gamma^R_i=R^{5/2}v_i\partial_i G_R^\epsilon .
$$
$\lambda_t$ 为[给定全部象限角后的期望](field.md)。在有界范围内允许全截面同时起伏，范围可预先任意指定。所有涉及的紧支测试均置于起伏区内部，距其边缘留固定的正物理间隙。截面也可以按第三节的选法在整个平面上起伏。

**结论。** 对每个实光滑紧支 $b,g$，取[第一色短程扣除势](potential.md) $U_i(g)$，源为 $R^{-2}g(i/R)$，则
$$
 \boxed{
  \lim_{\epsilon\downarrow0}\limsup_{R\to\infty}
    \left|R^{-3}\sum_i b(i/R)\mu[\Gamma_i^R U_i(g)]
             -\frac{\sqrt2 A}{m}\,\ell\big(b(-\Delta)^{-1}g\big)\right|=0 .
       \ }                                                        \tag{1}
$$
这里的 $b$ 是空间截断，可在任意给定盒上为一。第二色同理。以下证明只处理固定紧集，不以 (1) 自动交换无穷远的截断。

## 一、真实预测及其真实旋转的稳定性

令 $W(S)=\nu[\nu(F_R\mid s_S)^2]$。投影嵌套与反射给出
$$
 W(T_0)-W(T_{\lceil\epsilon R\rceil})
           \le C_u\epsilon+o_R(1),\qquad
 \limsup_R\|H_R^\epsilon-H_0\|_2\le C_u\sqrt\epsilon .              \tag{2}
$$
确实 $W(T_n)$ 是 $F_R$ 与它关于第 $n$ 面镜像的配对。由[残余二点公式 (1)](../plane-stiffness.md)，先取 $R$ 极限，两个配对的差由反射测试的平移差控制。其二阶测试范数为 $O_u(\epsilon)$。这一步对格点平移只需格胞极限的二阶连续性，对磁测试也可直接用格林界。

令 $B_b=R^{-1/2}\sum_i b(i/R)\partial_{\theta_i}$。对所有上述 $S$ 及平面投影，[真实旋转公式 (3)](physical.md#一真实旋转)仍然成立，因为变换为有限支撑，等式可先对记录区的任意柱测试作分部积分。于是 $B_b^k H_S$ 的二阶范数对 $k=1,2$ 一致有界，对 $H_0$ 也一样。利用 $B_b^*=-B_b+J_R^\nabla(b)$，对 $A_R=H_R^\epsilon-H_0$ 有
$$
 \|B_b A_R\|_2^2
   \le\|A_R\|_2\left(\|B_b^2 A_R\|_2+
                           \|J_R^\nabla(b)\|_4\|B_b A_R\|_4\right).
$$
因此由 (2) 和整面导数结论，
$$
          \limsup_R\|B_b H_R^\epsilon-\ell(b)\|_2
                             \le C_{u,b}\epsilon^{1/4}.             \tag{3}
$$

## 二、薄带内的导数预算

作[有限盒的随机截面](../plane-stiffness.md#有限盒的预测)中的同一构造，将有号内距改成 $i_1$，阈值 $z$ 在 $[\epsilon R/3,2\epsilon R/3]$ 上均匀。起伏位移对固定 $\epsilon$ 为 $o(\epsilon R)$。只在所需的有界物理范围加起伏时，保留帽函数三线性分片中支撑碰到使用区的全部项。在半径 $2l$ 的盒参与局部导数估计时，其中尺度 $l\le R^{1/8}$ 的帽函数之和为一。整个 $S$ 始终满足两半空间夹逼。

对有界盒 $D$，在 $RD$ 上用[宏观角导数 (2)](average.md)的同一随机权 $K_i$，有
$$
 \limsup_R R^2\sum_{i\in RD}\mu[K_i^{-2}|\partial_i G_R^\epsilon|^2]
                 \le C_u/\epsilon,\qquad
 \limsup_R R^2\sum_{i\in RD}
                   \nu|\partial_{\theta_i}H_R^\epsilon|^2\le C_u/\epsilon .
                                                                    \tag{4}
$$
常数可取不依赖固定的 $D$。这里说明三个细节。

第一，给定 $s_S$ 后，$H_S$ 对内部点的导数为零。若从 $S$ 去掉不触及其内边界的有限组点，也不改变 $H_S$，这由对这些点的有限 Gibbs 更新可见。对边界点的预测导数仍为与跨界边得分的条件协方差之和。可对记录角使用其条件密度比版本。投影计算与有限盒完全一致，不需要对任意形状的无穷区假设全局 Markov 性。

第二，在原文 (6) 的逐斜率估计中，阈值区间长度换为 $\epsilon R/3$，故固定一点在第 $k$ 组且距截面至多 $2l$ 的概率至多
$C l^4 k e^{-Bk}/(\epsilon R)$。对第 $k$ 组的 $\Delta_{2l}$ 的期望再按位置求和，阈值积分时 $W$ 的总变差现在至多是 (2) 的首项，因此上界为
$$
         C D_l^3 k l e^{Kk}\,\frac{C_u\epsilon+o_R(1)}{\epsilon R}
$$
其中 $D_l=\lceil A l^2\rceil$。为使去掉参数截断和移位后仍然适用 (2)，在原构造中将 $i_1\ge\lceil\epsilon R\rceil$ 的位置恒选入、$i_1<0$ 的位置恒不选入。参数在规定截断内时不改变记录。转移区域的各非负参数导数之和至多为负阈值导数，用分布导数或光滑卷积即可。只有原截面附近的位置需要作参数移动，受访问的小盒远离上下两端面。将两上界相乘，按平方和范数求和，再按[得分的分层](average.md#一抽出所有截面共用的随机权)取 $K_i$，给出 (4)。当只取有限参数时，阈值改变仍单调，参数导数的和只需对实际使用的有限个参数求和。

第三，$H_S$ 不要求有限支撑。与局部得分的条件协方差尾只需另一函数一致有界且可由相应外部自旋读出。对两色条件符号可先条件到越来越大的有限外部子集取极限。给定 $t$ 的条件期望的单角导数仍由局部重加权给出。若某点离截面很远，则直接用距离尾。由此对每个固定 $1<p<2$，
$$
       \limsup_R R^{-3}\sum_{i\in RD}\mu|\Gamma_i^R|^p<\infty .
$$
还可在固定范围上使用[符号得分的平方和 (8)](../plane-stiffness.md#有限盒的预测)，允许常数依赖 $\epsilon$。因此[真实角二次配对 (1)](physical.md)也可用。该证明只在固定测试支撑研究导数，不要求 $G_R^\epsilon$ 在全格的角梯度平方可和。

## 三、支撑和极限配对

如果需要在整个平面起伏，可在全横向平面用独立的未截断参数，并将 $i_1<0$ 及 $i_1\ge\lceil\epsilon R\rceil$ 两个区域按上节恒定处理。固定有界物理区及其扩大区中只涉及多项式多个参数，任一超过原截断时可对局部量用一致多项式界，代价小于 $R$ 的任意负次幂。在估计参数移动导数时，保持其余无穷个参数固定。对有限个参数的同步增加总被同一尺度的阈值降低支配，故仍用同样的总变差。可测性例如将观察集先交有限盒，用条件期望的二阶收敛。于是同一个截面律可在每个固定有界盒上使用 (4)。

取 $D$ 为较大的开盒。固定 $\epsilon$，按[宏观角导数](average.md#二块平均)及 (4)，$\Gamma^R$ 在 $L^p(D)$ 弱拓扑中依律紧，极限 $\Gamma_\epsilon$ 满足
$$
         \mathbb E\int_D|\Gamma_\epsilon|^2\le C_u/\epsilon,
        \qquad \Gamma_\epsilon=0\quad\text{在 }x_1\notin[0,\epsilon].
                                                                    \tag{5}
$$
支撑由离截面有固定物理距离时符号条件协方差的拉伸指数尾得到。记 $U$ 为 $U_i(g)$ 格胞常值插值的任意共同子列极限。由[势的空间紧性 (3)–(4)](../macro-potential.md#随机势在空间上的紧性)及高阶矩插值，$U_i(g)$ 的格胞常值函数在每个有限 $L^q(D)$ 强拓扑中依律紧，并且
$$
            \mathbb E U=\frac{\sqrt2 A}{m}(-\Delta)^{-1}g.
                                                                    \tag{6}
$$
因此 (1) 左侧求和部分的子列极限为
$\mathbb E\int_D b\, U\,\Gamma_\epsilon$。这里只须 $1<p<2$ 和一个大于其共轭指数的 $q$。

对任意固定光滑紧支 $h,\psi$，由 (3)、[真实旋转配对 (1)](physical.md)、[随机核的遍历替换 (4)](../macro-potential.md#随机势在空间上的紧性)，
$$
 \left|\mathbb E\left[\left(\int h\,\Gamma_\epsilon\right)
                  \left(\int \psi\, U\right)\right]
             -\ell(h)\int\psi\,\mathbb E U\right|
                  \le C_{h,\psi,g,u}\epsilon^{1/4}.                \tag{7}
$$
测试可以只取可数稠密组，或先固定有限个再取子列。此式的常数允许依赖这些测试的导数，不依赖于 $\epsilon$。注意这里的 $h$ 不再随着薄带厚度缩放。

## 四、薄带迹

补充 (7) 所需的均方迹逼近。取 $D'\Subset D$ 为含 $\operatorname{supp} b$ 的盒。在它们之间再留一个中间盒。由势的空间紧性证明，对每个 $1<p<2$，
$$
   \mathbb E\|U\|_{W^{1,p}(D')}^p\le C_p,\qquad
   \mathbb E\|U\|_{L^q(D')}^q\le C_q\quad(1\le q<\infty),
$$
在中间盒上同样成立。常数与所取极限无关。取固定 $p>1$，设 $p'=p/(p-1)$。把 $U$ 用中间盒内部支撑、在 $D'$ 附近为一的光滑截断乘过后零延拓，再在三维作半径 $\eta$ 的光滑卷积，得 $U^\eta$。则
$$
    \lim_{\eta\downarrow0}
       \sup_U\mathbb E\sup_{s\in\mathbb R}
            \int_{(s,x')\in D'}|U(s,x')-U^\eta(s,x')|^2dx'=0 .     \tag{8}
$$
确实，令 $V$ 为截断后的函数减去它的卷积。沿法向微分 $V^2$，
$$
     \sup_s\int |V(s,x')|^2dx'
                \le 2\|V\|_{p'}\|\partial_1 V\|_p .
$$
可先对光滑函数证明，再以同一估计对差取极限。第二因子的 $p$ 阶矩一致有界，第一因子的 $p'$ 阶矩由 $L^p$ 平移增益 $O(\eta)$ 及任意固定较高阶界插值而一致趋零。故 (8) 成立。

对固定 $\eta$，用有限秩光滑核 $\sum_j h_j(x)\psi_j(y)$ 在中间盒上一致逼近 $b(x)U^\eta(x)$ 对 $U$ 的积分核，取 $h_j$ 支撑在 $D'$ 内。其误差可按所需精度任意小，因为卷积核光滑，且 $\mathbb E\|U\|_{L^1(D)}^2$ 一致有界。由 (5)，对替换误差 $W$ 有
$$
       \left|\mathbb E\int\Gamma_\epsilon W\right|
           \le C_u\left(\mathbb E\sup_s\int|W(s,x')|^2dx'\right)^{1/2}.
$$
所以先固定有限秩逼近并用 (7) 送 $\epsilon\downarrow0$，再送逼近误差和 $\eta$ 到零，由 (6)、(8) 给出 (1)。$\mathcal P f$ 作用在固定紧集的二阶迹上连续，因左源与面有正间隔。上述估计对一切选出的共同极限一致，故亦证明所列的上极限形式。

这个论证只须有 (2)、局部 (4)、角导数极限的薄带支撑以及与真实旋转的比较。在有界范围内改变截面分布时可以逐项核对这四个条件。
