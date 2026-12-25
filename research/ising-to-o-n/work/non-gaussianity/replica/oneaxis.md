# 一根真实横轴给出的有号接触预测

**研究推导，待复核。** 取[参考角图预测](../reconnect/angular.md#结论)的三维最近邻零场球面、偶周期磁化率端点、W、磁盒和上指数二及两尺度条件。这里用 $N=3$，$r\ll t$，$c_t/c_r$ 有正下界，$tg_t/(rg_r)\to1$，对内端 $r$ 采用[近胞选择](../reconnect/cell.md#内端的选择)。先送偶周期热力学体积。沿[合并词](../reconnect/clusterword.md#结论)中的 $\kappa$ 存在的子列。以下 $v_i=v(i/t)$，$v\ge0$ 光滑，支在原点的小盒内。

## 结论

取[参考外窗](retreat.md#目标与缺口) $f=[f_D]_t$，$D$ 先固定且充分大。给出真实普通桥 $\gamma:f\to f$，实际时间为 $T_i$。在末图 $q=1-T$ 抽出一根实际磁轴 $Y=\sqrt2\,s^2$，记联合测度为 $\widehat\mu$。另一平面上取 $z=s^1+\mathrm i s^3$，其合计平方半径为 $\rho=q-Y^2/2$。给定 $Y$，圆周图的相互作用用这份真实半径。写
$$
    P_i=\sqrt{g_t}\tau_i h_r,\qquad
    p_i=\sqrt{g_t}\tau_i h_{\eta t},\qquad
    V_i=[z_i\bar z_{P_i}]_\rho,\qquad
    L=\frac1{t^3b_t}\sum_i v_i T_i .
$$
$\eta>0$ 是先固定的小二进数，两个母窗均在 $(8,9)^3$ 内、非负光滑、中心势为一。取 $L$ 及 $V_i$ 所用的格点在同一参考图上。

给任意 $|a_i|\le1$ 的确定表，定义
$$
    D(a)=\frac1{t^3u_4(t)}\sum_i a_i v_i T_i Y_i V_i,\qquad
    A=\frac1{t^3u_4(t)}\sum_i v_i T_i Y_i V_i Y_{p_i}.
$$
则
$$
  \boxed{\begin{aligned}
     \limsup_{\rm 格距}\sup_a\int D(a)^2\,d\widehat\mu &<\infty ,\\
     \lim_{\eta\downarrow0}\limsup_{\rm 格距}
             \int\left(A-\frac{\kappa}{2\sqrt2}L\right)^2
                     \,d\widehat\mu &=0 .
  \end{aligned}}                                                     \tag{1}
$$
也可把 $V_i$ 换为 $\rho$ 在 $tQ_l$ 诱导的自由圆周图读数 $V_i^l$，$l\ge1$ 固定。这里的真实半径仍扣了整条原桥。只扣其中一段时的另一个问题见[另读一份半径](../reconnect/virtual.md)。

## 按两处根展开

给定 $|Y|$，符号是零场铁磁 Ising，故每个偶次磁矩非负。圆周读数只依赖振幅。因此 $A$ 的各位置乘积在对 $Y$ 的符号积分后均非负，$D(a)$ 的平方也可按 $a_i=1$ 上控。对 $(i,j)$，用圆周角度的 Ginibre 不等式给
$$
 V_i V_j\le \tfrac12\Re
        [z_i z_j \bar z_{P_i}\bar z_{P_j}
                 +z_i\bar z_j\bar z_{P_i} z_{P_j}]_\rho .             \tag{2}
$$
在乘 $Y_iY_jY_{p_i}Y_{p_j}$ 以前先对符号取条件均值，即可应用 (2)。

把 $T_i T_j$ 用[时间切口](../traceaxis/active.md#普通链的绝对时间)开回三根实际桥，暂取 $i\ne j$。记 $S_{ij},R_{ij},D_{ij}$ 为[两处真实表](../reconnect/angular.md#异胞的两次标记)的三份读数，每份均有 $if,ij,jf$ 两种次序，均含 $iP_i,jP_j$。三份余下的接法依次为
$$
                  (ip_i,jp_j),\quad(ip_j,jp_i),\quad(ij,p_i p_j).
$$
在 (2) 中两项均含 $iP_i,jP_j$ 各一次，故
$$
    \int T_i T_j Y_i Y_j Y_{p_i}Y_{p_j} V_i V_j\,d\widehat\mu
             \le S_{ij}+R_{ij}+D_{ij}+E_{ij}.                        \tag{3}
$$
$E_{ij}$ 是把这三份的 $iP_i,jP_j$ 换为 $iP_j,jP_i$ 或 $ij,P_i P_j$ 的非负余项，每项系数至多一。去掉两枚 $p$ 时只剩 $ij$ 互接，$P$ 的三种取法相同。这些等式按实际坐标和球面配对计算，实轴 $Y$ 与圆周两种方向都正交。

给定 $Y$ 后，第一条余图圆周桥只有两个端。乘回 $Y_iY_{p_i}$，即把 $iP_i,ip_i$ 两条臂各自染一种颜色。故对 $L$ 的混合矩有
$$
     \int T_i T_j Y_i Y_{p_i} V_i\,d\widehat\mu=J_{ij},
$$
即所引两处真实表的单根读数。每根外腿在此只出现一次，未多出两种分派的倍数。

## 位置分开与靠近

令 $x=i/t,\ y=j/t,\ F=G*f_D$，记
$$
             K(x,y)=2 F(x)G(x-y)F(y),\qquad
             I=\iint v(x)v(y)K(x,y)\,dx\,dy .
$$
在任一固定分离紧区，先送格距，再送 $\eta\downarrow0$。据[分离位置的配对系数](../reconnect/angular.md#两个位置分开时的极限)，
$$
  \begin{aligned}
    \limsup (S_{ij}+R_{ij}+D_{ij}+E_{ij})/K_4(t)
                               &\le\kappa^2 K(x,y)/16 ,\\
    J_{ij}/(u_4(t)b_t)&\longrightarrow \kappa K(x,y)/(4\sqrt2).
  \end{aligned}                                                      \tag{4}
$$
确实在固定小 $\eta$ 时，$E_{ij}$ 全部含有未回本根的 $P$，按该页给小窗改同号的上界趋零。$R_{ij},D_{ij}$ 在 $\eta$ 趋零时为零，因而在 (3) 给它们系数一也不改变主项。$S_{ij}$ 的系数恰好是一。

对 $d=|i-j|_\infty\le Kr$ 的两项平方和，用[同胞估计](../reconnect/duo.md)，取任意固定充分大的 $K$，两项在本页单位都消失。对 $d>Kr$，去掉两枚 $p$ 以后用[四根外腿的界 (6)](crossweak.md#去一对腿或交换两根小窗)，在 $K_4(t)$ 单位下为 $O((d/t)^{-2})$，可积，故得 (1) 第一行。

带 $p$ 时，$d\ge100\eta t$ 部分用[六根外腿的界 (1)](crossweak.md#结论)及该文的交换小窗形式，给出 $O((d/t)^{-1})$ 的可积上界。$Kr<d\le\eta t/100$ 时同一估计给出的总积分为 $O(\eta^3)$。其余一段把支撑切成边长约 $\eta t/500$ 的方块，按 (3) 左边的非负性，每块与固定个数邻块的全部乘积可由块内平方和的固定倍数控制。因此 $d\le100\eta t$ 的总上极限为 $O(\eta^3)$。

合并 (3)、(4)，并对混合项只保留正间隙，得到
$$
       \limsup\int A^2\,d\widehat\mu\le\kappa^2 I/16,\qquad
       \liminf\int AL\,d\widehat\mu\ge\kappa I/(4\sqrt2).
$$
由[普通时间二阶](../saturation/zero.md#牛顿平台)有 $\int L^2\,d\widehat\mu\to I/2$，代入平方即得 (1)。

## 只读自由盒与固定分块

换为 $V_i^l$ 后的量加上角标 $l$。圆周 Ginibre 给 $0\le V_i^l\le V_i$。因 $Y$ 的符号偶矩非负，两项平方上界不变。另一方面 $V_i^l$ 大于等于全图中只取 $iP_i$ 路留在盒内的质量，因开出路后，余图与原图的配分比随外部增边不增。故按 $Y$ 符号平均后，
$$
          0\le\int(A-A_l)\,d\widehat\mu
                         \le \nu_4^{ff}(E_P(l)) .
$$
右端由[小窗臂不逃逸](retreat.md#最内侧的一臂不逃逸)趋零。两边乘 $L$ 时先在 $L\le M$ 的部分用此估计，在余下部分用 $A,A_l$ 的二阶界及 $L$ 的固定高矩。因此混合项下界也不变。

最后对固定 $\eta$ 把支撑切成有限小块 $B$。每块用一个共同非负光滑磁窗 $p_B^-$，要求对 $i/t\in B$ 有
$$
       0\le p_i-p_B^-\le\epsilon \widetilde p_i ,
$$
其中 $\widetilde p_i$ 换用另一固定光滑非负母窗，支在 $(8,9)^3$。可在母窗下作光滑内逼近，再使块宽相对于 $\eta$ 足够小。具体地，若原母窗为 $\phi$，取光滑非负截断 $\phi_\epsilon^-\le(\phi-c\epsilon)_+$，与 $\phi$ 的一致差至多 $2c\epsilon$。块中心的平移量在该窗单位下若不超过 $c\epsilon/(\|\nabla\phi\|_\infty+1)$，用固定包络盖住支撑的小邻域即可。格点中心取整只需再留一半余量。

于是有
$$
       \limsup_{\eta\downarrow0}\limsup_{\rm 格距}
       \left\|\sum_B Y_{p_B^-}D_l(\mathbf1_B)
                         -\frac{\kappa}{2\sqrt2}L\right\|_{2,\widehat\mu}
                 \le C_D\epsilon .                                  \tag{5}
$$
确实先对 $Y$ 的符号平均，再把差的平方逐项用 $\epsilon^2$ 乘改母窗的平方上控。后者由 (1) 有界，若其中心势不为一，先按势归一即可。
