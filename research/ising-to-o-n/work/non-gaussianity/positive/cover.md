# 从任意远点接入的单臂在首出以前受普通桥的两倍支配

**研究推导，待复核。** 三维最近邻铁磁单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，先送热力学极限。假设 W。内尺度 $r$ 为[可积二荷牛顿纪录](../plateau/selector.md)，外尺度 $R/r\to\infty$ 只需宽二荷纪录。用[单远端时间式 (1)](../arrival/hard.md#时间读数)并取其中 $\ell=1$，这由[一般分量的远壳结论 (1)](../summable/outer.md#结论)保证。以下推导对各分量相同，不使用两块 FKG。不限制 $R g_R/(r g_r)$ 或 $c_R/c_r$，亦不要求在对数倍数的中间尺度有纪录。

## 结论

写 $z=s^1+\mathrm i s^2$，$V(i,j)=\langle z_i\bar z_j\rangle$，$g_h=V(0,h e_1)$，$b_h^2=\langle z_0^2\bar z_{h e_1}^2\rangle$，$m_h=h^3 b_h$。磁窗用 $[g]_h(i)=g(i/h)/(h^3\sqrt{g_h})$。固定有界开直角盒 $D$，取 $p=[p_0]_r$，$p_0$ 是紧支在 $D$ 的光滑概率密度。取 $U$ 为一枚 $r$ 级非零非负光滑径向磁窗，支在包围 $D$ 的球外，调整到 $V(p,U)=1$。取 $W$ 为 $R$ 级固定紧环带中任意单点或非负权，按其普通二点归一成桥概率。

在 $p\to U$ 及 $p\to W$ 两种普通桥上，从 $p$ 读到首次实际格步离开 $rD$，不支付该次入步的停留，不预读远终点。包括起点、格步及已过的全部实际时间，前缀概率分别记为 $\lambda,\lambda_W$。则
$$
              \boxed{\qquad
                   \sup_H\{\lambda_W(H)-2\lambda(H)\}\to0 .
                 \qquad}                                          \tag{1}
$$
上确界取全部前缀事件，收敛对远端一致。因而不论内外振幅如何变化，**真正走过的格步**在该停止以前的连续插值曲线按 $r,m_r$ 定标都紧，任一极限被相应的布朗停止曲线律的两倍支配。后文另作连续曲线的识别。

## 先将读数放在远于前缀的普通区

取 $d\ge 1$ 为充分大的固定四进数，令 $s=d r$，
$\beta=\sqrt{g_s/g_r}\sim d^{-1/2}$。将 $W$ 乘常数使 $V(W,0)=\sqrt{g_s}$，于是 $V(p,W)\sim\beta$。写 $F=[f]_s$，其中 $f$ 为紧支在 $1<x_1<2$ 内的固定光滑概率密度。真点 $i$ 取在 $x=i/s$ 属于 $x_1>4$ 内的任一固定紧区。$G(x)=1/|x|_2$，$\alpha=1/\sqrt2$，$p_f=G*f$。先送格距，再送 $d\to\infty$，下文的 $o(1)$ 取这个次序。固定 $d$ 的 $s$ 级读数均可按 $r$ 级定标使用，因 $b_s/b_r\sim g_s/g_r\sim1/d$。在 $s$ 上需要统一的向内幂界时，对 $r\le l\le s$ 用牛顿二荷核，对 $l\le r$ 用原有的幂界，见[放大内盒](brown.md#放大内盒)。

令 $\sigma$ 为任意不晚于出盒的前缀停止规则，含停留内部。$q$ 是已扣去真实时间的平方半径表，$u$ 为活动点，$l=V_q(u,U)$，所有标签均带当前实际半径。按[活动端](../traceaxis/active.md#一访的矩阵)及[未闭端](../replica/continuation.md#有未闭端和没有未闭端的同一张余图)记
$$
 \begin{aligned}
   B_i^q(a,b)&=\tfrac12\langle z_i^2\bar z_a\bar z_b\rangle_q ,
       &\Lambda(P)&=\langle z_u P\rangle_q/l,\\
   Z_i(J)&=B_i^q(u,J)/(\beta l b_s),
       &C_i&=B_i^q(F,F)/b_s,\qquad E_i=B_i^q(W,F)/b_s,\\
   \widetilde C_i&=\Lambda(\bar z_i^2 z_F^2\bar z_U)/(2b_s),
       &\widetilde E_i&=\Lambda(\bar z_i^2 z_F z_W\bar z_U)/(2b_s).
 \end{aligned}
$$
$Z_i(J)$ 只用于 $J=F,W$。$\lambda$ 下 $l$ 几乎处处为正。对任意 $|H|\le1$ 的停时读数，记 $U_H$ 为[一根未闭端的局部读数](../reconnect/prefix.md#前缀是一枚局部带荷读数)。两种恒等式是
$$
 \int H\Lambda(P)\,d\lambda=\langle U_H P\rangle,\qquad
 \int H Z_i(J)\,d\lambda
              =\frac1\beta\int H\,\frac{T_i}{b_s}\,d\mu_{pJ}.
                                                                    \tag{2}
$$
第一式的额外标签均在前缀以外。第二式的 $T_i$ 是整条桥的实际时间，因为 $i$ 在停止盒以外。两式对停留内部也成立，只须在当前点将已经支付的时间从积分变量中平移出去。可先限有限图和有限步数，再放开步数，用[连续停时的处理](renew.md#停在磁二点首次偏离的位置)传到热力学极限。这里的停止规则可按旧终窗 $U$ 和确定的 $W$ 设计，换实际终窗后仍用同一份历史规则。

## 普通区的强比较

对每个固定紧区及任意这样的停止，
$$
 \begin{aligned}
       &\mathbb E_\lambda\sup_i
          |Z_i(F)-\alpha G(x)p_f(x)|=o(1),\\
       &\mathbb E_\lambda\sup_i
          |\widetilde C_i-\alpha p_f(x)^2|=o(1).
 \end{aligned}                                                       \tag{3}
$$
两项先逐点使用[普通端的两项 (3)](renew.md#普通端的两项)的证明，说明无需该页的附加条件。现在所有外侧测试都在普通尺度 $s$，只取固定 $d$ 再放大。$H$ 对出盒前缀可测。按 $r$ 级单位，$m(y)=\langle U_H^X X_y\rangle$ 在停止盒外的定标极限为调和函数 $h$，由 $|m(y)|\le V(p,y)$ 及有间隙的磁 Laplace 窗反射范数趋零。$X$ 是带 $\sqrt2$ 的实色。用球外 $|h(x)|\le C/|x|$ 和径向 $U$，有 $h(x)=(\lim\mathbb E_\lambda H)/|x|+O(1/|x|^2)$，余项常数与 $H$ 无关。可对球外调和函数作 Kelvin 变换再用内点导数估计。因此
$$
     m(i)\sqrt{g_r}/g_s
                   =G(x)\,\mathbb E_\lambda H+o(1).
$$
这一步不需跨过任意增大倍率的通量比较。

用 $Y$ 为与 $X$ 正交的另一实色，第一行的测试是
$$
        \frac1{\beta b_s}
                       \langle U_H^X Y_F X_iY_i\rangle .
$$
在 $F$ 与 $i$ 间留出正比例 $s$ 的间隙，左侧 $U_H^X Y_F$ 的反射范数为 $O(\beta)$。拼回并去掉筛选后须给 $p,p^\vartheta$ 和 $F,F^\vartheta$ 指定配对，$\vartheta$ 为镜射。用[两个交叉配对 (2)](../../continuity/cut.md#两个交叉配对)，代价为
$$
   C\{V(p,p^\vartheta)V(F,F^\vartheta)
                        +V(p,F)V(p^\vartheta,F^\vartheta)\}
                              =O(\beta^2).
$$
这里选能同时包含上述两种配对的四腿分组。于是按[普通端的点分裂](renew.md#普通端的两项)，在右侧换入 $\alpha X(\eta_{\epsilon,x})Y(\eta_{\epsilon,x})$，其中平滑窗用 $s$ 的磁单位。得到 $p\to\eta_{\epsilon,x}$ 的前缀测试，乘剩余图的一份 $F,\eta_{\epsilon,x}$ 二点。固定 $d,\epsilon$，用[普通桥后的二点](../arrival/linear.md#结论)和上式的 $m(i)$ 即得第一行的逐点一次范数界。对第二行，把 $U_H\bar z_U$ 减去均值，在距离正比 $s$ 的反射面上有 $O(\sqrt{r/s})$ 范数，见[近面到远面 (1)](../../continuity/prediction.md#结论)。另一侧 $\bar z_i^2 z_F^2/b_s$ 有常数反射范数，得逐点结论。

为把上确界放进期望，第一行的 $j$ 次格差在 $i$ 上仅作用于 $X_iY_i$，在上面同一反射面利用[谱乘子](../arrival/point.md#分成可以整组平移的块)即得一次范数至多 $C_j s^{-j}$。第二行将 $F$ 和 $i$ 一起平移，再将 $F$ 反移，以固定母窗的各阶格差界得到相同费用。可分别对每个混合格差取 $H$ 为其符号。在边长 $\epsilon s$ 的格盒内，对任一首阶差沿三个轴各作一次望远镜，得其上确界的一次范数至多 $C/s$，所需格差至多四阶。也可直接对覆盖紧区的有限个固定比例格盒作这个估计。故到固定有限网的误差在上确界的一次范数中至多 $C\epsilon$。先在网格点取限，再令 $\epsilon\downarrow0$，得 (3)。

## 当前图的混合二荷

记 $q_*$ 为读完 $p\to U$ 的末图。令
$$
       E_i^*=B_i^{q_*}(W,F)/b_s .
$$
对全部停止规则和上述真点一致，
$$
        \int\big|\widetilde E_i-
                     \mathbb E[E_i^*\mid\mathcal H_\sigma]\big|
                                           \,d\lambda=O(\beta^2).  \tag{4}
$$
在 $\widetilde E_i$ 中令 $u$ 直接接到 $U$，即为上述条件均值。其余配对均非负。放开前缀限制以后，$p$ 接 $i$，$U$ 接 $F$ 或 $W$，第二枚 $i$ 接余下的一根。将接 $U$ 的那根标为正，令 $p,U$ 都为负，$i$ 两枚均为正，最后一根为负。因此所求余项乘 $2b_s$ 至多为
$$
      \langle z_i^2 z_F\bar z_p\bar z_U\bar z_W\rangle
          +\langle z_i^2 z_W\bar z_p\bar z_U\bar z_F\rangle .
$$
用[根式交换 (1)](../reconnect/exchange.md#结论)与空表交换 $F$ 或 $W$。两者互配时费用至多 $C B_i(p,U)=O(\beta^2 b_s)$，因为 $p,U$ 到 $i$ 都是 $s$ 级距离，质量均为 $O(1/\sqrt{g_r})$。与 $p$ 或 $U$ 配时，普通二点为 $O(\beta)$，余下三点至多 $C\beta b_s$，由[固定远端 (3)](../twoplane/regular.md#结论)和[同号远腿 (2)](../arrival/remote.md#任意固定数目的同号远腿)。故有 (4)。这里仅出现一根 $W$。

为从 $\widetilde E_i$ 回到 $E_i$，先记
$$
  V_q(U,U)=O_{\mathbb P}(1),\qquad
                   V_q(U,F)+V_q(U,W)=O_{\mathbb P}(\beta)          \tag{5}
$$
在 $\lambda$ 下对任意停止成立。第一项用[终窗方差 (7)](../slow/return.md#当前图的结论)，其证明仅用余图上的单腿交错和原端窗四阶界。第二项用[换终窗 (9)](crossing.md#保留一枚未完端)，对 $J=F,W$ 有
$$
       V_q(U,J)\lesssim\Lambda(\bar z_J |z_U|^2)
                                  +V_q(U,U)\Lambda(\bar z_J).
$$
两个 $\Lambda$ 的期望各为 $O(\beta)$，由 (2) 的第一式和普通四标签估计得到。

现在用[保留两枚真点腿的交换式 (5)](../replica/continuation.md#有未闭端和没有未闭端的同一张余图)，
$$
 \begin{aligned}
      |\sqrt{C_i}-\sqrt{\widetilde C_i}|
          &\le 2\sqrt{\beta V_q(U,F)Z_i(F)},\\
      |\sqrt{E_i}-\sqrt{\widetilde E_i}|
          &\le\sqrt{\beta V_q(U,F)Z_i(W)}
                         +\sqrt{\beta V_q(U,W)Z_i(F)} .
 \end{aligned}                                                       \tag{6}
$$
第一行和 (3)、(5) 给 $\sup_i|C_i-\alpha p_f(x)^2|\to0$ 依概率。对光滑非负窗 $v$，支在所取紧区，写 $\mathcal A_v(P)=s^{-3}\sum_i v(i/s)P_i$。由 (2) 及单远端一次时间，$\mathbb E_\lambda\mathcal A_v(Z(W))$ 有界。给固定 $d$ 可直接在 $r$ 级应用，放大 $d$ 时其极限为 $\alpha\int v G$。又由 (4) 及原图的六腿上界，$\mathbb E_\lambda\mathcal A_v(\widetilde E)$ 有界。后者也可在全表中交换 $p$，与 $U$ 配时余下的 $B_i(W,F)=O(b_s)$，其它项同 (4)。于是第二行先平方，求和，再用 Cauchy。在满足 $V_q(U,F),V_q(U,W)\le1$ 的停止图上，得到
$$
           \mathbb E_\lambda\mathcal A_v(|E-\widetilde E|)=o(1).
                                                                    \tag{7}
$$
这里要求该停止规则下两项上界处处成立，稍后会在首次达到一时停止。

## 混合读数的远壳平均

取 $\psi$ 支在 $1<x_1<2$ 的非负光滑紧支窗，规范为 $\alpha\int\psi G=1$。置
$$
        d_j=4^{j+1},\qquad v=k^{-1}\sum_{j=1}^k d_j^{-2}
                     \psi(\cdot/d_j),\qquad v'=vG/p_f .
$$
以下先固定 $k$，对包含 $\operatorname{supp} v$ 的紧区使用上述估计。$\simeq$ 表先送格距、后送 $d$、最后送 $k$ 的误差消失。对满足 (7) 两项停止要求的任意 $\sigma$，
$$
                \mathbb E_\lambda|\mathcal A_{v'}(E)-1|
                                                  \simeq 0 .        \tag{8}
$$
由 (4)、(7) 只需对末图读数 $\mathcal A_{v'}(E^*)$ 证明。记 $L_s(v')=m_s^{-1}\sum_i v'(i/s)T_i$。在一份 $p\to U$ 完整路径以后，$\mathcal A_{v'}(E^*)$ 恰为在余图上 $W\to F$ 的 $L_s(v')$ 积分。因此
$$
 \begin{aligned}
   \int|\mathcal A_{v'}(E^*)-1|\,d\mu_{pU}
        &\le\int |V_{q_*}(W,F)-1|\,d\mu_{pU}\\
        &\quad+\int |L_s(v')-1|\,V_{\widetilde q}(p,U)\,d\mu_{WF}.
 \end{aligned}
$$
末项交换了两条桥的读取次序，$\widetilde q$ 为 $W\to F$ 的末图。第一项先固定 $d$，由[无场的任意弱探针 (2)](../plateau/current.md#无场时的任意弱探针)用于 $p+U+j F,\ j=1,2$ 后相减即得零极限，见[两种尺度的普通窗 (5)](shield.md#两种尺度的普通磁窗)。这里只是固定倍率，方差定标的四阶亏损直接由 W 趋零。第二项中 $V_{\widetilde q}(p,U)$ 趋一于二阶范数，按[一弱腿的末图 (3)](../arrival/linear.md#结论)先固定 $d$，用同一 $r$ 级大窗支配 $p,U,F$ 即可。$W\to F$ 的远壳平均时间趋一于二阶范数，用[单远端的真实占用](../arrival/hard.md#时间读数)取 $\ell=1$ 和[布朗壳估计](boost.md#取壳数极限时的指数)。因为 $G/p_f=1+O(1/|x|)$，换 $v'$ 与 $v$ 的代价也趋零。这就证明 (8)。

对 $p\to W$ 也有
$$
       \frac1\beta\int |L_s(v)-1|\,d\mu_{pW}\simeq 0 .
                                                                    \tag{9}
$$
仍先取固定 $d$，在 $r$ 级作相应固定倍率的测试。布朗缩放后是从 $p_0$ 的位置除以 $d$ 出发，壳均值和二矩估计对紧起点一致。这里没有对格点远端作任何平移。

## 在首次达到阈值的地方比较

给 $\epsilon\in(0,1/2)$。从零时开始，至出盒前任一时刻，停在以下任一情形第一次发生处，未发生时取出盒时刻。

* $V_q(U,F)$ 或 $V_q(U,W)$ 达到一。
* 某枚 $i$ 满足 $C_i\le(1-\epsilon)\alpha p_f(x)^2$。
* $\mathcal A_{v'}(E)$ 达到二。

上述量只依赖 $q$，所以路径停留期间连续，走步时不跳跃。开始时前两项都在界内。对最后一项，由原图的一访公式或 (8) 在零时的结论，$k$ 及 $d$ 充分大、格距充分晚时也在界内。于是 (7)、(8) 适用。用 (5)、(6) 第一行和 (8)，触到阈值的事件 $J$ 满足 $\lambda(J)\simeq0$。

在停止图上，$B_i^q$ 至多有一个正特征值且对非负端取值非负。因此[二荷方向比较 (7)](../traceaxis/active.md#只需二荷探针的相对方向)给
$$
                  Z_i(W)\le 2 Z_i(F) E_i/C_i .
$$
取任一停止时刻可测的事件 $H$。用 (2)、(9)、(3)，在停止点逐项使用 $C_i$ 的下界及 $\mathcal A_{v'}(E)\le2$，得到
$$
 \begin{aligned}
        \lambda_W(H)&=
               \mathbb E_\lambda\big[\mathbf1_H\mathcal A_v(Z(W))\big]
                          +e_{d,k,r}\\
         &\le \frac{2}{1-\epsilon}
                \mathbb E_\lambda\big[\mathbf1_H\mathcal A_{v'}(E)\big]+o(1)
                                                  +e_{d,k,r}\\
         &\le \frac{2}{1-\epsilon}\lambda(H)+e'_{d,k,r},
                   \qquad |e_{d,k,r}|+|e'_{d,k,r}|\simeq0 .
 \end{aligned}
$$
确实固定 $k$ 时，$G,p_f$ 在所取紧集有正下界，换 $Z_i(F)$ 的误差至多为常数乘 (3) 第一行。最后一步用 (8)。先取 $H=J$，故 $\lambda_W(J)\simeq0$。再对实际出盒前缀的任意事件取它与 $J^c$ 的交，此交已经在所选停止时可知。于是依次取极限再送 $\epsilon\downarrow0$ 得 (1)。所有迭代极限以前事件均可随格距变化。
