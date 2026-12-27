# 旧点响应的无权变化与一条反读的首达路

**研究推导，待复核。** 三维最近邻零场单位球面，$N=3,4$，在偶周期磁化率端点取同温度周期热力学极限。这里把[反向命中](backhit.md#连续时间的同一费用)中作分母的活动响应另作角度合并，得到普通终窗下的无权估计。还可以反读首达路，只保留一端磁行的对数变化。

## 两根之间的积分

用[实际时间桥](../traceaxis/active.md#普通链的绝对时间)的规范，
$G(i,j)=\langle z_i\bar z_j\rangle$，$K(i,j)=\langle z_i^2\bar z_j^2\rangle$，
$B_i(y,F)=\langle z_i^2\bar z_y\bar z_F\rangle/2$。$R$ 为[宽二荷纪录](../twoplane/regular.md#结论)，$F$ 是非负体窗，支在 $Q_{CR}$，逐点至多 $C R^{-3}/\sqrt{g_R}$。取 $i,y\in Q_{CR}$，$i\ne y$，把 $i\to y$ 普通桥实际时间从全一表扣掉，写 $p$ 为余表。则对任意固定 $\epsilon>0$，
$$
 \boxed{\begin{aligned}
   J(i,y)&=\int \frac{G_p(i,F) B_i^p(y,F)}{p_i^2}\,d\mu_{iy}\\
    &\lesssim_\epsilon
       R^\epsilon\left(K(i,y)\sqrt{g_R}\right)^{3/4}
       \left[g_R\big(G(i,y)+g_R\big)^2\right]^{1/5}
       \left[G(i,y)g_R^{3/2}\right]^{1/20}+R^{-10}.
 \end{aligned}}                                                      \tag{1}
$$
$R^{-10}$ 可换任意预定负幂，先取热力学上极限。两个 $F$ 可先取不同的受控窗，用同一非负罩窗即归结到 (1)。

### 在余图的角平面加场

先不带分母。给定余图前两轴的平方振幅，记角均值为帽号，取
$$
    L=\widehat{z_i\bar z_F},\qquad
    A=\widehat{z_i^2\bar z_y\bar z_F},\qquad
    C_k(t)=\widehat{z_i^k\bar z_y e^{t(z_F+\bar z_F)}} ,
        \quad Z(t)=\widehat{e^{t(z_F+\bar z_F)}} .
$$
负次表示共轭正次。由[两块振幅格条件](../traceaxis/slope.md#其余振幅的条件序)可把 $G_p(i,F)\,2B_i^p(y,F)$ 上估为同表 $LA$ 的均值。以下逐张表有
$$
     LA\le A^{3/4}\,C_3(5)^{1/5}\,C_{-2}(5)^{1/20}.                \tag{2}
$$
确实在当前角图加一枚固定为角零的外点，等价于 $t=1$ 的实场。由展开非负，
$L\le\widehat{z_i e^{z_F+\bar z_F}}$、$A\le C_2(1)$。对外点记号 $o$，取整数荷
$D=2i-y-o,\ E=i-o$，用[角荷的对数凸性](../../../../phase-diagram/work/fieldpower/ribbon.md#二荷偶极的三次合并)在 $-4,1$ 间作弦，得到
$$
        c(D)c(E)^4\le c(D+E)^{4/5}c(D-4E)^{1/5}.
$$
这里 $c$ 是不带端腿长的角均值。恢复腿长后左侧在 $i$ 多出的非负幂不超过一，故
$A L^4\le C_3(1)^{4/5}C_{-2}(1)^{1/5}Z(1)^4$。
又 $C_k(1)Z(1)^4\le C_k(5)$，由零场角图 Ginibre 逐次合并，因取实部后的场指数和带荷场指数都有非负余弦展开。开四次方即得 (2)。

### 三项分别接回

用 Hölder 在振幅及 $i\to y$ 桥联合测度上积分 (2)，只需三项的一次积分。每次可任选一根合适颜色给这条旧桥，保留指定配对后再放开。以下所有右端都在初图。

* $A$ 的积分至多
  $C\langle z_i^3\bar z_y^2\bar z_F\rangle
          \lesssim K(i,y) G(i,F)$，用[同号抽对](../frame/orient.md#同号端撤场)。这里 $G(i,F)\lesssim\sqrt{g_R}$。
* $C_3(5)$ 的积分至多
  $$C\langle z_i^4\bar z_y^2 e^{5(z_F+\bar z_F)}\rangle
            \lesssim g_R (G(i,y)+g_R)^2.$$
  确实 $i$ 处的四根同号腿不能自配，$y$ 处两根同样不能互配。在**实场图**上先用[指定跨线 (1)](../../../../phase-diagram/work/fieldpower/coefficient.md#结论)，$d=0,1,2$ 分别给
  $C m_i^{4-d}m_y^{2-d} K_d$。场沿第一轴，$m_j\lesssim G(j,F)$，$K_d\lesssim G(i,y)^d$，见[有限窗内的场](../../../../phase-diagram/work/fieldpower/local.md#正交场的两侧界)中的实磁化比较及[两块振幅格条件](../traceaxis/slope.md#其余振幅的条件序)。具体地，$K_1$ 用第三轴横向二点，前两轴的场使第三轴二点不增，$K_2\lesssim K_1^2$ 由所引跨线文的对数凹性。场配分比有界。每条从实配对中通到场端的线与 $z$ 或 $\bar z$ 的收缩是一，每条指定跨线的收缩是二。
* $C_{-2}(5)$ 中 $y$ 的号与 $i$ 相同。把旧桥放在平面以外的第三根实轴 $X=\sqrt2s^3$ 上，积分至多
  $$
      C\langle X_i X_y\bar z_i^2\bar z_y
                e^{5(z_F+\bar z_F)}\rangle
         \lesssim G(i,y)g_R^{3/2}.
  $$
  确实给定两块平方振幅后，两因子一降一升，故可按格条件拆开。余下三枚同号腿都通到场，按同号比较或所引指定跨线界的 $d=0$ 项估计。特别这里保留 $G(i,y)$，没有让旧桥的一根腿与本点反号腿就地配对。

为恢复分母，先只对没有场的 $G_p(i,F)B_i^p(y,F)$ 处理。将 $p_i$ 单独恢复到一，记该乘积为 $V$。原乘积除以 $p_i^2$ 至多 $C V$。确实两份分子展开中根 $i$ 上有一枚和两枚同号腿，均须接到其余标签，每次根接合带一个 $p_i$，配分只改一星。反向在任意 $p_i$ 上原乘积至少是 $c p_i^k V$，$k$ 为固定常数，由[积分半径导数 (8)](../traceaxis/slope.md#积分两侧的导数)及其后固定次数比较可取。给定步列及其余点的时间，若 $i$ 共访问 $n$ 次，$p_i$ 的条件律与 $\mathrm{Beta}(\kappa,n)$ 两侧可比，因为只改一星。故其 $k$ 次矩至少 $c_k(1+n)^{-k}$。只要 $n\le C_M\log R$，取条件均值后仅损对数幂。余部用[访问指数矩 (4)](infinite.md#非爆炸与局部访问)与 $V\lesssim\|F\|_1^2$，给任意负幂。这就证明 (1)。

## 两种用途

首先在 $y\to f$ 桥上直接看起点 $y$，$0\le f\le F$，$G(y,f)\gtrsim\sqrt{g_R}$。给定 $0<c<C$，
$$
 \boxed{\quad
   \mathbb E_{y,f}\!\int_{cR\le|I_t-y|\le CR}
      \left|\frac{d}{dt}\frac{G_{q_t}(y,f)}{G(y,f)}\right|dt
          \lesssim_\epsilon R^{3+\epsilon} b_R^{3/2}g_R^{1/10}
                     +R^{-5} .
    \quad}                                                         \tag{3}
$$
给 $t$ 在 $i$ 处的标记，先读 $y\to i$ 路。余段有质量 $G_p(i,f)$，[径向导数 (1)](../traceaxis/slope.md#普通两点和一枚标记)至多 $C B_i^p(y,f)/p_i^2$，故只须把 (1) 对壳内 $i$ 求和再除以 $G(y,f)^2$。用固定倍率上界即得 (3)。若两种增长指数均为 $9/8$，这里只给任给小幂，未给负幂。

其次取 $0\le w,f\le F$ 的桥 $\mu_{wf}$，$w$ 在一张面的下方，$y$ 为这张面上的**指定**位置。仅计首次入面在 $y$ 的事件 $E_y$，入步时刻 $u$。置 $p(t,u)=\mathbf1-T_{[t,u]}$，只扣 $t$ 与 $u$ 之间的时间，因而 $p_y=1$。对 $i\ne y$，
$$
 \boxed{\quad
   \int_{E_y} d\mu_{wf}
       \int_{0<t<u,\ I_t=i}
          \left|\frac d{dt}\log G_{p(t,u)}(y,f)\right|dt
                \le C J(i,y).
       \quad}                                                       \tag{4}
$$
这里考察的是从零段开始沿时间**反向增添**已读前缀，积分时朝哪个方向读都取绝对变化。先读 $i\to y$ 中段，到入步不读 $y$ 停留。剩余两条路共同扣量，为 $w\to i,y\to f$，放开筛选后其质量由[两块比较](../armmass/middle.md#先读中段再计两端)至多 $G_p(w,i)G_p(y,f)$。后者的第二因子恰被对数导数消去，余下用径向导数即为 (1) 的被积量。中段在 $y$ 补一次就地终止，停留在 $[1/4,1/2]$，只付单星常数，因两份读数在该区间的下界同上。再放开中段限制，证明 (4)。因此可对实际选出的入口用此界，但对各可能 $y$ 求和仍要计算候选数。
