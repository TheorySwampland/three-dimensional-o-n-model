# 有限剂量二荷改权的全格距极限

**条件推导，待复核。** 取[分离单位与混合矩](order.md)的三维最近邻零场临界自由 XY。假设有非零全格距磁场极限，**另假设标准柱曲率有界**。记 $Z_R(g)=A_R^{-1}\sum_x g(x/R)z_x$，$M=M_R=R^3\sqrt{K([R]e_1)}$。取复值紧支 Lipschitz 函数 $h$，允许任意固定大小，置
$$
     h_x=h(x/R),\qquad
     D_h=M^{-1}\sum_x\Re(h_x z_x^2),\qquad
     V_h=\tfrac12\langle D_h^2\rangle
        =\frac1{4M^2}\sum_{x,y}\Re(h_x\bar h_y)K(x-y).
$$
也允许 $h$ 为任意非负、有界、紧支、Riemann 可积函数乘一个固定相位。

## 结论

对任意有限个连续紧支窗的磁场多项式 $P_R=P(Z_R,\bar Z_R)$，
$$
           \boxed{\qquad
        e^{-V_h}\left\langle P_R e^{D_h}\right\rangle
                          \longrightarrow \mathcal A(h;P).
               \qquad}                                             \tag{1}
$$
极限仅由一荷二荷的分离核决定。有 $\mathcal A(h;1)>0$，以 $e^{D_h}$ 改权的磁场在温和分布上依律及任意固定阶矩全格距收敛。半平面内的剂量由下文直接处理，任意方向的复 Lipschitz 剂量用[相位的整数流估计](phase.md)。

这个结论包含 $D_2=3/2$。这时非零平滑窗的 $V_h$ 发散，然而实际改权下的磁场可以与零场不同，例见[两轴的严格分开](nematic.md#全格使用)。式 (1) 没有把无穷多个[固定阶 Wick 排序](order.md)直接相加。

## 只留分离的二荷插入

给 $0<\varepsilon<1$，取 $R\ge1/\varepsilon$。称 $\|x-y\|_\infty\le r=\varepsilon R$ 为近。写 $\mu_h$ 为 $V_h$ 中只留近对的部分。展开 $e^{D_h}$ 并要求插入的所有二荷位置两两不近，记此多项式为
$$
   E_{h,r}=\sum_{m\ge0}\frac1{m! M^m}
       \sum_{\substack{x_1,\ldots,x_m\\
                 \text{两两不近}}}\prod_{j=1}^m\Re(h_{x_j} z_{x_j}^2).
$$
则存在 $\kappa>0$ 使
$$
   \left|e^{-V_h}\langle P_R e^{D_h}\rangle
      -e^{-V_h+\mu_h}\langle P_R E_{h,r}\rangle\right|
                              \le C_{P,h}\varepsilon^\kappa .        \tag{2}
$$
右项中的两个量 $V_h-\mu_h$ 和 $\langle P_R E_{h,r}\rangle$ 在固定 $\varepsilon$ 时均有全列极限。因为可用的 $m$ 只有 $O_h(\varepsilon^{-3})$ 个，各项用[分离核](../pole/harmonic.md)及[删碰撞的末段](order.md#去掉其余碰撞)。因此 (2) 直接给 (1)。

下面在任意充分大的有限自由图上证明 (2)，$V_h,\mu_h$ 用该图真实二荷核，右侧估计只用全格上界。用 $+$ 作下标表示 $h$ 换成 $|h|$。有
$$
  0\le V_+-V_h\le C_h,\qquad 0\le\mu_+-\mu_h\le C_h\varepsilon .
                                                                    \tag{3}
$$
由 $|h_x||h_y|-\Re(h_x\bar h_y)\le |h_x-h_y|^2/2$，$K(x-y)\lesssim b_R^2(R/(1\vee\|x-y\|_\infty))^{13/4}$，按距离相加即可，固定相位时差为零。对任何余表 $q$ 同样成立。常数允许依赖固定支撑大小和剂量界。

## 按真空的每枚圈分开

记 $F=Q_{LR}$ 包含所有插入，$\ell=T(F)/M$。对真空中一枚圈 $\gamma$，用[时间与颜色](mass.md#沿圈的颜色)，沿圈以
$$
          B_x=\begin{pmatrix}
                   \Re h_x&-\Im h_x\\
                  -\Im h_x&-\Re h_x
                \end{pmatrix}
$$
作为二次插入矩阵。令 $F_h^\gamma$ 为此圈上零个到任意多个标记的因子之和。即按时间先后积分矩阵乘积的半迹，每个标记的时间元除以 $M$，只在有序单纯形上积分。奇数项为零。写
$$
   l_\gamma=\sum_x |h_x|T^\gamma_x/M,\quad
   Q_h^\gamma=\frac1{2M^2}\sum_{x,y}
                    \Re(h_x\bar h_y)T^\gamma_x T^\gamma_y.
$$
于是 $F_h^\gamma=1+Q_h^\gamma+\cdots$，各阶绝对值由 $\cosh l_\gamma$ 的同阶项控制。用 $w_h^\gamma$ 表示 $Q_h^\gamma$ 限近对。各圈的 $Q_h^\gamma$ 及 $w_h^\gamma$ 分别求和取期望得到 $V_h$ 及 $\mu_h$，余表 $q$ 下则得 $V_h(q)$ 及 $\mu_h(q)$。无特别说明时省去圈标。

给定 $0\le u\le1$，只对恰有两枚标记且为近对的一枚圈乘 $u$，置
$$
       F_{h,u}=F_h-(1-u)w_h,\qquad
       U_u=\cosh l-(1-u)w_+ .
$$
则 $|F_{h,u}|\le U_u$，$U_u\ge1$。在任一余表上，
$$
 \begin{aligned}
   \mathbb E_q^\circ \prod_\gamma U_u
      &\le \exp\{V_+(q)-(1-u)\mu_+(q)+C_h\},\\
   \mathbb E_q^\circ \prod_\gamma U_u^2
      &\le \exp\{2V_+(q)-2(1-u)\mu_+(q)+C_h\}.                       \tag{4}
 \end{aligned}
$$
用[指定圈的因子](tilt.md#指定圈的因子)同样的阶乘矩展开。二次项 $Q_+-(1-u)w_+$ 有非负位置权，在以后各余表上的单圈和期望由 Ginibre 不增。高次余项在每一枚圈上至多为 $C_h\ell^4 e^{C_h\ell}$，在任何余表中的单圈和期望由[超指数尾](tail.md#临界使用)统一有界。所有等式和求导可先在有限图使用，每份样本的 $\sum_\gamma\ell$ 有确定上界。

还要用到
$$
 \begin{split}
     \mathbb E_q^\circ\sum_\gamma w_+\ell^2 e^{C_h\ell}
                               &\le C_h\varepsilon^{5/8},\\
      \operatorname{Var}_q^\circ\!\left(\sum_\gamma w_h\right)
                               &\le C_h\varepsilon^{5/8}.
 \end{split}                                                       \tag{5}
$$
确实 $w_+\lesssim_h\ell\max_j\ell_j$，$\ell_j$ 为至多 $C_L\varepsilon^{-3}$ 座半径 $4r$ 小盒的时间除以 $M$。由[最近两标的估计](order.md#最近两标的额外下降)，$\max_j\ell_j$ 的四次矩积分至多 $C\varepsilon^{4(11/8)-3}$，其余因子用 $\mathbb E_q^\circ\sum\ell^4 e^{C'_h\ell}\le C_h$，即得第一式。对任意非负点对权，单圈线性读数和的方差不超过各单圈读数的平方和期望，用[两枚不同圈的比较](poisson.md#配分似然及一个复参数)。对 $\Re(h_x\bar h_y)$ 的正负部分分别应用，因 $w_+^2\lesssim_h w_+\ell^2$ 得第二式。

## 去掉孤立近对

对任意余表 $q$，考虑
$$
    B_q(u)= e^{-V_h+(1-u)\mu_h(q)}
                         \mathbb E^\circ_q\prod_\gamma F_{h,u}.
$$
注意 $V_h$ 始终用**初始图**。有
$$
                  |B_q(1)-B_q(0)|\le C_h\varepsilon^{5/16}.        \tag{6}
$$
对 $u$ 求导，括号中的被积表达式成为
$$
   \left(\sum_\gamma w_h^\gamma-\mu_h(q)\right)
                         \prod_\gamma F_{h,u}^\gamma
     +\sum_\gamma w_h^\gamma(1-F_{h,u}^\gamma)
                         \prod_{\gamma'\ne\gamma}F_{h,u}^{\gamma'} .
$$
第一项由 Cauchy 及 (4)、(5) 的二阶界，乘前置指数后至多 $C_h\varepsilon^{5/16}$，因 $V_+(q)\le V_+$、$\mu_h(q)\le\mu_+(q)$ 及 (3)。第二项先读指定圈，用 $|1-F_{h,u}|\le C_h\ell^2 e^{C_h\ell}$，余表用 (4) 第一式及二次项的单调性。故乘前置指数后至多 $C_h\varepsilon^{5/8}$。积分即得 (6)。

现在加上 $P_R$，只须对单项式处理。按所有普通端配偶先读有标号的开桥，记 $q$ 为最终余表。桥上开段矩阵展开的范数至多 $C e^{C_h\ell}$，零个标记也计入。将端点的测试函数取模，各桥配偶均保留正的标量时间权并计入 $A_R^{-1}$ 定标，所得测度记为 $\Pi$。由[桥矩 (6)](tail.md#两个普通端的单位)逐桥积分，
$$
            \int\exp\left(C_h\sum_{\rm 桥}\ell\right)d\Pi
                                    \le C_{P,h}.                     \tag{7}
$$
因此 (6) 可在全部开桥下使用。

将 $B_q(0)$ 中的 $\mu_h(q)$ 换成 $\mu_h$，额外误差积分也至多 $C_{P,h}\varepsilon^{5/16}$。事实上由 (3)、(4)，两个指数中任一者乘 $|\mathbb E_q^\circ\prod F_{h,0}|$ 都至多 $C_h$，因 $V_+(q)-\mu_+(q)\le V_+-\mu_+$。故差至多 $C_h\min(1,\mu_+-\mu_+(q))$，这里用 $|\mu_h-\mu_h(q)|\le\mu_+-\mu_+(q)$。另有
$$
                    \int(\mu_+-\mu_+(q))d\Pi
                          \le C_{P,h}\varepsilon^{5/8}.             \tag{8}
$$
把各普通端都取成 $X$，即每条桥带同一常数 $1/2$。对近对 $x,y$，$\prod X_a$ 与 $\cos(2\theta_x)\cos(2\theta_y)$ 的协方差非负，因两者都是余弦的非负线性组合。将两枚标记放在余真空上，恰读到相应的 $K_q(x,y)/2$，只在余真空上放一枚的项为零。因此损失至多为将两枚标记均放在开桥的项。对近对求和时，若在同一桥用[最近两标的额外下降](order.md#最近两标的额外下降)，若在不同桥则将其中一条最后读。两种分别赢 $\varepsilon^{5/8}$ 与 $\varepsilon^{11/8}$，证得 (8)。再将 (7) 用于两倍的常数，作 Cauchy 得所需误差。没有开桥时 $q$ 即初始表。

## 剩余的近标记

此时配分中的乘数已经变为 $e^{-V_h+\mu_h}$，真空中禁止恰有两标且为近对的圈。现在直接删去其余所有带近对的项。把各阶的标记系数取绝对值，以 $\cosh l$ 与 $e^l$ 的相应项控制，前者去掉 $w_+$。只须对一对指定的近标记求和，按出现次数计重。先取含它们的一组或两组，再读其它开桥和带标圈。余下开桥由 (7) 支付，余真空由 (4) 的 $u=0$ 支付并与前置指数抵消，因 (3) 代价有界。组可按任意顺序读，见[指定对的分组](order.md#留出指定的一对)。

若近对在同一组，普通桥的指定近对费用至多 $C w_+ e^l$，圈则至多 $C w_+\ell^2 e^l$，因圈上至少四枚标记。这里每组内指定两个位置的选择数由 $m(m-1)/m!=1/(m-2)!$ 支付，积分时可按全部标记的置换对称求和。由 (5) 和开桥对应的最大值四次矩、(7)，费用至多 $C_{P,h}\varepsilon^{5/8}$。

若在两组，第二组的指定位置限在第一组的指定点周围 $r$ 邻域。逐组的界如下，已对该组所有其余标记、可能的两枚普通端位置求和。

| 指定一标所在组 | 位置不限 | 位置限在给定的 $r$ 邻域 |
| --- | --- | --- |
| 普通桥 | $C$ | $C\varepsilon^{11/8}$ |
| 至少四标圈 | $C$ | $C\varepsilon^{11/8}$ |
| 双标圈 | $C_\eta\varepsilon^{-\eta}$ | $C_\eta\varepsilon^{3-\eta}$ |

前两行用 $\ell e^{C_h\ell}$ 及 $\ell^4 e^{C_h\ell}$，指定位置受限时将一枚 $\ell$ 换成对应小盒时间并用四阶 Hölder。最后一行用[双标圈行和](order.md#各组的尺度费用)，因为其两标必不近。表中 $C$ 可依赖 $P,h$，取 $\eta=1/8$ 即足够。这些估计保留了其余每枚带标圈的阶乘分母，按指定组作和用的正是不同圈的阶乘矩公式。删完后的各项恰好是 $E_{h,r}$。综上得到 (2)，例如可取 $\kappa=5/16$。先固定 $R$ 取自由极限即可。

## 改权后的磁场

若 $h$ 的值在同一闭半平面，作一次整体旋转使所有 $B_x$ 的非对角项非负。每圈的矩阵有序指数是实矩阵，行列式一且各项非负，由有限乘积逼近即知。因此半迹 $F_h\ge1$。用二阶主项和四阶余项得
$$
                   \log F_h\ge Q_h-C_h \ell^4.
$$
$\ell\le1$ 时用 $\log$ 的二阶下界，$\ell>1$ 时直接用 $Q_h\le C_h\ell^2$。由 Jensen 及单圈四阶矩，
$$
                    e^{-V_h}\langle e^{D_h}\rangle\ge e^{-C_h}.
$$
一般的复 Lipschitz 剂量由[相位界 (1)](phase.md)给同一下界。因此每个磁窗的所有矩在改权后收敛。进一步，任意平移单位盒中以模至多一的测试取磁场实部或虚部，偶次矩至多 $(2j-1)!!\, C_h^j$。按 (4) 的 $u=1$ 读开桥后的余真空，桥上取模后用 (7) 逐对积分即可。普通端同时平移时常数不变，因为[桥矩 (6)](tail.md#两个普通端的单位)中两端取盒只需半径至多 $R$，与 $F$ 的位置无关。奇次矩因整体转半圈为零。由单位盒分解和 Minkowski 得 Schwartz 窗的同类界，故紧支窗结果延至 Schwartz 窗，并由[磁场紧性](../../os/field.md)与矩确定性得温和分布上的全列收敛。
