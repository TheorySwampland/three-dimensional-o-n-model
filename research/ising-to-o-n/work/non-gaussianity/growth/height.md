# 两类区间共用的首越高度

**研究推导，待复核。** 取[区间选择](budget.md)的 $N,R=2^N$、长段长度 $k$、短段长度 $k_0$ 和预留距离 $J$。主尺度的字母 $s$ 代表当前所选区间的外端，$r$ 代表内端。按[有空档的入盒](stop.md)在同一份终点分割上使用全部区间。取[原首越构造](../height/record.md#由首越得到底层质量)的外端、辅助对面端和终点集，使用同一个充分大固定放大常数 $K$。本页用 $F$ 表高度。

## 按尺度加入波

起初 $F(x)=x_1$。在每个二进长度 $d$ 上至多作一次[随机变换 (1)](../height/normal.md)，即 $F\leftarrow F\circ\phi$，
$$
                  \phi(x)=x+\theta d V(x/d).
$$
系数独立，按长度从大到小进行。

* 长段内用 $d=s,s/2,\ldots,2r$ 全部 $k$ 个长度，$\theta=\delta/k$。
* 短段内只用 $d=s$，$\theta=k_0^{-2}$。
* 其它尺度无变换。

$\delta$ 为之后选定的充分小固定数，$k_0$ 预先固定充分大。每一微分距恒等至多 $C\theta$，位移至多 $C\theta d$。故全程末高度 $F_*$ 满足
$$
 \begin{aligned}
       |F_*(x)-x_1|&\le C(\delta+k_0^{-2})R<R/8,\\
       \sup|\nabla F_*|&\le
                   \exp(C\delta n_1+C k_0^{-2}n_0)=:U ,
 \end{aligned}                                                       \tag{1}
$$
$n_1,n_0$ 是所用长段、短段的数目。参数取到 $U=o(R)$。

## 每个区间内的局部形状

在开始一段以前，旧高度为 $F_0$，$Q(C)$ 为以当前外端胞 $C$ 的中心 $c_C$ 为心、最大范数半径 $8s$ 的盒。记 $L_C=|\nabla F_0(c_C)|$，$e_C=\nabla F_0(c_C)/L_C$。若一次变换长为 $d$，变换后全空间
$$
 \sup\frac{\|D^2(F\circ\phi)\|}{|\nabla(F\circ\phi)|}
          \le (1+C\theta)\sup\frac{\|D^2F\|}{|\nabla F|}
                        +C\theta/d .
$$
这是[二阶导数估计](../height/normal.md)的原递推。按长度缩放后，每过一层旧项乘至多 $3/4$，未用波的层乘 $1/2$。因此短段以前该导数比乘 $s$ 至多 $C(\delta+k_0^{-2})$；长段以前至多
$$
                         C(\delta+k_0^{-2}(3/4)^J).
$$
的确此前最近一短段若存在，其中的波距当前起点至少 $J$ 个二进步。中间即使有其它长段也保留该衰减。先取 $J$ 足够大使上式至多 $C'\delta$。同样可以将 $\delta$ 取到小于 $k_0^{-2}$，使短段上的梯度变化只有固定小量，不随 $k$ 增加。

一段内的新波复合的双向 Lipschitz 常数至多 $e^{C\delta}$ 或 $e^{C/k_0^2}$。由[局部梯度 (1)](../height/record.md#高度中的二进扰动)的同一链式法则，段内任一步的高度 $F'$ 在 $Q(C)$ 内有
$$
         |\nabla F'-L_C e_C|\le
              \begin{cases}C\delta L_C &\text{长段},\\
                            C k_0^{-2}L_C &\text{短段}.
              \end{cases}                                            \tag{2}
$$
固定倍数扩大 $Q(C)$ 也只改变常数。长段的各子层 $r_h=2^{-h}s$ 的高度 $F_h$ 仍满足 $|F_j-F_h|\lesssim\delta L_C r_h$ 于 $h\le j\le k$。若 $F_{\rm end}$ 为段末高度，则
$$
        |F_*(x)-F_{\rm end}(x)|\lesssim
                   (\delta+k_0^{-2})L_C r \quad(x\in Q(C)).           \tag{3}
$$
此式只用后面波的**总位移**及当前段末的梯度界。长段的各个二进波能在[入步计数](../sectorstep/angle.md)中按密度代价 $C_\delta k^2$ 使用，短段的唯一一波按 $C k_0^4$ 使用。给定当前波以前的所有波，法向密度来自[逐点法向](../height/normal.md#新一层不需要同点以外的独立性)，后面的细波只对被数的位置作统一双 Lipschitz 变换。

## 一项筛选

对当前的任一子胞 $D$（边长 $r$），用
$$
         E_D=\{F_{\rm end}(z)\le F_{\rm end}(c_D)+A r L_C
             \text{ 对全部在 }\tau_D\text{ 以前且属于 }Q(C)
                                       \text{ 的位置 }z\}.
$$
$A$ 为充分大绝对常数。使用 $W_D=W_C[(r/s)^a+(1-(r/s)^a)\mathbf1_{E_D}]$。空档的所有细分只继承此前的权。在最终高度于实际终点取得整条路径的最大值时，由 (2)、(3) 每个这样的 $E_D$ 都成立。因此按[首越质量 (3)](../height/record.md#由首越得到底层质量)逐行计算，终点集上无权总质量 $P_{\rm in}$、全部筛选后的质量 $P_{\rm out}$ 满足
$$
          \boxed{\qquad
          P_{\rm in}\lesssim X_R,\qquad P_{\rm out}\gtrsim R/U .
          \qquad}                                                    \tag{4}
$$
此处只需最外层 $R$ 有 $G(w-w')\gtrsim g_R\asymp X_R/R^3$，由 $N$ 是三半纪录及[合格壳比较](../ratio/record.md)成立。选定大横向终点范围以后截断到从 $w$ 要到 $w'$ 的普通桥，六面出盒成本由 $g_{LR}\lesssim g_R/L$ 控制。对高度阈值在 $[-R/4,R/4]$ 上积分，每条截到首越位置并在那里以零步结束的输出路径至多有 $U$ 长的阈值区间。这个付费在整条路径上只用一次，不随各胞内可能的反复穿越次数增加。
