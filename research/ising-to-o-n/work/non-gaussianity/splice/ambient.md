# 任意分量的共同余表与隔开两次首达的代价

**研究推导，待复核。** [三、四分量的共同表证明](common.md)在两个地方使用振幅格条件。相隔很远的多个读数可以改用**一条**磁线的粗协方差界。这足以把两个变表误差都处理掉，也足以同时估计共同表上的多个二荷。以下由此给出全分量的首达二荷估计。由二荷到对数密度仍有一个局部的能量协方差问题。

## 结论

取[三维零场最近邻单位球面的偶周期磁化率端点](../../continuity/endpoint.md)和[该温度的周期极限态](../../continuity/sphere.md)，固定有限整数 $N\ge3$。沿用[普通桥与距离档](neighbor.md#普通桥与距离档)，先热力学后格距，不假定 W 或其它阈值识别。设
$$
      0<e\le1/100,\quad \lambda=2-e,\quad
      G(i,j)\lesssim (1+|i-j|)^{-\lambda},
      \qquad X_R\lesssim R^{1+e}.
$$
两窗 $w,f$ 用[首达两窗](../continuation/response/bridge.md#假设和桥的质量)的尺度。以 $x=\limsup\log_R X_R$ 记上增长指数，$x<1+e$ 即给上述条件。

在 $w\to f$ 普通桥上，$u_h$ 是首达高度 $h$ 的入步，$I_t$ 为位置，$\zeta$ 为总时长，$d(t,s)$ 为中段离首点的最大距离，$\mathcal C$ 表留在固定倍数盒。记
$$
   q(t,s)=1-T_{[0,t]}-T_{[s,\zeta]},\qquad
   U(q;i,j)=\langle z_i^2\bar z_j^2\rangle_q/(q_iq_j)^2,
                  \qquad z_i=s_i^1+\mathrm i s_i^2.
$$
读数含实际半径。取 $\rho=280e^2$。任意 $\epsilon_0>0$ 有
$$
 \boxed{\quad
    \frac1R\sum_{|h|\le R/4}
     \mu_{wf}\left\{\mathcal C,\,
      \iint_{\substack{t<u_h<s,\ d(t,s)\ge 2R^\rho\\ I_t\ne I_s}}
             U(q(t,s);I_t,I_s)\,dt\,ds>\epsilon_0\right\}=o(1).
 \quad}                                                              \tag{1}
$$
特别在 $x=1$ 时，$\rho$ 可换成任意正数。在 $e=1/100$ 及其充分小的开邻域内，还有另一组参数给 $\rho=17/1000$。这后一版用于文末的有条件增长结论。

## 两个分量范围都能使用的估计

以下主要考虑 $N\ge5$。使用[相邻高度的选取 (3)](neighbor.md#选出相邻高度)，相邻高度的最小间距为 $32 M$，$Q=M R^{e+5\epsilon}$，其中 $\epsilon>0$ 可任意小。所有 $n$ 个中段各自游程在 $[D,2D)$、两端距在 $[L,2L)$，$1\le L\le D\le M$。在[共同表的记号](common.md#中段的共同表)下，$i_j,b_j$ 是中段 $P_j$ 的两端，$\Lambda$ 是读完 $n+1$ 个连接段的同表测度，$q^0$ 是此时的余表，$a^2=X_R/R^3$。令
$$
        P_n^{\rm ext}=a^2\prod_{j<n}(1+|b_j-i_{j+1}|)^{-\lambda}.
$$
此处的 $P_n^{\rm ext}$ 与路径 $P_n$ 分别使用。假定 $M\ge L^{3n}$，则
$$
    \int\prod_{j=1}^n
      U(q^0;i_j,b_j) G_{q^0}(i_j,b_j)\,d\Lambda
              \lesssim_n P_n^{\rm ext}\, L^{-13n\lambda/6}.         \tag{2}
$$

确实，固定 $q=q^0$，一对位置 $i,b$ 上记 $r=q_iq_b$、$K_m=\langle z_i^m\bar z_b^m\rangle_q$。由[条件角图的二荷矩 (5)–(6)](../continuation/response/all.md#两臂以后的二荷矩)，
$$
              U G_q(i,b)\lesssim U^{5/6} K_3^{1/6}.
$$
只须积分两种乘积 $\prod_j U$ 和 $\prod_j K_3$。对 $m=2,3$ 置 $F_j=z_{i_j}^m\bar z_{b_j}^m$。可用[有限窗的协方差 (1)](../../os/vector/energy.md#仿射单点权)逐次合并，得到
$$
  \left|\prod_j\langle F_j\rangle_q
                      -\Big\langle\prod_j F_j\Big\rangle_q\right|
       \lesssim_n \sum_{s\ne t}\sum_{u\in\{i_s,b_s\},v\in\{i_t,b_t\}}
                        \frac{G_q(u,v)}{\sqrt{q_u q_v}} .          \tag{3}
$$
是将各腿写成单位方向的前两坐标再乘半径，复多项式分别取实、虚部。改变后的边强仍一致有界，余维至少二，窗大小只依赖 $n$。这里并未把异点径向导数同二荷比较。

在 $m=2$ 时给 (3) 各项补上 $\prod_j(q_{i_j}q_{b_j})^{-2}$，$m=3$ 不补。合并后的单表仍在每个根有 $m$ 条同号腿，用[指定桥 (2) 及逆幂](neighbor.md#给定一份配对)给 $C_n P_n^{\rm ext} L^{-mn\lambda}$。误差项只有一条横跨 $M$ 的新桥。在它的端点可能有 $5/2$ 次逆幂，但至少新增一次接合，$5/2<1+N/2$。其余点逆幂至多二，$2<N/2$。故同一估计给 $C_n P_n^{\rm ext} M^{-\lambda}$，由 $M\ge L^{3n}$ 可吸收。两类乘积再作 Hölder 即得 (2)。

第二项估计针对[对数和二荷增量](common.md#从小组逐级还原)。这次不需要分组，增量按任意固定顺序展开，保留全组的选时积分。固定位置后，按该文 (6) 的选时律，$W>1$ 或某个 $A_j>2A_j^0$ 的费用至多为
$$
             C_n R^{n\epsilon} P_n^{\rm ext} D^6 M^{-\lambda}.
                                                                    \tag{4}
$$
在该文的增量中只需如下两个逐余表界。用 $Z(p)$ 表方向配分。若 $v,v'$ 相异，且 $v$ 到 $i,b$ 的距离均至少为二，则
$$
 \begin{aligned}
  |\partial_{p_v}\partial_{p_{v'}}\log Z(p)|
       &\lesssim G_p(v,v')/(p_vp_{v'}),\\
  |\partial_{p_v}U(p;i,b)|
       &\lesssim \frac{1}{p_i p_b\sqrt{p_v}}
        \sum_{y\in\{i,b\},\ z\in\{v\}\cup\{v'':v''\sim v\}}
                          \frac{G_p(y,z)}{\sqrt{p_yp_z}} .
 \end{aligned}                                                       \tag{5}
$$
第一行用[两颗星的粗界 (1)](../continuation/energy/radial.md)。第二行把 $U$ 写作两处单位方向二荷除以 $p_i p_b$。对 $p_v$ 求导产生与
$\sum_{v''\sim v}\beta_*\sqrt{p_{v''}}\,\sigma_v\cdot\sigma_{v''}/(2\sqrt{p_v})$
的协方差，$\sigma$ 是单位方向。把点积按坐标展开，每项连同两处二荷至多使用三根坐标轴，故 $N\ge5$ 仍满足上述有限窗协方差界。这证明 (5)。

照[对数增量](common.md#对数增量)在不同中段各切一次，或照[二荷增量](common.md#二荷增量)在另一中段切一次。每个新切口至多有 $O(D^3)$ 种位置。超过阈值的对数增量直接付其模乘固定常数，二荷增量还要除 $A_j$，恰由选时密度中的分子抵消。其余各处 $A_l$ 用常数上界。在各增量所用的表 $p$ 上，未读的中段与未读后段**全部放开**，逐段质量至多一。由 (5) 只须在 $p$ 上新添一条距离至少为 $M/2$ 的桥，逆幂都至多为 $3/2$。用[指定桥界](neighbor.md#给定一份配对)，除连接段外已读的段可只取常数，新桥付 $C M^{-\lambda}$。这给 (4)。

$N=3,4$ 时 (2) 有[更好的指数 (7)](common.md#中段的共同表)；(4) 由[增量界 (8)](common.md#从小组逐级还原)取 $k=n$、全部间距下界改为 $32M$，舍去 $L$ 的收益即得。因此 (2)、(4) 可统一使用。

## 高度平均

用[四壳所有档 (6)](excursion.md#一份四阶矩的两种插值)处理 $D\ge R^{7.5e}$，因为
$$
                 7.5(7\lambda/3-9/2)>1.
$$
在 $R^\rho\le D<R^{7.5 e}$，若 $L<D^{1-c}$，取 $c=0.035$，由 $c>3e+e^2/\rho$ 及[长返回 (1)](neighbor.md#普通桥与距离档)，这类时刻对的存在本身已有负幂上界。余下的档取
$$
     n=\lfloor 0.03/e\rfloor,\qquad b=3n+1,\qquad
     M=D^b,\qquad t=(13\lambda/6-3)(1-c)-1 .
$$
有 $n\ge3$，$b e\le0.1$，$M\le R^{0.75}$，$M\ge L^{3n}$。

取事件 $E_h=\{J_h(L,D)>R^{-\epsilon}\}$，$J_h$ 是相应档的实际时间二荷积分。按[相邻高度 (3)](neighbor.md#选出相邻高度)及[共同余表上的选时和换律](common.md#中段的共同表)，对相邻高度组加总其联合事件质量再除以 $RM^{n-1}$。位置求和与[分组加总](common.md#加总)相同，每根连接段的横向和至多 $C_e Q^e$。代入 (2)、(4)，上界为
$$
      C_n R^{O_n(\epsilon)} R^e (M R^e)^{(n-1)e}
               \left[D^{-nt} + D^{4n+6} M^{-\lambda}\right].
                                                                    \tag{6}
$$
这里 $(D L^3)^n$ 为数位置时的共同因子，已在首项用 $L\ge D^{1-c}$，在次项用 $L\le D$。只须
$$
 \begin{aligned}
      [nt-(n-1)be]\rho &> e+(n-1)e^2,\\
      [\lambda b-4n-6-(n-1)be]\rho &> e+(n-1)e^2 .
 \end{aligned}                                                       \tag{7}
$$
因 $n e>0.0225$，$t>0.265$，第一行左侧大于 $280\cdot0.165\cdot0.0225 e>1.03e$。且 $\lambda b-4n-6\ge 1.97 n-4.01>n t$，故第二行也成立。于是可取 $\epsilon$ 足够小，按所引高度选择得到每档的负幂上界，证明 (1)。

取 $e=0.01$ 时，可另取 $n=4$、$b=12$、$c=0.0375$、$\rho=0.017$。此时 $M\le R^{0.9}$，(7) 两行左侧减去右侧依次大于 $0.00142$ 和 $0.0155$，其它不等式也有严格余量。这里不再要求 $n=\lfloor 0.03/e\rfloor$，故在 $0.01$ 附近也适用。

## 对数密度尚需的局部输入

以 $V(q;i,j)=\partial_{q_i}\partial_{q_j}\log Z(q)$ 记异点方向导数。在[两外段](../stair/outer.md#先扣两外段)的读序中，若进一步有
$$
         V_+(q;i,j)\le C\left(U(q;i,j)+(1+|i-j|)^{-2.1}\right)        \tag{8}
$$
于这些余图，则 (1) 成立时，左端的 $U$ 可换成 $V_+$，包括 $e=0.01$ 附近的另一组参数。

说明多出的距离项。把上述长返回的应用延长到 $D\le R^{0.9}$。$D>R^{0.9}$ 时只用[长返回证明中的一次计数](neighbor.md#每段返回取三处步标记)，即 $n=1$，有 $C R^e L D^{-1+2e}$，在 $L<D^{1-c}$ 仍有负幂节省。否则用[真首达处的占时 (1)](../continuation/next/arrival.md#设置和结论)，每档的高度平均积分费用至多
$$
       C_\gamma R^\gamma D^{1+e+\gamma}L^{1+e+\gamma-2.1}
$$
对任意小 $\gamma>0$ 成立。因 $1+e-(1-c)(1.1-e)<0$，此项也给负幂节省。

因此，在 $x\le1.01$ 及 (8) 下，首达后留到首次出半径 $\lceil 8R^{0.017}\rceil$ 盒的中段，两外段对数密度超过一的留盒质量按高度平均趋零。若还假定[首个公共点以前所需的负部界 (7)](../continuation/response/all.md#哪一步还依赖分量数)，则有条件地推出 $x>1.01$。确实取 $e$ 略大于 $0.01$，用[任意分量的首达四阶矩](../continuation/response/all.md#首达下界中的另一个四阶矩)给 $S_R$ 下界幂
$$
                1-5e/3-(8+4e)\,0.017/3>0.9377 .
$$
同文负部比较在[原上界三档](../continuation/response/bridge.md#三种尺度)取 $\alpha=0.3,\ \beta=0.6$，相同的三档公式给 $S_R\lesssim_\gamma R^{0.9+3e+\gamma}$，取足够小的 $\gamma>0$ 即矛盾。上界部分只需这些分档和 $1+0.3(2-e)<0.6(3-2e)$，未沿用原证明限定 $e$ 的正部游程估计。

对 $N\ge5$，(5) 已能处理组与组之间的比较，但 (8) 及负部界仍未证得。特别是 (1) 的小量没有覆盖单一中段的所有能量响应，该段内的两个切口可以只隔着一次近距离游程。
