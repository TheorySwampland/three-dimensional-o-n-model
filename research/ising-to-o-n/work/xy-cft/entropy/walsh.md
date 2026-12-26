# 短域上稀疏实轴报告的多点预测

**研究推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，假定非零全格距磁极限 W。用到[严格维数区间](../endpoint/strict.md) $1<q=2\Delta<3/2$。本页不假设柱曲率、磁恢复或共形。对[由远到近揭示](../witten/reveal.md)里的自然半径以内，给出一个直接的匹配估计。信号取线性磁窗的正弦，目标可同时取多枚磁腿。允许一侧远处给出整张原格半空间。计算中只需成对 Wick 上盖及 $2q<3$，不对所有报告的支撑并集取体积上确界。

## 结论

先在极限场计算。令实信号为
$$
       X_i=H^\Delta\Phi^{c_i}(\psi_{i,H}),\qquad
       |\psi_{i,H}(y)|\le C_0 H^{-3}\mathbf1_{\{|y-x_i|\le H\}},
$$
分量 $c_i$ 可各自指定。取互不交的报告和目标指标集 $S,T$，$k=|T|$ 固定，$S$ 可任意稀疏。所有中心在直径 $R$ 以内，互距至少 $g$，$R\ge g\ge8H$。给定场后独立读
$$
       Y_i=\pm1,\qquad
       \Pr(Y_i=\pm1\mid\Phi)=\tfrac12(1\pm\rho\sin(a X_i)),
                      \qquad 0<a\le1,\quad i\in S.
$$
记 $B_i=X_i$ 或 $a^{-1}\sin(a X_i)$，$i\in T$，每个目标另取
$$
      H\le R_i\le R,\qquad R_i+R_j\le |x_i-x_j|
                                      \quad(i,j\in T,\ i\ne j).
$$
此处只用目标之间的距离选半径，不用缩到最近报告。置
$$
       \lambda=a^2 (R/g)^3(H/R)^q,\qquad
                    A_T=\prod_{i\in T}(H/R_i)^\Delta.
$$
任给 $1\le p<\infty$，有常数 $c>0,\rho_0>0$ 使
$$
   \boxed{\qquad
     \lambda\le c,\quad 0<\rho\le\rho_0
       \quad\Longrightarrow\quad
       \left\|E\left[\prod_{i\in T} B_i
                           \,\middle|\,Y_S,\mathcal E\right]\right\|_p
                                    \le C_{p,k} A_T .
        \qquad}                                                     \tag{1}
$$
无额外资料 $\mathcal E$ 时用上述全部 $p$。若 $1\le p<2$，可将所有中心放在同一张坐标面的前侧，离面至少 $R$，再给出后侧包括该面的全部磁场或其私有报告作为 $\mathcal E$。各常数可依赖 $C_0,p,k,q$，不依赖点数、取点和 $R/g$。同样可取任意 $S$ 子表或私有加工。允许目标为一次导数的无量纲光滑窗，因可直接按测试上界使用。

条件 $\lambda\le c$ 恰是
$$
          R\le c^{1/(3-q)}
                  (g^3 a^{-2}H^{-q})^{1/(3-q)} .
$$
这里没有把短域伸展到任意大表，也没有允许额外真记录围住目标。

## 原格版本

对固定的上述有限几何，取光滑窗，$H$ 长度含有的格步数趋于无穷。真半空间版允许直接给出对应的整个后侧原角。则 (1) 对原格上极限成立，右侧参数不变。也可只在原格使用如下非渐近假设，以格步为单位。

* 允许取 $H=1$、$X_i$ 为原点平移后的一枚真分量，或取 $H\ge1$ 的线性窗。在 $S\cup T$ 上，对每个窗系数逐点取模，记同一色配对得到的二点为 $G_{ij}$。
* 要求 $G_{ii}\le C_1$，$G_{ij}\le C_1(H/|x_i-x_j|)^{q'}$ 于 $i\ne j$，在半空间版还要对加上全部镜像的表成立。此时 (1) 中 $q,\Delta$ 换成 $q',q'/2$，其中 $1<q'<3/2$。镜面取过原格点的坐标面。

这个版本可在 W 下取任何 $1<q'<q$，用[磁单位及两尺度估计](../winding/bath.md)开头的 (1) 及二点轴向上盖。窗系数用 $C_0/(H^3 a_H)$，其中 $a_H^2=X_H^{\rm sus}/H^3$。也允许自由删弱图，在使用反射时须保证对称和整层分隔。对固定几何先送格距时，所有正窗二点趋于相应极限二点，故非渐近假设最终可直接取 $q'=q$、常数加倍，无需慢变因子跨无界倍率的一致界。

## 奇图的路径

以 $\nu$ 表独立公平位的乘积。先把输出稀释参数取为一，写
$$
 \begin{aligned}
  f(y)&=E\left[\prod_{j\in S}(1+y_j\sin(aX_j))\ \middle|\ \mathcal E\right],\\
  N(y)&=E\left[\prod_{i\in T}B_i
              \prod_{j\in S}(1+y_j\sin(aX_j))\ \middle|\ \mathcal E\right].
 \end{aligned}
$$
对 $U\subset S$，$N_U$ 表 $N$ 的 Walsh 系数。其平方均值至多为下列乘积的期望的绝对值。

* 无额外资料时，用两份独立样本，各取一份 $\prod_{i\in T}B_i\prod_{j\in U}\sin(aX_j)$。
* 给出远半空间时，取同一份样本上的这个乘积和它的镜像。由[原格整层分隔](../../ising-ii/plane.md)取等，极限场只用[反射收缩](../separated/plane.md#连续预测与反射向量)。

每一份位置都只出现一个奇函数。对幂级数取绝对值，逐项用[实色 Wick 上盖](../../os/cluster.md#分量不等式)，把所有槽换成协方差为 $G$ 的同一个实高斯向量 $Z$；独立两份时跨份协方差取零。每个目标再付 $a^{-1}$，统一把所有因子上盖成高斯的 $\sinh(a Z_i)$ 的奇次正系数。这里比较的是乘积的期望展开，不是负自变量上的逐点序。高斯的绝对指数矩保证收敛。

记两份表的槽为 $V$，$j_{uv}=a^2G_{uv}$，非对角元组成矩阵 $J$，对角置零。按独立号 $\epsilon_u$ 写高斯指数母函数，得到
$$
 E\prod_{u\in V}\sinh(a Z_u)
      = \exp\!\left(\tfrac12\sum_u j_{uu}\right)
        E_\epsilon\left[\left(\prod_u\epsilon_u\right)
                    \exp\sum_{u<v} j_{uv}\epsilon_u\epsilon_v\right].
$$
只余每点度数为奇的非负多重图。每张图可依次抽取连接两枚尚未配对的奇点的简单路径，每次从图中减去该路径的一份重数。其余图仍有偶数个奇点。给出所抽的路径及最后的余图即可恢复原重数，重数阶乘只须保留余图的分母。因此用所有可能的配对和游走作上盖，有
$$
              E|N_U|^2\le
                   a^{-2k} e^{C|V|}
                       \sum_{\pi}\prod_{uv\in\pi}
                                    \left(\sum_{m\ge1}J^m\right)_{uv}.
                                                                    \tag{2}
$$
确实余图费用至多 $\exp(\sum_{u<v} j_{uv})$，以下行和界使其至多为 $e^{C|V|}$。

## 两份槽合成环

在全部未复制指标上置非负对称矩阵 $B$，常数取足够大，
$$
          B_{ii}=C a^2(H/R)^q,\qquad
          B_{ij}=C a^2(H/|x_i-x_j|)^q\quad (i\ne j).
$$
这也上盖两份之间的每个非对角槽配对。由间距及 $2q<3$，
$$
   \max_i\sum_j B_{ij}\le C'\lambda,\qquad
   \max_i\sum_j B_{ij}^2\le C'\lambda a^2(H/R)^q,\qquad
           \|B\|_{\rm HS}+\operatorname{tr}B\le C'\lambda .         \tag{3}
$$
前两式逐二倍距离档求和，半径 $s\ge g$ 内点数至多 $C(s/g)^3$。对任意 $i,j,l$，有
$$
                     B_{il}B_{lj}\le C B_{ij}(B_{il}+B_{lj})
                                                   \quad(i\ne j).
$$
故在未复制表上，$B^2\le C\lambda B$ 逐项成立，对角用 (3)。每个中间点两种复制选择至多再付二。因此 $\lambda$ 充分小时 (2) 每条配对只付 $C B_{ij}$，包括同一指标在两份表中的配对。

对任何预先固定 $D\ge1$，$\lambda$ 取得充分小时有
$$
                      \sum_{U\subset S}D^{|U|} E|N_U|^2
                                               \le C_{D,k} A_T^2 . \tag{4}
$$
将同一指标的两枚槽合并，配对图变为每点度数二的无向环族，允许单点环和重边。给出无向图后，每点至多两种接到两槽的次序。故以上求和只须对 $T\cup U$ 上的置换环求和，每边计 $C_D B_{ij}$，另乘 $a^{-2k}$。不经过目标的所有环之和按指数展开至多
$$
               \exp\left(\sum_{l\ge1}\operatorname{tr}((C_D B)^l)\right)
                        \le C_D' .
$$
第一阶用迹，第二阶以后用平方和及行和。对经过目标的环，将连续两个目标之间的普通点串全加起来，删去互异限制，每一段至多为 $\sum_{l\ge1}[(C_D B)^l]_{ij}\le C_D''B_{ij}$。若同一目标走回自身，这里仍用 (3) 的对角界。最后在目标上至多有 $k!$ 个置换，每边
$$
                     B_{ij}\le C a^2
                            (H/R_i)^\Delta (H/R_j)^\Delta .
$$
于是 $a^{2k}$ 恰好消去 (2) 的因子，得 (4)。$T$ 为空时同一证明适用于 $f$。

## 条件分母

由 (4)，对任意预定有限 $m\ge2$，
$$
                 \left\|\|N\|_{L^m(\nu)}\right\|_{L^2(\mathcal E)}
                         \le C_m A_T,\qquad
                 E\int f^2\,d\nu\le C .                            \tag{5}
$$
第一式用实数 $x,y$ 的单点估计 $\|x+y\epsilon\|_m^2\le x^2+C_m y^2$，取上方偶次幂展开即可。依次对各位使用，在剩余坐标用 $m/2$ 阶的三角不等式，便只须在 (4) 中预置 $D=C_m$。

以 $T_\rho$ 表每位独立保留概率 $\rho$，否则重抽公平位的算子。实际密度和分子分别为 $f_\rho=T_\rho f,N_\rho=T_\rho N$。固定 $l>0,0<b<1$，当 $\rho_0$ 足够小时，
$$
       \|f_\rho^{-1}\|_{L^l(\nu)}
                 \le \left(\int f^b\,d\nu\right)^{-1/b}
                 \le \|f\|_2^{2(1-b)/b}.                            \tag{6}
$$
事实上对一位取值 $1\pm u$，$|u|\le1$，左端的对数至多 $C_l\rho^2 u^2$，中项的对数至少 $c_b u^2$。由[逐坐标幂平均的次序](../channel/erasure.md#逐点比较)张量化，第二式按 $\int f\,d\nu=1$ 插值。具体在两组坐标上，先对第一组用负阶到 $b$ 阶的比较，再把内层 $b$ 阶平均调到外侧，因 $b$ 大于负阶，这样只增大原逆范数的上界。随后对另一组用同一比较。

取 $l\ge 2(p-1)$，由实际律换回 $\nu$ 后，(1) 左侧的 $p$ 次方为
$$
          E\int |N_\rho|^p f_\rho^{1-p}\,d\nu
             \le E\left[\|N\|_{2p}^p
                                \|f\|_2^{2(p-1)(1-b)/b}\right].
$$
无外部资料时右侧两个范数都是数，(5) 已足够。有半空间时取 $b$ 充分接近一使 $p+2(p-1)(1-b)/b\le2$，用 (5) 及 Hölder 即得 (1)。这一步说明为什么给出整张真面后只在二阶以下使用该结论。
