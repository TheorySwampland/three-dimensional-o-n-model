# 同号磁对的温差保留体积幂

**条件推导，待复核。** 本页只用 XY。采用[真实升温的局部温差](../radial/thermal.md#局部误差严格优于一次)，包括一致标准柱、自由盒热预测、$d_0<2$ 和 $\Delta_*<1$ 的磁尺度界。实际逆温在 $\beta_c-L/T_N\le\beta_N\le\beta_c$，$N$ 为原格观察长度。临界磁极限满足[共形磁场 M](../radial/template.md)，$1/2<\Delta<1$。在热态与临界态都使用同一个临界单位。取连续极限后再看相对比例 $s\downarrow0$，每腿 $\phi_\pm=(\Phi^1\pm\mathrm i\Phi^2)/\sqrt2$ 在位置 $sx$ 多乘 $s^\Delta$。记此时的纯磁核为 $P_c,P_b$，省略 $s$。$P_c(\delta_x-\delta_y)=|x-y|^{-2\Delta}$。

## 结论

沿用[奇点对页](odd-charge.md#有限物理尺度)的 $q=\delta_x-\delta_y$、$r=\delta_{x'}-\delta_{y'}$，$x,x'\in B$、$y,y'\in C$。两盒都在固定有界集内，盒距至少 $\delta$，$0<\delta\le1$，各直径至多 $\delta/20$。取
$$
                  1<p<\min(2\gamma,3-d_0)
$$
如[局部误差 (1)](../radial/thermal.md#局部误差严格优于一次)的升温版本。则某个固定 $K<\infty$ 使
$$
 \boxed{\quad
        \iint_{(B\times C)^2}
          |P_c(q+r)P_b(q-r)-P_c(q-r)P_b(q+r)|\,dq\,dr
                              \le C\delta^{-K}s^p .
        \quad}                                                     \tag{1}
$$
同时 $\int_{B\times C}|P_c(q)-P_b(q)|\,dq\le Cs^p$。$K$ 不依赖磁包所要达到的后续逼近精度。

[异质量奇部的积分估计](../lattice/odd.md#升温一对端点的代价)另可从[固定位置的磁温差](../lattice/fixedleg.md#结论)取得，使用全中间尺度磁幂 $\sigma<3/4$。此处用同号分组，只要求其原格磁幂 $\Delta_*<1$。要应用于 GG，另一侧仍须保证[两份角核乘积的一致可积性](../lattice/odd.md#取红外极限)。这一点不由 XY 的同号估计提供。

## 同号点的预测不随两点靠拢变坏

在原格长度 $m=\lfloor sN\rfloor$ 看两只盒。下述估计只在每份固定盒和固定更小盒下先送 $N\to\infty$。给定任何 $0\le J_e\le\beta_c$，在两只原盒外各放一张距盒 $\asymp\delta m$ 的小壳，两内区彼此分开。条件于两内区外的角，按[任意场角与全对齐](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)，盒内两枚同号角色的条件期望绝对值至多为全钉零边界下的值。用[带源配对 (6)](../insertion/fold.md#任意磁词)，将外钉位置视作一枚共同的自由幽灵点，给它两枚反号角色，所得上界至多两倍两份全钉单腿之积。此处同号两腿彼此不能直接配对，重合也允许。按[单臂上盖](../thermal/volume.md#尺度与输入)，每腿代价 $\le C v_{\lfloor c\delta m\rfloor}$。乘临界磁单位 $O(v_m^{-1})$ 后每腿至多 $C\delta^{-\Delta_*}$。

所以对同号型 $q+r$，**任意外部角条件**下，四枚归一角色的条件期望模都至多 $C\delta^{-4\Delta_*}$；外部指在这两只小壳以外给定。两小壳的条件独立由最近邻性，给更远的一道壳可用塔式。若两图在半径 $l\ge C_0m$ 盒内相同，按[单端删边的总变差](../thermal/collar.md#整块与整壳的总变差)比较包含四点的小固定倍 $m$ 盒的壳记录，如[整空间背景的截断](../thermal/background.md#改变远处的代价)，两图的四点误差便逐点至多
$$
               C\delta^{-4\Delta_*}(m/l)^\sigma,
                          \qquad p<\sigma<2\gamma.                  \tag{2}
$$
这一点不需要已归一磁点作为概率变量一致有高矩。

## 用小盒作高阶插值

取四个边长分别为 $u,u,v,v$ 的子盒，前两个放在 $B$，后两个放在 $C$；也允许与原盒相交后取交。$u,v\le1$。对非负、上确界一、相应子盒支撑的四份测试，记同号核的乘积窗积分为 $P_{++--}$。对任意小的 $\epsilon>0$ 有
$$
     0\le P_{c,++--}-P_{b,++--}
          \le C_\epsilon \delta^{-K}
                             (uv)^{6-\epsilon}s^p .                 \tag{3}
$$
左端由 Ginibre。证明先对光滑窗，正性和逼近即给盒函数。也可直接在格上求加权和，取极限后用开盒下半连续性。

沿[温差的二进截断插值](../radial/thermal.md#按圈插值)，记相邻半径 $l,2l$ 的紧支热表差沿 $\tau$ 的函数为 $F(\tau)$，$F(0)=0$，真实参数为 $T_l/T_N$。具体内盒取真实逆温，外圈用 $\beta_c+\tau a_e/T_l$，$a_e=T_N(\beta_N-\beta_c)\le0$，外面取临界。取固定 $A>1+\sup_{l\le N}T_l/T_N$，$0\le\tau\le A$。全部图在充分大 $m$ 时介于零和临界之间。按 (2) 在每枚子盒上积分，得
$$
 \sup|F|\le C\delta^{-K}(uv)^6(m/l)^\sigma,\qquad
 \sup|F^{(n)}|\le C_n(l/m)^{12} .
$$
第二式直接是该页的紧支参数导数上盖，四份测试只付上确界，次数 $n$ 不改变幂十二。初始盒内的变化也有此式，第一式用同号绝对上界，$l/m$ 固定。单侧高阶差商给
$$
  \sup_{[0,A-1]}|F'|
          \le C_n\delta^{-K}(uv)^{6-6/n}
                             (m/l)^{\sigma-(12+\sigma)/n} .
$$
例如在每点取步长 $c_n(uv)^{6/n}(m/l)^{(12+\sigma)/n}$ 的 $n$ 点差商。选 $n$ 充分大使 $6/n<\epsilon$ 且最后的幂严格大于 $p$。乘 $T_l/T_N\le C(l/N)^{3-d_0}$ 后按圈求和，最后一个半径与 $N$ 同阶时用 (2) 控真实整空间的尾。由[磁单位的同尺度换算](../radial/thermal.md#同尺度的短距极限)即得 (3)。

## 求和

记 $\Delta P=P_c-P_b$，各个固定角色积的差在互离点非负。将 (1) 被积式以上盖
$$
                       P_c(q+r)\Delta P(q-r)
                        +P_c(q-r)\Delta P(q+r).
$$
第一项中 $P_c(q+r)\le C\delta^{-K}$，由同号上盖或复角色配对。剩余的 $\Delta P(q-r)$ 在固定大盒内的积分至多 $Cs^p$，直接用[局部误差 (1)](../radial/thermal.md#局部误差严格优于一次)和 Ginibre。两点的结论同理。第二项中由[复角色配对](../insertion/fold.md#任意磁词)，
$$
 P_c(q-r)\le C\delta^{-K}
             (1\wedge|x-x'|)^{-2\Delta}
             (1\wedge|y-y'|)^{-2\Delta}.
$$
对后两个距离按二进 $u,v$ 分层。$x,x'$ 在相邻的 $u$ 盒，$y,y'$ 在相邻的 $v$ 盒，所需的四盒配置数至多 $C(uv)^{-3}$。按 (3) 得每层代价至多 $C_\epsilon\delta^{-K}(uv)^{3-2\Delta-\epsilon}s^p$，可和。得 (1)。这里用到真实 XY 角色的同号预测，单凭积分四点温差和普通实颜色 Wick 逐项放大，会在端点相遇处损失一部分温差幂。
