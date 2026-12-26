# 下端随尺度移动的多盒守卫

**研究推导，待复核。** 接[固定质量的守卫](guard.md)、[多盒失效](../guard/sparse.md)与[负质量重标](segment.md#停在较细高度)。以下盒的边长也随物理质量改变。记 $a_j=d5^{-j},\ g_j=e\sqrt{a_j},\ \ell_j=-\log g_j$，原 GG 的 $\kappa,d,e$ 固定。

## 结论

取整数 $h\to\infty,\ N>h$。设 $\lambda\ge1$，$i=\lceil\log_5\lambda\rceil$，且
$$
      i\longrightarrow\infty,\qquad
      h-2i=O(1),\qquad
                     \lambda\sqrt{a_h}/e\le1 .                     \tag{1}
$$
对每个这样的 $N,h,\lambda$ 先取充分大的共同容许偶环面。任意给定站点物理质量平方增量表满足
$$
                        t_x\ge4\kappa(1-\lambda^2) .               \tag{2}
$$
按[多盒失效的定义](../guard/sparse.md#结论)使用真实增广律、同一组八向网格和 $j$ 层块阈值，但把物理边长 $d$ 的盒改为物理边长 $a_i$ 的盒，扩大也按同一边长的固定倍数。则对不同指定盒 $B_p$ 与任意 $h\le j_p\le N$，
$$
   \boxed{\qquad
        \Pr_t(\text{每个 }B_p\text{ 在各自的 }j_p\text{ 失效})
                    \le e^{-c\sum_p\ell_{j_p}^3} .
        \qquad}                                                     \tag{3}
$$
此外 $\sup_x E_t |Z_h(x)|^4\le C$。$Z$ 是用原正粗化核及噪声得到的复标量。块阈值和此点矩界均可取与 (1) 的 $O(1)$ 常数无关，允许 $h$ 的下端依赖该常数。仍按原有限体积配平，随后在送体积时换到同一冻结中心，可预留严格的质量余量。本页用于局部正质量域外有深负质量的比较。

## 参照模型

先取整张表恒等于 (2) 的右端。依[同一中心的重标](segment.md#停在较细高度)，在原始格站上取
$$
       d'=\lambda a_i\in[d/5,d],\qquad
       e'=e/\sqrt\lambda,\qquad
       N'=N-i,\qquad M'=5^iM,\qquad a'_j=\lambda a_j .
$$
高度 $j$ 仍用原编号，新编号为 $j-i$。最细裸参数中真空项由 $-2\kappa\epsilon^2$ 改为 $-2\kappa\lambda^2\epsilon^2$，反项保持。各高度的 $g_j,\ell_j$ 以及原正增广核都不变，$a_i$ 盒正变成一份 $d'$ 盒。用[紧区间的末层输入](uniform.md#要用的结论)和[历史绝对权及价格](history.md#保留区与有符号权重的总量)，全部常数在 $d'$ 段和充分大的 $\ell_i$ 上共同。选原始几何时可先重建铺分。参数改变通向的是同一真空项下的受控轨道，无须在移动下端另付反项似然比。

[原来的连续若干步收缩](guard.md#连续若干步的标量收缩)不能在这里直接从原点开始套用，因为重标后 $a'_j$ 可能比 $\sqrt{g_j}$ 大。下面给出保留这份确定项的替换。

## 不积累经典解的常数

在重标的模型上，一张高度 $k$ 的全局小实数据表 $U$ 用该高度的归一化，标量为 $g_k Z_k$、键为实角。记 $\mathcal T_{k,l}U$ 为该表的经典解在 $l\ge k$ 的层数据，也用各自的层归一化。对充分小的共同数据球，
$$
  \begin{aligned}
       \mathcal T_{k,k}&=I,\quad
       \mathcal T_{j,l}\mathcal T_{k,j}U=\mathcal T_{k,l}U,
                                        \qquad k\le j\le l,\\
       \|\mathcal T_{k,l}U-\mathcal T_{k,l}V\|_\infty
                           &\le C5^{-(l-k)}\|U-V\|_\infty .         \tag{4}
  \end{aligned}
$$
第一行沿[临界方程在所有更细层的保持](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFlowProof.lean#L207)和[小球唯一性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L59-L65)，因[中间数据的界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L101-L121)保证新数据和旧解在所需球内。第二行是[同一真空参数的比较 (1)–(2)](vacuum.md#同一数据的两个解)，此处只用原变量的小实球。零数据给零。对一致给定的指数尾，可先选择所有共同小球足以覆盖这些估计。

固定一个要控制的高度 $k_*$，先允许 $k_*\ge 0.99 h$，令
$$
                 J=i+\lfloor 2(k_*-i)/7\rfloor .
$$
在一个 $a_i$ 盒的固定扩大内，要求从 $J$ 到 $N$ 无[保留集的近邻](guard.md#坏盒的指数矩)，内部标签至多 $\ell_j^2$。按[实际窗口的一致参考界 (5)](history.md#全部窗口内的小参考场)，归一标量和面角的上界分别为
$$
                 C(a'_j+\sqrt{g_j}\ell_j^9),\qquad
                                C g_j\ell_j^9 .                   \tag{5}
$$
对所有 $j\ge J$，$a'_j=o(g_j^{2/5})$。事实上 $a'_j\le d5^{-(j-i)}$，$g_j=e\sqrt d\,5^{-j/2}$，而 $4J/5-i$ 对 $k_*\ge0.99h$ 都以正线性速率增大。于是所需的小球、[内部标签的尾界](guard.md#内部标签的尾界)和[球心规范匹配](localize.md#球心的读数)仍适用。特别没有把 (5) 误写成只含 $\sqrt{g_j}$ 的界。

在 $J$ 处将所需祖先球上的径向规范小表延零为 $U_J$。逐步取 $U_{j+1}$ 等于 $\mathcal T_{j,j+1}U_j$ 加一份修正 $\delta_{j+1}$，使之在下一步所需的祖先球上与真实数据规范相连。修正只支在所需球内，
$$
                       \|\delta_{j+1}\|_\infty\le C g_{j+1}\ell_{j+1}^2 .
                                                                    \tag{6}
$$
具体在当前球内削去厚度 $2\,\mathrm{rh}(j+1)+10$ 的边带，所余子层用[折叠背景的局部替换](localize.md#球心的读数)。以整表 $U_j$ 的小场解为参考，父层的规范由当前球上已对齐的表给出。各块的子站相位用这同一父站相位及该整表解的 $\mathrm{phs}$，块内和跨块的精确相位关系同所引证明。折叠背景与整表解在所读数据的差至多 $C e^{-cK\ell_{j+1}}$，实际标签的有界线性提升给 (6)。在保留的子球外直接用整表解的读数，边上仅须对两端都在子球内的键要求对齐，下一步照样削去边带。所需起始球的 $J$ 层半径至多
$C\sum_{u\ge J}5^{J-u}(\mathrm{rh}(u)+10)\le C'\ell_J$，
可在初始扩大盒内取得，因为 $5^{i-J}\ell_J\to0$。

依 (4) 对任一 $l\ge J$ 取望远镜和，
$$
 \begin{aligned}
       \|U_l\|_\infty
           &\le C5^{J-l}\|U_J\|_\infty+
                 \sum_{j=J+1}^l
             \|\mathcal T_{j,l} U_j-
                        \mathcal T_{j,l}\mathcal T_{j-1,j} U_{j-1}\|_\infty\\
           &\le C5^{J-l}\|U_J\|_\infty+
                         C\sum_{j=J+1}^l 5^{j-l}g_j\ell_j^2 .
 \end{aligned}                                                       \tag{7}
$$
每份改动只支付一次跨层常数。小球条件可按首个出球时刻证明，因为右端为 $o(1)$ 且单步读数在略大的统一小球内。所有处理中允许用稍大的局部半径将指数截断代价吸收进 (6)。$J$ 层径向规范的键上界为 $C g_J\ell_J^{10}$，以 (5) 上控起始项。除以 $g_l$，在 $l\ge k_*$ 上得到
$$
                  |Z_l|\le C\left(\lambda\sqrt{a_l}/e+\ell_l^2\right).
                                                                    \tag{8}
$$
确实 $5^{J-l}a'_J/g_l=\lambda\sqrt{a_l}/e$，另一项为 $C\ell_J^9 5^{3J/4-l/2}$ 乘固定常数，$J=i+\lfloor 2(k_*-i)/7\rfloor,\ k_*\ge0.99h$ 保证 $l/2-3J/4\ge c k_*$。求和项除后至多 $C\ell_l^2$。整个计算只保留模长，阶段间相位无需作为可观测量一致。

## 联合守卫

对 $k_*\ge0.99h$，在参照律上用 (8) 的阈值和原真面阈值。以 $a_i$ 盒计，[坏盒指数矩及棋盘](guard.md#坏盒的指数矩)仍给指定不同盒和不同起始高度的联合失效概率
$$
                       \prod_p C e^{-c\ell_{k_{*,p}}^4}.           \tag{9}
$$
说明各项的一致性。保留区的一个近邻至少支付 $c\ell_J^4$ 的价格，$\ell_J\ge c'\ell_{k_*}$。其原格物理直径至多 $C a_J\ell_J=o(a_i)$，扩大只损失固定重叠。每个 $a_i$ 盒第 $j$ 层站数为 $O(5^{3(j-i)})$，[内部标签的条件尾](guard.md#内部标签的尾界)逐盒求和仍然有效。总绝对权和分母差给 $e^{C(M')^3}$，除以棋盘的 $(M')^3$ 后只多固定常数。这里就在重标的齐次受控基线上算，不作改变到另一质量的似然比。不同字母同棋盘及真面分割用[固定基线守卫](../guard/sparse.md#分离与固定基线的守卫)。对 $k_*=N$ 时可先取 $N-1$。故 (9) 成立。

在 $j\ge h$ 的站点，(8) 中确定项有界。还需[联合小块偏差 (7)](../guard/sparse.md#内部偏差)。用该页的 $R=a_j^{-1/1000},\ L=\lceil R^8\rceil,\ b=5^k\asymp R^4$，此处按**原物理格距**取幂。则 $j-k\ge0.99h$，且 $L a_j=o(a_i)$。盒内小规范和真实高层条件的联合失效仍由 (9) 控制。真粗块 $b$ 的读数在好事件上使一份 $b$ 块内的平均满足
$$
 \left|\,|\Lambda|^{-1}\sum_{\Lambda} Z_j\,\right|
       \le C\left(\ell_j^2 b^{-1/2}
                     + b g_j\ell_j^4+\lambda\sqrt{a_j}/e\right)
       \le C' .                                                      \tag{10}
$$
这在[原块均值的计算](../guard/sparse.md#盒内的规范与较粗读数)中将 $|Z_{j-k}|/\sqrt b$ 用 (8) 代换即可。原来的 $o(1)$ 变为共同常数。

[单盒平移 (5)–(6)](../guard/sparse.md#任意外部下的一次平移)的条件密度比较依然成立。较细的活动积分在重标参数上计算，扩大盒按 $d'$ 取固定宽度。经典解负质量从 $O(a_j^2)$ 变为 $O((a'_j)^2)$，因 (1) 至多 $C g_j^2$。去掉该项的误差至多 $C L^3 g_j^2\ell_j^C$，其余角与高阶项为 $O(L^3 g_j\ell_j^C)$，都满足[局部高斯密度](../gauge/cavity.md#局部活动积分的比较)所需的小量。各层支撑球相距的格步数至少为原来的固定倍对数窗，因 $j-i\ge c j$。在最细层 $j=N$ 直接用[最细层比较](../guard/half.md#内盒的完整高斯比较)，因为 $|4\kappa(1-\lambda^2)|\epsilon^2\le C g_N^2$。外部冻结读数的可测性只依赖分盒距离和逐层核支撑，均按 $a_i$ 盒照旧。

于是[调和均值的内区上界](../guard/sparse.md#内部偏差)在 (10) 下为 $C'+o(1)$，取块阈值 $S$ 大于 $(R_0+C'+1)^2$，$R_0$ 是该处中心波动阈值，即仍有 (7) 的 $e^{-c\ell_j^4}$。固定阶点矩也保持。确实在[单盒指数平移](../guard/sparse.md#任意外部下的一次平移)取单位坐标的正负固定倍数，条件中心化的二阶以上固定矩有界。调和均值在上述高概率集上有 (10) 的常数上界，余项按[首个成功高度](../guard/sparse.md#不同失败深度下的混合矩)给出的 $C\ell_j^2$ 粗矩付例外概率。该证明在最细层只需 $|\nu_x|\le C g_N^2$ 于参照律，刚由 (1) 得到。

最后用[理想标量的积矩序](../guard/half.md#理想模长的乘积序)和[由混合矩回到真实表](../guard/sparse.md#用理想读数返回正半轴)将上述界传给 (2) 的全部模型。真实与理想的失配由真面高斯尾，后代回推也适用于真实核本身，因为系数绝对行和仍是 $\sqrt5$。更具体地，回推可将真实和理想后代一起取最大，首次成功率用理想标量矩及失配尾，未成功至最细层的尾按径向序比较参照律。因此固定阶真实点矩随同转移。联合失效从四次幂降为三次幂，与[原多盒估计](../guard/sparse.md#结论)相同。这给 (3)，固定扩大用有限着色后求并即可。
