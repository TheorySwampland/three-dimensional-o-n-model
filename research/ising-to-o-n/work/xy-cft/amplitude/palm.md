# 在按时间取出的内点，单侧首达也有二荷单位的幂下尾

**研究推导，待复核。** 三维零场临界自由 XY，假设[非零全格距磁极限](../normalization.md)，沿用[停时占据](sparse.md)的 $G,g_r,b_r,d_r=b_r/g_r,\Gamma_r=r^3 b_r$。在任意位置取边长至多 $R$ 的立方格块 $U$。给定两个普通端 $a,t$，令
$$
       A=\operatorname{dist}(a,U),\quad B=\operatorname{dist}(t,U),
       \qquad \min(A,B)\asymp R,\quad D=\max(A,B).
$$
距离取最大范数。允许 $D/R$ 任意大，也允许 $a=t$。取充分小的固定 $h>0$ 使 $U+Q_{4hR}$ 与两端仍分离。从普通桥 $a\to t$ 的时间 $v$，位置 $x_v\in U$ 起往 $t$ 读，至第一次到达距 $x_v$ 为 $\lceil hR\rceil$ 的点以前所费的实际时间记为 $S(v)$，包括这次停留的剩余部分。则存在 $C,c>0$ 使
$$
 \boxed{\qquad
   \int\!\!\int
        \mathbf1_{\{x_v\in U,\ S(v)\le u\Gamma_R\}}\,dv\,d\mu_{at}
                         \le C g_D \Gamma_R u^c
                     \qquad (1/\Gamma_R\le u\le1).
 \qquad}                                                            \tag{1}
$$
$\mu_{at}$ 只除真空配分。反读给出另一侧，故还可取两侧首达时间的较小者。这里的内点按实际时间求和，尚未固定在单个格点。对非负纵场的未归一单色横向路同样成立，由[逐路撤场](../arm/vacuum.md#记号与抽路)。

沿用[高斯反设下的内点迟返](../../non-gaussianity/fourarm/middle.md)的两次读路，但严格二荷间隙使该处的荷比慢变输入失效。以下只换一次终点，费用由[真正首达后的时间](first.md#首达前的时间和回头的代价)吸收。前缀附近须把稀疏点数限制在**当前标记的邻域**，这一步要用[停时稀疏集](sparse.md)中接近 $1-D_2/3$ 的体积幂。

## 窗内归一和停时

记 $V=U+Q_{2hR}$，按 $\mathbf1_{\{\gamma\cap V\ne\varnothing\}}d\mu_{at}/g_D$ 取积分 $\mathbb E_*$。这是总质量有界的测度。确实由[任意距离比的小盒命中 (1)](../pressure/touch.md)，用固定多个足够小的盒覆盖 $V$ 即可。写
$$
      \alpha=D_2-2\Delta>0,\qquad
      2\alpha<\gamma<\frac{2\alpha}{2\Delta-1+2\alpha}.
$$
可以这样选，因为 $2D_2-2\Delta<2$。所引命中界给
$$
         \sup_{i\in V}\mathbb E_*
          \mathbf1_{\{\operatorname{dist}(i,\gamma_{\rm path})
                                         \le dR\}}\lesssim d^\gamma
                      \qquad (1/R\le d\le1).                        \tag{2}
$$
固定任意 $\xi<3-D_2$，$\xi>0$，则
$$
          \mathbb E_*\left[
              \sup_{\substack{i\in V\\1\le l\le R}}
                 \frac{T_{(i+Q_l)\cap V}}{\Gamma_R(l/R)^\xi}
                      \right]^p\le C_{p,\xi}                         \tag{3}
$$
对所有固定 $p\ge1$ 成立，这里 $T_E$ 是集合上的全程时间，左式指方括号内取 $p$ 次幂再积分。

若 $D$ 远大于 $R$ 或 $|a-t|\gtrsim R$，这是[上占据 (3)](occupation.md#允许重访)。对可能接近的 $a,t$，分格只用大奇数 $m$ 的时间矩。对边长 $l$ 的格胞内 $m$ 个互距至少 $c_m l$ 的标记，割成 $m$ 枚交替双荷和两负普通端 $a,t$，用[带号匹配](network.md)上界。两负端互不配对，故每个双荷仍有 $d_l$ 因子，普通匹配至少一条长边给 $g_D$，另 $m$ 条边至多 $C_m g_l$。得到 $C_m g_D b_l^m$。底层 $l$ 有界时 $T_i\le1$，命中质量已足够。按上引分格和插值即得 (3)。

若只在 $V$ 内停下，所选 $E\subset V$ 在停止时已知，则
$$
   \mathbb E_* T_E^+/\Gamma_R
          \lesssim_\vartheta (R^{-\gamma}+\mathbb E_*|E|/R^3)^\vartheta,
                        \qquad 0<\vartheta<1-D_2/3 .                \tag{4}
$$
未停时取空集。说明[停时稀疏集](sparse.md)的三个改动。

* 已有空隙 $dR$，$d\ge K/R$ 时，[多标记 (2)](sparse.md#已读位置留下空隙)仍成立，取格距 $l$ 为 $R\nu^{1/3}$ 的充分小固定倍数，不再要求 $l\le |a-t|/10$。碰撞用 (3)。恢复两负端后按[带号匹配](network.md)估计，所有保留正腿距这两端均至少 $cR$，其中一枚负端距离至少 $cD$，所以该端的配对改付 $C g_D$，取代原证明的一份 $g_s$。$a,t$ 可以重合。$s\asymp dR$ 是辅助偶极长度，保留双荷的另一伙伴时仍只涉及至多四枚标记。因此除以 $g_D$ 后原来的 $d^{-16}$ 仍够。
* 最窄层停点 $u$ 已在 $V$，截去最后入边后 $\int d\alpha_{\rm pre}\lesssim R^3 g_A$，后段任意集合矩按[有限桥 (3)](../../large-charge/finitebridge.md#结论)保留 $C_m g_B$。$g_A g_B/g_D\lesssim1$。故该层仍有同一多标记上界。
* 对 $\mathbb E_*|E|\le C d^\gamma R^3$，随机体积分层从 $\nu=d^\gamma$ 起即可，费用 $C_m d^{-16/m} d^{\gamma\vartheta'}$，$\vartheta<\vartheta'<1-D_2/3$。取 $m$ 充分大得到 $C d^{\gamma\vartheta}$。由 (2) 对前缀距离层求和，最后按 $d=\max(K/R,(\mathbb E_*|E|/R^3)^{1/\gamma})$ 分近远即得 (4)。

## 一次迟返的乘积

取固定的
$$
                        D_2/\gamma<L<D_2/(2\alpha).
$$
令 $R^{-\epsilon_0}\le\delta\le\delta_0$，$\epsilon_0$ 充分小，$\delta_0$ 为小常数。置 $l=\lfloor\delta R\rfloor,\ d=\delta^L,\ r=\lfloor dR\rfloor$。对每个标记 $v$，从 $x_v$ 首次到达上述半径 $\lceil hR\rceil$ 时作停止，$T^+(v)$ 表后段时间。要证存在 $\chi>0$ 使
$$
  I_l:=\int\!\!\int_{\{x_v\in U\}}
            T^+_{x_v+Q_l}(v)\,dv\,d\mu_{at}
                      \lesssim g_D\Gamma_R\Gamma_l\delta^\chi .       \tag{5}
$$

先计距此前缀至多 $M r$ 的部分，$M$ 为大固定常数。将 $v$ 的积分改按 $U$ 中的时钟 $w$，对每个 $w$ 取上述停止，令 $E_w$ 为 $x_v+Q_l$ 内距前缀至多 $M r$ 的点。时钟不能到达时置空。停点一定在 $V$。对全程读数有
$$
 \int_0^\infty |E_w|\,dw\le
       \sum_{y\in V}\mathbf1_{\{\operatorname{dist}(y,\gamma_{\rm path})\le Mr\}}
                            T_{(y+Q_l)\cap V}.
$$
由 (2)、(3) 与 Hölder，任取 $\gamma'<\gamma$ 接近 $\gamma$，有
$$
       \frac1{\Gamma_R}\int_0^\infty
             \mathbb E_*|E_w|/R^3\,dw\lesssim d^{\gamma'}\delta^\xi .
$$
对 $w\le\delta^{-\epsilon}\Gamma_R$，用 (4) 及 Jensen。对更大 $w$，仅需 (3) 的充分高阶矩。前缀附近的费用除以 $g_D\Gamma_R^2$ 后至多
$$
   C\left[\delta^{-\epsilon}R^{-\gamma\vartheta}
       +\delta^{-\epsilon(1-\vartheta)}
                            \delta^{(\xi+L\gamma')\vartheta}+\delta^4\right].
$$
因为 $L\gamma>D_2$，可以取 $\xi$ 逼近 $3-D_2$，$\vartheta$ 逼近 $1-D_2/3$，$\gamma'$ 逼近 $\gamma$，使 $(\xi+L\gamma')\vartheta>3-D_2$。再减小 $\epsilon,\epsilon_0$，上式即比 $\Gamma_l/\Gamma_R$ 多一个严格正幂。

## 距前缀尚远时换终点

以固定网格的边长 $r$ 格胞覆盖所余位置。每个被选胞 $J$ 的大固定倍邻域未动，取 $M$ 充分大。设 $u'$ 为停止时的活动端，$F$ 为当前二点。则
$$
              \int T_J\,d\mu^*_{u't}
                   \lesssim d_r g_B \sum_{z\in 5J}F(u',z),            \tag{6}
$$
$5J$ 表同中心放大五倍。事实上对每个 $y\in J$ 用[未动标记 (2)](late.md#一枚未动的标记)，得右端改为
$$
       C\frac{g_B}{r^3g_r}\sum_{z\in 5J}\int T_{5J}\,d\mu^*_{u'z}.
$$
再用[完整小窗到任意弱端 (1)](../arm/weak.md)即得 (6)，保留当前活动端半径。这里的 $t$ 可以在以前已削弱的位置。

按前缀恢复 $a\to z$ 的普通桥。各 $5J$ 重叠有界。原来标记 $x_v$ 距 $z$ 不超过 $2l$，在此标记之后仍到达过距它为 $\lceil hR\rceil$ 的点。从 $z$ 反读，到达该标记以前必已离开 $z+Q_{\lfloor hR/2\rfloor}$。对原来一切 $w$ 求积分即为原标记的全部时间。因此这部分至多
$$
      C d_r g_B\sum_{z\in V}\int
          T^{\mathrm{late}}_{z+Q_{2l}}\,d\mu_{za}
                \lesssim d_r g_B R^3 g_A\Gamma_l \sqrt{b_R/b_l}.
$$
第二步用[首达以后 (2)](first.md#首达前的时间和回头的代价)按位置求和。恢复桥时固定 $w$，由 $U$ 内时钟达到 $w$ 的位置决定标记；这一规则和其后的停止都不预读被更换的终点。反读也保留标记的停留内坐标。

除以 $g_D\Gamma_R\Gamma_l$，所得至多
$$
             C\frac{d_r}{d_R}\sqrt{\frac{b_R}{b_l}}
                    \lesssim_\epsilon
                       \delta^{D_2/2-L\alpha-\epsilon}.
$$
这是 $L$ 的上限来源。与前一节合得 (5)。

## 保留每一格胞的最后一段

以边长 $l$ 的格胞覆盖 $U$，每胞 $J$ 的全程时间为 $D_J$。给 $0<z\le1$，格胞内从标记起至全程结束在该胞的剩余时间至多 $2z\Gamma_l$ 的标记，总量至多 $\min(D_J,2z\Gamma_l)$。取[普通桥分数阶 (1)](../pressure/mass.md#窗与端距)中某个固定 $p<1$，得
$$
     \int\min(D_J,2z\Gamma_l)\,d\mu_{at}
          \lesssim (z\Gamma_l)^{1-p}\int D_J^p\,d\mu_{at}
          \lesssim z^{1-p}g_D b_R l^3 .
$$
对所有格胞求和至多 $C z^{1-p}g_D\Gamma_R$。

若 $u\Gamma_R\le z\Gamma_l$，其余标记满足 $S(v)\le u\Gamma_R$ 时，首达以后还必须在 $x_v+Q_l$ 留下至少 $z\Gamma_l$。由 (5) 其质量至多 $C g_D\Gamma_R\delta^\chi/z$。取 $z=\delta^{\chi/2}$，$\delta=u^\lambda$，$\lambda>0$ 充分小。由 $u\ge1/\Gamma_R$ 和正规变化，可同时保证 $\delta\ge R^{-\epsilon_0}$ 与 $u\Gamma_R\le z\Gamma_l$，只需先处理充分小的 $u$ 和足够大的 $R$。合并得到 (1)，其余用一次矩即可。

(1) 限制的是一枚典型时间标记以后的**单侧**时间。先选一条任意游程，再取其入点，会给标记律带来额外偏置，不能直接沿用此结论。

## 缩小门槛与非常小的时间

(1) 还可对 $0<u\le1$ 和任意 $0<h\le h_0$ 使用，右端改为 $C h^{-P}g_D\Gamma_R u^{c'}$，其中 $P<\infty,c'>0$ 固定。所有固定邻域的外框都可用最初的 $h_0$。当 $\delta\ll h$ 时 (5) 在末次反读仅须把 $b_R$ 换为 $b_{\lceil hR\rceil}$，相对损失至多固定的 $h^{-1}$ 幂。其余比较无需新的 $h$ 依赖。当 $\delta=u^\lambda$ 不小于 $h$ 的固定小倍数时，取 $P$ 充分大就可改用一次矩。

最后，对任意一次到达，停留内所求标记的长度至多 $u\Gamma_R$。在 $U$ 内全部到达数的未归一均值至多 $C g_D\Gamma_R$。确实指定 $x$ 的首次到达后，依[单点提高振幅 (3)](distinct.md#顺序选点)在后段得到到达总数的一致条件均值上界，故以命中质量为单位即可。该质量是 $H_{at}(x)\le Cg_D b_R$，用[一访](../../switch/visit/ordinary.md#一访与二访)及[单远端](../../large-charge/onefar.md#结论)。对 $u<1/\Gamma_R$，将 $u\Gamma_R$ 与 $u=1/\Gamma_R$ 时已有的 $\Gamma_R^{-c}$ 取小，即得 $u^{c/(1+c)}$ 的上界，仍允许上述 $h^{-P}$。
