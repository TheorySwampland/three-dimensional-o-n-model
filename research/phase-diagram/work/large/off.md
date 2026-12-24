# 离开原点的响应和反射差

研究推导，待复核。用[整段输入](site.md)及[双窗口](weak.md)的记号与归一化。远标签可以是 $g(a)\ge N^{-14}$ 的点源，或在 $|a|_\infty\ge2N^{4/5}$ 的[光滑源](quarter.md#远端的质量误差)，后一种源取 $H=N^{4/5}$。点源时 $H\le\min(|a|_\infty,N^{4/5})$，比较两个源时取共同的 $H$。$H$ 小于固定对数幂时下列结论由粗界成立。写
$$
      n=H^{5/4}\le N,\qquad S=n^{1/2},\qquad
      P=n^{3/5},\quad r=\lfloor c H/\log^5(2N)\rfloor .
$$
小常数 $c$ 和各次缩小的盒子只需容纳固定次数测试，假定 $P\ll r$。以下各式也用于把 $r$ 乘固定倍数。

## 结论

对单源的 $R_{ij},D_i$，在 $Q_{cH}$ 的内区有
$$
 \boxed{\begin{aligned}
       |D_i|&\lesssim_*\langle i\rangle^{-2}+P^{-2},\\
       |R_{ij}|&\lesssim_*\langle i\rangle^{-1}+\langle j\rangle^{-1}+P^{-1}.
 \end{aligned}}                                                       \tag{1}
$$
比较两个远端时，记 $\Delta^v$ 为[偏心的反射差](reflect.md#允许稍微偏心的对称源)，即各自平均正反源，远端都再平移 $-v$，分母不动。取 $|v|\le C P$。有
$$
 \boxed{\begin{aligned}
     |\Delta^v D_i|&\lesssim_*P^{-2}+
                            |v|^2/(H^2\langle i\rangle^2),\\
     |\Delta^v R_{ij}|&\lesssim_*P^{-1}
            +\frac{|v|^2+\langle i-j\rangle^2}{H^2}
                    \left(\langle i\rangle^{-1}+\langle j\rangle^{-1}\right)
                                            &&(i,j\in Q_{CP}).
 \end{aligned}}                                                       \tag{2}
$$
第一行同样在 $Q_{cH}$ 的内区成立。这里允许任意固定的 $C$。第二行即使 $i$ 恰在原点，仍保留另一个点与它之间的距离。

## 第一遍测试

由[局部输入 (2)–(3)](site.md#有序点)，旧的[尺度界 (3) 及双窗口 (1)](weak.md#尺度及记号)在此处的 $H$ 成立，允许在右侧用较小的 $n$ 代替 $N$。旧尺度的收缩只取半径 $S$，双窗口中 $g-G$ 的误差及局部界中的对数因子可收入 $\lesssim_*$。所有标签的平均都至多在 $H$ 尺度，$1/N$ 可以放大成 $1/n$。远源平移及卷积的处理见[带权三个窗口](smooth.md#远端带光滑权时的三个窗口)。权可以有符号，分母为正且可比于 $g(a)$，这是因为在 $|a|_\infty\le2N^{7/8}$ 用 $p_l*U=U$ 于支撑以外及 (2) 的 $g-G$ 界，在更远处用相对变化为 $o(1)$。点源平移后需要的下界 $N^{-15}$ 由[局部输入 (3)](site.md#有序点)保证。

对角测试的权、分层及六维格林核的用法见[反射作差 (2)–(5)](reflect.md#双窗口界在两个核上的使用)。取半径 $r$ 可得
$$
  |\Delta^v D_z|\lesssim_* n^{-1}+\frac{|v|^2}{H^2\langle z\rangle^2}.
                                                                      \tag{3}
$$
原证明中改用 $n$，$H\le n$，因而粗的双窗口界足够。换核费用中 $\langle z-i\rangle^{-2}$ 的和至多 $C H$，与 $\langle i\rangle^{-2}$ 卷积则一致有界。取 $i,j\in Q_{C S}$，同一文的六维反演还给
$$
 |\Delta^v R_{ij}|\lesssim_* H^{-1}+n^{-1}+H^2/n^2+S/n+
                         (S^2+|v|^2)/H^2\lesssim_* n^{-2/5}.         \tag{4}
$$
这是把[近对角反演](reflect.md#近对角的二点积响应差)中的距离上界换成 $S$，保留 $|v|^2/H^2$，两者无须相同。该处右端接触行只用
$|\Delta^v w_j|\lesssim_* (\langle j\rangle^2+|v|^2)/H^2$。
$|v|\le CP$ 所需的额外余量在 $Q_{cH}$ 内均可取到。

## 对角读数的第二遍

在中心 $z$、半径 $r$ 的测试 $T^z$ 上，先对所有 $z$ 用 $\Delta^v$。另外对 $|z|_\infty\ge C_1 S$ 用单源，$C_1$ 取足够大的固定数。以下记相应的三点积误差为 $\mathcal E$，即 $\Delta^v E$ 或 $E$。证明
$$
                    |\sum_{p,q}T^z_{pq}\mathcal E_{pq}|
                                               \lesssim_* n^{-1/5}.   \tag{5}
$$
在较大距离 $\max(\langle p-z\rangle,\langle q-z\rangle)\ge S$ 的光滑层，直接用[外层求和 (2)](reflect.md#双窗口界在两个核上的使用)得 $O_*(1/S+H/n)$。

在距离 $\le C S$ 内，仿照[两圈内部 (4)](inner.md#内部的总误差)用半径 $S$ 的内测试。说明中心及参数改变的影响。

* 单源时所有内指标都在离原点至少 $S$ 的地方。用旧界 $|R|\lesssim_*1/S,\ |D|\lesssim_*1/S^2$，无原点行。
* 差的情形，若中心离原点在 $C_1S$ 以内，用 (4)，否则各用旧单源界。因此统一可取 $|\Delta^v R|\lesssim_* n^{-2/5}$。由 (3)，$|\Delta^v D_i|\lesssim_* S^{-2}+n^{-2/5}\langle i\rangle^{-2}$。后一项与 $A^{pq}_{ij}$ 的乘积直接用 $|A|\le C$ 可在内圈积分到 $O_*(n^{-2/5}/\langle p\rangle)$，因为
  $\sum_i\langle p-i\rangle^{-2}\langle i\rangle^{-2}\lesssim1/\langle p\rangle$。外圈再积分至多损失对数，平移中心后仍然如此。
* 原点行只在中心离原点至多 $C_1S$ 时出现。把活动端 $j$ 移回原点时，(4) 所用偏移变为 $v+j$，仍小于 $C'P$，因而整行仍只需 $O_*(n^{-2/5}/\langle p\rangle^2)$。$E$ 中的原点项在偏移时同样用平移后各份 $R$ 的线性组合。
* 余项保留该文逐层费用。具体地，分部 $O_*(S^{-1})$，换核及高阶项 $O_*(S/n)$，$S^{-2}$ 部分乘 $A$ 的费用 $O_*(S^{-3/2})$。$\lambda$ 项的因子是 $O_*(1+S/\sqrt n)$ 乘上面 $R$ 的界。两接触行和外权的二阶平移费用是 $O_*(n^{-2/5}+S/n)$，这里用 $D_0^*-1=1-\delta+O_*(1/N)$。所有光滑分格只相对于中心 $z$ 平移，大小与差分界不变。对偏心源也是逐个源按各自归一化作线性组合。

合计即 (5)。将它乘以 $N^{-1}$，恰不超过 $O_*(P^{-2})$。分部费用 $O_*(H^{-2})$，零行源项在差时为 $O_*(H^{-2}+|v|^2/(H^2\langle z\rangle^2))$，单源时为 $O_*(\langle z\rangle^{-2})$。换核费用在差时用 (3) 得
$$
    \lesssim_* H/n^2+|v|^2/(nH^2)\lesssim P^{-2},
$$
单源时用旧 $D$ 界得 $O_*(H/n^2+1/(n\langle z\rangle))$。由 $H=n^{4/5}$ 得到 (1)、(2) 第一行。单源 $|z|_\infty<C_1S$ 的原界已经足够。

## 半径 $P$ 的六维反演

对[响应方程 (2)](response.md#两次求导)两变量的和，用六维格林核光滑截断在半径 $P$，直接反演。截断余下的平均用[双窗口 (4)](weak.md#矩形测试的计算)给 $O_*(1/P)$。三点积项按[核测试 (3)](reflect.md#双窗口界在两个核上的使用)只花费 $O_*(1/n+P^2/n^2)\lesssim_*1/P$。

对观察点 $(i,j)$，反演中变量写成 $k,l$。在六维半径 $t\lesssim P$ 的一层上，核为 $O(t^{-4})$。$P^{-2}g(k-l)$ 的费用至多 $C t/P^2$。以 $\langle k\rangle^{-2}$ 替代 $P^{-2}$ 时，用
$$
     \sum_{|l-j|\le C t}g(k-l)\le C t^2,\qquad
     \sum_{|k-i|\le C t}\langle k\rangle^{-2}\lesssim
                                        t^3/(t+\langle i\rangle)^2
$$
可得总计 $O(1/\langle i\rangle)$。两变量互换同样成立。原点源行 $k=0$ 只在 $t\gtrsim\langle i\rangle$ 出现，单源代价至多 $C/t$。反射差时乘上
$$
           C\log^C(2N)\,(t^2+\langle i-j\rangle^2+|v|^2)/H^2 .
$$
求和后第一项只花费 $O_*(P/H^2)\lesssim_* 1/P$，余项进入 (2) 第二行。至此证明 (1)–(2)。
