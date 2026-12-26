# 真二点单位球上实相位的统一多项式逼近

**研究推导，待复核。** 取三维自由 XY 在 $\beta_\chi$ 的磁场极限，二点无接触、纯幂 $1/2<\Delta<3/2$。不假定柱曲率或高阶标度律。固定 $B<\infty$、$1\le p<\infty$、$\epsilon>0$。存在 $C<\infty$ 和一个固定复系数二元多项式 $P$，使每枚支在任意球 $D$ 内、$\|f\|_{\mathcal H}\le B$ 的实窗都可分成
$$
 \boxed{\quad
     f=f_0+f_1,\quad \|f_i\|_{\mathcal H}\le 2B,\quad
     \operatorname{supp} f_i\subset C D,\qquad
     \|e^{i\Phi(f)}-P(\Phi(f_0),\Phi(f_1))\|_p\le\epsilon .
       \quad}                                                       \tag{1}
$$
$C D$ 是同心倍球。多项式可取为两个分别截断的相位 Taylor 多项式的乘积。$f_1$ 是有界多个标准化的平滑小窗之和，位置和半径可各不相同。这里没有先假设真二点单位球的所有信号都由各自的矩唯一确定。

## 没有一处一档聚集时的高斯性

按[分层磁窗](packet.md#频率分层)取光滑环带分割 $P_j$。对 $r=2^{-j}$ 及该档边长 $r$ 的格立方 $Q$，记
$$
           M(f)=\sup_{j,Q} r^s\|P_j f\|_{L^2(Q)},
                                     \qquad s=3/2-\Delta .
$$
对每个固定 $n\ge3$，
$$
           \lim_{\delta\downarrow0}
              \sup_{\|f\|_{\mathcal H}\le B,\ M(f)\le\delta}
                          |U_n(f,\ldots,f)|=0 .                     \tag{2}
$$
确实，先按[跨频率余项 (5)](gap.md#选频率差)舍去各槽频率编号差大于 $L$ 的项，误差为 $C_{n,B}2^{-c_n L}$。固定余下的一组相对偏移。设半径最大值为 $r$，各槽用[立方卷积](packet.md#频率分层)分解成带中心窗。记第 $i$ 槽的立方系数为 $a_{i,z}$，该槽全部系数的二阶和范数为 $b_i$。于是
$$
          \max_{i,z}|a_{i,z}|\le\delta,\qquad
                  b_i\le C B,\qquad
                     \sum_{r} b_i^2\le C B^2 ,
$$
最后一式中固定相对偏移改变共同半径档。

取 $H\gg1$。若一组中心的直径超过 $H r$，则该组累积量至多 $C_n H^{-\Delta}$，与 $L$ 无关。确实从直径的一端选[空环带](distance.md#一档分层累积量)，其半径至少是直径的固定倍数。截去各带中心窗的远尾并用[中心化板](cell.md#远处的任意有号磁窗)控制混合累积量即得。另一方面，令 $D_*$ 为各中心的最大最近邻距离除以 $r$，还有 $C_{n,N}(1+D_*)^{-N}$ 上界，见[孤立高频消去](isolate.md)。将两界取几何平均，按[高频中心图求和](gap.md#按高频中心求和)得直径大的部分至多
$$
                         C_{n,L} H^{-\Delta/2}\prod_i b_i .
$$
这一步也处理了远离的多组近对，因而不会漏掉各连通分支恰有两枚窗的情形。

若直径至多 $H r$，固定首中心时其余相对网格偏移只有 $C_{n,L,H}$ 种。按首中心求和时前两个槽用 Cauchy，其余用上确界，得到
$$
                            C_{n,L,H}\, b_1 b_2\,\delta^{n-2}.
$$
按共同半径档及有限偏移求和，先取 $L$ 大，再取 $H$ 大，最后取 $\delta$ 小，得 (2)。所有用到的常数都对球心、半径及振荡一致。由此也见若一列 $\mathcal H$ 有界窗有 $M(f_j)\to0$ 且方差收敛，则磁读数按各阶矩及分布趋于对应高斯。

## 逐个取出大系数

现在给定 $\delta>0$。若 $M(f)>\delta$，取相应一档、一个立方及支在立方内的单位二阶实窗 $a$，使
$$
        \langle f,u\rangle_{\mathcal H}
             = r^s\langle P_j f,a\rangle_{L^2}>\delta,\qquad
                   u=c_\Delta^{-1} r^s |\nabla|^{2s} P_j^* a .
$$
导数只在环带频率取。因环带乘子固定且光滑，$u$ 以立方中心 $z$ 为心，满足
$$
              |u(x)|\le C_N r^{\Delta-3}(1+|x-z|/r)^{-N}
$$
由卷积核及 Cauchy。故 $\||u|\|_{\mathcal H}\le C$。在半径 $C_{\delta,B}r$ 内光滑截断，得到窗 $v$，仍有 $\langle f,v\rangle_{\mathcal H}\ge\delta/2$，因为截尾部分的绝对值二点范数可一致任意小。

若当前 $f$ 支在半径 $R$ 的球内，则 $r\le C_{\delta,B} R$，且立方中心离原球不超过 $C_{\delta,B}R$。前者由[小支撑的低频端 (5)](distance.md#求和)，后者由[物理尾部 (3)](distance.md#频率分层与空间支撑)。故 $v$ 可保持在同心固定倍球内。现在从 $f$ 中减去
$$
                    \frac{\langle f,v\rangle_{\mathcal H}}
                                   {\|v\|_{\mathcal H}^2}\,v .
$$
这使真二点范数平方至少下降 $c\delta^2$，该项的绝对值二点范数至多 $C_{\delta,B}$，因为 $\|v\|_{\mathcal H}\ge\delta/(2B)$。以余窗继续，至多 $C B^2/\delta^2$ 次便得到 $M(f_0)\le\delta$。把取出的和记作 $f_1$，则它有绝对值二点范数上界 $C'_{\delta,B}$。全部支撑只扩大固定倍数，且 $\|f_0\|_{\mathcal H}\le B,\ \|f_1\|_{\mathcal H}\le2B$。

## 先定余窗所需的矩阶

记 $P_k$ 为 $e^{ix}$ 在零点到 $k-1$ 阶的 Taylor 多项式，以下与频率分割无关。对实 $x$，误差至多 $|x|^k/k!$。先将 $p$ 提高到整数，取 $k$ 足够大，使方差不超过 $B^2$ 的中心高斯量用此多项式在 $2p$ 阶概率范数中的误差小于 $\min(1,\epsilon)/8$。再按 (2) 对至多 $2pk$ 阶取 $\delta$ 足够小，利用矩与累积量的有限分拆，可让 $M(f_0)\le\delta$ 时同一余项上界小于 $\min(1,\epsilon)/4$。

据此作上节分解。因 $\||f_1|\|_{\mathcal H}$ 一致有界，普通 Wick 给
$\|\Phi(f_1)\|_l\le C_{\delta,B}\sqrt l$。此时再取 $k'$ 足够大，$P_{k'}$ 对第二窗的误差也满足同一目标。用 Hölder 处理两因子之积，取 $P(x,y)=P_k(x)P_{k'}(y)$ 即得 (1)。整个过程只在选定 $\delta$ 后才需对取出部分升阶。
