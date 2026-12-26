# 体积流在单个尺度上的局部平均输入

**研究推导，待复核。** 取[体积流与两流四次上界](volume.md)的三维临界自由 XY 和测试。这里放松标准柱曲率的一致前提。用[柱曲率平均](prefix.md)的 $H_i$，固定 $A_0\ge1$，记
$$
   D_i=\max_{0\le k\le i}
                   \left(\sum_{j=k}^i (H_j-A_0)\right)_+ .
$$
于是 $H_j\le A_0+D_j$ 且 $D_j\le D_i+A_0(i-j)$ 对 $0\le j\le i$ 成立。

对每个 $\lambda>0$ 有 $C=C(A_0,\lambda)$，使在 $2^i\le r<2^{i+1}$，
$$
 \boxed{\begin{aligned}
        K_h(B)&\le C 2^{\lambda D_i},\qquad
             P_h(t\,2^{-\lambda D_i}B)\le C_t ,\\
      \sup_{r\le d(e,f)\le 2r}|E j_e j_f|
                  &\le C 2^{\lambda D_i} r^{-4} .
 \end{aligned}}                                                      \tag{1}
$$
首行取半径 $r$ 的平滑测试 $B$，同[远处加场](amplify.md)，$h$ 可为任意有正距离的非负纵场，$P$ 指整数流对数矩母函数。第二行取无场全格的真实角流。两项常数与 $i$ 无关。特别在当前尺度向下每一段的平均均不超过 $A_0$ 时，$D_i=0$，结论与一致曲率下相同。

## 穿越数的加权树

先取 $2^j\le r<2^{j+1}$。给定任意 $\eta>0$ 都有某个 $q>1$ 使[矩形有向穿越](linking.md)对该尺度的开路计数测度满足
$$
                 \|k_F\|_{L^q(\mu)}\le C_\eta 2^{\eta D_j}.          \tag{2}
$$
为说明，先取 $0<\eta_0<\eta/8$。在半径 $l\le r/16$ 的小盒，由[任意尺度的余项 (5)](prefix.md#任意尺度的余项)在 $j$ 和 $\lceil\log_2 l\rceil$ 及[缩点触及](../arm/wire.md)，有
$$
        \mu(\text{命中小盒})\le C\,2^{2\eta_0 D_j}(l/r)^b ,
                        \qquad b=1+2\epsilon'>1 .
$$
小盒以测试的 $Q_r$ 内点为心。只对 $l\ge1$ 使用。常数倍几何变化可先用 $j$ 下方相邻的若干个下标，$D$ 只增加常数。粗档在路径触及 $Q_r$ 的集合 $\mathcal D$ 上用 $\mu(\mathcal D)\le C H_j^2$。

沿每条棱保留同一棵自适应树，但给深度 $a$ 的每个现存结点分配代价 $1+D_j+a$，四棵树总和记作 $W$。对任一 $1<q<\min(2,b)$，由[结点计数 (3)](linking.md#沿四条棱分段)同一三角不等式，
$$
       \|W\|_{L^q(\mathcal D,\mu)}
         \le C (1+D_j)^3 2^{2\eta_0D_j}
                   \sum_{a\ge0} (1+a) 2^{a(1-b/q)} .
$$
对于一种固定分割，删管、把底平面钉住后，分片证明中关联到深度 $a$ 结点的所有小盒的总费用至多 $C(1+D_j+a)$。确实曲率费用只用与 $r2^{-a}$ 相差固定倍数的一项柱曲率，若为 $H_{j-a-c}$ 的一项，$c\ge0$ 有界，则用 $H_{j-a-c}\le A_0+D_j+A_0(a+c)$。可总取小一固定倍数的盒盖住待分片区域以保证下标不大于 $j$；最小几个尺度照旧用裸界。故固定分割的压强至多 $C W$。$W$ 至少为树的结点数，用同样的图样计数，在 $|k_F|>C' W$ 上的一切固定阶矩仍一致有界，得到 (2)。

## 较小体窗的代价

固定 $i$，置 $R=2^i$，$\alpha=1/4$。定义
$$
        V=1+\sup_{1\le r<2R}\,(r/R)^{2\alpha} K_h(B) .
$$
上确界同样取遍允许的图和测试。由[二阶到指数矩](amplify.md#从方差到指数矩)有
$$
                 P_h(t\,(r/R)^\alpha B/\sqrt V)\le C_t .
$$
确实只在该证明的 (2) 修改小盒尺度因子。半径 $s$ 的小测试相对母测试多了 $(s/r)^\alpha\asymp L^{-\alpha}$，故反过来小盒归一化只需将原先的 $C_0/L$ 替换成 $C'_0 L^{\alpha-1}$。这仍能吸收固定的放大倍数和颜色数。

对 $2^j\le r<2^{j+1}$ 的测试取 (2)，与上式合用[远处加场 (3)–(6)](amplify.md#一条场路上的线积分)，得到
$$
 \begin{aligned}
   K_h(B)-K_0(B)
           &\le C_\eta 2^{\eta D_j}(R/r)^\alpha\sqrt V\\
           &\le C_\eta 2^{\eta D_i}(R/r)^{2\alpha}\sqrt V ,           \tag{3}
 \end{aligned}
$$
只需 $\eta A_0\le\alpha$。在同一尺度，给定外部的真实流均值的二阶矩也有末行上界。因此全格自由态上，两枚半径 $r$ 的相应真流测试在间隔至少 $10r$ 时有同一协方差上界。

## 加权去平滑

令
$$
           U=1+\sup_{2\le d(e,f)\le 40R}
                   (d/R)^{2\alpha} d^4 |E j_e j_f| .
$$
与[分离窗与真实键](volume.md#分离窗与真实键)相同，在原式 (5) 的右侧多一项 $(D/R)^{-2\alpha}$。这是因为镜像距离仍为 $D$ 的固定倍数。以 $r=\lfloor\delta D\rfloor$ 的光滑窗平均时，(3) 中的 $(R/r)^{2\alpha}$ 与 $U$ 上的权相乘只多 $C\delta^{-2\alpha}$。故
$$
           U\le C_{\eta,\delta}\,2^{\eta D_i}\sqrt V+C\delta U
              \le C'_\eta 2^{\eta D_i}\sqrt V ,
$$
第二步为固定足够小 $\delta$ 后吸收末项。

在[消去同点项](volume.md#消去同点项)时还需改变一次仿射势。固定 $e=(x,x+e_m)$，把势的第 $l$ 个斜率 $B_l(x)$ 换成
$$
      B_l(x)+\tfrac12\sum_{a=1}^3 (e_m-e_l)_a\,\nabla_a B_l(x).
$$
由于另一枚键与其绕 $e$ 中点反演像的两起点之和为 $2x+e_m-e_l$，相加后零阶及一次差分项均消去。在 $d\le r/2$ 时残差至多 $C(1+d)^2/r^3$，由沿格路的二次差分余项即得。距 $e$ 较远时仍用 $C/r$。因而该行曲率核与 $B$ 的配对绝对值至多
$$
     C U R^{2\alpha}
       \left(r^{-3}\sum_{l\le r/2}(1+l)^{-2\alpha}
                  +r^{-1}\sum_{l>r/2}(1+l)^{-2-2\alpha}\right)
          \le C U r^{-2}(R/r)^{2\alpha}.
$$
这里 $2\alpha<1$，有界的 $r$ 可直接用裸界。故 $K_{\rm full}(B)\le C U(R/r)^{2\alpha}$。回到 (3)，
$$
           V\le 1+C_\eta 2^{\eta D_i}\sqrt V,\qquad
           U+V\le C'_\eta 2^{2\eta D_i}.
$$
再取 $2\eta\le\lambda$，便得 (1)。

## 二进前缀平均的推论

若仅知 $\sum_{j=0}^n\mathcal T_{2^j}\le C_0(n+1)$，则对任意 $\xi>0$ 可取 $A_0$ 使 $D_i=0$ 的指标的下密度至少 $1-\xi$。直接用[长区间的覆盖](prefix.md#长区间的串联)，不合格指标在 $[0,n]$ 中的数目至多 $\sum_{j\le n}H_j/A_0$。对这些好指标和任意 $l\le i$，(1) 在 $2^{i-l}$ 尺度上的常数最多多付 $C_\lambda 2^{\lambda A_0 l}$，指数可任意小。

反过来，若只要某一固定 $n$ 及 $D_n=0$ 下至多 $2^{n+1}$ 的结论，无需假设更长的前缀平均。此结论不从前缀平均排除全部异常尺度。
