# 把内测试的中心移开

研究推导，待复核。沿用[离开原点的响应](off.md)的全部假设、范围及
$$
      H=n^{4/5},\quad P=n^{3/5},\quad n\le N .
$$
对两个远源取 $\Delta=\Delta^0$。需要在 $E$ 的两个活动指标距离变小时同步缩小平均尺度，同时让内测试半径比此尺度大。移动内测试中心是为处理 $g-G$ 的截距，可以一开始就只用 $\|g-G\|_\infty\lesssim_*1/N$。

## 结论

设 $1\le s\le C r$，$\rho(p,q)$ 是[光滑双窗口](weak.md#结论)的权，两窗直径及间距均不超过 $C s$，位置在 $Q_{cH}$ 的内区。有
$$
 \boxed{\quad
       \left|\sum_{p,q}\rho(p,q)\Delta E_{pq}\right|
                                      \lesssim_* \frac1{sP}.
 \quad}                                                               \tag{1}
$$
对单份 $E$，在 $s\ge P$ 时也有 (1) 的界。作为推论，
$$
 \boxed{\quad
   |\Delta D_z|\lesssim_* H^{-2}\qquad(z\in Q_{cH}\text{ 的内区}).
 \quad}                                                               \tag{2}
$$
$z=0$ 的情形比较两处 $\beta\mathcal Lg/g$，允许一处或两处换成光滑源。

## 偏移后的三点积

先对单源置
$$
 \mathcal W_v=\sum_{p,q}\rho(p,q)W_{p+v}^{pq},\qquad
 B=s^{-2}+(sP)^{-1},\quad A=s^{-1}+P^{-1},\qquad
 K(v)=\langle v\rangle^{-2}.
$$
证明在 $|v|\le C r$ 有
$$
                    |\mathcal W_v|\lesssim_* B+A K(v).              \tag{3}
$$
取[三点积方程 (3)](response.md#两次求导)，用中心 $p+v$、半径 $s$ 的对角测试取出 $\mathcal W_v$。换核一项仍然是同一族读数，权为
$$
        M_h(w)=\sum_j T^{0,h}_{w j}\big(g(w-j)-G(w-j)\big),\qquad
        |M_h(w)|\lesssim_*\frac1N K(w)\mathbf1_{\{|w|\le C h\}} .     \tag{4}
$$
这里先取 $h=s$。由于 $i=(p+v)+w$，换核的整项是 $\sum_w M_s(w)\mathcal W_{v+w}$，无需在移位后重新取绝对值权。其余项如下。以下 $t$ 是 $i,j$ 到内中心的较大距离，$d$ 为 $i,j$ 之距，均加一作光滑二进层。权质量至多 $C d^2/t$。

* 左侧分部按[第二次测试](weak.md#在插入端作第二次测试)只花费 $O_*(s^{-2})$。原点行和 $i=q$ 行分别用 $p,q$ 的平均控制 $K(p+v),K(p+v-q)$，也至多 $O(s^{-2})$。
* 对 $D_i A^{pq}_{ij}$，固定 $i$，用 $p,q,j$ 在 $t,s,d$ 上的平均给 $C/\sqrt{tsd}$，再按 $i$ 的边缘权在尺度 $s$ 平均 $|D_i|$。由[响应 (1)](off.md#结论)得 $O_*((s^{-2}+P^{-2})/\sqrt s)$，小于 $O_*(B)$，因 $\sqrt s\lesssim P$。
* 对 $\lambda_i^{pq}R_{ij}$，固定 $i,j$ 用[局部化 (1)](outer.md#单次对角的局部化)给 $O_*(1/(t^2s)+n^{-4/5}/\sqrt{ts})$。两活动位置 $i,j$ 在剩余求和中的边缘权各按 $s$ 平均，故由[响应 (1)](off.md#结论)只需 $O_*(A(1/s+n^{-4/5}))\lesssim_* B$。
* $N^{-1}$ 倍的三、四点积按[增强双窗口](outer.md#增强的双窗口)额外展宽原点。固定 $i$ 和短边，再给 $p,q,j$ 尺度 $t,s,d$，得到 $O_*(1/\sqrt{tds})$，故至多 $O_*(1/(N\sqrt s))\lesssim_* B$，用 $P\sqrt s\lesssim n$。带有原点指标的行直接计入原点行。
* $i=p$ 的行绝对和至多 $C K(v)$。固定 $j-p$ 时，$R_{qj},R_{pj},R_{pq}$ 各自的绝对值在 $p,q$ 平均后均为 $O_*(A)$。$N^{-1}B^{pj}_{pq}$ 直接用粗界也够。这一行合计为 $O_*(AK(v))$。

所有尺度分格与[双窗口的计算](weak.md#矩形测试的计算)相同，只是 $p$ 与 $i-v$ 相距 $O(t)$，固定 $v$ 不改变光滑界。于是
$$
 |\mathcal W_v|\lesssim_* B+A K(v)+
          \frac1N\sum_{|w|\le C s} K(w)|\mathcal W_{v+w}| .
$$
后一算子的无穷范数 $O_*(s/N)$，且它作用于 $K$ 后至多为 $O_*(1/N)$，由 $\sum K^2<\infty$。$A/N\lesssim B$。迭代十次即可，余项 $O_*((s/N)^{10})\lesssim_* B$ 只用 $\mathcal W$ 的粗界。所需偏移仍在 $Q_{C' r}$。这证明 (3)。

## 较大的两窗

取 $s\ge P$ 及 $v=0$。上述估计除 $i=p$ 行之外都已达到 $O_*(1/(sP))$，包括换核，因为
$$
    \sum_w |M_s(w)\mathcal W_w|\lesssim_*\frac{s B+A}N .
$$
$i=p$ 行按[两行抵消](weak.md#两行接触与主项抵消)。其中 $R_{qj}$ 换为 $R_{qp}$ 的二阶平移只用粗界，代价 $O_*(s^{-2})$，$g(p-q)R_{pj}$ 用一次倒数及 $p$ 平均，代价 $O_*(A/s)$。$N^{-1}B^{pj}_{pq}$ 的贡献用 $q$ 和原点两次尺度 $s$ 的平均，至多 $O_*(1/(N\sqrt s))$。余下行和与 $1-\delta$ 的差乘 $\sum\rho R_{pq}$ 至多为 $O_*((s^{-2}+1/N)A)$。原点接触指标另付 $O(s^{-3})$。得到 $E$ 的单源结论。

## 较小的两窗

取 $s\le P$，直接对差用半径
$$
                       h=(sP^2)^{1/3},\qquad s\le h\le P
$$
的内测试，中心 $p$。若两窗在原点的 $Q_{C P}$ 内，按[反射差 (2)](off.md#结论)估计。否则可使所有活动位置均离原点至少 $P$，用该文 (1) 分别估计。于是总有
$$
 \begin{aligned}
 |\Delta D_i|&\lesssim_*P^{-2},\\
 |\Delta R_{ij}|&\lesssim_* P^{-1}+\langle i-j\rangle^2/H^2 .
 \end{aligned}                                                       \tag{5}
$$
以下仍保留两处距离 $t,d$，固定 $i$ 时 $p,q,j$ 可分别展宽到 $a=\min(t,s),s,d$。当 $t>s$，$i$ 在半径 $O(t)$ 的盒中，每个 $i$ 对应的 $p,q$ 两窗仍只按尺度 $s$ 平均。

**分部。** 固定 $p$，对 $i,j,q$ 在 $d,d,s$ 上平均，额外因子为 $O(1/\sqrt{d\min(d,s)})$。截断处按[分部界](inner.md#内部的总误差)的质量 $O(d/h^2)$ 求和，得到
$$
                 O_*(h^{-3/2}s^{-1/2})=O_*(1/(sP)).
$$
修正项可直接用 $d=h$。

**四点积及换核。** 对不含原点接触指标的 $N^{-1}$ 倍高阶项，展宽原点到尺度 $s$。固定 $i$ 和短边后，四个可动标签的尺度为 $s,a,s,d$。丢掉其中最大者，至少得 $O_*(1/\sqrt{sa\min(s,d)})$ 的因子。乘层质量并求和只需
$$
  O_*\left(\frac1{N\sqrt s}+\frac{h}{N s^{3/2}}\right)
                    \lesssim_* \frac1{sP},
              \qquad P^{5/3}=n\le N .
$$
含原点指标的 $N^{-1}$ 倍行直接求和。换核用 (3)、(4)，至多 $O_*((hB+A)/N)\lesssim_*1/(sP)$，因为 $hP\le N s$。

**乘积项。** 在 $\Delta D_i A^{pq}_{ij}$ 中取 (5) 和 $1/\sqrt{asd}$，得 $O_*(P^{-2}\sqrt{h/s})\lesssim_*1/(sP)$。在 $\lambda_i^{pq}\Delta R_{ij}$ 中使用[局部化 (1)](outer.md#单次对角的局部化)。$t\le s$ 的层至多花费
$$
  C\log^C(2N)\left(\frac1{st}+n^{-4/5}\sqrt{\frac ts}\right)
                                      (P^{-1}+t^2/H^2).
$$
$t\ge s$ 时，$p,q$ 各用尺度 $s$，再对 $i$ 在尺度 $t$ 平均两个峰的位置，如[两圈内部](inner.md#内部的总误差)。于是只须把括号中的 $\sqrt{t/s}$ 放大为 $t/s$。各层均在所需上界内，由 $t\lesssim P$、$P^2\le H^2$ 及 $P^4=H^2 n^{4/5}$ 即见。

**原点行。** 仅在近原点的情况出现。该行除 $\Delta R_{pq}$ 乘二点外还有 $\Delta^j R_{p-j,q-j}$，由[偏心差 (2)](off.md#结论)至多为
$O_*(P^{-1}+(\langle j\rangle^2+s^2)/H^2)$。
$\sum_j|T^p_{0j}|\le C K(p)$，$\sum_j|T^p_{0j}|\langle j\rangle^2\lesssim_*1$。后式可先在 $|j|\lesssim |p|+1$ 用前式，余下按 $O(\langle j\rangle^{-5})$ 求和。故费用至多 $O_*(P^{-1}s^{-2}+H^{-2})$。$\mathbf1_{p=0}\Delta R_{pq}$ 也符合 (1)。

**插入行。** $i=q$ 时与上段相同，只须将原点改为 $q$，二次矩仍只费对数，$N^{-1}$ 倍项直接用粗界。$i=p$ 时按[两行抵消](weak.md#两行接触与主项抵消)，记 $w=j-p$。$g(p-q)\Delta R_{pj}$ 用 (5)、$g$ 的 $q$ 平均及行的二次矩，花费 $O_*(1/(sP))$。$N^{-1}B^{pj}_{pq}$ 仍用原点和 $q$ 的展宽，至多 $O_*(1/(N\sqrt s))$。

将 $\Delta R_{qj}$ 换为 $\Delta R_{qp}$ 时，对 $|w|\le s$ 将两种位移的平均移给 $\rho$，二阶差的绝对和至多 $C |w|^2/s^2$，在平移后位置仍可用 $O_*(P^{-1}+s^2/H^2)$。对 $|w|>s$ 直接用 $O_*(P^{-1}+\langle w\rangle^2/H^2)$ 及行尾。两部分费用至多 $O_*(P^{-1}s^{-2}+H^{-2})$。最后行和与 $1-\delta$ 之差，包括 $g(p-j)$ 换成 $G(p-j)$ 的误差，均乘 $\sum\rho\Delta R_{pq}$，代价至多 $O_*((h^{-2}+1/N)/s)$，用[双窗口 (4)](weak.md#矩形测试的计算)，$h^2\ge P$。这就得到 (1)。

## 回到对角

对[反射方程 (4)](reflect.md#允许稍微偏心的对称源)，以中心 $z$、半径 $r$ 测试。将两指标间距记为 $s$，到中心较大距离记为 $u$。分格到 $s$ 后每对窗口间距至多 $C s$，所以 (1) 的总贡献在除以 $N$ 后至多
$$
       \frac{C\log^C(2N)}N\sum_{u\lesssim r}\sum_{s\lesssim u}
                         \frac{s^2}{u}\frac1{sP}
                            \lesssim_* \frac1{nP}=H^{-2}
                                  \ \text{乘对数幂}.
$$
分部及零行源费用仍为 $O_*(H^{-2})$。换核正是 (4) 作用于 $\Delta D$，无穷范数 $O_*(H/N)$。如 (3) 的证明迭代十次，只用最末 $\Delta D$ 的粗界，得到 (2)。
