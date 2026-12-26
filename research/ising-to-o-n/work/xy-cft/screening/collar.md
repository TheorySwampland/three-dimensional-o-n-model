# 真实桥命中薄壳后的相对短时下尾

**原格推导，待复核。** 三维最近邻铁磁 XY 在 $\beta_\chi$，全格零场取自由态。记 $a_r^2=G_\infty(0,re_1)$，$b_r^2=C_\infty(2\cdot0-2re_1)$，$\Gamma_r=r^3 b_r$，$H_r=(r^3a_r)^{-1}$。沿用[已有远处时间指数](time.md#已有远处的时间指数)的真实路和绝对时间。这里去掉全格距极限假设，并允许桥的两端在壳的同一侧。壳宽可以远小于壳半径。

## 两个命中事件

在一张有限自由删弱原格图上，给定非负纵场 $h$ 和两枚非负横向端权，$\mu_h$ 为这两端的真实横向路，质量是横向二点。在 $h=0$ 下可用质量加倍的普通桥。取最大范数下的格盒，盒心固定但任意。设
$$
              A=Q_{D+R}\setminus Q_D,\qquad D\ge0,\ R\ge1
$$
且 $A$ 中的顶点、振幅及内部格边完整。外部可任意删弱。取任一支在 $A$ 外的确定表 $v\ge0$，写
$$
             d\nu=\exp\Big(-\sum_i v_i T_i\Big)d\mu_h,\qquad
                           T_A=\sum_{i\in A} T_i .
$$
$T_A$ 是**全路**在壳内的时间，包含重访。任选下表一行，另一端不限制位置。

| 一端的支撑 | 事件 $E$ | 事件 $E^+$ |
| --- | --- | --- |
| $Q_{D+R}$ 外 | 访问 $Q_D$ | 访问 $Q_{D+R}$ |
| $Q_D$ 内 | 访问 $Q_{D+R}$ 外 | 访问 $Q_D$ 外 |

固定 $C_0<\infty$。有常数 $K,c>0$，使 $1\le r\le R/K$，$h_i\le C_0 H_r$ 于 $A$ 时，
$$
 \boxed{\qquad
          \int_E e^{-T_A/\Gamma_r}\,d\nu
                  \le e^{-cR/r}\,\nu(E^+).
        \qquad}                                                     \tag{1}
$$
若在 $A$ 内有 $h_i\le C_0H_R$，则有某个 $p>1$ 使所有充分大的 $R$、所有 $0<t\le1$ 满足
$$
 \boxed{\begin{aligned}
   \nu\big(E\cap\{T_A\le t\Gamma_R\}\big)
     &\le C e^{-c\min(R,t^{-p})}\nu(E^+),\\
     \int_E(\Gamma_R/T_A)^l\,d\nu&\le C_l\nu(E^+)
                         \qquad(l>0,\ R\ge R_l).
 \end{aligned}}                                                     \tag{2}
$$
常数不依赖 $D$、图、两端强度、壳外的场和 $v$。不要求 $E$ 或 $E^+$ 有正概率。特别在两端分居内外时两事件均必然，可以用本图带权路的**自身总质量**归一。两端同侧时没有将 $\nu(E^+)$ 改为 $\nu(E)$。

## 一座小盒上的时间代价

下列输入均在原格上使用。

* 由[任意区间的二荷增长 (2)](../aperture/interval.md)及[同盒亏损 (1)](../aperture/drift.md#结论)，$s^3b_s^2$ 与二荷磁化率可比且有严格正下幂。由[普通历史 (2)](../pole/history.md#结论)及[严格次二次增长 (2)](step.md#结论)，取某个 $0<\delta<1/4$，有
  $$
       (s/r)^{3/2+\delta}\lesssim \Gamma_s/\Gamma_r
                 \lesssim(s/r)^{2-\delta},\qquad
                    H_s/H_r\lesssim1\qquad(1\le r\le s).             \tag{3}
  $$
  上幂只须 $b_s/a_s^2\lesssim b_r/a_r^2$。用[严格的荷比幂降](../pole/history.md#如何判别严格上幂)和滑动红外也能取得某个 $\delta>0$。
* [普通桥的两弱端命中上界](joint.md#结论)现在全尺度一致成立。确实在该页取 $\sigma$ 小于二荷磁化率的下幂，每个二进半径的历史误差都有界，且每个半径均为[二荷近纪录](../column/pair.md)。亦可直接用[两弱端的乘积与时间 (2)](../aperture/product.md#结论)。[柱曲率上界](../column/history.md#只检验真二荷磁化率)也由同一二荷增长给出。

设 $J=Q_r(z)$，$Q=Q_{10r}(z)$，$Z=T_Q/\Gamma_r$。先在**零场**图上，两端在 $Q_{Lr}(z)$ 外，$L$ 足够大且该盒完整。对其普通桥 $\mu$，上项命中界和[两弱端时间矩](../column/pair.md#消去已释放的辅助偶极)给
$$
     \mu\{\text{访问 }J\}\lesssim\int Z\,d\mu,\qquad
                        \int Z^2\,d\mu\lesssim\int Z\,d\mu .
$$
次式在所引文末用 $A_Q\lesssim H_Q$，固定倍数改变 $r$ 只用 (3)。有界 $r$ 可在单点用[真实时间](../kelvin/budget-hit.md#真实时间与条件)并求和，二次矩再用 $T_Q\le|Q|$。故取充分大的固定 $B$，$\int Z\mathbf1_{\{Z>B\}}d\mu$ 至多为一阶矩的一半，得到
$$
                \mu\{\text{访问 }J\}\lesssim\int(1-e^{-Z})\,d\mu.
                                                                    \tag{4}
$$

回到有场的初图。可固定 $L'\gg L$，使 $Q_{L'r}(z)\subset A$ 时，对两端均在 $Q_{L'r}(z)$ 外的每对固定端点及支在该大盒外的任意表 $w\ge0$，
$$
  \boxed{\qquad
      \int_{\{\text{访问 }J\}} e^{-w\cdot T}\,d\mu_h
               \lesssim\int(1-e^{-Z}) e^{-w\cdot T}\,d\mu_h .
        \qquad}                                                     \tag{5}
$$
这正是[时间指数的两次保护](time.md#已有远处的时间指数)在 (4) 下的用法。详列常数。先在原图用[完整格块的保护 (3)–(4)](../wire/field.md#完整格块的保护)要求场路都不进 $Q_{Lr}(z)$。近场取 $Q_{5Lr}(z)$ 内的部分，各点磁化由[全正一臂](../../os/vector/twist.md#同样的柱体给出完整体积的一臂估计)与[正场响应](../../lee/response.md)至多为 $C a_r+C C_0H_r X_r\lesssim_{C_0}a_r$，其中 $X_r=\sum_{Q_r}G_\infty$。所以近场期望标签数有界。其余场的角曲率由[两端分片](../../lee/series.md#串联与分片)及柱曲率上界控制。保护费用因而固定，给定保护后的每份图已是零场。再在该图用[远处删圈 (3)](../fractal/protect.md#先读一条普通桥)，以 $w$ 删圈并保留 $Q_{Lr}(z)$，费用至多二。对所得零场删弱图用 (4)，两边再分别恢复成原场带权路，得 (5)。每一步都保留真实路的时间与端点振幅。

## 一层一层收紧事件

先固定两端，用 (5) 以后再按端权求和。以首行为例。在 $D+R$ 到 $D$ 间从外向内依次取 $m\gtrsim R/r$ 个整数半径 $s_j$，各距两端至少 $Mr$，相邻间隔 $Mr$，$M>10L'+200$ 固定，$K$ 取得足够大。取中心 $z\in r\mathbb Z^3$ 使 $J$ 遇 $\partial Q_{s_j}$。删去有一端属于其中某座 $Q_{L'r}(z)$ 的整层，至多两层，仍保留 $\gtrsim R/r$ 层。对每层按 $z/r$ 的三个坐标模 $M$ 染色，同色的 $Q$ 均避开另一中心的 $Q_{L'r}$，跨层也成立。

记 $E_0=E^+$，$E_j=\{\text{访问 }Q_{s_j}\}$。由最近邻性，$E_j$ 中每条路均访问这一层至少一座 $J$。若路访问这一层任何 $Q$，则它属于 $E_{j-1}$。令 $\nu_0=\nu$，第 $j$ 层从 $\nu_{j-1}$ 出发。按颜色选一类，使在 $\nu_{j-1}$ 下访问这一颜色至少一座 $J$ 的质量不小于 $\nu_{j-1}(E_j)/M^3$。将这一颜色全部 $Q$ 的 $e^{-Z}$ 依次乘入，得到 $\nu_j$。同色选取只凭测度，不看某条路。每次乘以前，已有指数都远离当前小盒，所以对该步使用 (5)。累加得
$$
 \begin{aligned}
   \nu_{j-1}(E_{j-1})-\nu_j(E_{j-1})
     &\gtrsim \nu_j\{\text{访问所选颜色至少一座 }J\}.
 \end{aligned}                                                       \tag{6}
$$
左侧能限制到 $E_{j-1}$，因为每一笔实际损失都支在对应的 $Q$ 被访问的事件上。右侧从层初到层末损失至多为 (6) 左侧，故 (6) 左侧至少为 $c_1\nu_{j-1}(E_j)$。由此
$$
       \nu_j(E_j)\le
        \min\{\nu_{j-1}(E_j),\,
                 \nu_{j-1}(E_{j-1})-c_1\nu_{j-1}(E_j)\}
        \le (1+c_1)^{-1}\nu_{j-1}(E_{j-1}).
$$
迭代后 $E\subset E_m$，所选 $Q$ 不交且都在 $A$，补足时间指数即得 (1)。次行改为向外逐层，$E_j=\{\text{访问 }Q_{s_j}\text{ 外}\}$，上述两处访问包含仍然成立。

## 格点截止

由 (3) 可用 $h_i\le C_0H_R$ 统一覆盖全部内半径，改变一次常数即可。在 (1) 取 $p=1/(1-\delta)$，$k=\min(R,\lambda t^{-p})$，$r=\lceil R/k\rceil$，$\lambda>0$ 足够小。只须考虑 $k\ge2K$。因
$$
        t\Gamma_R/\Gamma_r-cR/r
                     \le C t k^{2-\delta}-(c/2)k\le-(c/4)k ,
$$
即得 (2) 首式。

对更短的时间，给定步列和 $A$ 外各次停留，选该步列在 $A$ 中访问过的 $R$ 个不同位置。事件 $E$ 上必有这些位置。每个点被访问 $n\ge1$ 次时，其总时间的单点条件密度至多为 $C n u^{n-1}du$ 于 $[0,1]$，由[时间单纯形](../../os/vector/suffix.md#时间密度)。改变该点剩余半径，配分比只付至多 $6\beta_\chi+C_0H_R$ 的对数费用，且 $v$ 在此为零。故每个条件 Laplace 变换在参数 $\lambda\ge1$ 至多为 $C/\lambda$，因为 $n u^{n-1}du$ 随 $n$ 随机增大。依次对这 $R$ 个点积分，取 $\lambda=R/(t\Gamma_R)$，得
$$
        \nu(E\cap\{T_A\le t\Gamma_R\})
             \le (C' t\Gamma_R/R)^R\,\nu(E)
                             \quad(t\Gamma_R\le R).
$$
取 $t_0=R/(2C'\Gamma_R)$，增大 $C'$ 使 $t_0\le1$。当 $t\ge t_0$ 时由 (3) 有 $t^{-p}\lesssim R$，(2) 首式可去掉截断。$t<t_0$ 时用最后的格点幂界，因 $t_0^{-l}\lesssim_l R^{(1-\delta)l}$，积分 $l t^{-l-1}\,dt$ 在 $R\ge2l+1$ 时一致有界。由此证毕 (2)。

估计没有按真正的首达时刻切断时间。单条子弧很快而同一桥稍后在壳内长留，不违反本页任何结论。
