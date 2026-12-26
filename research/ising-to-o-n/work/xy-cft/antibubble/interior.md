# 正场内半径的重叠与远二荷状态

**研究推导，待复核。** 取[正场中介](mediator.md)的三维临界自由 XY 及非零全格距磁场极限，齐次正场 $c_*a_s\le m\le\epsilon_0 a_s$，交点 $x=0$。仍记 $C_h,C_0,C$ 为带场、撤场、共同自由场端 $\star$ 的磁矩，$U=C_h(2x)$，$g_r=a_r^2$，$q=2\Delta$。在 $r\to\infty,\ r/s\to0$ 的内半径上得到[无穷远二荷](../endpoint/tail.md)的同一状态。这样可以使用该状态的[实重叠混合](../endpoint/order.md)，不需要正场无限体积对配对事件有唯一极限。

## 中性词

设 $H$ 为 $n$ 枚正、$n$ 枚负的普通位置表，位置互异且不含原点，$H_r$ 表各位置乘 $r$ 并取整的格点表。对任意形状紧集及 $1\le p<\infty$ 有
$$
 \boxed{\quad
       D^h_r(H)=\frac{C_h(2x+H_r)}{U g_r^n}
                      \ \longrightarrow\ D_\infty(H)
                              \quad\text{在 } L^p .
         \quad}                                                    \tag{1}
$$
测度是各位置的 Lebesgue 乘积。$D_\infty$ 是零场上先取磁极限，再在正第一轴把一枚负二荷送到无穷远所得的核。除数 $g_r^n$ 在这里始终取零场单位。

先记一个估计。$z$ 距原点同阶于 $t$，$r\ll t\ll s$，则
$$
       |C_h(2z+H_r)-U C_h(H_r)|
                   \lesssim U g_r^n (g_t/g_r).                     \tag{2}
$$
$n=0$ 时左边为零。以下省略 $H_r$ 的下标。由[差向交换](../../switch/identity.md#定向数)，
$$
 \begin{aligned}
 |C_h(z+H)-m C_h(H)|
           &\le\sum_{u\in H_+}G_{zu} C_h(H-u)
               +\sum_{v\in H_-} G_{zv} C_h(H+v)
                               \lesssim g_t m g_r^{n-1},\\
 |m C_h(2z+H)-U C_h(z+H)|
           &\le\sum_{u\in H_+} C_h(z+u) C_h(2z+H-u)\\
           &\quad+\sum_{v\in H_-} C_h(2z-v) C_h(z+H+v)
                               \lesssim U m g_t g_r^{n-1}.
 \end{aligned}
$$
这里 $H_\pm$ 分别列出正负腿的位置。第二行的两份输入为 $2z-2\star+H,z-\star$ 或 $2z-2\star,z-\star+H$，在差向均从 $z$ 出发。到 $\star$ 的部分一一对应，余项分别按另一端的标号放宽。首行同理少一枚共同的 $z-\star$ 背景。首行用普通 Wick。第二行用[同号比较](split.md)，有 $C_h(2z-v)\lesssim m b_t,\ C_h(z+u)\lesssim U/d_t$。又
$$
    C_h(2z+H-u)\lesssim m b_t g_r^{n-1},\qquad
    C_h(z+H+v)\lesssim (U/d_t)g_r^{n-1}.
$$
左式按[实际伙伴分组](../stress/ring.md#保留真实配对)，两枚 $z$ 如接 $\star$ 及一枚普通腿，费用 $C m b_t$；如都接普通腿，费用 $C g_t b_t$，余下还要配 $\star$，总计至多 $C g_t b_t m g_r^{n-2}$。右式在 $z-\star$ 上作[带背景配对](../endpoint/insert.md#带背景的费用)，配给另一枚 $\star$ 的一项付 $C U/(m d_t)$，其余普通配对付 $C g_r$，再乘回 $m$。代入即得 (2)。

## 用同点中介更换场端

在[正场中介 (1)](mediator.md#一个有限图内积)中增添向量 $u_H=v_{2x+H_r}$。给定有界可测权 $|f|\le1$，令
$$
          V_r=g_r^{-2n}\int f(H) u_H\,dH .
$$
可将形状紧集分成有限个小块，每块内各标签的移动范围互相分开。则 $\|V_r\|\lesssim1$，因为
$$
   [u_H,u_{H'}]
       = C_h(H_r-H'_r) C_h(2x+H_r+H'_r)/U.
$$
第二因子除以 $U$ 按[带背景配对](../endpoint/insert.md#带背景的费用)及[两层有向核 (3)](annulus.md#两层背景的有向核)至多 $C g_r^{2n}$，其中所有异号位置仍分离。第一因子在两张表同时积分后由普通 Wick 至多 $C g_r^{2n}$，因为同槽两位置独立，核的奇性可积。

取 $t=[Tr]$，$T$ 充分大且固定，用所引 $W_t$。另记 $C_\infty$ 为[真二荷及普通腿的零场分离极限](../pole/harmonic.md)，$D_y(H)=|y|^{2D_2} C_\infty(2x+H-2y)$。则
$$
 \begin{aligned}
   [V_r,e]&=\int f(H) C_\infty(-H)D^h_r(H)\,dH +o(1),\\
   [V_r,W_t]&=
      \iint f(H) C_\infty(-H)|u|^{-2D_2}D_{Tu}(H)\,dH\,d\pi(u)
                         +O(T^{-q})+o_T(1).                         \tag{3}
 \end{aligned}
$$
所有小量在 $|f|\le1$ 上一致。首行按 Gram 展开，$C_h(-H_r)/g_r^n$ 可撤场，由[实色配路](../amplitude/source.md#把二荷窗的矩带入正场)多出的项至少有两腿接场，至多 $C m^2 g_r^{n-1}$。第二行展开所得的两个因子是
$$
    \frac{C_h(2x+H_r-2z)}{g_r^n b_t^2},\qquad
    \frac{C_h(2z+H_r)}{U g_r^n}.
$$
在第二因子用 (2) 及刚才的撤场。首因子在 $z$ 平均下按[局部中性读数 (7)](mediator.md#弱场的局部中性读数)撤场，固定 $T$ 后送 $r\to\infty,\ r/s\to0$。首因子撤场以后的极限为 $|u|^{-2D_2} D_{Tu}(H)$，在形状紧集上一致有界且界与大 $T$ 无关，见[远二荷 (3)](../endpoint/tail.md#一个远处真二荷偶极)。所以 (2) 的误差在这一次极限后至多 $C T^{-q}$。

由[更换远端](../endpoint/tail.md#一致地更换远端)，$D_{Tu}(H)$ 在 $T\to\infty$ 时于形状紧集的 $L^1$ 中趋于 $D_\infty(H)$。说明方向：所引证明中可把 $Re_1$ 改为任意趋远点，仍用同一组较小尺度的中介。确实该处 (3)–(4) 只用原格的分离距离倍率，[中介内积](../pole/interval.md#两种平均向量)在任意远端的说明见[中间宽度](../pole/mesoscopic.md#两个原格中间半径)。远端的轴向比值替换为 $|Tu|$ 后，真二荷二点仍是径向纯幂，故所有方向都逼近同一组积分。

由[正场中介 (2)](mediator.md#一个有限图内积)，给定 $N$ 和 $\eta>0$，可选 $T_1,\ldots,T_N$ 充分大且两两远隔，使 $t_j=[T_jr]$ 有
$$
  \limsup_{r\to\infty,\ r/s\to0}
         \left\|N^{-1}\sum_j W_{t_j}-h_0e\right\|^2\le C/N+\eta.
$$
这是先固定各倍率，末后将倍率之比取得充分大，两次上极限的交换可用 (2) 的任意序列版本。对 (3) 平均，用 $\|V_r\|\lesssim1$，先取 $N$ 大并令 $\eta$ 小，得到 $D^h_r-D_\infty$ 在所述紧集上乘 $C_\infty(-H)$ 后的 $L^1$ 范数趋零。这里允许按该差取符号，且 $h_0>0$。由[分离中性表下界](../pole/word.md)可除去 $C_\infty(-H)$。$D^h_r$ 在紧集上一致有界，由带背景配对及有向核 (3) 即得。故有 (1)。

## 实重叠的有限维矩

在物理荷 $2x-2\star,2x-2\star$ 下取[中性方向实重叠](shift.md#回到未移荷的重数表) $Q_i$。固定光滑紧支实测试 $f$，支于正第一坐标半空间，以
$$
         Y_\lambda(f)=g_\lambda^{-1}\int f(z)\,Q_{[\lambda z]}\,dz
$$
记格点读数。固定有限多个 $t$ 和测试时，$Y_{[e^{-t}r]}(f)$ 的全部固定联合矩，在依次送体积再送 $r\to\infty,\ r/s\to0$ 后，收敛到[无穷远二荷的实重叠](../endpoint/order.md#结论) $X_t(f)$ 的联合矩。

确实，给定重数独立取中性方向读数，得到 [同一背景的实重叠](../winding/dual.md#两张符号表)。$k$ 阶矩在给定格点上取 $2^{-k}$ 倍下列项之和：对总和为零的每种赋号 $H$，取 $C_h(2x+H) C_h(2x-H)/U^2$。这里 $Q_i$ 是整个增广零场图上的实重叠，$\star$ 也取自由角，重叠检验不另在 $\star$ 加腿。故必须是中性表。

固定各个时间后全部位置都在避开原点的某个紧环内。分离时按 (1) 和 $g$ 的正规变化得到所需极限，前置归一化之比给 $e^{-qt}$。恢复相近位置时，在 $P=2x-2\star$ 背景对每个表作配对上界，每对 $i,j$ 至多付 $C(G_\infty(i,j)+g_r)$。以 $g_r$ 除过后可用 $C(1+|z_i-z_j|^{-q'})$ 上界，$z_i,z_j$ 表按 $r$ 读的连续位置，$q<q'<3/2$。任一配对中每个位置只用一次，两份乘积按 Cauchy 可积，且有稍高于一次的统一矩。因此可一致删除近对角。对有限个给定时间及位置表，有限环面的矩在体积极限由物理磁矩的极限给出，不需另取配对的极限。
