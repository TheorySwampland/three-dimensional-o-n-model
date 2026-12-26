# 原格普通桥避开穿带钉扎和抽样真盒

**原格推导，待复核。** 三维最近邻自由 XY，$\beta_\chi$，取[原格两阶尺度 (1)](kernel.md)的 $g_l=a_l^2,b_l$，$\Gamma_l=l^3b_l$。用[两弱端的命中比较](product.md)、[远处删圈的保护](../fractal/protect.md)和[薄片内指数衰减](../separated/plate.md)。不要求 W 或两点函数的正规变化。

## 几何与结论

取 $N=R/r$ 足够大，$r\ge1$ 为整数。在 $[R,4R]$ 中取宽度至少 $R N^{-\beta}$ 的径向区间，所得最大范数立方壳记为 $D$。有限零场图在壳内保留全部点、内部边及单位振幅，壳外可删弱。端点 $x,y$ 分别在壳的两侧，$|x-y|_\infty\le C_0R$。$\mu_{xy}$ 是普通桥，质量为本图带振幅的复二点，$T$ 表真实时间。$J$ 为至多 $k_0$ 个轴向格长方体的并，形状任意，允许为空。

选择 $d,\sigma,x_f$ 及各档壁网格如[原格档位](../twoleg/design.md#逐档取值)。本页只需固定个正档位，最小档指数 $x_1>\sigma>0$，最大档 $x_f$ 与一有固定正距。第 $j$ 个正档位的格壁间隔 $\asymp r N^{x_j}$。要求初始中心数指数满足
$$
       d\ge D_1+\varepsilon,\qquad
       D_1=\log_N(b_r/b_R),\qquad d<3/2,\qquad \varepsilon>0
$$
且 $\varepsilon$ 固定。记 $g=\lceil N^{1-d/3}\rceil$，每轴 $g$ 个边长 $r$ 的小格组成一块。对于足够小的固定 $\beta>0$，取 $w=\lceil R N^{-3\beta}\rceil$。可预选 $O(N^d)$ 个大块，各块独立均匀选一小格中心，按[间距和壁距规则](../fractal/near.md#选真盒后替换)筛去冲突及近壁者。全部候选中心 $o$ 都满足
$$
        o+Q_{\lceil10rN^{x_f}\rceil}
            \subset \{z\in D:\operatorname{dist}(z,J\cup D^c)>w\}.
$$
保留中心周围半径 $r$ 真盒的并记为 $A$。这份计划不读端点和路径。对每个固定 $K>0$，
$$
      \boxed{\quad E_{\rm 计划}\mu_{xy}\{\gamma\cap(J\cup A)
                 =\varnothing\}\le C_K N^{-K}G_\infty(x,y).\quad}   \tag{1}
$$
适用于[带钉扎的回避](../transmission/plate.md)，以及 $J=\varnothing$ 时[只保留全格端距的回避](../fractal/series.md#保留全格端距单位的取盒界)。

## 两个时间上界

设 $B$ 为半径 $s$ 的盒，充分大固定倍的放大盒完整且不含端点。由[单个近纪录的稀疏集 (2)](thin.md#单个近纪录的稀疏集)及[一访与时间 (4)](../twoleg/annulus.md#零场中保留放大盒命中)，有固定 $\zeta>0$，每个充分大的奇数 $m$ 和 $E\subset B$ 满足
$$
      \int (T_E/\Gamma_s)^m\,d\mu_{xy}
          \le C_m (|E|/|B|)^{\zeta m} G_\infty(x,y).                \tag{2}
$$
确实放大盒的归一一阶时间不超过命中质量的常数倍，用所引 (4) 的二阶矩及 Cauchy。命中质量至多 $G_\infty(x,y)$。固定倍数变更半径只改常数。因[真二荷增长 (2)](interval.md)，所有半径均可用同一近纪录参数。以下只在端点外的完整盒使用，亦可取 $E=B$。

令 $D'$ 是 $D$ 的中间一半，令 $E$ 为 $D'$ 内各档壁距 $\le 3rN^{x_j-\sigma}$ 的禁区。其体积至多 $CR^3N^{-\sigma}$。取 $\eta>0$ 充分小，再取 $\beta>0$ 更小，令
$$
       4\eta<\min(\varepsilon,\zeta\sigma/2),\qquad
       \lambda=\eta/4,\qquad
       3\beta<\min(\lambda/4,1-x_f,d/3,\sigma/2),\qquad
       3\beta<\eta .
$$
取 $\asymp R N^{-\beta}$ 的足够小固定倍为覆盖盒半径 $s$，至多 $CN^{3\beta}$ 盒盖住 $D'$，满足 (2) 的完整条件。各覆盖盒中的禁区比例至多 $C N^{-\sigma+3\beta}$，$\Gamma_s\lesssim\Gamma_R$。由 (2) 和三角不等式，$T_E/\Gamma_R$ 在除以 $G_\infty(x,y)$ 的测度下有 $m$ 阶范数至多 $C_m N^{3\beta-\zeta(\sigma-3\beta)}$。对步长 $r$ 的所有碰 $D'$ 的小格 $C$ 也用 (2)，至多 $C' N^3$ 格。因而除去质量至多 $C_K N^{-K}G_\infty(x,y)$ 的部分，
$$
              T_E\le N^{-2\eta}\Gamma_R,\qquad
                   \max_C T_C\le N^\eta\Gamma_r .                   \tag{3}
$$
这里只取充分大的固定 $m$。不必在禁区内再按原格标记距离分组。

## 穿过中段的时间

置 $U=\{z\in D':\operatorname{dist}(z,J)>8w\}$，$J$ 为空时 $U=D'$。有
$$
 \mu_{xy}\{\gamma\cap J=\varnothing,\ T_U\le N^{-\eta}\Gamma_R\}
                      \le C_K N^{-K}G_\infty(x,y).                  \tag{4}
$$
先处理避开 $J$ 且在 $D'$ 中间三分之一内全部访问点离 $J$ 至多 $12w$ 的路。此类路在该段内必须留在至多 $6k_0$ 张平面的 $12w$ 邻域中。由[删去未用点及薄片式 (8)](../separated/plate.md#一段漏斗)，其质量至多
$$
          C(R/w)^3 g_w\,\exp(-c N^{2\beta}).
$$
这里只用 H。因 $|x-y|_\infty\le C_0R$，$g_w/G_\infty(x,y)$ 至多为 $N$ 的固定幂。$J$ 为空时无此分支。

其余避开 $J$ 的路在该中间段有一点离 $J$ 超过 $12w$。从该点走到半径 $w$ 外，必命中至少 $c w/s$ 座半径 $s=\lfloor RN^{-\lambda}\rfloor$ 的网格盒 $B$，其大固定倍保护盒 $B^*$ 仍在 $U$ 中。取步长 $s$ 并只保留满足保护条件的盒。所用盒数至多 $C N^{3\lambda}$，放大盒重数有界。

记
$$
       F(t)=\int\mathbf1_{\{\gamma\cap J=\varnothing\}}
                           e^{-tT_U}d\mu_{xy},
       \qquad t_*=N^{-\lambda/2}/\Gamma_s .
$$
对每个 $B$ 用[保护后的命中比较 (3)](../fractal/transit.md#在一道过渡区先取得任意负幂)，保留回避 $J$ 的指标，命中换时间的系数为 $C/\Gamma_s$。确实只在 $U\setminus B^*$ 给时间势，并在 $J$ 另给趋于无穷的时间势。按[删圈恒等式 (2)](../fractal/protect.md#先读一条普通桥)，保留完整命中估计所需的放大盒只付常数，随后在保留图上用[统一命中界](product.md)。访问点真实时间几乎处处为正，故无限势给出回避指标。所得右侧保留 $T_{10B}$，只漏掉 $B^*$ 内的衰减。

对 $0<t\le t_*$，$T_{B^*}\le 1/t$ 时恢复衰减只付 $e$。其余部分除以 $\Gamma_s$ 后由 (2) 至多付 $C_m N^{-(m-1)\lambda/2} G_\infty(x,y)$。对盒求和，除以每路至少命中的盒数，用 $T_U e^{-tT_U}\le C e^{-tT_U/2}/t$，有
$$
       F(t)\le \frac{C N^{-\lambda+3\beta}}{t\Gamma_s} F(t/2)
                   + C_M N^{-M}G_\infty(x,y) .
$$
这里 $M$ 任意预定，只需先固定足够大的 $m$。从 $t_*$ 起取固定次对半，任一次的系数至多 $N^{-\lambda/8}$ 于充分大的 $N$。取次数超过 $8K/\lambda$，用 $F(0)\le G_\infty(x,y)$。最后 $t_*\Gamma_R\lesssim N^{5\lambda/2}\le N^\eta$，得到 (4)。

## 按访问小格取点

以所有碰 $U$ 的大块作候选，因 $r g+r N^{x_f}=o(w)$，所有可能中心均满足所需位置条件。由 (3)、(4)，除去所许例外质量，避开 $J$ 的路在 $U\setminus E$ 内访问的小格数至少为
$$
            cN^{-2\eta}\Gamma_R/\Gamma_r
                       =cN^{3-D_1-2\eta}.
$$
每一格若被抽中，中心均满足壁距要求，半径 $r$ 盒也含被访问点。中心间距离小于 $rg/10$ 时同时删去。给定一块所取小格，它不被冲突删去的概率有统一正下界，因只需检查有限个相邻块且各块独立。按大块坐标模三分组，选含访问小格最多的一组。该组各块的选中且未删事件相互独立。故整路被漏掉的概率至多 $\exp(-cN^{d-D_1-2\eta})$。按原桥积分得 (1)。
