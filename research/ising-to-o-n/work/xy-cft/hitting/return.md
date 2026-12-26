# 越过格面以后仍有固定比例的返回

**原格推导，待复核。** 沿用[前缀损失](history.md)的三维零场自由 XY、$\beta_\chi$、W、图、$x,F,\mu,A,\mathbb P$。不要求 $x$ 处有任何响应下界，也不假设柱曲率 H。

## 结论

沿 $x\to F$ 读到一个到达步 $\mathcal S$，不读当次停留，不预读 $F$ 内的实际终点。最迟停在第一次进入 $Q_{\lfloor s/2\rfloor}$ 时。允许另外独立的随机数。记 $z$ 为停点，$p$ 为扣去已读时间的平方振幅。选任意固定的坐标格面方块
$$
        P\subset Q_{9s/4}\setminus Q_{5s/4},\qquad
        m=|P|\asymp s^2 .
$$
$T_P^+$ 为停后直至结束在 $P$ 的实际时间。则对于任给 $\epsilon>0$，存在 $c_\epsilon>0$，对所有充分大的 $s$，
$$
       \boxed{\quad
        \mathbb P\left\{
           \mathbb E[T_P^+\mid\mathcal S\text{ 的记录}]
                   \ge c_\epsilon m b_s
                     \right\}\ge1-\epsilon .
                   \quad}                                           \tag{1}
$$
可把 $P$ 换成任意固定一批这种面片，$m$ 表总面积，时间按重数计算，常数不依赖面片数。因而也包括任意正整数厚度的薄层及单层。若 $\mathcal A$ 是此前已知且 $\mathbb P(\mathcal A)\ge 2\epsilon$，则有
$$
        \mathbb P\{\mathcal A,\ T_P^+\ge c'_\epsilon m b_s\}
                       \ge c'_\epsilon.                            \tag{2}
$$
式 (1) 只在判据 $P$ 预先选定时使用。下面的证明其实在同一份前缀上给出 $P$ 内除去任意小比例的位置后，逐位置的停后一访下界。

[整格的单侧薄层](../arm/onepanel.md#从任意记录以后到一张薄层)要求停下以前留在面的一侧。本页允许已经到过面内任意多个位置，甚至已到离终端窗只有固定比例间距的内部。关键是按余图磁损失寻找通道，而不用实际访问数去寻找整条未触及的管。

## 余图中的格块

取 $1<\sigma<D_2$，$l=\lfloor\delta s\rfloor$，$\delta$ 是稍后固定的小常数。用[坏格计数 (1)](history.md#结论)的 $l$ 格网和边长 $10l$ 的立方格块 $D_u$。对中心在 $Q_{5s/2}$ 的格块，若
$$
         G(f_u,f_u)-G_p(f_u,f_u)\le\eta g_l,
$$
称它可用。$\eta$ 是足够小的固定正常数。对可用格块取
$$
         E_u=\{v\in D_u:(G_\infty-G_p)(v,f_u)
                              \le \eta^{1/3} g_l\}.
$$
因为起图完整，$0\le (G_\infty-G)(v,f_u)\lesssim g_s$，见[留在完整邻域](../arm/transfer.md#真实外端)。先取 $\eta$，再缩小 $\delta$，有 $|D_u\setminus E_u|\le 2\eta^{2/3}|D_u|$。每枚 $v\in E_u$ 的振幅有固定正下界，且对任意非负端权 $a$ 有
$$
          G_p(v,a)\ge c\operatorname{Av}_{w\in E_u} G_p(w,a).
                                                                    \tag{3}
$$
确实可在[体窗好行 (2)](../amplitude/point.md#三维窗)使用稍宽的行损失门槛，保留这里的集合。该证明以好行的均匀平均计费，放宽门槛只增大并集的未归一和，归一的倍数有固定界。对 $E_u$ 中一点，在本格中除去任意小固定比例的点以外，到其余点的二点均至少为 $c g_l$，亦由行损失和全格下界得到。相距至多 $2l$ 的两个中心所留 $E_u$ 交叠固定比例，因此沿可用格块链可按 (3) 传递平均值。

## 从整张面到终端窗

记 $\mathcal D$ 为所有坏中心。对 $i\in P$ 与 $y\in Q_{\lfloor s/20\rfloor}$ 作线段。若它离每个坏中心都超过 $50l$，从 $i$ 到 $y$ 按间距 $l/2$ 取点，移到最近网格中心即给一串可用格块。为便于计入两座局部测试窗，也要求 $i$ 到所有坏中心的距离超过 $100l$。所用范数为最大模，常数可统一放大。

固定坏中心 $w$，先固定 $i$，在内窗按体积均匀选 $y$，线段经过 $w+Q_{50l}$ 的概率至多
$$
                  C\min\{1,(l/|i-w|_\infty)^2\}.
$$
确实从 $i$ 所见的立体角有此上界，在距 $i$ 至多 $C s$ 内积分，先把每个格点加宽到单位格即可。对 $i\in P$ 平均，包括 $|i-w|_\infty\le100l$ 的费用至多 $C\delta^2(1+\log(1/\delta))$，按面上二进环求和。故没有所需格块链的点占比的期望至多
$$
          C_\eta\delta^{\sigma-1}(1+\log(1/\delta)).
$$
这里用[前缀损失 (1)](history.md#结论)而未对前缀附加任何位置筛选。对留下的每个 $i$，链只须有一条，长度至多 $C/\delta$。终点小窗及 $F$ 的固定邻域从未削弱，在该区域可接到 $F$ 的任意位置，链长仍至多 $C/\delta$。近 $i$ 的格块也可在 $i+Q_{20l}$ 内任意转移。以下常数可依赖固定的 $\delta$。

用边长 $l$ 的方块 $B$ 覆盖 $P$，有界重叠。在各块上方距该面 $2l$ 和 $5l$ 处各取一座边长 $l$ 的立方小窗，记为 $U_B,V_B$，均匀概率沿用相同字母。两窗各落在一座离 $i\in B$ 至多 $10l$ 的格块内。记其落在对应 $E_u$ 的部分为好点。取 $i$ 所在最近格块并要求 $i$ 本身也是好点。由[单行损失 (2)](history.md#结论)，不满足最后要求的点占比期望至多 $C_\eta b_s/b_l$，因为该格块的均匀概率逐点受 $C f_{i,12l}$ 控制。取 $c_0$ 时可预留这一固定放大倍数。

在这些条件下，记 $A_j=G_p(z,j)$。对两座小窗的好点集合 $E^U,E^V$，
$$
  A_i\gtrsim_\delta G_p(z,F)
               +\operatorname{Av}_{E^U}A_j
               +\operatorname{Av}_{E^V}A_j,\qquad
  G_p(j,y)\gtrsim_\delta g_s
          \quad(j\in E^U\cup E^V,\ y\in\operatorname{supp}F).       \tag{4}
$$
首式逐步用 (3)，终端窗以固定多座完好格块覆盖。后一式从 $y$ 所在的完整格块出发，以 $y$ 为另一端，对该格块内的平均先用留盒下界，再沿链传回。

## 在余图合并一枚弱腿

写 $H_{uv}^p(i)=C_p(2i-u-v)$。在起图，
$$
                   C(2i-U_B-V_B)\gtrsim g_l b_l
                             \qquad(i\in B).
$$
这是[完整管中一访 (1)](../arm/onepanel.md#只有一端和观察点之间需要保留完整管)在尺度 $l$ 的应用，必要时将两个小窗再细分固定次。分离三点的逐项上界为 $C g_l b_l$，先用 Ginibre 放大到全格，再用[分离荷二 (1)](../../large-charge/dipole.md#输入和交换)及正规变化。按[二荷损失 (3)](history.md#结论)，除去占比期望至多 $C_\sigma\delta^\sigma$ 的点后，余图仍有
$$
                   C_p(2i-U_B-V_B)\gtrsim g_l b_l.
$$
因而两窗间有固定比例的 $u,v$ 使 $H^p_{uv}(i)\gtrsim g_l b_l$。可同时限制 $u,v$ 为各自的好点，要求 $G_p(i,u),G_p(i,v)\gtrsim g_l$，并有 $A_u,A_v\lesssim_\delta A_i$。前两种坏比例由先选小 $\eta$ 及 (3) 前的行损失给出，后一项由 (4) 和 Markov 给出。还可每份记录舍去距 $z$ 至多 $20l$ 的点 $i$，至多占 $C\delta^2$。

下面核对[完整管的换腿](../arm/onepanel.md#只有一端和观察点之间需要保留完整管)在这些格块上的使用。由
$$
         H^p_{uv}(i)A_i\le H^p_{zu}(i)G_p(i,v)+H^p_{zv}(i)G_p(i,u)
$$
至少有 $c l^3$ 个小窗好点 $v$ 满足 $H^p_{zv}(i)\gtrsim b_l A_i$。固定其中一枚为 $v$，取与它相距至少 $c'l$ 的其余好点为 $E$，取 $c'$ 充分小后仍有 $|E|\gtrsim l^3$。由 (4) 选 $F$ 中至少一半的 $y$ 使 $A_y\lesssim_\delta A_i$。对其中每枚 $y$ 作以下比较。置
$$
      P_0=2i-z-v,\qquad D_{ab}=C_p(P_0-a+b)/C_p(P_0).
$$
仅在 $G_p(z,F)>0$ 的前缀上使用。对标签碰消时保留全部振幅，若使用单位振幅的背景公式，可先吸入耦合。$i,v,E,y$ 的振幅一致有正下界，$z$ 的实际振幅在比中相消。于是如原文，由在 $P_0-a+b,i-v$ 之间从 $i$ 作差向交换，取 $a,b\in E\cup\{y\}$，
$$
       D_{ab}\lesssim_\delta G_p(a,b)+g_l,\qquad
       D_{yu}\gtrsim_\delta g_l\quad(u\in E).
$$
上界中只有 $C_p(i-v-z+b)$ 用到弱腿，普通 Wick 给 $C g_l(A_i+A_b)$，再用 $A_b\lesssim_\delta A_i$。下界用 (4) 和 $D_{yu}D_{uy}\ge G_p(u,y)^2$ 的单位振幅版本。由[背景开迹一访与二访](../../switch/background.md#定理)，
$$
    c_\delta g_l^2\left(\sum_{u\in E}D_{uv}\right)^2
          \le C D_{yv}\sum_{u,w\in E}D_{yu}D_{uw}D_{wv}
          \le C_\delta D_{yv}|E| g_l^2\sum_{w\in E}D_{wv}.
$$
末步用全格二点行和。因 $D_{uv}=H^p_{zu}(i)/C_p(P_0)$ 至固定振幅倍，乘回分母并对 $y$ 平均即得
$$
                     C_p(2i-z-F)\gtrsim_\delta b_s G_p(z,F).       \tag{5}
$$

## 回到原条件律

给定停时记录，后段是 $\mu_{zF}^p/G_p(z,F)$，由[停在到达步的时间密度](../../os/vector/suffix.md#时间密度)或[停留中暂停的条件律](../arm/pause.md#停在一份前缀)得到。因而 (5) 给该点停后时间的条件均值至少 $c_\delta b_s$。上述例外点总比例的期望随 $\delta\downarrow0$ 一致趋零。先固定 $\delta$，用 Markov 令点中至少一半合格的概率不低于 $1-\epsilon$，即得 (1)。多张预定面片按总面积平均例外比例即可，不要求每张面都同时合格。若另给占比至少 $2\epsilon$ 的前缀事件，由条件均值下界得
$$
        \mathbb E[\mathbf1_{\mathcal A}T_P^+]\gtrsim_\epsilon m b_s .
$$
再用[单面时间二次矩](plane.md#结论)及 Minkowski 给 $\mathbb E[(T_P^+)^2]\lesssim(mb_s)^2$，截低尾后用 Cauchy 即有 (2)。

取 $\mathcal S$ 为首达 $Q_{\lfloor s/2\rfloor}$ 的时刻，则 (2) 中所有成功时间都来自折返。这说明只用首达后整段成功率时，必须另外处理成功全落在折返上的可能性。本页没有给出在到达下一张面以前的成功率。
