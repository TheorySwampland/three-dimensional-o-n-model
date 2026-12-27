# 给定半径后的二荷读数也容许有号磁报告

研究推导，待复核。用[单根局部化](focus.md#结论)的真实无序带、好参数、普通增长历史 (H) 和二荷根 $x=0$。取一列这样的 $R\to\infty$，假定在这一列上活动磁场以 $1/\sqrt{g_R}$ 为单位有高斯极限。记真实极限磁核为 $\mathcal G$，即 $G([Ry])/g_R$ 的极限。这里普通历史指数 $1+\tau>1$ 已足够，二荷历史幂可以大于二。记 $n=R^3$，格点窗 $f$ 用格胞体积 $1/n$ 积分。令
$$
       D_a(f,h)=\frac1{n^2 b_Rg_R}
             \sum_{y,z} f(y/R)h(z/R)\, E_a[P_0^2\bar P_y\bar P_z] .
$$
本页测试均支于任意固定的有界闭区域 $I\subset\mathbb R^3\setminus\{0\}$，可把 $I$ 放大为有限个闭盒的并。取卷积核 $\mathcal G$ 在该区域的限制，同符号表示积分算子。给有界非负分片连续实函数 $c^\pm$，设置
$$
       \Gamma=1+\tfrac12(c^+\mathcal G c^-+c^-\mathcal G c^+),
           \qquad T=1-\tfrac12 c^+\Gamma^{-1}c^-\mathcal G .
$$
要求 $\Gamma\ge c\,1$，$c>0$。普通历史给 $\mathcal G(y)\lesssim_I |y|^{-(2-\tau)}$ 在原点附近。格点滞后或插值只影响取格胞平均的约定。

## 结论

对任意固定非负有界分片连续 $f,h$，用 $Tf,Th$ 各自的格胞平均，有
$$
            \boxed{\quad
                \lambda [D_a(Tf,Th)]_-\longrightarrow0 .
                  \quad}                                            \tag{1}
$$
其中 $[u]_-=\max(0,-u)$，负部在表平均**以前**取。若 $f$ 为实有号有界分片连续且 $\mathcal G(0,f)=0$，则
$$
                 \lambda[D_a(f,f)]_+\to0 .                           \tag{2}
$$
(2) 为同根一访矩阵的零方向。$Tf,Th$ 不必非负，若在 $L^2$ 读取这些函数，两处测试的普通线性误差在表平均后都由它们的 $L^1$ 范数控制，因[真实分离二荷与两枚普通腿](history.md#适用于两块不等强的格点输入)对普通端彼此重合也成立。

本页从[有号报告后最高阶 (2)](../../../ising-to-o-n/work/non-gaussianity/blocktilt/survival.md#结论)取有限图结论。需处理的是报告和条件磁场相互匹配的二点核、二阶插入的随机大小，以及把报告送回实际端点权。

## 表上的几项同时上盖

记 $\widetilde\lambda$ 为相对 $\lambda$ 具有非负密度 $W/\lambda W$ 的表，其中 $W\ge1,\ \lambda W\le C$，各固定阶 $\|W\|_p\le R^{o(1)}$。下列任意固定数量的收敛，均在 $\widetilde\lambda$ 概率下成立。各项若在普通表下有负幂的 $L^1$ 误差，乘 $W$ 时可用任一固定高矩及插值；此外对有界量的无速率确定性收敛直接沿用。

先处理两枚普通端。$L_i$ 是[全表端系数](factor.md#结论)，令
$$
     c_i=(1+L_i)^{-1},\quad p_i=c_i L_i,\quad
      \sigma^2=\lambda p_0^2>0,\qquad
      S_i=c_i P_i/\sqrt{g_R},\quad A_{ij}=E_a[S_i\bar S_j].
$$
这是给定表后的角图，只把外端另作正伸缩。$A$ 作积分算子时一律取格胞体积。对任一固定的有界区域，以格胞常值函数读 $p_i$。有
$$
 \begin{gathered}
           p^2/\sigma^2\rightharpoonup 1,\qquad
              L\rightharpoonup1,\qquad
                 n^{-1}\sum_i L_i^2=O(1),                         \tag{3}\\
            \|A-p\mathcal G p\|_{\rm op}\to0 .                    \tag{4}
 \end{gathered}
$$
弱收敛指对固定有界分片连续函数积分的收敛。前者及 $L$ 的一、二次读数由[关联性和端点间协方差](leg.md#乘积的转移)得到，因为 $p_i^2$ 有界且随 $L_i$ 非降、斜率有界，$L_i^2$ 可截在小幂次再用高矩。方差正幂小，均值为平移不变量。第二式的 $\mathcal G$ 用核在两个格胞上的平均，或投影到格胞常值空间。分离处由[普通分解 (1)](factor.md#结论)及真实分离二点一致收敛，在核的平方积分中可换；近对用下面的上盖。

具体地，取 $\rho_0=2-\tau<\rho<2$，记 $d_{ij}=(1+|i-j|)/R$。可写
$$
        0\le A_{ij}\le C_I d_{ij}^{-\rho}+E_{ij},
            \qquad n^{-2}\sum E_{ij}^2\longrightarrow0.             \tag{5}
$$
取非负超出量即可。由 (H) 和[全阶二点正矩](unit.md#结论)，$\|A_{ij}\|_p\le C_p d_{ij}^{-\rho_0}$，包括 $i=j$。对 $d_{ij}\le R^{-\delta}$，用高阶 Markov 估计超出 $C_I d_{ij}^{-\rho}$ 的平方代价，可比任意固定幂的 $d_{ij}$ 还小。对 $d_{ij}>R^{-\delta}$，因 $p_i\le1$ 且 $G(i-j)/g_R\lesssim d_{ij}^{-\rho_0}$，用[普通分解](factor.md#结论)的二阶误差，$\delta>0$ 足够小时仍有固定负幂。由此得 (5)。$d^{-\rho}$ 的近对绝对行和按距离截断有一致正幂，给 (4)。按[二点分壳 (2)](../../../ising-to-o-n/work/non-gaussianity/forecast/weight.md#换测度)或每壳算子范数与平方积分插值，亦有 $\|A\|_{\mathfrak S_3}=O(1)$。

在实坐标 $U_i=(-\mathrm i\sqrt2\Re S_i,\sqrt2\Im S_i)/\sqrt n$ 上，以实际协方差 $C=E_a UU^{\mathsf T}$ 作 Wick 排序，则对每个固定整数 $k\ge1$ 有
$$
                     \|E_a {:}U^{\otimes k}{:}_C\|_{\rm HS}\to0 .    \tag{6}
$$
说明近对的处理，以免把 $G$ 的平方当作可积。固定 $k$，在给定表上用[同时消去近对 (4)](../../../ising-to-o-n/work/non-gaussianity/fock/cumulant.md#近对的一条出边移给第三点)的有限图估计。更直接地，在[含有误差的展开 (3)](../../../ising-to-o-n/work/non-gaussianity/forecast/weight.md#在新测度下消去近对)中不换测度，$N_{ij}$ 直接取角图 $A_{ij}$ 并乘固定常数。平方上盖是有限个箭头表的和，每枚标号发出一根箭，同块的一对至多一根箭指向自己的伙伴，互为最近邻的两点按格距分成同一块。先不使用 (5)，利用全部固定正矩和 Hölder，在普通表下每张箭头表任一固定 $L^p$ 范数均至多
$$
                       C_{k,p}\prod_i d_{i,\varphi(i)}^{-\rho_0}.
$$
离最近的两个位置小于 $R^{-\delta}$ 的格胞体积积分由此仍有负幂小的 $L^p$ 上盖。确实若有箭头二圈，它的两端不是原先互选的一块，必有第三点到二者距离至多二圈长度两倍。将其中一根箭改指这第三点，避免与它的出箭构成新二圈。剩下长度至少三的圈用[平方可积的一致余量](../../../ising-to-o-n/work/non-gaussianity/fock/cumulant.md#平方的一致可积性)，任取略大于 $\rho_0$ 仍小于二的指数。此证明在格点相同时也适用。

在 $d_{ij}\ge R^{-\delta}$ 的所有标号对上，先以[一般分离单腿 (4)](distinct.md#只移动单荷)将每一词恢复真实均值乘各 $L_i$，因为全是单荷，按该处 (3) 把全部已平均的角词换回真实均值，格点位移误差由[有界插入的格差](leg.md#全部端点都已平均)控制。$\delta$ 按 $k$ 取足够小，每个位置词仍有负幂的二阶误差，乘回 $c_i$ 即给真实格点 Wick 读数乘全部 $p_i$。该确定性 Wick 读数在互离紧集上趋零，由当前列的磁高斯假设及分离解析性。它的平方在近对一致可积，由同一份改箭证明直接用于真实模型，活动两轴的实稳定性仍见[有向报告中的闭锥](../../../ising-to-o-n/work/non-gaussianity/schur/report.md#在平面内换时间方向)。因此剩下误差只含负幂随机误差与趋零的确定性上界，得到 (6)。这里并未把未知速率的真实 Wick 误差乘以无界权。

## 根的二次型

以下对给定格点窗 $f,h$ 用算子与格胞体积的约定，核
$$
          B_a(i,j)= c_i c_j D_a(i,j),\qquad
             D_a(i,j)= E_a[P_0^2\bar P_i\bar P_j]/(b_Rg_R).
$$
在 $\widetilde\lambda$ 下 $\|B_a/W\|_{\rm HS}$ 紧，甚至 $\|D_a/W\|_{\rm HS}$ 紧。为证，在任一两只正距分离的紧盒上，由[局部化 (1)–(2)](focus.md#结论)有
$$
     D_a(i,j)/W
          =L_iL_j\,U_a(i,j)/W+o(1)
                          \quad\text{在格胞平方积分中}.              \tag{7}
$$
$U_a/W$ 和定标后一阶格差的上确界紧，因为 $\widetilde\lambda(|Z|/W)\le\lambda |Z|$，可在稍大分离盒应用同处的上确界结论。由 (3) 即得该处平方积分紧性。

给 $I$ 另取一个离开根及 $I$ 的辅助小盒 $J$，用下标 $J$ 表均匀位置平均。按[同号角三角 (3)](../../../ising-to-o-n/work/large-charge/collisionlimit.md#两条格点比较)，
$$
       D_a(i,j)
       \le D_a(i,J)\frac{A^a(0,j)}{A^a(0,J)}
                    +D_a(j,J)\frac{A^a(0,i)}{A^a(0,J)} ,
                                  \qquad i,j\in I .
$$
$A^a$ 仍是两端含真实半径的普通核。分母正。按 (3) 及[普通分解](factor.md#结论)，$A^a(0,i)/(g_R L_0)$ 在 $I,J$ 分别以格胞二阶误差趋于 $L_i\mathcal G(i/R)$，这里的 $L_0$ 可用[根负矩](unit.md#结论)取小负幂门槛，舍去概率趋零。故普通分式的格胞二阶有界且分母在此单位有正底。与 (7) 的分离版本合用，得到完整 $I^2$ 上的平方积分紧性。

置 $f^\natural_i=\sigma^{-2}p_i f(i/R)$，允许改取格胞平均。给单张表的二次型按格胞内积计算。对任意固定 $L^2$ 窗 $f,h$ 有
$$
            [B_a(f^\natural,h^\natural)-D_a(f,h)]/W\to0             \tag{8}
$$
于 $\widetilde\lambda$ 概率。先对支撑互离的连续窗用 (7)。左边第一项乘到 $U_a/W$ 上的点权是 $p_i^2/\sigma^2$，第二项是 $L_i$，由 (3) 的弱收敛及 $U_a/W$ 的等度连续紧性可相互替换。再将任意连续乘积窗避开小对角切成有限多份支撑分离的连续乘积窗。所删小对角的面积趋于零，用刚证的平方积分紧性。最后逼近 $L^2$ 窗即可。

## 与报告匹配的伸缩

在给定表的角图里取报告 $c^\pm/\sigma$，磁坐标是 $S_i$，协方差为 $A$。在格胞空间上相应的 $\Gamma_R,T_R$ 是
$$
       \Gamma_R=1+\frac1{2\sigma^2}(c^+ A c^- +c^- A c^+),
       \qquad T_R=1-\frac1{2\sigma^2}c^+\Gamma_R^{-1} c^- A.
$$
有
$$
      \Gamma_R\gtrsim 1,\qquad \|T_R f^\natural-(Tf)^\natural\|_2\to0 .
                                                                    \tag{9}
$$
具体由 (4) 可在算子范数中将 $\Gamma_R$ 换为 $1+p(\Gamma-1)p/\sigma^2$ 的格胞版本。$\Gamma-1$ 为紧算子，在其任一固定有限秩自伴逼近中，所有向量乘 $p/\sigma$ 后的 Gram 由 (3) 仍趋于原 Gram，故最小谱值有下界，取足够好的有限秩逼近即可。分片连续乘子及格胞投影强收敛，夹紧算子时即为算子范数收敛。对任一固定 $L^2$ 向量 $v$，(3) 及紧性给
$$
       \Gamma_R(pv/\sigma)-p\Gamma v/\sigma\to0,\qquad
                   A f^\natural-p\mathcal G f\to0
                         \quad\text{在二阶范数内}.
$$
用第一式于 $v=\Gamma^{-1}c^-\mathcal G f$，即证 (9)。

按[有号报告 (2)](../../../ising-to-o-n/work/non-gaussianity/blocktilt/survival.md#结论)的证明，在满足上述 (3)–(9) 及固定阶收敛的确定性表列上，
$$
                      \liminf\, B_a(T_R f^\natural,T_R h^\natural)/W
                                                     \ge0.          \tag{10}
$$
具体使用根外腿 $V=-\mathrm i P_0/\sqrt{g_R}$，$F=V^2/\lambda_*$，取 $\lambda_*=W b_R/(2g_R)$，故该文二阶响应为 $B_a/W$。普通两颜色坐标可逐处另作正伸缩，所有外腿和报告的实稳定条件仍成立，因[逐点负平方](../../../ising-to-o-n/work/non-gaussianity/blocktilt/boost.md#实锥)本来允许各点不同的非负系数。有限图为给定表后的 XY，自由图极限由每个格距的有限位置积分及正伸缩逼近。证明所用的只有 (5) 和 $\mathfrak S_3$ 界、(6) 及该二次型的平方积分界。由[统一阶乘尾 (5)](../../../ising-to-o-n/work/non-gaussianity/forecast/signal.md#允许有限枚插入)作有限步 Hermite 传递，最后[最高磁阶 (1)](../../../ising-to-o-n/work/non-gaussianity/blocktilt/leading.md#结论)保留 $f^\natural,h^\natural$ 两个非负窗的符号。特别这里的 $W$ 只在尺度归一化使用，不进入稳定性报告的作用。

若 (10) 的负部在 $\widetilde\lambda$ 概率下不趋零，可同时留住任意有限批紧量的固定界和可数个收敛项的对角事件，取确定性反例列，矛盾。因此 (8)–(10) 给 $[D_a(Tf,Th)]_-/W\to0$ 于 $\widetilde\lambda$ 概率。同理对 (2)，在给定表的[一访矩阵 (1)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#一访的矩阵)中，将 $f$ 沿一固定正窗修正到 $A^a(0,\cdot)$ 的精确零空间，修正为 $o(1)$，因为 $A^a(0,\cdot)/(g_R L_0)$ 的弱极限为 $\mathcal G(0,\cdot)$。在这个零空间二次型非正，用完整平方积分紧性即得 $[D_a(f,f)]_+/W\to0$。

最后取
$$
     W=1+D_a(|Tf|,|Th|)+D_a(|f|,|f|),
$$
这里对函数先取绝对值再格胞平均。$\lambda W\le C$ 由真实三点上界，各固定正矩至多 $R^{o(1)}$ 由[四点正矩](quartet.md#结论)，即使两普通端重合亦然。所需两个比值已有一致上界一，故在 $\widetilde\lambda$ 下取均值再乘回 $\lambda W$ 即得 (1)、(2)。
