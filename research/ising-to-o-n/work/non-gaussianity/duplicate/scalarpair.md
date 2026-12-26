# 两条外段共用一张条件 Ising 图

**研究推导，待复核。** 在[两枚内刀](interior.md)中把两根外段实色合为同一根。这里先在外刀上把新桥的小量转到条件 Ising 图的端点边缘乘积，再作内刀。关键是中段改染改变了条件图上的端点对，不能在改染时保留任意依该图选择的事件。仅把边缘乘积上的小量传下去。

## 外刀读数

沿用[中段两刀](transfer.md#同一个端点对测试)的三维最近邻零场单位球面、偶周期磁化率端点及该温度的周期热力学极限、W、$3/2<\rho<2$ 的宽二荷纪录和磁链共同子列。固定有限 $N\ge3$。两根实色 $Y,Z$ 在角图，$Y$ 加场 $\lambda Y(F)$。另用一根独立实色 $B$，其平方半径给出后是单轴 Ising 图。先固定 $\lambda>0$ 取热力学及格距上极限，再取 $\lambda\to\infty$ 的上极限，合记 $\mathcal E$。

取非负非零光滑紧支磁窗 $w\le F$，$F$ 在紧区 $K$ 邻域严格正。普通桥 $w\to F$ 的真实停法 $\sigma$ 给出 $D\subset RK$，要求主桥末图上新增 $F\to F$ 桥的 $D$ 定标时间积分在零场一次均值趋零。对外刀 $k,j$ 用
$$
   \phi=F/(\alpha p_F),\qquad r_k=\phi(k/R)v_k/m_R,\qquad
   U_{kj}=\frac1{v_k v_j}
       \int J_{kj} v'_j\,d\mu^{a,\lambda}_{w,k}.
$$
这里 $a$ 是角图平方半径，$v_j=v_j(a)$ 是[角图横向行](angle.md#两处用同一平面)，$v'_j=v_j(a-L)$，$L$ 为角图从 $w$ 到 $k$ 的前段所用的实际时间。在该段上 $J_{kj}=\mathbf1_{\{\sigma<s\}}\mathbf1_D(j)$，$s$ 为段长。$m_R=R^3 b_R$。零分母取零，$0\le U_{kj}\le1$。

在单轴图上写 $B(k,i)$ 为单实色二点，实色含 $\sqrt2$ 和半径。$P(ki;jl)$ 为普通桥 $k\to i,j\to l$ 共表指定配法的质量。$V=B(r,r)$，$\pi_k=r_k B(k,r)$。则
$$
       \boxed{\qquad
         \sum_{k,j}U_{kj}\pi_k\pi_j\longrightarrow0
                              \quad\text{依概率}.
            \qquad}                                                \tag{1}
$$
收敛按 $\mathcal E$ 的顺序。这里没有使用 $V^2$ 的一致可积性。

## 标量的两种比较

对单轴零场任意确定半径图及非负腿，记
$$
      \Delta(ki;jl)=B(k,i)B(j,l)-P(ki;jl).
$$
则
$$
              0\le\Delta(ki;jl)\le 2B(k,j)B(i,l).                 \tag{2}
$$
第一式因先读 $k\to i$，各半径只减，单轴 Ising 的其余二点按 Griffiths 不增。三种 $\Delta$ 之和正是负四阶累积量，故次式用 Ising 随机流切换即可。具体对单点腿，在四源流加无源流的共同边重数中，用任一条连通两标签的路径交换两份流的奇偶。固定各边副本的编号后这是双射，副本选择的二项式数正给两流的阶乘权。因此每个二点积等于这份四源表中相应配对的两个端点分别连通的质量。四标签若分成两对连通，则三种切换有一种可作，若同连通则有三种。扣掉四点矩后剩两倍同连通质量，至多为任一二点积的两倍。重复点保留标签，零长路径也允许切换。半径因子是外腿的公共乘积。

对任意 $0\le b\le r$，还有
$$
     B(k,b)B(b,F)
       \le \langle B_k B_b^2 B_F\rangle_B
       \le 2P(kr;bF)+P(kF;br).                                  \tag{3}
$$
第一步是单轴 Griffiths，第二步按三种指定配法展开后每项只放大一枚 $b$。

## 新桥上再取一枚时间

先证
$$
     \sum_{k,j} r_k r_j U_{kj}
             \{P(kr;jF)+P(kF;jr)\}\longrightarrow0
                         \quad\text{依概率}.                       \tag{4}
$$
这两项中的 $r$ 展开在格点 $i$，记 $W=P(ki;jF)$ 或 $P(kF;ji)$。对每一份分别控制
$$
       \frac1{m_R^3}\sum_{k,j,i}\phi_k\phi_j\phi_i W
                       \int J_{kj} v'_j v_i\,d\mu^{a,\lambda}_{w,k},
         \qquad \phi_k=\phi(k/R).
                                                                    \tag{5}
$$

先限 $V,B(F,F)\le M$，两者在 $\mathcal E$ 下紧，由[单个外窗 (3)](transfer.md#将两根普通外端也换成条件窗)。还可先限 $k,j,i$ 互距至少 $\epsilon R$。确实按 (2) 和 $U\le1$，未筛选的三位置权至多为
$$
        \gamma_{ki}\pi'_j\quad\text{或}\quad\pi'_k\gamma_{ji},
        \qquad
        \gamma_{ki}=r_k r_i B(k,i),\quad\pi'_j=r_j B(j,F).
$$
$\sum|\pi'-\pi|\to0$ 依概率，由
$\sum r_j|B(j,F-r)|\le\sqrt{V B(F-r,F-r)}$。$\gamma$ 的边缘是 $\pi$，且
$$
   \lim_{\epsilon\downarrow0}\mathcal E\,\mathbb E_\lambda
                 \sum_{|i-k|\le\epsilon R}\gamma_{ki}=0 .
$$
事实上取消前缀筛选，起、终窗取 $F$，按[共用角图 (5)、(8)](angle.md#对角处只付几何平均)把 $v_kv_i$ 换成角图两臂共表质量，总误差上极限 $O(1/\lambda)$。所得正是实际桥两刀的近对，用[小胞时间界](../offdiagonal/separate.md#真实时间的高阶界)和撤场。对不同份之间的近对，用每座 $\epsilon$ 胞 $Q$ 的
$\pi(Q)^2\le V\gamma(Q\times Q)$ 即可。由此在 (5) 可作上述限制，误差依概率任意小。

给定已走段，在 $a-L$ 的角图上用 $P'(jF;iF)$ 表两条指定横桥质量。把 (5) 中 $v'_j v_i$ 换成 $P'(jF;iF)$，先估计换完后的项。放开三处互距限制，在 $W=P(ki;jF)$ 时正是主桥从 $k$ 到 $i$ 用单轴，新增桥从 $j$ 到 $F$ 用同一单轴，其余各段及场用角图。$W=P(kF;ji)$ 时，新增桥先从 $F$ 在角图到 $j$，经单轴到 $i$，再在角图到 $F$，主桥从 $k$ 起留在单轴。因此两项均含新增桥在 $D$ 的时间。按[两块拼接](../traceaxis/color.md#一份公共的底层测度)、[场的总变差及时间高矩](../saturation/zero.md#用已走路径的总变差)，固定 $\lambda$ 先送格距，换后各项一次均值趋零。

下面付替换费用。记 $H_{ij}$ 为原角图带场横向二点，$H'_{ij}$ 为扣过前段后的。由[角图恒等式 (3)](angle.md#逐路差和双角上界)及余弦的 Ginibre 正关联，
$$
    0\le v_kv_i-P^{a,\lambda}(kF;iF)\le H_{ki}/\lambda^2 .
$$
确实两端同乘 $\lambda^2$ 后，中间差为 $H_{ki}-\operatorname{Cov}(Y_k,Y_i)$。同式适用于余图。于是
$$
   0\le v'_j v_i-P'(jF;iF)
               \le v_j(v_i-v'_i)+H'_{ij}/\lambda^2 .              \tag{6}
$$
最后一项按前段积分后，除去 $1/\lambda^2$ 是角图指定两臂 $w\to k,i\to j$ 的质量。乘 $W$ 取平均时，用原图的横色 $B,Z$，这是一份三枚横向标记 $B_k Z_k,B_j Z_j,B_i Z_i$ 和普通磁腿 $B_F,Z_w$ 的配法，由[分离横向上界](../offdiagonal/transverse.md#混色分离估计)在固定分离档的格距上极限有与场强无关的界。

首项去掉 $J$ 并将 $w$ 放大到 $F$，对前段积分至多为
$v_j(v_kv_i-P^{a,\lambda}(kF;iF))$。在第一种 $W$ 下用 $W\le B(k,i)B(j,F)$，求和 $j$ 给 $B(r,F)$，在截断上有界。余下由 $H_{ki}B(k,i)/\lambda^2$ 的分离二荷界即得。在第二种 $W$ 下用 $W\le B(k,F)B(j,i)$，放开 $j$ 的限制并求和给 $B(i,r)$。将此行换成 $B(i,F)$，因角差至多 $v_k v_i$，误差至多为
$B(r,F)\sum r_i|B(i,r-F)|$，在截断上依概率趋零。此后用
$$
       B(k,F) B(i,F)\le\langle B_k B_i B_F^2\rangle_B
$$
并乘 $H_{ki}/\lambda^2$，仍是分离的横向两枚标记及两枚磁腿。先固定分离距和 $M$ 再送场强，最后放开两项限制，得到 (4)。

## 转到两份边缘

对任意点对集 $E$ 写 $E_k=\{j:(k,j)\in E\}$。取 (3) 中 $b=r\mathbf1_{E_k}$，乘 $r_k$ 后求和，得到
$$
       \sum_k\gamma(k,E_k)\pi'(E_k)
          \le \sum_{(k,j)\in E}r_k r_j\{2P(kr;jF)+P(kF;jr)\}.
$$
若右边依概率趋零，左边可把 $\pi'$ 换为 $\pi$，误差不超过 $V\|\pi-\pi'\|_1$。在 $\gamma_{kj}\le L\pi_k\pi_j$ 的部分，每行用 $\gamma(k,E_k)\le L\pi_k\pi(E_k)$，再作 Cauchy，故这部分 $\gamma$ 质量依概率趋零。在这同一部分用 (2)，
$$
      \pi_k\pi'_j\le r_k r_j P(kr;jF)+2 B(r,F)\gamma_{kj}.
$$
于是该部分的乘积质量也趋零。另一部分的 $\pi\otimes\pi$ 质量至多 $V/L$。先固定 $L$ 再放开，得 $(\pi\otimes\pi)(E)\to0$ 依概率。用 $E=\{U\ge c\}$，按 (4) 对每个 $c>0$ 都适用，再令 $c\downarrow0$，这就证明了 (1)。
