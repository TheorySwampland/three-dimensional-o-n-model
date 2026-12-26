# 穿过分隔带的已知真角

**条件原格推导，待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$，假设 [W](../normalization.md)、[H](../../os/vector/twist.md)。在分隔带内已有一批须保留的真角 $s_J$，它们可以从一端连续延伸到另一端。下面把[普通桥回避估计](../fractal/series.md#保留全格端距单位的取盒界)改成只在离 $J$ 有间隙的地方抽取真盒。遗漏的穿越另用[薄片上的接线串联](../separated/plate.md#一段漏斗)控制。

## 几何

用最大范数。$J$ 是至多 $k_0$ 个轴向格长方体的并，允许某些边只有一个点。允许 $J$ 为空。记
$$
       q=2\Delta,\quad \tau=3-D_2,\qquad
       a_s^2=G_\infty(0,se_1),\quad \Gamma_s=s^3 b_s ,
$$
其中 $G_\infty$ 是全格复二点，$b_s$ 是轴向二荷二点的平方根。按[预置表的参数](../fractal/fill.md#参数余量)固定 $d>D_2$、$x_f<1$、$\sigma>0$，令 $r=R/N$ 为二幂，$r\ge N^{2\sigma}$。
在 $[R,4R]$ 中取一段径向区间，宽度至少为 $R N^{-\beta}$。记所成的立方壳为 $D$。在它两侧取端点 $x,y$，端距至多为 $C_0 R$。角表的计划不得用这两个点。

对充分小的 $\beta>0$，取 $\rho=3\beta$ 和 $w=\lceil R N^{-\rho}\rceil$。有一张[逐大块抽样](../fractal/gain.md#一张任意掩膜的-fisher-费用)的真盒表 $\mathcal A$，每个可能候选中心 $o$ 都满足
$$
        o+Q_{10 r N^{x_f}}\subset
                     \{z\in D:\operatorname{dist}(z,J\cup D^c)>w\}.
$$
$A$ 表抽到的全部格点。对普通桥 $\mu_{xy}$ 和任意固定 $K$，
$$
  \boxed{\quad E_{\rm 计划}\mu_{xy}\{\gamma\cap(J\cup A)=\varnothing\}
                          \le C_K N^{-K} G_\infty(x,y) .\quad}       \tag{1}
$$
这在 $N\ge(\log(2+R))^{C_*}$ 时成立。另有[固定剂量正场检验](../winding/replace.md)时，只需 $N$ 充分大。可先在有限自由盒中读普通桥，要求保留 $Q_{6R}$ 的全部格边，并将 $x,y$ 包含在图中。

## 给未进真钉扎的路径留出位置

按[逐带撤去剂量 (3)–(4)](../fractal/series.md#每撤去一条带付固定折扣)选 $\eta>0$，令 $\lambda=\eta/4$。先选 $\eta$ 再选 $\beta$，使 $4\beta<\lambda/8$ 且 $\rho<\min(1-x_f,d/3)$。在 $D$ 的中间一半取 $m\asymp N^\beta$ 道不交带 $D_i$，每道宽 $\asymp R N^{-2\beta}$。设
$$
      U_i=\{z\in D_i:\operatorname{dist}(z,J)>8w\},\qquad
      s=\lfloor R N^{-\lambda}\rfloor,\qquad t=N^{-\lambda/2}/\Gamma_s .
$$
网格半径 $s$ 的固定倍数比 $w$ 小。对每道带，考虑避开 $J$ 的路。

若该路在 $D_i$ 中间三分之一的访问点全在 $J$ 的 $12w$ 邻域，则它在这一段仅能走至多 $6k_0$ 张平面的 $12w$ 邻域。在该带中只保留这些薄片，带外不变。由[删去未用点的路权比较](../separated/plate.md#触及一个指定块)，这类路的质量不超过新图零场二点。在[薄片式 (8)](../separated/plate.md#一段漏斗)取常宽 $12w$，覆盖维数二，中层至多付 $C(R/w)^3$ 个盒，积分长度至少 $c N^\beta$。
因此该部分不超过
$$
        C(R/w)^3 a_w^2 e^{-cN^\beta}
                  \le C_B N^{-B}G_\infty(x,y)
                           \quad(B<\infty).
$$
用到了 $|x-y|\le C_0 R$ 及普通二点的正规变化。$J$ 为空时这一部分不存在。

否则沿路有一点距 $J$ 超过 $12w$，且在该带中间三分之一内。由此点起，走出以它为心的半径 $w$ 盒以前，全段离 $J$ 超过 $10w$。用步长 $s$、半径 $s$ 且固定倍保护盒仍在 $U_i$ 的小盒，至少触到 $c w/s$ 座。这里用的是单次离开一个盒的几何位移，不要求大带内停留次数的下界。

## 保持原来的回避要求

对指标集 $I\subset\{1,\ldots,m\}$ 令
$$
  F(I)=\int\mathbf1_{\{\gamma\cap J=\varnothing\}}
           \exp\left(-t\sum_{i\in I}T_{U_i}\right)\,d\mu_{xy}.
$$
给定 $i\in I$，对上述小盒用[保护后的命中估计 (3)](../fractal/transit.md#在一道过渡区先取得任意负幂)。两侧都保留回避 $J$ 的要求。事实上可先在 $J$ 给任意大的非负时间势，因 $J$ 在保护区之外，[远处删圈的保护](../fractal/protect.md#先读一条普通桥)与势的大小无关。最后用单调极限，访问过的点实际时间几乎处处严格为正。

在每座保护区的时间至多 $1/t$ 时，将该区漏掉的指数放回只付 $e$。其余用[保留端距的高阶时间](../amplitude/occupation.md#允许重访)及足够大的固定阶数。盒数至多 $C N^{3\lambda}$，重叠次数有界。计入薄片，在其余部分除以 $c w/s$，用 $T_{U_i}e^{-tT_{U_i}}\le 1/t$，得
$$
    F(I)\le C\mathscr L(s) N^{-\lambda/2+\rho}\,F(I\setminus\{i\})
                  +C_B N^{-B}G_\infty(x,y).                         \tag{2}
$$
这里 $\mathscr L$ 是[命中转时间 (2)](../fractal/diagonal.md#命中与时间)的损失。它可取[对数幂](../fractal/series.md#小盒接触及两阶接线)，故 $N\ge(\log(2+R))^{C_*}$ 时不超过 $N^{\lambda/8}$。有固定剂量检验时为常数。

取 $N$ 大使 (2) 系数至多 $1/2$。从全部下标起步，逐个撤去，末段用 $F(\varnothing)\le G_\infty(x,y)$。
因 $t\Gamma_R\le N^\eta$，得到
$$
 \mu_{xy}\left\{\gamma\cap J=\varnothing,\
                \sum_i T_{U_i}\le N^{-\eta}\Gamma_R\right\}
                              \le C_B N^{-B}G_\infty(x,y).           \tag{3}
$$

## 抽取真盒

对 $U=\bigcup_i U_i$ 用[禁区和局部上占据](../fractal/series.md#保留全格端距单位的取盒界)。这些上界只要求计数区域包含于 $Q_{C R}$，对其中任意子集照旧。
在 (3) 用 $2N^{-\eta}$ 代替 $N^{-\eta}$ 也只改常数。去掉禁区时间及每个小格的超额时间后，由 $\Gamma_R/\Gamma_r\gtrsim_\eta N^{\tau-\eta}$，除去相同量级的例外，至少 $c N^{\tau-3\eta}$ 个步长 $r$ 的格子有访问点在 $U$ 且满足预留三倍的离壁要求。

按[大块取点](../fractal/near.md#选真盒后替换)，取一切与 $U$ 相交的边长 $r\lceil N^{1-d/3}\rceil$ 的大块。因为 $rN^{x_f}$ 与该块边长都是 $o(w)$，并且 $U$ 离 $D^c$ 至少 $cR N^{-\beta}$，块内任何小格中心均符合所需位置条件。

每块独立均匀选一个小格中心，按冲突及格壁规则筛选。将块按三个坐标模三分组。在命中小格最多的一组中，各块的选中且未被删事件只用互不相交的随机数。故漏掉所有命中小格的概率至多 $\exp(-c N^{d-D_2-3\eta})$。事先取 $3\eta<d-D_2$，即得 (1)。
