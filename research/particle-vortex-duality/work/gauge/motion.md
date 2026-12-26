# 移动单极时软钉逆的定量连续性

**研究推导，待复核。** 本页给[固定高度软钉极限](anchor.md)一个同层比较式。两个背景从最细处起共用辅助核心，只改变一串短路径，因而能同时让停止高度升高。下游用于[单极余因子的幂次界](holder.md)。

## 两张位置表

取[紧支弦势](chart.md#紧支弦的极限)的整数荷列表、固定物理盒和截断 $\rho$。两张位置表为 $\epsilon x_{i,1},\epsilon x_{i,2}$，有相同荷 $d_i$，允许任意重合和抵消。令
$$
 \lambda=\epsilon\max_i|x_{i,1}-x_{i,2}|_\infty,\qquad
 a=a_h,\qquad s=a/\epsilon,\qquad r=\lambda/a .
$$
以下只需 $0<r\ll1$，特别 $s r\ge1$。取 $h$ 足够大，$N>h$。每个 $N$ 先取热力学极限，故确定核可在无限格计算。$\Delta$ 记两张表对应量之差。常数可依赖固定盒、标签数、各荷上界及 GG 参数。

第一张表用固定次序的整数坐标弦。第二张表保留这份弦，加上逐个从 $x_{i,1}$ 到 $x_{i,2}$、重数 $d_i$ 的坐标短弦。取同一物理截断，在所有路径外有固定正余量。两张表的[确定父键与调树](chart.md#只改核心的辅助父键)都把**两表实际点位的并**用作 $D_j$ 的测距集合，每张表在另一张表的位置另添零荷。重选父键及[内核行的判据](../convex/attach.md#密度与两种读法)遂完全相同，无须避开临界距离或块边界。固定倍数增加的点数只改变常数。[软钉强制性](../convex/magnetic.md#跨层极小化)只用有界个坏块，[细管](../convex/strip.md#确定联络的分离)把额外标记也作为零长度段计入。最细真实变换、动力学键的平均均照旧。

写 $Q_{\sigma,\tau}$ 为[软钉逆 (2)](anchor.md#极限算子)在第 $\sigma=1,2$ 份末端树规范中、未嵌入的算子，
$$
 Q_{\sigma,\tau}=(s^2\mathcal L_{\sigma}+I+\tau U_s)^{-1},\qquad
        U_s=\alpha_s P_s-I,\qquad 0\le\tau\le1 .
$$
$D$ 遍历 $s$ 块，$\mathfrak S_2$ 是 Hilbert–Schmidt 范数。则
$$
 \boxed{\begin{aligned}
   \|\Delta Q_\tau\|_{\rm op}+\|\Delta K_{h,A}\|_{\rm op}
                                      &\le C r^{1/2},\\
   \sum_D\|(\Delta Q_\tau)\mathbf1_D\|_{\mathfrak S_2}
                                      &\le C a^{-3}r^{1/10}.
 \end{aligned}}                                                        \tag{1}
$$
树规范的选法要成对使用。若两张表各自另选跨越整个物理盒的弦或另用不连续的核心分界，第二行的证明不能直接套用。

## 短弦与树相位

以 $d(z)$ 表物理点 $z$ 到全部标记的距离。未截断实角 $A_{C,N}$ 的差是短弦上的 $-2\pi\mathcal R^*G_{\mathbb Z^3}$ 之和。每段长至多 $C\lambda/\epsilon$。按[格核差分](green.md#粗协方差和插值)，$d(z)\ge C_1\lambda$ 时
$$
     |\nabla_{\rm lat}^p\Delta A_{C,N}(z)|
                  \le C\lambda\epsilon^{1+p}d(z)^{-2-p},
                          \qquad 0\le p\le2 .                         \tag{2}
$$
$\nabla_{\rm lat}$ 不除格距。截断后的 $A_N^0$ 也有此界。由[紧支代价](../convex/pole.md#紧支的确定场)的记号，在热力学极限有
$$
 \begin{aligned}
   \|\Delta(F-U)\|_2^2&\le C\epsilon\lambda^2,\qquad
                 |\Delta B_F|\le C\lambda ,\\
   \|\Delta f\|_\infty&\le C\lambda\epsilon^3,\qquad
                \|\Delta l_h\|_2\le C\lambda a^{3/2}.
 \end{aligned}                                                        \tag{3}
$$
确实 $F-U=D((\rho-1)A_{C,N})$，只需在离所有短弦有固定距离处按 (2) 积分。$B_F$ 用平方差及原来的 $\|F-U\|_2\le C\sqrt\epsilon$。$f$ 只支撑在截断变化带，[提升 (4)–(5)](../convex/pole.md#自由-maxwell-提升与线性项)给 $\Delta l_h$ 的逐点上界 $C\lambda a^3$ 和带外指数尾。按[曲率读数](../convex/patching.md#局部读数)，$\widehat L_h$ 作为 $D B/g_h$ 的线性函数，其系数差的二阶范数至多 $C\lambda$。

对最细站 $z$，按物理坐标记距离。在[树乘子 (2)](chart.md#只改核心的辅助父键)和终点键上有
$$
       |\Delta M_{h,N}(z)|\le C\min(1,\lambda/d(z)),\qquad
       \|\Delta V_h\|_\infty\le Cr .                                \tag{4}
$$
在标记上第一项直接用二。为证它，设 $d(z)\ge C_2\lambda$。按层看通往 $z$ 的树路中的任一枚高度 $j$ 的未调树键。被重选的键没有差。若未重选，它的全部后代读数与 $z$ 相距至多 $C_3 a_j$，且到标记距离至少 $c(d(z)+a_j)$。后一点在 $d(z)\le 2C_3 a_j$ 时用重选半径 $C_0$ 足够大，在其余情形用三角不等式。最细键没有重选，直接用 (2)。

在未重选的局部盒取第一份最细联络的小代表。第二份用同一站变换，故实势只多 $\Delta A_N^0$，在读数盒内振幅至多 $C\lambda\epsilon/(d(z)+a_j)^2$。第一份势按径向面带取至多 $C\epsilon a_j/(d(z)+a_j)^2$，当 $a_j$ 与 $d(z)$ 可比时另用大 $C_0$ 给出小常数。两者每层所需的小圈均避开支切。按[角点平均公式 (3)](chart.md#逐层极限)，这枚父键的相位差由
$$
       C\frac{\lambda}{(d(z)+a_j)^2}\sum_{i=j}^N a_i
             \le C\frac{\lambda a_j}{(d(z)+a_j)^2}
$$
控制。同一站变换造成的角点比在两份中一样。每层树路长有界，按 $a_j$ 大、小于 $d(z)$ 分别求几何和，得第一式。对终点未重选的键直接用其后代离标记至少 $c C_0 a$，同理得到第二式。

## 小球截断

暂不调树，令 $R_\sigma=(s^2\mathcal L_{A_{N,\sigma}^0}+I)^{-1}$。若 $\|F\|_2\le1$，$u=R_\sigma F$，则
$$
        \|u\|_2+s\|\nabla_\sigma u\|_2\le C,\qquad
                         \|u\|_\infty\le Cs^{-3/2}.
$$
第一式用正能量，第二式用[单列界 (5)](../convex/magnetic.md#跨层极小化)。取 $[0,1]$ 实切口 $\chi$，在距任一标记 $C_4\lambda$ 内为零，距所有标记 $2C_4\lambda$ 外为一，$C_4$ 充分大，格差分至多 $C/(sr)$。则
$$
 \|(1-\chi)u\|_2\le Cr^{3/2},\qquad
 s\|(\nabla_{\rm lat}\chi)u\|_2+
 s\|\chi(\Delta A_N^0)u\|_2\le Cr^{1/2}.                            \tag{5}
$$
相邻站错开一格也成立。前两项只用 $O((sr)^3)$ 个站。末项用 (2)，切口外的角差平方和至多 $C\lambda/\epsilon$，因径向积分 $\int_{C\lambda}^\infty x^{-2}dx=O(1/\lambda)$。

取 $u=R_1 F,\ v=R_2 G$。在
$\langle F,(R_1\chi-\chi R_2)G\rangle$ 中用两份方程，质量抵消，磁能量之差可写成
$$
 s^2\left[
  \langle\nabla_2(\chi u)-\chi\nabla_1u,\nabla_2 v\rangle
  -\langle\nabla_1u,\nabla_1(\chi v)-\chi\nabla_2v\rangle
 \right],
$$
键上的 $\chi$ 用起点值。两个差只含切口差分与键相位差，故由 (5) 在单位球上界为 $Cr^{1/2}$。补回被切掉的两项，得 $\|\Delta R\|_{\rm op}\le Cr^{1/2}$。

现在 $Q_{\sigma,0}=M_{h,N,\sigma}R_\sigma M_{h,N,\sigma}^*$。对任一 $R_\sigma$ 输出，在半径 $a\sqrt r$ 内用上确界控制模长，外部用 (4)，得到 $\|(\Delta M_{h,N})R_\sigma\|_{\rm op}\le C(r^{3/4}+\sqrt r)$。故有 (1) 的 $\tau=0$ 算子界。在其余 $\tau$ 用
$$
    \Delta Q_\tau=(I-\tau Q_{2,\tau}U_s)\,
                 \Delta Q_0\,(I-\tau U_s Q_{1,\tau})                \tag{6}
$$
及[软钉强制性](../convex/magnetic.md#跨层极小化)。以 $s$ 块归一常向量嵌入 $J_s$，由
$K_{h,A}=\alpha_s(I-\alpha_s J_s^* Q_{\sigma,1}J_s)$
得 (1) 第一行。

## 局部平方迹

取 $p=31/20>3/2$。对每个 $s$ 块 $D$ 有
$$
     \operatorname{Tr}\mathbf1_D Q_{\sigma,0}^{\,p}\mathbf1_D
                  \le C s^3\int_{[-\pi,\pi]^3}
                                  (1+c s^2|\xi|^2)^{-p}d\xi\le C .
$$
调树对对角无影响。负幂用磁邻接矩阵的二项级数，逐路取模后由普通格核支配。以 $b=\sqrt r$ 把 $Q_{\sigma,0}$ 按谱切为 $\le b$ 与 $>b$ 两份。前者右乘 $\mathbf1_D$ 后的平方迹至多 $Cb^{2-p}$。后者两端分别乘 $\mathbf1_{D'},\mathbf1_D$ 后的迹范数至多 $Cb^{1-p}$，因为可分成两份平方根分别取局部平方迹。两份背景的大谱部分之差有算子界 $Cb$，由 (1) 第一行和小谱部分的算子界。以迹范数乘算子范数控制平方迹，得
$$
   \|\mathbf1_{D'}(\Delta Q_0)\mathbf1_D\|_{\mathfrak S_2}
                   \le C b^{1-p/2}=C r^{9/80}.
$$
由[加权单列界](../convex/magnetic.md#跨层极小化)，同一左端至多 $C e^{-c d(D,D')}$，距离按块计。两界取几何平均，指数 $9/80$ 可降至任一稍小的数并保留可和尾。取 $17/160$，对 $D'$ 求和。由 (6)，对 $\Delta Q_\tau$ 的同一单块列也得 $C r^{17/160}$，因右括号的第二项乘 $\mathbf1_D$ 后有一致平方迹界，而 $\|\Delta Q_0\|_{\rm op}\le C\sqrt r$。

设 $E$ 是包住两份确定表及树乘子支撑的固定物理立方所占的块。与平坦逆逐一比较，用[远列估计 (2)](../convex/pinned.md#以齐次小质量代替末端软钉)，还得单块列界 $Ce^{-c d(D,E)}$，常数独立于 $E$ 的大小。再次取几何平均，将幂降至 $1/10$，保留到 $E$ 的固定指数尾。对 $D$ 求和只花 $Ca^{-3}$，证毕。
