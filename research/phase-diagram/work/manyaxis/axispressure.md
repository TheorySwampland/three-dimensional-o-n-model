# 平面长度及无向轴的独立抽取超过三次根

**研究推导，待复核。** 使用[按支集的整行估计](orderedrow.md)、[双号压强](symmetric.md)、[逐点棋盘](../sampling/sparse.md#在指定位置加场)、[终点场幂](../anisotropy/combine.md)及[撤噪声和分批](packetaxis.md#先撤掉一点独立噪声)。相对[有限阶矩传递](evenodd.md)也撤掉了改权密度的上界要求。

## 结论

三维最近邻，$m_*(\beta)=0$，$\mu$ 为平移不变原态。取任意 $n$ 点集 $S$，各点独立随机报告 $Y_i$，其核只读 $s_i$，要求任一有界报告测试的条件均值与单球面一次谐波正交。允许各点核不同，可给整根无向轴或指定平面长度。以概率 $U/n$ 各点独立抽取 $A$，与其余随机性独立。任意改权 $\nu$ 满足
$$
 \boxed{\qquad
       E_A D(\nu_{Y_A}\Vert\mu_{Y_A})\le C_\gamma U n^{-\gamma}D(\nu\Vert\mu)
       \quad
       \begin{cases}
         \gamma<97/277,&N\ge3,\\
         \gamma<131/375,&N=2 .
       \end{cases}
       \qquad}                                                      \tag{1}
$$
特别 $N\ge3$ 可固定 $\gamma=7/20$。更一般地，若齐次磁场的每点增压至多 $C h^{1+\alpha}$，$0<\alpha\le1$，可取任意
$$
                   \gamma<\frac{2+a}{3(2-a)},\qquad
                              a=\frac{\alpha}{1+\alpha}.
$$
这里用 $N\ge3$ 时任意 $\alpha<7/135$，XY 用[同号二荷截断](../response/cut.md)的 $3/61$。与[完整自旋](packetaxis.md#结论)一样，可改成固定 $k$ 点不放回抽取，$U$ 换为 $k$，也控制标签互信息和最大相关的平方。固定 $S$ 时充分大的偶周期同样成立。

## 用一个光滑函数收集全部高阶项

沿用[支集记号](orderedrow.md#一个支集的截断) $H_E$。对 $m=|E|\ge1$，另有
$$
 \boxed{\qquad
      \sum_{E\subset S,\ |E|=m} H_E^2
                        \le [C_b(n/m)^{1-b}]^m,\qquad 0<b<a .
       \qquad}                                                      \tag{2}
$$
取一根坐标 $X=s^1$，对小的固定 $\delta>0$ 定义单点函数
$$
      D(X)=\sum_{l\ge2}\delta^l E_u\,(X+\mathrm i u\cdot s')^l,
               \qquad s=(X,s'),\quad u\in S^{N-2}.
$$
$u$ 取均匀分布。每项均为次数 $l$ 的球谐，只依赖 $X$。展开后 $|s'|^2=1-X^2$，故取 $\delta$ 足够小得到 $[-1,1]$ 上实解析函数，均值为零。所有位置词的矩非负，允许重复位置，因为对每个因子独立取方向，零向量配对的双线性内积非负。

取 $E$ 各点归一实基球谐 $h_i$，次数 $l_i\ge2$，$L=\sum l_i$，$d_E=\mu\prod_{i\in E}D(X_i)$。按[零向量比较](sparseharmonic.md#任意阶数去第一步)，在 $N\ge3$ 时对每份无自配的图取横向平均的代价至多 $C^L$，故
$$
                       |\mu\prod_i h_i|\le C^L d_E .
$$
$N=2$ 则逐点展开成正负两个 Fourier 字符，$D$ 中这两种字符都以 $\delta^l/2$ 出现，仍有同一界。另将 $E$ 以外全部自旋固定，只对触及 $E$ 的边权一起展开。总作用的模至多 $Cm$，每阶多项式的总次数至多为该阶的两倍。因球谐正交性，到阶数 $L/2$ 前全部积分为零。条件归一分母至少 $e^{-Cm}$，故还满足
$$
                  |\mu\prod_i h_i|\le e^{Cm}(Cm/L)^{L/2}.
$$
后式可由指数级数余项或在正参数上缩放取得。归一基函数的单点一阶范数至多一。取前一界的 $1-\epsilon$ 次和后一界的 $\epsilon$ 次相乘，对所有次数与基编号求和，得
$$
                         H_E\le C_\epsilon^m d_E^{1-\epsilon}.
$$
确实给定 $L$ 的编号总数至多 $C^L$，而 $(Cm/L)^{\epsilon L/2}$ 在 $L/m$ 足够大以后吸收任意这样的指数。又由局部密度上界 $H_E\le C^m$，故 $H_E^2\le C_\epsilon^m d_E^{1-\epsilon}$。

取 $F=\sum_{i\in S} D(X_i)$。选正交于 $X$ 的另一根轴作隐轴，$F$ 满足[双号压强](symmetric.md#结论)的光滑假设，点权在 $S$ 上取同一充分大的常数即可。结合[逐点棋盘](../sampling/sparse.md#在指定位置加场)，
$$
            \log\mu e^{tF}\le C n |t|^{1+\alpha},
             \qquad\|F\|_m\le C n^{1-a}m^a .
$$
大的 $t$ 直接用有界性，矩界取 $|t|=(m/n)^{1/(1+\alpha)}$。所有重复位置词非负，故
$$
            \sum_{|E|=m} d_E\le\mu F^m/m!\le[C(n/m)^{1-a}]^m .
$$
对 $d_E^{1-\epsilon}$ 用 Hölder 和 $\binom nm\le(en/m)^m$ 得 (2)，取 $b=(1-\epsilon)a$。这里的棋盘先在大偶周期上用，只需有限支集和次数，按局部收敛传回原态。

## 两个阶数范围

按[随机排序 (3)](orderedrow.md#随机排序) 和 (2)，对 $b$ 充分接近 $a$，
$$
 \begin{aligned}
 \left(\sum_{|E|=m} H_E^2\right)^{1/m}
 &\le C_b\min\left\{\sqrt{n/m}+m n^{1/3},\ (n/m)^{1-b}\right\}\\
 &\le C_\gamma n^{1-\gamma}.
 \end{aligned}                                                       \tag{3}
$$
确实第一项的根号不超过 $n^{1/2}$，另外两项在 $m=n^{(2/3-b)/(2-b)}$ 相交，幂为 $4(1-b)/(3(2-b))$。这是在每个次数上分别选界，不要求被抽到的位置分布均匀。

## 给定第一批后的合并

取[撤噪声](packetaxis.md#先撤掉一点独立噪声)中只读局部参数的 $p\in(0,1)$，对确定表 $B\subset S$ 定义
$$
                      V_B=\sum_{\varnothing\ne E\subset B}
                                                   p^{-2|E|} H_E^2 .
$$
若 $V_B\le1$，则对 $B$ 的任意不交分批 $B_j$，
$$
               \sum_j D(\nu_{Y_{B_j}}\Vert\mu_{Y_{B_j}})
                                              \le C D(\nu\Vert\mu).  \tag{4}
$$
说明对一般报告如何使用[任意分批的熵](packetaxis.md#任意分批的熵)。每个报告位置以均匀自旋下的报告律为单点参考。先对 $B$ 的自旋密度撤噪声，再独立作单点报告，所得仍为概率密度，因为原图上的撤噪声保持非负。与在报告侧用同一 $p$ 撤单点噪声的结果相同，因两者只把每个非空支集系数乘 $p^{-|E|}$。报告只保留至少二阶的部分，所以撤后密度平方积分至多 $1+V_B$，原密度亦然。于是该文[正阶到负阶](packetaxis.md#正阶到负阶)给报告密度负 $\eta$ 次矩至多 $e^{C V_B}$，其中 $\eta>0$ 与表无关。$\sum_j V_{B_j}\le V_B$，同一 Hölder 及[小额外矩](fractional.md)论证即得 (4)。极限态的非负性按固定表先传自旋概率，再施报告即可。

只需 $U n^{-\gamma}$ 充分小且非零。取 $L=\lfloor c n^\gamma/U\rfloor$，彼此互斥地独立标记各点，每个批号 $j\le L$ 有概率 $U/n$，留下空白的余量。写 $A_j$ 为各批，$B$ 为并集。由 (3)，
$$
           E V_B\le\sum_{m\ge1}(C_\gamma p^{-2} L U n^{-\gamma})^m
                                                                \le1/8 .
$$
选 $c$ 小使几何比足够小。给定 $A_1$ 后，$V_B$ 中来自 $E\cap A_1=\varnothing$ 的条件期望仍至多 $1/8$，因为其余点的入并概率 $(L-1)U/(n-U)\le LU/n$。与 $A_1$ 相交的部分，其无条件期望至多
$$
                    \sum_{m\ge1}\frac mL(C_\gamma p^{-2}L U n^{-\gamma})^m
                                                           \le C/L ,
$$
因为给定 $E\subset B$ 后，每个位置为第一批的概率是一除以 $L$。故除去概率 $O(1/L)$ 的第一批后，这一部分的条件期望也不超过 $1/8$。这样给定其余任一第一批，$V_B\le1$ 至少有一半条件概率。在合并成功时按交换性用 (4) 再除以 $L$，异常第一批按普通数据处理，便得 (1)。
