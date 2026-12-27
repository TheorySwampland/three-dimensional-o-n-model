# 不动场列上不同荷的振幅比较

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的一列伸缩不动磁场 $P_i\to P$，固定超滤与[整荷的跨场识别](quotient.md#物理能带中的全部荷标)。记 $N$ 为在极限子群 $G_*$ 上平凡的所有荷。取 $\chi\in N$ 的[球面共同尺度](ratio.md#有限热迹使一档保留正质量) $t_\chi=(t_{i,\chi})$，置 $t_1=1$。每份非平凡荷都有 $t_{i,\chi}\to_{\mathscr U}\infty$。以下的渐近关系均沿同一超滤。

## 乘法与三次底层

对任意 $\alpha,\beta\in N$，有
$$
 \boxed{\begin{aligned}
          t_{\bar\alpha}&\asymp t_\alpha,\\
          t_{\alpha\beta}&\lesssim t_\alpha t_\beta,\\
          t_{\alpha\beta}&=o(t_\alpha t_\beta)
               &&\text{若 }\alpha,\beta\ne1,\quad d_{\alpha\beta}=3 .
 \end{aligned}}                                                       \tag{1}
$$
$d_\chi$ 为整份物理荷的底能，比较常数可依赖所取的荷。若 $d_\alpha=3$ 且取[单荷首项归一 (1)](ratio.md#共同尺度及其归一)，则 $t_{\bar\alpha}/t_\alpha\to1$。特别地，若 $\alpha$ 非平凡，$\chi=\alpha^2$ 底能三，则 $t_\chi^{-1}$ 严格大于 $t_\alpha^{-2}$ 的任意固定倍数，沿超滤最终成立。

先证第一行。由[盘模共轭](inversion.md#磁层与完整模共轭)，$J_1$ 在磁平面坐标上为欧氏单位反演乘复共轭。按[半空间到球的分式](cayley.md#映射)，在球图上就是球心第一坐标镜像乘复共轭，保持绝对值分布与常数。它随场[强传递](../cofinal/family.md#两个图核心)，且 $J_1 v_\alpha=v_{\bar\alpha}$，见[正底配对 (1)](fusion.md#结论)。将 $v_\alpha$ 的任一有限带磁代表逐行这样变换，所得振幅分档与原来完全相同，故有第一行。若底能三，镜像还把 $W_\alpha$ 变成 $W_{\bar\alpha}$。确实在每个 $r<1$ 的积分上，镜像将 $e^{z\cdot P}v_\alpha$ 送到 $e^{z'\cdot P}v_{\bar\alpha}$，$z'$ 为镜像点，按[升算子的传递](../copy/cylinder.md#生成元)也可逐阶验证。再送 $r\uparrow1$ 并截到任一正向量之下。故归一唯一性给出所称比值。

## 三只球的共同命中

只须讨论 $\alpha,\beta,\gamma=\alpha\beta$ 都非平凡的情形。写 $\chi_0=\bar\gamma,\chi_1=\alpha,\chi_2=\beta$，简记 $t_j=t_{i,\chi_j}$，在真球面概率图取能量 $\le L$、范数一的磁代表 $w_{j,i}$，分别趋于正单位底态 $v_{\chi_j}$。$L$ 固定且大于三个底能。这是[磁带识别 (2)](quotient.md#物理能带中的全部荷标)给出的代表，未要求逐行是物理的正底态。取
$$
        A_{j,i}(R)=
          \{t_j/R\le |w_{j,i}|\le Rt_j,\quad u_i\ge t_j/R^2\}
$$
及[删边权](balance.md) $u_i$。由[单荷截幅 (3)](ratio.md#在这一档同时截取外删权)，
$$
       \mu_i(A_{j,i}(R))\le R^2/t_j^2,\qquad
       \lim_{R\to\infty}\lim_{\mathscr U}
               \|\mathbf1_{A_{j,i}(R)^c} w_{j,i}\|_2=0 .           \tag{2}
$$
该处关于 (3) 的证明仅用单档、有限带和权的检测，适用于任意底能。把尺度改动有界正倍率只需相应放大 $R$。

在同一时零平面上取球心 $0,4e,8e$，$e$ 为一根空间坐标方向。三球半径均一。按平移将 $w_{j,i}$ 搬到三球，记相应变量为 $F_j$。则
$$
                 \lim_{\mathscr U} E_i[F_0 F_1 F_2]>0 .             \tag{3}
$$
确实在每个场上，球面读数对外即为球心的有限带插入。逐个换到更小半径时换用 $r^{-D}w_{j,i}$，由[共同芽及单场全矩](../oddgain/fixed.md#有限带在真球上的矩)得同一期望。按[磁平面插入 (1)](../copy/identify.md)与[物理欧氏带连续性](../copy/euclidean.md#结论)，极限恰是三枚 $v_{\chi_j}$ 的物理欧氏点配对。三枚都是旋转标量，故可将点列转到欧氏时间轴。其荷积平凡，由[底层严格正配对](fusion.md#结论)得 (3)。

将各自的 $A_{j,i}(R)$ 搬到相应球面，记作 $A_j(R)$。由[分离绝对矩 (2)](joint.md#可在另一张球面上作条件化)，将三份变量都限制到各自的 $A_j(R)$，期望误差至多 (2) 中三个二阶误差的和乘固定常数。先固定充分大的 $R$，由 (3) 便有
$$
          \boxed{\quad
       \Pr_i\big(A_0(R) A_1(R) A_2(R)\big)
                         \ \ge\ \frac{c_R}{t_0 t_1 t_2}.
                 \quad}                                             \tag{4}
$$
并列事件表示相交。左侧又至多 $R^2/t_0^2$，得 $t_0\lesssim t_1t_2$。用第一行即得 (1) 第二行。

## 在两只子球外各加一道壁

现设 $d_\gamma=3$。若末行失败，按前段必有 $t_0\asymp t_1t_2$，特别
$$
                         t_1/t_0,\ t_2/t_0\longrightarrow0 .
$$
关于第一只单位球作反演。母面上的读数和事件不变，另外两只球变为严格内的两只互离子球 $B_1,B_2$，都可用有理中心和有理半径。搬来的 $F_j,A_j(R)$ 在各自的图下读取，仍用原记号。$F_0$ 可按母球的开补球读取。记 $E=A_0(R)A_1(R)A_2(R)$，则由 (4) 有
$$
                          \lim_{\mathscr U} t_0^2\Pr_i(E)>0 .        \tag{5}
$$

在两只子球外各取稍大的 $C_1,C_2$，使 $\overline B_j\subset C_j$。再取任意有限批 $C_3,\ldots,C_m$，全部 $C_j$ 都是母球紧内的闭包互离球，中心与半径有理。用**标准的平移及正伸缩**把母记录事件 $A_{0,i}(R')$ 搬到各 $\partial C_j$，记为 $D_j(R')$。对每个固定 $m,R'$ 和给定的球族，均有
$$
                \lim_{\mathscr U}t_0^2\Pr_i(E D_j(R'))=0 .          \tag{6}
$$
事实上，先取 $j\ge3$。关于 $\partial C_j$ 的外侧有三只互离球，即母球的开补球及两子球。由[一份条件二阶界](joint.md#可在另一张球面上作条件化)及 $\Pr_i(D_j(R'))\le (R'/t_0)^2$，有
$$
             E_i\big[\mathbf1_{D_j(R')}|F_0 F_1 F_2|\big]
                                                  \le C_j R'/t_0 .
$$
在 $E$ 上绝对值至少 $t_0t_1t_2/R^3$，所以得 (6)。对 $j=1$，只用外侧的母球开补球及 $B_2$ 两份。由 $|F_1|\le Rt_1$ 于 $E$，
$$
 \begin{aligned}
             E_i\big[\mathbf1_{E D_1(R')}|F_0 F_1 F_2|\big]
                  &\le Rt_1 E_i\big[\mathbf1_{D_1(R')}|F_0 F_2|\big]\\
                  &\le C_1 RR't_1/t_0=o(1).
 \end{aligned}
$$
这又给 (6)，$j=2$ 同理。内层改动球不必与外加的球同心。

## 体积取等迫使至少一道壁命中

按[单荷饱和 (4)](ratio.md#每一枚底荷单独的体积饱和)，在测度 $t_0^2\mu_i$ 下以 $A_{0,i}(R)$ 分层形成的空间 $L^2(S,\sigma)$ 上，有
$$
                J_C 1=\frac1{|B_1(0)|}\int_C v_z\,d^3 z,\qquad
                1=\frac1{|B_1(0)|}\int_{B_1(0)} v_z\,d^3 z ,
$$
其中 $v_z=e^{z\cdot P}\Pi_3 1\ge0$，见[子球体积公式 (1)](../oddgain/volume.md)。$J_C$ 是按标准球图搬入 $C$ 再给母面的预测，$\Pi_3$ 为本序理想上的三次投影。将共同尺度换成归一前的有界倍率不会改变该公式。令 $a_R$ 为第 $R$ 个事件的指标，$\|a_R\|_1\le R^2$ 且 $a_R\uparrow1$。

对上述任意固定球族，两子球同时命中且母球亦命中的概率在乘 $t_0^2$ 后趋于零。此处的两子球指任意不同的 $C_j,C_k$，所用事件为 $D_j(R'),D_k(R')$ 和 $A_0(R)$。可直接用[单荷三球上界](ratio.md#在这一档同时截取外删权)，或在这三只球的固定图上用[分离绝对矩 (1)](joint.md#可在另一张球面上作条件化)与三份下截幅。因此
$$
 \begin{aligned}
   &\lim_{R'\to\infty}\lim_{\mathscr U}
             t_0^2\Pr_i\left(A_0(R)\setminus\bigcup_{j=1}^m D_j(R')\right)\\
      &\hspace{35mm}=\int_S a_R\left(1-\sum_{j=1}^m J_{C_j}1\right)d\sigma .
 \end{aligned}
$$
每个单项先是 $\langle a_R,J_{C_j}a_{R'}\rangle$，随后作单调收敛。保留 $C_1,C_2$，用有理球从内填满剩下开集至零体积余量。可先按 Vitali 取有限球，再略缩并取有理近似，逐轮填充。由体积公式、非负性及 $a_R$ 可积，右侧趋零。左侧依 (6) 却始终至少为 (5)。矛盾，得 (1) 末行。

因此任意固定个数至少两枚非平凡荷的乘积若有三次底层，其振幅也严格小于各因子振幅之积的同阶。把第一枚和其余乘积分开即可，若其余乘积平凡则直接用各自发散。这个比较只对每一份固定分解作出，没有给出小量的幂，也没有排除一枚独立的三次底荷。
