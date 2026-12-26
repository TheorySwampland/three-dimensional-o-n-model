# 按条抽取的横向贯穿在几乎所有层上的二荷势

**研究推导，待复核。** 三维最近邻自由 XY 取磁化率阈值 $\beta_\chi$，假设[非零全格距磁场极限](../../../ising-to-o-n/work/xy-cft/normalization.md)。记
$$
   g_j=a_j^2=\langle z_0\bar z_{je_1}\rangle,\qquad
   b_j=\langle z_0^2\bar z_{je_1}^2\rangle^{1/2}.
$$
用[严格指数](../../../ising-to-o-n/work/xy-cft/endpoint/strict.md)及二荷正规变化，$a,b$ 的指数分别为 $-\Delta,-D_2$，$1/2<\Delta<3/4$，$2\Delta<D_2\le3/2$。起点是已有的[二荷势与外沿](../../../ising-to-o-n/work/xy-cft/amplitude/potential.md)。以下加入幂距离内任意分散测试的线性估计，并在**只给定访问支撑后**保留低势部分的权。所得限制可用在没有柱曲率上界的同一尺度上。

## 局部结论

有限图上有同向场 $h=u+v$。写 $K_h$ 为横向核，$T=K_h(u,v)\ge1$。取一条[实色横向路](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)，用其测度 $\mu_{uv,h}/T$，支撑 $S$ 包括两端。给路后附上余振幅 $p$，并取[含路的原横向 FK 簇](../../../ising-to-o-n/work/xy-cft/arm/attach.md#路径给定后的补开) $A$。边强、度数和场强有一致上界。要求半径 $L s$ 的格盒 $Q_{Ls}$ 内部是完整三维原格，内部无场，且
$$
       w=W_{\lfloor Ls/8\rfloor}\le\epsilon a_s .
$$
$W_j$ 是半径 $j$ 的立方盒外全正固定时的中心纵磁化，$L$ 足够大，$\epsilon$ 足够小。下文也允许 $Q_{Ls}$ 嵌在横向周期柱中。所有格距均取最大范数，只在嵌入盒中测量。

固定 $\Delta<d\le1$ 和 $0<\xi<1$。存在 $\eta,c,C>0$，取 $D=\lfloor s^\eta\rfloor$，定义
$$
 \begin{aligned}
   U_S(z)&=\sum_{x\in S\cap Q_{Ls}}
               b_{\min(s,\max(D,|x-z|_\infty))},\\
   \mathcal B_d(S)&=
       \sup_\lambda\sum_{z\in S\cap Q_s}\lambda_z e^{-C U_S(z)},\\
   &\quad \lambda\ge0,\quad \|\lambda\|_1\le1,\qquad
             \lambda(Q_j(x))\le(j/s)^d\quad(1\le j\le s).
 \end{aligned}
$$
允许看过全部支撑再选 $\lambda$。只须考虑支在 $S\cap Q_s$ 上的权。对充分大的 $s$，
$$
 \boxed{\qquad
   \mathbb E\,\mathcal B_d(S)
        \le C\left(\frac{w}{a_s\sqrt T}\right)^\xi.
 \qquad}                                                           \tag{1}
$$
左边控制任一坐标投影上逐层取最小势后，$e^{-C U}$ 的和除以 $s$，至多差固定因子。没有路点的层记作零。事实上每层选一个点，各给 $1/(3s)$ 即为允许的测度。还可取其中任意阈值 $U_S(z)\le H$ 上的最大允许总测度，期望上界只需将右侧乘 $e^{CH}$。这个最大总测度与该集合归一的 $d$ 维 Hausdorff 内容可比，格盒半径最小为一。取包含盒的二进树，将每一节点的容量取为自身边长与 $s$ 之比的 $d$ 次幂，与子节点容量之和的较小值，最底层只在所给集合上留容量；再从根向下分配质量即可。任意格盒用有界多个同阶二进盒覆盖，常数只依赖 $d$。

## 一次重抽只需控制线性和

先在 $Q_{\lfloor Ls/2\rfloor}$ 内计算，外部全正固定，记这张图的场为 $H$。内点一律保留实际的 $p$，称此图为余图。固定整条路和 $p$。用 $f_0$ 表居中边长 $s$ 的体窗均匀概率，$G_\infty,G_p$ 分别是全格和该盒内撤场后的**单分量**二点，后者保留 $p$。先假设
$$
   (G_\infty-G_p)(f_0,f_0)\le \delta g_s,\qquad f_0(S)\le\delta        \tag{2}
$$
其中 $\delta>0$ 充分小。取[裁剪入口估计 (3)](../../../ising-to-o-n/work/xy-cft/amplitude/entrance.md#体窗裁剪后允许任意非负入口)的 $f$，即把 $f_0$ 限在 $S$ 外且 $(G_\infty-G_p)(i,f_0)\le\sqrt\delta\,g_s$ 的位置再归一。$f\le2f_0$。各测试点处的余图纵磁化至多 $w$，可用该估计。

给定任意支在 $Q_{2s}$ 中距 $S$ 至多 $D$ 的非负测度 $\ell$，总重至多一，且 $\ell(Q_j(x))\le C_0(j/s)^d$。给余图各簇 $B$ 记
$$
    F_B=\sum_{i\in B} f_i r'_i,\qquad L_B=\sum_{z\in B}\ell_z r'_z,
                    \qquad r'_i=p_i|\sin\theta_i| .
$$
令 $P=a_s^{-1}\mathbb E[\sum_{i\in A} (f_0)_i|Y_i|\mid\gamma,p]$，读数用含路的原图。则
$$
      \boxed{\qquad
          K_{p,H}(f,\ell)\le C g_s \left(P^\xi+\frac{D^{A_0+d}}{s^d a_s}\,P\right).
             \qquad}                                                \tag{3}
$$

$A_0$ 是下文的固定局部接通指数。先说明局部余图的用法。实际余图在所选盒内的横向绝对值、未读内部 FK 边，对递增事件支配本节余图，见[外部记录的比较](../../../ising-to-o-n/work/xy-cft/channel/ward.md#余图的局部条件)。这一步保留 $p$，只将外邻的纵向幅度提高到一并钉正。另用[小接线图](../../../ising-to-o-n/work/xy-cft/arm/box.md#一个较小的接线图)，在 $i\notin S,j\in S$ 的邻接对上，若 $p_j<1/4$ 且 $r'_i\ge1/2$，给余图添独立固定概率的补开机会。这个操作在所用偏序下递增，成功的连接可在原图实现。把 $S$ 视为同一个目标，$M$ 记用此图接到 $S$ 的 $f_0$ 横向质量，使用余图绝对值。于是 $\mathbb E M\le a_s P$。局部盒内的 $S$ 可以不连通，所有接入者都能在原图借已经指定的整条路相连。

由裁剪入口估计及其任意非负端版本，
$$
       c K_{p,H}(f,\ell)\le
                  \mathbb E\sum_{B:F_B\ge c a_s} F_B L_B .
$$
固定充分小的 $c_0>0$。在 $M\ge c_0 a_s$ 上，右端至多 $C g_s P^\xi$。确实逐图和至多
$(c a_s)^{-1}\sum_B F_B^2\max_B L_B$，体窗的平方和除以 $g_s$ 有全部固定阶矩，见[剪后余图矩](../../../ising-to-o-n/work/xy-cft/amplitude/entrance.md#接到原路只剩一个截断)。由[测度型单簇矩](../../../ising-to-o-n/work/xy-cft/amplitude/content.md#测度型的单簇高矩)，$\max_B L_B/a_s$ 也有全部固定阶矩，应用 Hölder 即可。

在 $M<c_0 a_s$ 上，改用[最短入口](../../../ising-to-o-n/work/xy-cft/arm/box.md#求和)及[保护一枚标点](../../../ising-to-o-n/work/xy-cft/arm/pin.md#线点周围的局部应用)。具体地，对每个 $z$ 取所引局部重抽区域 $U_z\subset Q_{4D+6}(z)$，含 $z$ 和选中的 $S$ 点。任一由外记录决定的入口在区内接到 $S$ 的概率至少 $cD^{-A_0}$，$A_0$ 固定。在求和的簇 $B$ 中，$B$ 还未接到 $S$，每个 $z\in B$ 有
$$
              \sum_{y\in B\setminus U_z} f_y r'_y\ge F_B/2 ,
$$
因 $D^3/s^3=o(a_s)$。用 $r'_z\le1$，按这些 $y$ 和 $z$ 将和上界为两倍的入口事件加权和，权为 $f_y r'_y\ell_z$。入口事件只读取外部，要求从 $y$ 可到 $U_z$，删该区后 $y$ 不能到 $S$，删区后的接线质量仍小于 $c_0a_s$。入口取最短者，追加其在区内接通只付 $CD^{A_0}$。将候选 $z$ 先按边长 $D$ 的格块分组，每格只需选使去掉 $\ell_z$ 后上述入口权期望最大的一个 $z$，整格质量至多 $C(D/s)^d$。这个选择是在给定路径与 $p$ 之后、抽余图以前作的。再将格块分成固定多批，每一批入选的区域两两不交。对固定 $y$ 每批至多一个区域会成功，由所引最短入口的严格长度比较。成功必有 $y$ 已接到 $S$。所以一批对全部 $y$ 的成功权期望至多 $2\mathbb E M$，直接保留接入后的质量即可。加回格块权和重抽代价，总和至多 $C D^{A_0}(D/s)^d a_s P$。这是 (3) 的第二项。取 $\eta(A_0+d)<d-\Delta$ 使括号中的系数有界，且要求 $D^3/s^3=o(a_s)$。本节保留了低响应时的实际接入质量，无需付与 $P$ 无关的误差。

## 固定支撑和逐层自选

记 $m$ 为抽路前的纵磁化。盒内 $Q_{2s}$ 的各点 $m_i\le w$。先证
$$
                 \Pr\{\text{(2) 不成立}\}
                         \le C w^2/(T g_s).                         \tag{4}
$$
用 $C_h(i,j)=\langle z_i\bar z_j\rangle_h$ 及路后 $C_h^p$ 记原有限图的复二点，包括端点的振幅。由[一对位置的损失 (1)](../../../ising-to-o-n/work/xy-cft/pressure/fractional.md#一对位置的损失)及同号矩界，
$$
    0\le \mathbb E(C_h-C_h^p)(i,j)\le 2m_i m_j/T .
$$
在 $f_0$ 上，$C_h(i,j)\ge2G_\infty(i,j)-w^2$，可先留下一张完整邻域的自由盒，再与其外全钉的横向核比较，见[局部完整性的证明](../../../ising-to-o-n/work/xy-cft/channel/trace.md#幂距离与稀疏支撑)。反过来，在 $C_h^p$ 中把 $Q_{\lfloor Ls/2\rfloor}$ 外全钉正，只使复二点增加。此时内部的纵磁化至多 $w$，故
$$
                    C_h^p(i,j)\le 2G_p(i,j)+w^2
$$
由[横向核夹逼](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)及同号矩界得出。于是 (2) 第一项失败时，$(C_h-C_h^p)(f_0,f_0)\ge\delta g_s$，只须 $\epsilon^2\le\delta/2$。第二项用同点 $1-C_h^p(i,i)=1-p_i^2$；给定步列后，已访问点的此量期望有固定正下界，见[实际命中](../../../ising-to-o-n/work/large-charge/defect.md#三个精确读数)。两项合起来得到 (4)。

给定 $S$ 选 $\lambda$，将每枚质量在半径 $D$ 的格盒中均匀摊开得到 $\ell$。它满足 (3) 所用增长条件，对 $j<D$ 用 $C(D/s)^d(j/D)^3$ 即可。置 $V=Q_{\lfloor Ls/2\rfloor}$，
$$
       R_p(y)=\sum_{x\in S\cap V}
                b_{\min(s,1\vee|x-y|_\infty)}(-\log p_x).
$$
在 (2) 成立时，对每个 $y\in Q_{2s}$ 有
$$
                 K_{p,H}(f,y)\ge c g_s e^{-C R_p(y)} .             \tag{5}
$$
确实，未削弱时对所有 $i\in\operatorname{supp} f_0$ 有 $K_H(i,y)\ge c g_s$，由留盒及 $w\le\epsilon a_s$。按[测试路的 Jensen 公式](../../../ising-to-o-n/work/xy-cft/channel/potential.md#用另一路作测试)和[二荷势](../../../ising-to-o-n/work/xy-cft/amplitude/potential.md#给定路径的局部势)，得到 (5)。这里 $f$ 在读到 $p$ 后确定，逐个 $p$ 的论证只用 $f\le2f_0$，无需求 $f$ 与 $p$ 独立。

在条件于 $S$、不再给定重访次数时，由[保留支撑的两次删除 (3)](../../../ising-to-o-n/work/xy-cft/channel/potential.md#保留边支撑的两次删除)，$\mathbb E[-\log p_x\mid S]\le C$。再对 $y$ 在 $Q_D(z)$ 上平均，有
$$
         \mathbb E_{y,p\mid S} R_p(y)\le C U_S(z).
$$
对 $|x-z|_\infty\le2D$ 的项用 $D_2<3$，远项用固定比例比较。故对每个这样的 $\lambda$，
$$
 \sum_z\lambda_z e^{-C' U_S(z)}
    \le \mathbb E\left[\sum_y\ell_y e^{-C R_p(y)}\ \middle|\ S\right].
$$
在右侧坏事件上只付一，其余用 (5) 和 (3)。令 $\lambda$ 对每个 $S$ 取最优，再对支撑平均。[含路原簇的一阶矩](../shell/palm.md#不带加项的比较)给 $\mathbb E P\le C w/(a_s\sqrt T)$。合用 (4) 及 Jensen 就得 (1)。

## 同一半径的柱

取[标准柱](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)，长度 $2R+2$，横截面为边长 $8R+1$ 的正方形。假定沿所考察的半径
$$
       W_{\lfloor R/1000\rfloor}\le A_0' a_R                         \tag{6}
$$
其中 $A_0'$ 固定。为免侧壁，**仅在这条推论中**给两个横向都补上周期边。原曲率与新曲率分别写成 $T_R,\widehat T_R$，由[两端相位单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)，$T_R\le\widehat T_R$。以下概率是新柱上 $\mu_{uv,h}/\widehat T_R$，没有按中段访问加权。

选固定充分大的 $L$，取 $s=\lfloor R/(4L)\rfloor$。在 $|x_1|\le R/3$ 的中段以有界多座半径 $s$ 格盒覆盖，外扩 $L$ 倍仍完整。$W_{\lfloor Ls/8\rfloor}\le A_0' a_R$，由正规变化使 $L$ 足够大即可用 (1)。在中段把 $U_S$ 的求和扩至 $S$ 落在 $|x_1|\le 2R/3$ 的部分，距离用横向周期距离，记新势为 $\widehat U$。因此
$$
 \mathbb E\,\frac1R\sum_{|j|\le R/3}
       \exp\left[-C\min_{z\in S:\,z_1=j}\widehat U(z)\right]
                      \le C (1+\widehat T_R)^{-\xi/2}.              \tag{7}
$$
这是把 (1) 的逐层版对有限多个盒相加。每条贯穿在各层至少有一个点。因而若 $T_R\to\infty$，除去期望比例趋零的层，**该层所有路点**都有 $\widehat U(z)\ge c\log T_R$。更一般地，门槛可取 $c\log(1+\widehat T_R)$，例外比例期望为 $O((1+\widehat T_R)^{-\xi/4})$。

记 $N$ 为 $|x_1|\le 2R/3$ 内的不同路点数。每层任取一个 $z_j\in S$，对固定 $x$，按层差和 $D_2>1$ 有
$$
     \sum_{|j|\le R/3} b_{\min(s,\max(D,|x-z_j|))}
             \le C\left[D b_D+\sum_{k=D}^s b_k +R b_s\right]
             \le C' D b_D.
$$
这里仍用横向周期距离。先按层 Jensen 再用 (7)，得到
$$
 \boxed{\qquad
      \mathbb E \exp\left(-C N D b_D/R\right)
                   \le C(1+\widehat T_R)^{-\xi/2}.
        \qquad}                                                     \tag{8}
$$
所以在 (6) 下，只要沿所考察的半径存在固定 $M,c>0$ 使按条抽取的周期贯穿以至少 $c$ 的概率满足 $N\le M R/(D b_D)$，原柱曲率就有统一上界。更弱地可以只要求 (7) 左侧有正下界。这是关于小尺度拥挤的检验，允许路径在其余层上有任意多的点。尚未由磁极限得出 (6) 或排除 (7) 所刻画的拥挤。

## 按整层积分的幂次上界

仍只在 (6) 的半径上。任取
$$
         \frac{2}{2+D_2-2\Delta}<p<1.
$$
有
$$
  \boxed{\qquad
       T_R\log^p(2+T_R)
             \le C_p (R^2 b_R)^p\,D b_D^p .
       \qquad}                                                      \tag{9}
$$
$D=\lfloor s^\eta\rfloor$ 如上，可取 $\eta$ 充分小以使右边趋向无穷。对比用每条路在每层至少有一点的下界，这里多出 $D b_D^p=R^{-\eta(pD_2-1)+o(1)}$，其中 $pD_2>1$。

令 $N_k$ 为第 $k$ 层上的不同路点数。先对横向周期柱的未归一测度 $\widehat\mu$ 说明
$$
          \int N_k^p\,d\widehat\mu\le C_p(R^2 b_R)^p,
                                    \qquad |k|\le 2R/3.            \tag{10}
$$
用[小目标的分数矩 (3)](../../../ising-to-o-n/work/xy-cft/pressure/fractional.md#按目标的覆盖数计费)的平面情形。可将一层用固定多个边长在 $r/20$ 到 $r/10$ 的方块覆盖，$r$ 是 $R$ 的充分小固定比例。对每块取半径 $N=\lfloor R/8\rfloor$ 的完整邻域，$r\le N/1000$，$W_{\lfloor N/8\rfloor}\le\epsilon_0 a_r$，依 (6) 可达到。检测点在同一层距块心 $r$ 处，实际复二点下界由留盒及增边增场取得。为处理周期边，分数矩证明中路后核的损失仍直接用上文 (4) 的有限图恒等式；访问时间及标记后读数在[切开标点](../../../ising-to-o-n/work/xy-cft/pressure/marked.md#保留被选格点)以前只用有限图。切开后所需 $\langle z_x^2\rangle_h$、$C_h(2x+w-y)$ 等磁矩是整荷余弦，可先把上述邻域以外全部正钉，再用原格内区估计。故原分格证明及每点时间和命中的比较均适用，系数 $W_{\lfloor N/8\rfloor}^2/g_r$ 有界。各块用 $p<1$ 的次可加性相加便得 (10)。

当 $\widehat T_R$ 超过固定大常数时，由 (7)，在路和均匀中层 $j$ 的联合概率下有至少一半的概率使该层最小势至少为 $c\log(2+\widehat T_R)$。逐路对每个这样的 $j$，用任一层内路点作中心，
$$
    c^p\log^p(2+\widehat T_R)
       \le C_p\sum_{|k|\le 2R/3}
             b_{\min(s,\max(D,|k-j|))}^p N_k^p .
$$
对路用 $\widehat\mu$ 积分，按 $j$ 平均。由于 $pD_2>1$，按 $j$ 求和的二荷权至多 $C_p D b_D^p$。代 (10) 得到 (9)，实际上左侧可以保留 $\widehat T_R$。这里上界仍随半径增长。
