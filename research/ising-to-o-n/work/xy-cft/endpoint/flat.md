# 未删图的普通贯穿和指数一的长区间

**研究推导，待复核。** 三维最近邻零场自由 XY，温度取 $\beta_\chi$。沿用[两种贯穿](plate.md)的 $G,g,X,a,b,\Gamma,U,V$、两端 $w_-,w_+$ 及厚度 $s$ 的层 $S_s$，半径只取二进。期望以各自的桥质量归一，先算有限自由盒，固定半径送热力学极限。这里考察未删图上的普通桥。其时间 $T$ 的一次矩只用三点，所以不涉及整条桥的弱收敛。

## 一致下界的充要条件

固定充分小的 $\kappa>0$。有等价式
$$
 \boxed{\quad
 \inf_{\substack{64s\le R\\g_{2R}\ge\kappa a_R}}
              \frac{E T(S_s)}{\Gamma_s}>0
     \quad\Longleftrightarrow\quad
             \sup_R \frac{\bar V_R}{V_R}<\infty .
 \quad}                                                             \tag{1}
$$
若右侧成立，实际有 $\bar U_R\lesssim U_R$，且不必要求 $g_{2R}\ge\kappa a_R$ 就有
$$
 \boxed{\qquad
          \frac{E T(S_s)}{\Gamma_s}\asymp \frac{V_R}{V_s},\qquad
          \frac{E N(S_s)}{X_s}\asymp \frac{U_R}{U_s}
                                  \qquad (64s\le R).
       \qquad}                                                      \tag{2}
$$
$N$ 是双副本的不同访问点数。这里两个时间单位均采用当前轴值或盒和，未把真二荷的过去换成磁场的过去。

取 $\kappa$ 小到只要有 $U_{2R}\ge U_R$ 就有 $g_{2R}\ge\kappa a_R$，这是[右端选取](plate.md#在整个长区间选取内端)的固定常数。假定 (1) 左侧成立。若 $\bar U_R/U_R$ 无界，[未删图幂界 (7)](plate.md#无界跌幅时不必删点)已给出矛盾。因此 $\bar U_R\lesssim U_R$。

反设在 $u\to\infty$ 时 $V_u/\bar V_u\to0$。取 $s\le u$ 使 $V_s=\bar V_u$。取固定 $0<\theta<1$ 和[指数 $2+\theta$ 的包络](plate.md#无界跌幅时不必删点) $A,B$。由 $b$ 的轴向对数凸性，对每个固定二进 $0<\alpha<1$，
$$
       b_{\alpha u}\le
       b_{\alpha u/2}^{1-\tau} b_u^\tau,\qquad
                       \tau=\alpha/(2-\alpha).
$$
因为 $b_{\alpha u/2}\le4\bar V_u/(\alpha u)^2$，故 $V_{\alpha u}/\bar V_u\to0$。于是 $u/s\to\infty$，且 $B(u)/\bar V_u\to0$，后一式只需把 $d\le\alpha u$ 的包络尾用 $\alpha^\theta\bar V_u$ 控制。

取 $R\ge u$ 使 $U_R$ 取未来最小值，有 $U_R\le U_u$ 及 $g_{2R}\ge\kappa a_R$。由[历史比较 (2)](../drift/ratio.md#任意前两尺度的单向界)，
$$
       B(R)\lesssim B(u) A(R)/A(u)\lesssim B(u),
$$
因为 $A(R)\le\bar U_R\lesssim U_R\le U_u\le A(u)$。用[贯穿上界 (2) 的证明](plate.md#两种时间的上界)，在未删图有
$$
       E T(S_s)/\Gamma_s\lesssim R^2 b_{R/32}/V_s
                                  \lesssim B(R)/\bar V_u\longrightarrow0 ,
$$
矛盾。此时也有 $s\to\infty$，因为普通桥的不同访问点数至少为 $s$，且有同样的上界。

反之，$\bar V_R\lesssim V_R$ 对所有半径都给[指数二的近纪录 (1)](../../non-gaussianity/twoplane/regular.md#结论)。故 $\bar U_R\lesssim U_R$，且 $g_R\asymp a_R$，$g,b$ 均有固定倍率比较。双副本由[一访](../../ising-i/trace.md#单访)及端窗距离即得 (2)。普通桥需要对**指定的两侧**有
$$
          C(2y-w_--w_+)\asymp a_R b_R
                    \qquad (R/2\le |y|_\infty\le 33R/64).           \tag{3}
$$
两窗均按线性展开。上界由[两腿同时远离](../../large-charge/pointmirror.md)给出。若下界失败，平移 $y$ 至零，取一列 $y/R$ 收敛。按[三点的解析图](../../embedding/association/harmonic-array.md#解析图)，
$$
             \frac{C(2\cdot 0-u-v)}{a_R b_R}
$$
以 $u/R,v/R$ 为坐标，在互异且非零的分离构形上有局部一致收敛子列，极限为非负实解析函数。它不恒零，因[一访壳平均 (2)](../../non-gaussianity/twoplane/regular.md#结论)给固定厚壳上严格正的积分下界。该处允许 $u,v$ 靠近，但[逐点上界](../../large-charge/pointmirror.md)对两个端点只要求离开零，故可去掉近对角。另一方面，若 (3) 下界失败，极限在平移以后的两窗内点乘积上积分为零，故在非空开集恒零。分离构形空间连通，矛盾。对有界的 $R$，正性直接来自连通图。将 (3) 乘 $1/2$ 并在层上求和，再除以 $G(w_-,w_+)\asymp a_R$，得到 (2) 首式和 (1)。

## 只有高斯场的长区间

若 (1) 成立但普通盒和没有一致超一次增长，就有任意长的二进区间 $[r,R]$，满足
$$
         U_l\asymp U_R,\qquad V_l\asymp V_R
                         \qquad(r\le l\le R).                       \tag{4}
$$
事实上[有界跌幅下选取两端](plate.md#在整个长区间选取内端)给第一式，[两项历史之比 (2)](../drift/ratio.md#任意前两尺度的单向界)取指数二即得 $\bar V_R\lesssim\bar V_r$，再用 (1)。此处的 $r,R$ 可同时取为[同一张图上的两种快速贯穿](plate.md#结论)的两端，**两种都可用厚度 $r$**，因为 (2) 和 (4) 给出各自的未删图上界。在删去该层中的点后，[贯穿上界 (2)](plate.md#结论)把两项同时压到零。

可进一步选出长度仍趋于无穷的子区间 $[r',R']\subset[r,R]$，$r'/r,R/R'\to\infty$，使在这些子区间任取格距 $1/l$，盒和单位下的每一磁场聚点都是高斯，且其分离复二点 $G_*$ 满足
$$
            c|x|^{-2}\le G_*(x)\le C|x|^{-2}
                             \qquad(x\ne0).                         \tag{5}
$$
未断言精确的齐次性。更具体地，在任一列 (4) 的长区间中，对每个固定 $\delta>0$，
$$
 \frac{1}{1+\log_2(R/r)}
 \#\left\{r\le l\le R:
          1-\frac{\langle|\sum_{Q_l}z_x|^4\rangle}
                       {2\langle|\sum_{Q_l}z_x|^2\rangle^2}\ge\delta
    \right\}\ \longrightarrow\ 0 .                                \tag{6}
$$

在整段均匀取根，取[盒磁场平移表](../../non-gaussianity/selection/return.md#用磁场律作为表中坐标)的任一平稳极限。远离两端任意固定档不改变该极限。内侧 $X_t/X_l\lesssim t/l$ 排除接触，(4) 给出 (5)，先取每个固定倍率，再用位置比较及可数交。因 $b_l/a_l=V_l/U_l$ 在整段可比，[一次远访与奇数次近访 (1)–(2)](../drift/visits.md#同号两腿下界)在 $l,2^{-m}l$ 上可用同一个常数，$m\ge2$ 固定。对一个固定非负光滑概率窗缩至半径 $2^{-m}$，在距原点二的平面作反射，得到同号平方在盒单位下的反射范数有一致正底。先传到平稳极限再对 $m$ 取可数交，如[有界荷比段](../pole/history.md#如何判别严格上幂)的证明。因而极限上几乎处处有非零二荷点裂，按[伸缩不变概率](../kelvin/orbit.md)只能高斯。由盒窗的联合矩收敛及闭集上极限，得 (6)。这里盒窗也可先在内外用光滑窗逼近，边带误差由二点盒和及普通 Wick 一致控制。

最后在平稳极限的支撑内取一张磁场高斯的表，用原区间中远离两端的实际根实现。全部固定偏移均是同一高斯场的换元。按表空间的紧度量作对角选择，可让半径趋于无穷的整段偏移都逼近相应的高斯表，误差一致趋于零。高斯律族在这里闭合，即得所称的 $[r',R']$。

这些子区间上还有
$$
 \frac{l^3 a_l^2}{\sum_{Q_l}G^2}\lesssim r/l,\qquad
 \frac{\max_{d\le l}(d/l)^{1/2}\,d^3 b_d^2}
      {\sum_{Q_l}\langle z_0^2\bar z_x^2\rangle}
                           \lesssim (r/l)^{1/2}.                   \tag{7}
$$
两式分母在半径 $r$ 的内盒上分别至少为 $c U_r^2/r,c V_r^2/r$，用轴值比较。对 $d\ge r$ 取 (4)，对 $d<r$ 直接以分母控制 $d^3 b_d^2$。第二式正是[白噪声尺度](../winding/white.md#可取的尺度及白噪声)所用量的平方，故[任意有孔图的温度微扰](../zero/white.md)也可用。这样即使两种未删图的贯穿都具有正常的一阶矩，仍须排除 (5) 与同一薄层内删点后的快速贯穿共存。
