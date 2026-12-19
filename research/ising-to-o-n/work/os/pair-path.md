# 一条内路上的两种电荷插入

用[桥削减](bridge.md)中的有限反射图和 $u,v,h,I$，设 $a\ne c$。本页把[共同轨道](cable.md)的式 (4) 对边重数求和，给出 $u-v, I$ 的两个严格正权展开和 $u+v$ 的同轨道下界。在每条路上，$u-v$ 与 $u+v$ 分别用到同号镜像和反号镜像，后者是一个反射正性范数。

## 路与径向积分

取左内区由 $c$ 到 $a$ 的任意有限步行 $\gamma=(i_0,\dots,i_l)$，允许重边、回头或重访端点。$k_i$ 为顶点出现次数，包含两端。在被访问的左内点赋予独立积分变量 $0\le t_i\le1$，右侧取 $t_{i^*}=t_i$，其余各点取一。用下标 $t$ 表示把整张物理图上每条耦合改为 $J_{ij}\sqrt{t_i t_j}$ 后的读数，原图配分函数记作 $Z$。置

$$
 d\lambda_\gamma(t)=
 \frac{Z_t}{Z}\prod_{j=1}^l\frac{J_{i_{j-1}i_j}}2
 \prod_{i:k_i>0}\frac{(1-t_i)^{k_i-1}}{(k_i-1)!}\,dt_i .
$$

记 $z_i=e^{\mathrm i\theta_i}$，以下两个乘积都按步行的有向步逐个取，反向回头也各取一次。

$$
 \begin{aligned}
 K_\gamma&=\prod_{(i,j)\in\gamma}(1+z_i z_{i^*}\bar z_j\bar z_{j^*}),\\
 K'_\gamma&=\prod_{(i,j)\in\gamma}(1+z_i \bar z_{i^*}\bar z_j z_{j^*}).
 \end{aligned}
$$

**命题。** 有

$$
 \boxed{\begin{aligned}
 u-v&=\sum_\gamma\int\langle K_\gamma\rangle_t\,d\lambda_\gamma,\\
 I&=\sum_\gamma\int\sqrt{t_a}\,\langle z_a\bar z_d K_\gamma\rangle_t\,d\lambda_\gamma,\\
 u&\ge\sum_\gamma\int\langle K'_\gamma\rangle_t\,d\lambda_\gamma,\\
 u+v&\ge\sum_\gamma\int\langle(1+z_a\bar z_b)K'_\gamma\rangle_t\,d\lambda_\gamma .
 \end{aligned}}                                                            \tag{1}
$$

这些是复单项式的期望，展开后的每项均为实非负数。任一插入本身无需逐构形非负。直接由反射正性还有

$$
 0\le\langle K_\gamma\rangle_t\le\langle K'_\gamma\rangle_t.                 \tag{2}
$$

事实上给每个步子集 $S$ 置 $F_S=\prod_{(i,j)\in S}z_i\bar z_j$，给定面自旋后的左半图条件期望记作 $f_S$。两边的镜像分别给出 $\mathbb E_t[f_S^2]$ 与 $\mathbb E_t[|f_S|^2]$。这利用了无跨面直连边。每个 Fourier 单项的非负性由带方向的高温展开得到。

## 证明

取折叠变量 $\theta_i=\psi_i+\alpha_i,\theta_{i^*}=\psi_i-\alpha_i$，面上 $\psi_i=\theta_i,\alpha_i=0$。两层的定向数分别是[共同轨道](cable.md)中的 $N,P$。除面内边外，每个标号边副本给出因子

$$
 \frac{J_{ij}}2(2\cos(\psi_i-\psi_j))(2\cos(\alpha_i-\alpha_j)).
$$

在计算 $(u-v)Z$ 时，在 $P$ 层披露一条从 $c$ 到 $a$ 的直接轨道。其余 $P$ 边为无源边表 $V$，$N$ 层则须在 $V\sqcup\gamma$ 上求 $N_{c-a}$。与[共同轨道](cable.md)式 (4) 相比，这里省掉了在另一份图上独立求和得到的 $hZ$。计算 $2IZ$ 时则在 $P$ 层的两个 $a$ 标签中选一条接 $c$，留下余边表 $H$ 和 $P_a$，并在 $H\sqcup\gamma$ 上求 $N_{c-d}$。两种标签的因子二与左边的二相消。此处也可直接从 $2I=\langle z_a\bar z_b\bar z_c z_d\rangle-\langle z_a\bar z_b z_c\bar z_d\rangle$ 折叠。

选取给定顶点序列所用的标号副本时，每条边上的有序选择数把原展开的阶乘分母恰好变成余边的阶乘分母。故只剩 $\prod_\gamma(J_{ij}/2)$。每个被访问点的配对因子为

$$
 \frac{z!}{(z+k_i)!}
 =\int_0^1 t_i^z\frac{(1-t_i)^{k_i-1}}{(k_i-1)!}\,dt_i ,
$$

其中第一行取 $z=\deg_V(i)/2$，第二行取 $z=(\deg_H(i)+\mathbf1_{i=a})/2$。这恰把余边耦合改为 $J_{ij}\sqrt{t_i t_j}$，第二行多一个 $\sqrt{t_a}$。$N$ 层保留了轨道边的方向和，连同外荷给出

$$
 e^{\mathrm i(\psi_c-\psi_a)}
 \prod_{(i,j)\in\gamma}2\cos(\psi_i-\psi_j)=K_\gamma .
$$

第二行多出的相位为 $e^{\mathrm i(\psi_a-\psi_d+\alpha_a)}=z_a\bar z_d$。求和余边即得前两行。

反过来，计算 $uZ$ 和 $vZ$ 时都可在 $N_{c-a}$ 层配对。保留从 $c$ 到 $a$ 不碰面点的轨道，其余配对全部非负。此时余边在 $N$ 层为无源，$P$ 层的外荷分别取 $c-a,c+a$。前者产生

$$
 e^{\mathrm i(\alpha_c-\alpha_a)}
 \prod_{(i,j)\in\gamma}2\cos(\alpha_i-\alpha_j)=K'_\gamma,
$$

后者多 $e^{2\mathrm i\alpha_a}=z_a\bar z_b$。这就给出后两行。以上换序均可先在标号边表的非负计数中作，有限配分函数和有界原始插入保证总和有限。

## 逐步行的障碍

记 $A_\gamma,B_\gamma,C_\gamma$ 分别为 (1) 的第一、第四、第二行右侧单条步行的积分。只要能证
$$
 C_\gamma^2\lesssim h^2 A_\gamma B_\gamma                                    \tag{3}
$$
就可由 Cauchy–Schwarz 得到[镜面角流](plane.md)式 (2)。这里可先把步行分组取和再证明 (3)。式 (2) 本身未提出 $h$ 因子。

若直接在每个 $t$ 上把 (3) 的 $h$ 改为 $G_{ad,t}$，去掉积分，即使在细链上也没有一致常数。取左侧为 $a$ 沿 $\gamma$ 到 $c$ 再接 $d$ 的链，右侧为镜像，$d$ 为唯一面点，$\gamma$ 为逆向的简单路 $c\to a$。所有 $J$ 取同一很小正数，先固定路长，令 $J\downarrow0$。在 $t_i=1$ 处，对每个步子集 $S$，$z_a\bar z_d F_S(F_S\circ *)$ 所需的单位流，恰好把 $a$ 到 $d$ 的单位流在 $S$ 的每条边反向搬到镜像上，其余边不动。两侧耦合相同，树上的荷流唯一，因此每项都恰等于 $G_{ad}$。故 $\langle z_a\bar z_d K_\gamma\rangle/G_{ad}=2^l$，而 $\langle K_\gamma\rangle,\langle (1+z_a\bar z_b)K'_\gamma\rangle$ 均趋于一。对 $t$ 接近一也有同一障碍。保留积分时，弱耦合首项在 $\sqrt{t_a}G_{ad,t}/G_{ad}$ 中产生沿路各点的 $\prod_{i\in\gamma}t_i$，积分给 $2^{-l-1}$，消掉了这项损失。

实际上**即使先对 $t$ 积分，逐条步行的 (3) 仍然失败**。将上面的链改成每个左内点和它的镜点各接一条耦合为 $L>0$ 的叶边。主链原耦合均取 $\varepsilon$，仍考察不走叶边的简单步行。树上无外荷的叶边对归一化关联无影响，每个被访问的左内点却在 $Z_t/Z$ 中给出因子 $I_0(L\sqrt{t_i})^2/I_0(L)^2$。这里 $I_j$ 为修正 Bessel 函数。令

$$
 m_L=\frac{\int_0^1 t I_0(L\sqrt t)^2\,dt}{\int_0^1 I_0(L\sqrt t)^2\,dt}>\tfrac12,
$$

严格不等式因为权严格递增。在固定 $l$ 时，$\varepsilon\downarrow0$ 给出

$$
 \frac{B_\gamma}{A_\gamma}\longrightarrow1,\qquad
 \frac{C_\gamma}{hA_\gamma}\longrightarrow2^l m_L^{l+1}.
$$

确实，主链各边贡献 $\tau(J)=I_1(J)/I_0(J)=J/2+O(J^3)$，所以 $\sqrt{t_a}G_{ad,t}/h\to\prod_{i\in\gamma}t_i$，在积分域上一致。每个步子集仍给出同一个 $G_{ad,t}$。现在让 $l$ 增大，(3) 的常数必须无界。整图只有一个面点，仍满足[单关节点界](plane.md)，故这个反例的损失来自过细的分组。

## 时间擦圈后的精确求和

以下分组能消掉上述叶边和一切不含面点及外端的单关节附图。内点集合记 $V$，对步行 $\gamma$ 作时间顺序的擦圈得到一条简单路 $\xi$。从 $c$ 的最后一次访问开始，取其下一步，再从该新点的最后一次访问向前一步，依此直到 $a$，即得同一 $\xi$。把 $A_\gamma,B_\gamma,C_\gamma$ 在这一组内分别求和，记作 $A_\xi^{\rm er},B_\xi^{\rm er},C_\xi^{\rm er}$。

固定所有 $\psi$ 角，写 $E_W$ 为面内边指数。对 $V$ 上的内边、连面边分别置

$$
 A_{ij}=J_{ij}\cos(\psi_i-\psi_j),\qquad
 b_i=\sum_{w\in W}J_{iw}\cos(\psi_i-\psi_w).
$$

不相邻处和对角处 $A_{ij}=0$，平行耦合相加。以 $p_i$ 为独立 Laplace 变量，置

$$
 Q=\operatorname{diag}(p)-A,\qquad R=Q^{-1},\qquad
 M_\xi=\left(\prod_{(i,j)\in\xi}A_{ij}\right)\frac{\det Q_{V\setminus\xi}}{\det Q},
 \qquad
 H=\frac{\exp(b^\dagger R b)}{\det Q}.
$$

$Q_U$ 表示主子矩阵，空行列式为一。写 $\mathcal J$ 表示对每个 $p_i$ 作逆 Laplace 变换并在各半径平方等于一处取值。等价的代数定义是展开为 $p_i^{-1}$ 的级数，把每项 $\prod_i p_i^{-n_i-1}$ 换为 $\prod_i1/n_i!$，再求和。以下各式在乘上 $H$ 后每个逆幂的指数都至少为一。于是

$$
 \boxed{\begin{aligned}
 A_\xi^{\rm er}
 &=Z^{-1}\int d\psi\,e^{E_W}
   \cos(\psi_c-\psi_a)\,\mathcal J[M_\xi H],\\
 C_\xi^{\rm er}
 &=Z^{-1}\int d\psi\,e^{E_W}
   \cos(\psi_c-\psi_d)\,\mathcal J[M_\xi (Rb)_a H].
 \end{aligned}}                                                            \tag{4}
$$

对于 $B_\xi^{\rm er}$，固定所有内点 $\alpha$ 及面上 $\psi$，改用

$$
 A'_{ij}=J_{ij}\cos(\alpha_i-\alpha_j),\qquad
 b'_i=\cos\alpha_i\sum_{w\in W}J_{iw}e^{\mathrm i\psi_w}.
$$

沿用带撇的 $Q',R',M'_\xi,H'$。则

$$
 B_\xi^{\rm er}
 =\frac2Z\int d\alpha\,d\psi_W\,e^{E_W}
 \cos\alpha_a\cos\alpha_c\,\mathcal J[M'_\xi H'].                              \tag{5}
$$

各角均用归一化 Haar 测度。尽管每个组的最终值非负，固定角后的积分核仍可能异号。

### 变换与擦圈

先看 (4)。固定 $\psi$ 后，令 $x_i=\sqrt{t_i}e^{\mathrm i\alpha_i}$。余图的非面内指数是 $x^\dagger A x+2\operatorname{Re}(b^\dagger x)$。在每个内点以 $dt_i\,d\alpha_i/(2\pi)$ 积分等于复平面 Lebesgue 测度除以 $\pi$。取 $p_i$ 充分大，乘 $\exp(-\sum_i p_i t_i)$ 后在正半轴作 Laplace 积分。配方得 $H$，再插入 $x_a$ 得 $(Rb)_a H$。在第二行中余下相位为 $e^{\mathrm i(\psi_c-\psi_d)}$，实部即为式中余弦。第一行是 $e^{\mathrm i(\psi_c-\psi_a)}$。

轨道在点 $i$ 的积分因子 $(1-t_i)^{k_i-1}/(k_i-1)!$ 是与 $s^{k_i-1}/(k_i-1)!$ 的卷积在总半径平方一处的值。其 Laplace 乘子为 $p_i^{-k_i}$，未触及处乘子为一。每个有向步在提取首尾相位后贡献 $A_{ij}$。故要计算

$$
 \sum_{\gamma:\operatorname{LE}(\gamma)=\xi}
 \prod_{(i,j)\in\gamma} A_{ij}\prod_{i\in V} p_i^{-k_i}=M_\xi.                \tag{6}
$$

依次写 $\xi=(v_0,\ldots,v_m)$，$V_j=V\setminus\{v_0,\ldots,v_{j-1}\}$。按最后离开时刻分割，步行唯一分成每个 $V_j$ 内从 $v_j$ 出发又返回它的任意闭步行及两次闭步行间的一步。包括终点 $v_m$ 上的闭步行。由几何级数，该处所有闭步行的权和是 $(Q_{V_j}^{-1})_{v_jv_j}$。这些逆矩阵元等于 $\det Q_{V_{j+1}}/\det Q_{V_j}$，相乘即为 (6)。上述变换也可全按幂级数进行。在 $1/p_i$ 的一个公共小多圆盘内，去掉显式逆幂后剩余函数解析且一致有界，角度取值在紧集。系数至多指数增长，$\mathcal J$ 附加的各点阶乘分母保证绝对收敛。用 $|A_{ij}|,|b_i|$ 作上界也同样成立。

对 (5) 改用 $x_i=\sqrt{t_i}e^{\mathrm i\psi_i}$。前置相位为 $e^{\mathrm i(\alpha_c-\alpha_a)}+e^{\mathrm i(\alpha_c+\alpha_a)}$，取实部得 $2\cos\alpha_a\cos\alpha_c$。其余论证相同。

### 消去单关节附图

设一组左内点 $Y$ 不含 $a,c$，没有连面边，且仅通过一个左内点 $j\notin Y$ 与其余图相接。则在左右两半同时删去这组点及相关边，**每一条简单路上的三个归一化读数保持不变**。简单路不进入 $Y$。在 (4) 中取 $r=(A_{ij})_{i\in Y}$，令 $s=r^\top Q_Y^{-1}r$。消去 $Y$ 后，Schur 补只在余图里作 $p_j\mapsto p_j-s$，而行列式另乘 $\det Q_Y$。$b_Y=0$，故 $b^\dagger R b$ 和 $(Rb)_a$ 仅受此平移。$M_\xi$ 中的两行列式约掉了同一 $\det Q_Y$，若 $j\in\xi$，分子本来就与 $p_j$ 无关。于是 $\mathcal J$ 对 $p_j$ 作逆变换时，平移只额外给出 $e^s$，留下附图因子

$$
 \mathcal J_Y\left[\frac{\exp(r^\top Q_Y^{-1}r)}{\det Q_Y}\right].
$$

再积分 $\psi_Y$，按刚才的复高斯公式，它恰为左右两份附图在根处角度固定的配分函数，此处根取 $\alpha_j=0$。由于两份只与各自的根相连，整体旋转使该因子与根角无关，并与 $Z$ 中的同一因子相消。(5) 同理，改为固定根处 $\psi_j=0$。所以附图引发的任意多次回游在 (4)–(5) 中已经精确相消。

尚不清楚用 $A_\xi^{\rm er},B_\xi^{\rm er},C_\xi^{\rm er}$ 替换 (3) 中逐步行的读数后是否存在统一比较。附图经两个不同内点接入时，Schur 补一般也改变非对角元，单关节论证不能直接推广。

## 同一组变量下的整图公式

还可不分路径，保留第二条通向面的开线。仍固定 $\psi$，沿用 (4) 中的无撇矩阵，记 $\mu=Rb$，定义线性泛函
$$
 \mathcal L(F)=Z^{-1}\int d\psi\,e^{E_W}\mathcal J[H F].
$$
若 $C_{ij}=\cos(\psi_i-\psi_j)$，则
$$
 \boxed{\begin{aligned}
 1&=\mathcal L(1),&
 h&=\mathcal L(C_{ad}\mu_a),\\
 u-v&=\mathcal L(C_{ac}R_{ac}),&
 u+v&=\mathcal L(C_{ac}(R_{ac}+2\mu_a\mu_c)),\\
 I&=\mathcal L(C_{cd}R_{ac}\mu_a).
 \end{aligned}}                                                             \tag{7}
$$
这里 $C_{ij}$ 是余弦，区别于带路径下标的积分。确实，复高斯变换中的 $\operatorname{Re}x,\operatorname{Im}x$ 独立，均值为 $\mu,0$，各自协方差为 $R/2$。半径均回到一后，$u-v,u+v$ 分别插入 $2C_{ac}\sin\alpha_a\sin\alpha_c$ 与 $2C_{ac}\cos\alpha_a\cos\alpha_c$，$I$ 插入 $2C_{cd}\cos\alpha_a\sin\alpha_a\sin\alpha_c$，已利用 $\alpha\mapsto-\alpha$ 对称性。代入高斯矩即得。最后一行也从 (4) 用 $\sum_\xi M_\xi=R_{ca}$ 得到。

式 (7) 中所有显式乘积在作最终的 $\psi$ 积分后均有非负级数系数。将每个 $R$ 展开为步行，把 $\exp(b^\top R b)$ 展开为端点在面上的步行族，把
$$
 (\det Q)^{-1}=\prod_i p_i^{-1}
 \exp\!\left(\sum_{n\ge1}\frac1n
 \operatorname{tr}\big[(\operatorname{diag}(p)^{-1}A)^n\big]\right)
$$
展开为闭步行族，所得余弦积的 Fourier 系数都非负。这样 $u+v$ 还计入两条各自终止于面的开线，远多于 (5) 只保留不碰面的那部分。但 $\mathcal J$ 在任意平方多项式上并不保持正性。例如单变量下 $\mathcal J[p^{-1}(1-p^{-1})^2]=-1/2$。因此不能直接对 $\mathcal L$ 作一般的 Cauchy–Schwarz。

## 擦圈分组的一种可证情形

若删去物理图上的 $c$ 使 $a$ 与 $b,d$ 分离，且左内区只有一条 $c$ 到 $a$ 的简单路 $\xi$，则
$$
 C_\xi^{\rm er}\le h A_\xi^{\rm er},\qquad
 (C_\xi^{\rm er})^2\le h^2 A_\xi^{\rm er} B_\xi^{\rm er}.
$$
这包括上面逐步行反例的整族树。确实，给定 $z_c$ 后 $\mathbb E[z_a\mid z_c]=u z_c$，故 $h=uG_{cd}$，且
$$
 2I=u(h-F_{cc;bd}),\qquad F_{cc;bd}=\langle z_c^2\bar z_b\bar z_d\rangle .
$$
[同点融合界](../switch/identity.md)给 $h F_{cc;bd}\ge v^2G_{cd}^2$，所以 $2I\le uh(1-(v/u)^2)\le2h(u-v)$。若 $uh=0$，则由 $0\le2I\le uh$ 直接得到结论。这个线性界本身不要求简单路唯一。路唯一时，由 (1)–(2) 得 $C_\xi^{\rm er}=I$ 且 $B_\xi^{\rm er}\ge A_\xi^{\rm er}=u-v$，代入即证。
