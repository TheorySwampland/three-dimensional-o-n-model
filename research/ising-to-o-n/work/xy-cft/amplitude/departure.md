# 从普通端到纵场的路径在标记两侧的首达时间

**研究推导，待复核。** 采用[停时二点损失](damage.md)的三维临界自由 XY、非零全格距磁极限及 $W,s,k,a,R$。对该文的内区情形，以下取**全格普通边**，非负纵场 $h$ 支在 $Q_N$ 外；也允许以全格加场固定外部的极限。平面情形仍用无限平行硬端的中面。前者可用 $k=3$ 的体格或 $k=2$ 的格面，后者取 $k=2$。统一写 $P$ 为所计格点组成的体格或格面，$T_D$ 为整路在 $D$ 内的实际时间，
$$
       q=2\Delta,\quad\alpha=D_2-q,\quad
       d_j=b_j/g_j,\quad\Lambda_j=j^k b_j,\qquad
       \mathcal I=\frac1W\int d\mu_{ah,h}.
$$
距离用三维最大范数。取 $P$ 内边长至多 $R/10$ 的格块 $D$，$R\le\operatorname{dist}(a,D)\le 2R$，$R\le s/100$，在所用区域内有固定的 $R$ 倍数余量。沿从 $a$ 到全场的真实单色路，$x_v$ 为时间 $v$ 处位置。对 $x_v\in D$ 记 $S_\pm(v)$ 为从该切口分别向前或向后至首次到达距 $x_v$ 为 $R$ 的位置以前，**只计在 $P$ 上**的实际时间。切口处按方向计各自剩余的当次停留。

## 两侧下尾

有一致的 $C,c>0$ 使
$$
 \boxed{\qquad
      \mathcal I\left(\int_{\{x_v\in D\}}
          \mathbf1_{\{\min(S_+(v),S_-(v))\le u\Lambda_R\}}\,dv\right)
                        \le C u^c\Lambda_R\qquad(0<u\le1).
       \qquad}                                                      \tag{1}
$$
给定固定系数 $0<h_0<1/100$，把首达半径缩为 $\lceil h_0R\rceil$ 仍成立。此处的 $h_0$ 与外场 $h$ 无关。由计时到任一相应半径所需的实际时间只增不减，以下证明缩小半径的版本。所有常数可以依赖固定的半径倍数。下文正向证明只用到 $a$ 与标记区的距离属于 $[3R/4,5R/2]$，以便反向时稍放大标记区。

## 一次以下的矩

对 $D$ 邻近的 $P$ 上边长 $l\le R/100$ 的格胞 $J$，有
$$
      \mathcal I(T_J^p)\lesssim_p (b_R/b_l)\Lambda_l^p
                            \qquad (p_0<p<1)                        \tag{2}
$$
其中 $p_0<1$。用[共同自由点](damage.md#一枚共同自由点) $\star$ 的完整增广桥 $\nu_{a\star}$ 来放大左端。以下写 $V_*=W b_R$。在距 $J$ 为 $4l$ 量级的同层点 $y$ 作比较，$w,x\in J$，$r=1\vee |w-x|\le l/10$。写 $\tilde p$ 为整条增广桥的剩余振幅。由[分数阶的配对计算 (2)–(3)](../pressure/mass.md#在原测度保留一条配对)有
$$
 \begin{aligned}
   \int [G(w,y)-G_{\tilde p}(w,y)]\,d\nu_{a\star}
       &\le\tfrac12 C(a+\star-w-y)\lesssim V_*/d_l,\\
   \int T_x G_{\tilde p}(w,y)d\nu_{a\star}
       &\le\tfrac12 C(2x+w-a-\star-y)
                    \lesssim V_* g_l\, d_l/d_r .
 \end{aligned}                                                       \tag{3}
$$
第一行末步用[一普通一场的裂腿](../pressure/holder.md#保留一根外腿的裂腿界)。第二行末步如所引分数阶证明用共同负源
$$
          Z_\omega=z_a/g_R+z_\star/W+(d_R/d_l)\,z_y/g_l .
$$
以 $c(B)=\langle z^B\bar Z_\omega^{|B|}\rangle/|B|!$ 记同号矩，则 $c(x)\gtrsim1$、$c(x,x)\lesssim d_R$、$c(x,w)\lesssim d_R/d_r$。展开后，带一枚 $\star$ 的项用第一行同一裂腿，带两枚用[弱场同号](../pressure/net.md#同一尺度的输入)；两枚普通远腿用[增广图局部四点 (4)](../pressure/ghost.md#增广图内的输入)。在平面上这些裂腿证明用同层方块取辅助点即可。确实以较近的一枚普通腿为锚时，所需 $H_{yz}(x)$ 下界可先撤场；二点的方块行和为 $O(r^2g_r)$，因 $q<2$。同点三点上界见[逐点磁矩 (4) 的输入](damage.md#逐点磁矩和全程上界)。用 $c(x,x,w)\le c(x,x)c(x,w)/c(x)$ 即得 (3)。

把 $J$ 以直径 $r$ 的格胞覆盖，各选一枚 $w$。由第一行及 $G(w,y)\gtrsim g_l$，任一代表点削弱到 $G_{\tilde p}(w,y)<c g_l$ 的并事件在增广桥上质量至多 $C(l/r)^k V_*/b_l$。在其余部分对 $x$ 用第二行。因此限制增广桥的 $T_J\le t\Lambda_l$，一次矩至多
$$
                 C V_* l^k [t(l/r)^k+(r/l)^{\alpha'}],
                       \qquad 0<\alpha'<\alpha.
$$
当 $lt^{1/(k+\alpha')}\ge1$ 时取 $r$ 为此量向上取整，直到 $l/10$，较大的 $t$ 用一次矩。更小时对每枚实际到达计至多 $t\Lambda_l$ 的时间。该格胞中每点的总到达均值至多 $C V_*$，因为在任一次到达的来边上切开，所需的两条同号近腿移至同一格点，由[邻点换位](../../embedding/energy.md#有界电荷的局部换位)和 $C(2x-a-\star)\lesssim V_*$ 即得；这里 $J$ 内无直接场边。此时 $t\Lambda_l\lesssim t^{\alpha'/(k+\alpha')}$。两种情形都给相同的 $t$ 幂，分档积分再用真实路径仅是增广桥的最初一段，得到 (2)。

## 好点上的三角比较

在真实路径的一个停止步，记当前活动端为 $u'$、余振幅为 $p$，$C_p,G_p$ 仍在带场图或等价的增广图，$m_j^p=G_p(j,\star)$。写 $K_p$、$\mu^p$ 为当前图带原场的横向核和实际横向路。若 $y\notin B_r(p)$，即[式 (3)](damage.md#结论)的好点，则
$$
 \boxed{\quad
   \int T_y\,d\mu^p_{u'h}
     \lesssim W d_r K_p(u',y)+W^2 d_r m_{u'}^p
      +\frac{W}{r^k g_r}\sum_{z\in\mathcal A_r(y)}
                           \int T_y\,d\mu^p_{u'z}.
       \quad}                                                        \tag{4}
$$
这里 $y,z$ 均在 $P$ 上，$u'$ 可以在任何位置；路径下标省去原场。只在余图使用比较，实际恢复的前缀不换场。

写 $H^p_{ij}(y)=C_p(2y-i-j)$。左侧至多 $H^p_{u'\star}(y)$ 的固定倍。用[同号三角](../../large-charge/collisionlimit.md#两条格点比较)，
$$
    H^p_{u'\star}(y)G_p(y,z)
        \le H^p_{z\star}(y)G_p(y,u')+H^p_{u'z}(y)m_y^p .
$$
有 $H^p_{z\star}(y)\lesssim W b_r$、$m_y^p\le W$，并且
$$
 \begin{aligned}
       G_p(y,u')&\le 2 K_p(y,u')+ Wm_{u'}^p,\\
       H^p_{u'z}(y)&\lesssim
           \int T_y\,d\mu^p_{u'z}
             + W H^p_{u'\star}(y)+m_{u'}^p H^p_{z\star}(y).
 \end{aligned}
$$
第二式把实际配对按两负端分类。两者都接到 $y$ 时还原为带时间切口的普通横向路。若 $z$ 接场，则最后读这条场段，以 $m_z^p\le W$ 上界，余下三腿的总量是 $H^p_{u'\star}(y)$；若 $u'$ 接场则交换两者。各自收缩系数只有固定倍。故对三角式取 $z$ 平均后，用 $W^2\ll g_r$ 可吸收 $W^2 H^p_{u'\star}(y)$，给出 (4)。这里从未假设 $p$ 在 $y$ 邻域等于一。

## 从标记走远之后

写 $T_E^{\rm late}(v)$ 为标记后沿去场方向首次走至距 $x_v$ 为 $H=\lceil h_0 R\rceil$ 后在 $E$ 的实际时间。$Q_l^P(x)$ 表 $P$ 上的半径 $l$ 盒。令
$$
          l=\lfloor\delta R\rfloor,\quad
          d=\delta^L,\quad r=\lfloor dR\rfloor,\qquad
          D_2<L<D_2/(2\alpha).
$$
这个区间非空，因为 $2\alpha<1$。在 $R^{-\epsilon_1}\le\delta\ll h_0$，$\epsilon_1$ 充分小时有某固定 $\chi>0$ 使
$$
       I_l=\mathcal I\left(\int_{\{x_v\in D\}}
                       T_{Q_l^P(x_v)}^{\rm late}(v)\,dv\right)
                        \lesssim\Lambda_R\Lambda_l\delta^\chi .      \tag{5}
$$
用 $D$ 内累计时间 $w$ 指定标记，随后在首次走到距离 $H$ 时停止。于是 $w$ 是确定参数，标记位置 $x_v$ 及停止都是按前缀确定的。未能取到标记便不计。

先考虑 $Q_l^P(x_v)$ 中的坏点 $B_r(p)$。比逐个 $w$ 用 (3) 更强的是
$$
  \int_0^\infty\!\mathcal I
     \left(\frac{|Q_l^P(x_v)\cap B_r(p)|}{R^k}\right)
                                      \frac{dw}{\Lambda_R}
                   \lesssim \delta^\xi d ,\qquad 0<\xi<k-D_2 .       \tag{6}
$$
确实，各个停时的坏点都包含在**整条路径读完**的坏点集中，因增广点积逐点单调。固定一个坏点 $y$ 后，可用的 $w$ 总量至多 $T_{Q_l^P(y)}$。由[全程上界 (5)](damage.md#逐点磁矩和全程上界)及[损失 (1)](damage.md#结论)对每个 $y$ 用 Hölder，取 $1<q'<q$ 及充分高矩，使 $d^{q'}$ 经 Hölder 后仍至多 $d$。对 $y$ 求和即得。

在 $w\le\delta^{-\epsilon}\Lambda_R$ 处对停时选择的坏点用[稀疏集 (2)](damage.md#结论)，再用 (6) 和 Jensen；更大的 $w$ 用全程高矩。除以 $\Lambda_R^2$ 后代价至多
$$
           C\left[\delta^{-\epsilon}R^{-\theta}
              +\delta^{-\epsilon(1-\theta)+(\xi+L)\theta}
              +\delta^4\right],
                   \qquad 0<\theta<1-D_2/k .
$$
取 $\theta,\xi$ 充分接近上端，因 $L>D_2$，有 $(\xi+L)\theta>k-D_2$。再取 $\epsilon,\epsilon_1$ 充分小就得到 (5) 要求的幂。

### 在好点上恢复两条普通腿

对其余 $y\in Q_l^P(x_v)$ 用 (4)。中间项接回全场的原路，贡献至多
$$
                         C W^2 d_r l^k\Lambda_R .
$$
在第一项把 $y$ 改名 $z$。第一项和末项分别接回从 $a$ 到 $z$ 的真实横向路，按 $z$ 先求和。反读时在抵达原来标记 $x_v$ 之前必已走到距 $z$ 至少 $H/2$。原来标记在 $Q_{2l}^P(z)$，末项额外的 $y$ 标记在 $Q_{2r}^P(z)$。在 $w$ 上积分恢复第一枚标记的时间；后一枚标记可以放到恢复后整条路径上。这两项合计至多
$$
       C\sum_{z}\int T^{\rm late}_{Q_{2l}^P(z)}
                 \left[d_r+\frac{T_{Q_{2r}^P(z)}}{r^k g_r}\right]
                                                 d\mu^0_{za}.       \tag{7}
$$
这里 $z$ 共 $O(R^k)$ 种，$\mu^0_{za}$ 是撤场后全格零场普通桥，迟返相对 $z$ 的首达半径 $H/2$。对每个 $w,z$，在恢复的路径中原标记仍由时钟 $w$ 识别，停止不使用后段终点标签，所以没有额外重数。外部场撤去是对这条**完整**普通桥逐路进行。平行硬端时，原薄层内每条给定步列和实际时间的配分比在全格加两道正场后取硬钉极限即得，路径本身从未使用外层点。因而也受全格撤场权控制。这一步没有把任意删除图上的单条路直接增边。

由[普通桥迟返 (2)](first.md#首达前的时间和回头的代价)在 $k$ 维位置求和，
$$
          \int T_{Q_{2l}^P(z)}^{\rm late}d\mu^0_{za}
                    \lesssim g_R\Lambda_l\sqrt{b_H/b_l}.
$$
同时 $T_{Q_j^P(z)}/\Lambda_j$ 在 $d\mu^0_{za}/g_R$ 下各固定阶矩有界，由[普通桥上占据 (1)](occupation.md)；$k=2$ 时同一分离步骤估计不变，分格只须把 $L^3$ 改为 $L^2$，取 $\rho\in(D_2,2)$ 即可。用 Hölder，把迟返时间的一份 $\lambda$ 次幂付以前式，另 $1-\lambda$ 次幂和额外的时间用高矩，$0<\lambda<1$。所以 (7) 至多
$$
                     C_\lambda R^k d_r g_R\Lambda_l
                                           (b_H/b_l)^{\lambda/2}.
$$
好点合计除以 $\Lambda_R\Lambda_l$ 至多
$$
          C_\lambda\frac{d_r}{d_R}
                      [(b_H/b_l)^{\lambda/2}+b_R/b_l].
$$
因 $L\alpha<D_2/2$，可取 $\lambda$ 充分接近一，再用正规变化得严格正幂，证明 (5)。

## 时钟的两个方向

正向沿用[格胞最后一段](palm.md#保留每一格胞的最后一段)。当 $u\Lambda_R\le z\Lambda_l$ 时，格胞最后 $2z\Lambda_l$ 的时间由 (2) 支付，其余正向快标记之后至少有 $z\Lambda_l$ 的迟返时间。故归一到 $\Lambda_R$ 后费用至多
$$
                    C [z^{1-p}+\delta^\chi/z].
$$
取 $z=\delta^{\chi/2}$，$\delta=u^\tau$，$\tau>0$ 充分小，先处理 $u\Lambda_R\ge1$。这样可同时保证 $\delta\ge R^{-\epsilon_1}$ 和上述时间比较。$u\Lambda_R<1$ 时每次到达至多付 $u\Lambda_R$ 的标记时间，沿用 (2) 证明中的到达上界，与 $u=1/\Lambda_R$ 时的结果取小，仍有严格正幂。这就证明正向估计。

反向不需要从场端开始作停时。记 $V'$ 为 $D$ 在三维中的 $H/4$ 邻域，记 $U'=V'\cap P$。以整条路在 $P$ 上的累计时间坐标 $t$ 表示 $D$ 中的标记。置 $\tau=u\Lambda_R$。若反向快标记满足 $t\ge\tau$ 且 $t-\tau$ 处在 $U'$，则从 $t-\tau$ 开始的正向路径在不超过 $\tau$ 的 $P$ 时间内达到至少 $H/2$ 的位移。确实该段含有原标记与一枚距它为 $H$ 的点。时钟平移保测，故可用稍大目标上的正向结论，覆盖固定数目块即可。$P$ 时间不计离面部分，取其逆时在各平段端点的选择只涉及零测时间集。

余下反向快标记必在一次连续访问 $V'$ 的最初 $\tau$ 单位 $P$ 时间内。该次访问若有至少 $\sqrt u\,\Lambda_R$ 的 $P$ 时间，全部此类标记的总时间至多 $\sqrt u\, T_{U'}$。若不足，则从该标记起在 $\sqrt u\,\Lambda_R$ 时间内即离开 $V'$，故可用半径 $H/5$ 的正向估计。场端在 $V'$ 外，所以不存在停在 $V'$ 内的末段。结合 (5) 所用全程矩及正向估计，得到 (1)。

内区结论先在全格仅有有限支撑的非负纵场下读出。可用自由穷竭并先截断路径；恢复后的普通桥逐路由撤场量控制，标记在固定盒内所需的矩由[停时二点损失](damage.md)一致控制。对固定外层作全正硬钉时，可先取有限包围层，硬钉后的内路密度即极限；若场支撑同时增长，结论适用于相应有限图上极限。平行硬端直接用[无限薄层极限](../pressure/plate.md#热力学极限)。全篇未假设标准柱曲率界。
