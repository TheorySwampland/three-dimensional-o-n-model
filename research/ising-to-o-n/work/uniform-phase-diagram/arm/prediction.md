# 给定整个远外部的预测误差

取三维最近邻单位球面铁磁，固定有限整数 $N\ge 2$ 和 $\beta>0$，假设 $m_*=0$。记该温度[唯一平移不变 Gibbs 态](../../continuity/sphere.md)为 $\pi$。令 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$\mathcal F_R$ 为 $Q_R$ 外全部自旋生成的域。以下为研究证明，待复核。

## 结论

任取 $\epsilon>0$，对任一固定有限集 $D$，有

$$
 \boxed{\quad
   \mathbb E_\pi\|\pi(s_D\in\cdot\mid\mathcal F_R)-\pi_D\|_{\rm TV}^2
       \le \tfrac12 I_\pi(s_D:\mathcal F_R)
       \le C_{D,\epsilon} R^{-2/3+\epsilon}.
 \quad}                                                               \tag{1}
$$

另有两个不固定观察窗的估计。取单位分量 $Y$、格轴 $e$ 和 $1\le d\le R/2$。以 $j=\beta(Ts_0)\cdot s_e$ 表示一个单位平面生成元 $T$ 的角流。则

$$
 \boxed{\begin{aligned}
   \operatorname{Var}_\pi \pi(Y_0Y_{d e}\mid\mathcal F_R)
       &\le C_\epsilon (1+d) R^{-2/3+\epsilon},\\
   \operatorname{Var}_\pi \pi(j\mid\mathcal F_R)
       &\le C R^{-2}\log^2(2R).
 \end{aligned}}                                                        \tag{2}
$$

角流一式对固定方向的一条边，常数统一于位置和轴。第一式用于[从远处两簇回到一条边](cluster.md)。这些是参考态下的平均界。式 (1) 尚未控制任意给定外自旋的最坏情况。

## 给定共同外部后再作平移差

用 $F_x=F\circ\tau_x$ 表示局部函数的平移，$v$ 为一根格轴。先假设对某个 $p\in(1,2)$ 和所有实有限表 $b$ 有

$$
       \log\pi\exp\left(\sum_x b_x(F_{x+v}-F_x)\right)
                    \le C_p\sum_x |b_x|^p .                            \tag{3}
$$

任意固定支撑上的有界读数都可用[局部梯度指数界 (1)](../../continuity/slope.md)，常数只需其上确界。下面所有 $R$ 均充分大。设支撑在 $Q_{R/400}$，取 $l=\lfloor R/160\rfloor$，用[内外联合律 (1)](../../ising-ii/prism/joint.md)于 $Q_l$ 及 $Q_{2R}$ 外部，

$$
        \mathbb E_\pi D_{\rm KL}(\pi_{Q_l}(\cdot\mid\mathcal F_{2R})
                              \Vert\pi_{Q_l})\le C R\log^2(2R).
$$

这是 $\pi$ 为偶周期极限的用处。逐份条件律在相对熵变分式中选取 (3) 的测试，逐项优化 $b$，再取平均。写 $s=p/(p-1)$，得到

$$
   \sum_{x\in Q_{\lfloor l/3\rfloor}}
     \mathbb E_\pi|\pi(F_{x+v}-F_x\mid\mathcal F_{2R})|^s
                 \le C'_s R\log^2(2R) .
$$

$\mathcal F_{2R}$ 包含 $(x+Q_{3R})^c$ 上的全部自旋信息。缩小信息只会减小该范数，平移后各项相同。因此

$$
      \|\pi(F_v-F_0\mid\mathcal F_{3R})\|_2
           \le C_s R^{-2/s}\log^{2/s}(2R).                            \tag{4}
$$

对 $1\le m\le R/2$，把 $F_0$ 换成 $m$ 项线平均 $m^{-1}\sum_{k=0}^{m-1}F_{kv}$。给定 $\mathcal F_{4R}$ 后的替换误差在二范数至多为 (4) 右侧的 $m$ 倍，仍是按包含关系缩小信息再平移。若 $F$ 的支撑半径为 $d$，则由[线平均的最大相关估计](../../continuity/maximal.md#半空间与有限厚度观测)，对 $\|F\|_\infty\le1$ 有

$$
 \operatorname{Var}_\pi\pi(F_0\mid\mathcal F_{4R})
   \le C_s m^2 R^{-4/s}\log^{4/s}(2R)+C(1+d)\log(2m)/m .             \tag{5}
$$

取 $m=\lfloor R^{4/(3s)}\rfloor$，让 $s>2$ 充分接近二，再用包含关系调整固定倍数。若支撑半径大于 $R/400$，相应的 (2) 直接放大常数即可。

对 (1)，用给定外邻时 $D$ 内的 Gibbs 密度在固定构形 $z$ 处的值作 $F$。这些测试仅依赖固定外邻集，一致有界。给定远外部后对测试取条件期望即为条件密度。对 $z$ 按乘积先验积分上述方差界，利用 $\pi_D$ 的密度一致离零，先控制平均卡方散度，再用相对熵上界及 Pinsker 即得 (1)。

## 两点相距可增大

取 $v\perp e$。说明对 $F=Y_0Y_{d e}$，(3) 中可用与 $d$ 无关的常数。把 $v$ 作时间，$S=\{0,d e\}$ 在同一层。对 $S$ 上相邻两层自旋 $a,b$ 记 $V=\beta\sum_{i\in S}a_i\cdot b_i$，$C=e^V$。有一致展开

$$
                   F(a)=\sum_{k\ge0}F_k(a,b),\qquad
         F_k=\frac{F(a)V^k}{k!\,C(a,b)}.
$$

显然 $\|F_k\|_\infty\le c^{k+1}/k!$。按[两层测试的一阶差](../../continuity/local-wave.md#一两层测试的一阶差)，$F_k$ 在 $p=2$ 的 (3) 中可取常数 $(c_1^{k+1})^2$。这里有两处一致性。

* 对称与反对称的分子分别只读 $a,b$ 中各自至多 $k+2$ 次的球谐空间。$C^{-1}$ 在单侧该空间上的范数至多 $c_2^{k+3}(k+2)!$，见[次数估计 (3)](../../continuity/factorial.md#两层的次数代价)。左右各用 $C^{-1/2}$ 也只付同一总因子。分子核的二范数至多 $(2\beta)^k/k!$，可把余下多项式增长计入 $c_1^{k+1}$。
* 中层两点接触的边数有统一上界。使各个 $S$ 平移彼此不交且不邻接时，冲突图的度数至多为 $|S|^2$ 乘固定常数，可用有界个颜色。时间奇偶另分两组。从自由柱传至 $\pi$ 时，对每张给定有限系数表及 $d$ 先送柱宽、柱长趋于无穷，不需用于复制该表的密度关于 $d$ 一致。

在 $p=1$ 可用 $2c^{k+1}/k!$。按[两端插值 (3)](../../continuity/slope.md#有界读数的两种矩母函数估计)，每个 $1<p<2$ 的常数开 $p$ 次根后对 $k$ 可和。于是 (3) 一致成立，(5) 给出 (2) 首式。

## 角流不需平移差

由[角流次高斯界 (3)](../../continuity/ordered-current.md#空间谱)，(3) 中可把差换成 $j_x$ 本身并取 $p=2$。在零场偶周期图给定平面外投影后就是该式用的圆周积分。故重复得到 (4) 的步骤，无须取线平均，直接给出 (2) 末式。特别是[局部流预测 (6)](../../continuity/pressure-stiffness.md#预测项)在这里可取 $\operatorname{Tr}P_D\le C l^2$，因为距外部 $a$ 层的边数为 $O(l^2)$，$a^{-2}\log^2(2a)$ 可和。
