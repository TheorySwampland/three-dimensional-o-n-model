# 固定相对倍率下的单条根迹与多壳低尾

**研究稿，待复核。** 取[真实根试验](../hole/trial.md)的三维临界自由 XY、W 和镜面 $\{x_1=0\}$。W 指按方差定标的磁场每个标度子列极限的四点均满足 Wick 分解。置 $a=ne_1$，按一份折叠真空的触面份额 $\Lambda_a$ 偏置，再按该点份额选取一条触面迹 $\lambda$ 和一个接合。记 $\mathbb P_*$、$\mathbb E_*$ 为此根律及期望，$L_\lambda(x)$ 为这条迹在 $x$ 的单纯形份额。总是先固定几何取自由盒穷竭的上极限，再令 $n$ 增大。写 $g(r)=G(re_1)$，$X_r=\sum_{Q_r}G$，$A_r=X_r/r^3$。所用半径 $r_1<\cdots<r_m$ 的二进指标是[下降纪录](weight.md) $\mathcal R$，因而逐壳满足
$$
   g(r)\gtrsim A_r,\quad X_l/X_r\lesssim(l/r)^{1/2}\ (1\le l\le r),
                       \qquad g(2r)\le 2^{-13/10}g(r).
$$
令 $V_i=a+(Q_{3r_i}\setminus Q_{\lceil r_i/2\rceil-1})$，记 $N_i^*=\sum_{x\in V_i}L_\lambda(x)$。

## 结论

固定 $\kappa>0$。存在常数 $\theta,\xi,c,\gamma>0$，使对每个充分大的**固定** $m$，可取 $d=d(m)$ 足够大，只要
$$
         g(2n)\ge\kappa A_n,\qquad
         r_1\to\infty,\qquad r_{i+1}\ge d r_i,\qquad n\ge d r_m ,
$$
便有
$$
 \boxed{\quad
   \limsup_{n\to\infty}\limsup_{\rm box}
       \mathbb P_*\big\{\#\{i:N_i^*\ge\theta X_{r_i}\}<\xi m\big\}
                                      \le e^{-c m^\gamma}.
 \quad}                                                            \tag{1}
$$
这里可以用外半径的固定小比例，间距无上限。两门槛 $\theta,\xi$ 与 $m$ 及误差精度无关。相比[单迹顺序差](../occupation/order.md)，此处主估计采用下降纪录，给出固定的成功比例和显式依赖 $m$ 的低尾。没有给出 $d(m)$ 的增长控制，故不能把 (1) 读成某个固定间距下对一切 $m$ 的形如 $e^{-c m^\gamma}$ 的上界。

还有条件版。此时无需 $g(2n)\ge\kappa A_n$，改用
$$
            \exp((\log n)^{1/4})\le r_1<\dots<r_m\le n^{1/30}.
$$
在根处切开并反向，得到两条正根腿。$M_i$ 取两根腿从 $a$ 至首次距根 $\lceil r_m^8\rceil$ 之前，在 $V_i$ 中的接合份额和。旧读数 $0\le f\le1$ 读 $a+Q_H$ 内的无向折叠资料，对交换两根标签不变，$H\le r_1^{1/64}$，详见[读数条件](../hole/insertion.md#记号和极限次序)。对每个固定 $D>0$，可取 $d,C$ 依赖 $m,D$，当 $r_{i+1}\ge d r_i$ 时
$$
 \boxed{\quad
 \mathbb E_*[f\,;\ \#\{i:M_i\ge\theta X_{r_i}\}<\xi m]
             \le e^{-c m^\gamma}\mathbb E_* f+C(\log r_1)^{-D}.
 \quad}                                                            \tag{2}
$$
$m$ 的起点可独立于 $D$。特别地，对任意 $b>0$，只要先选 $m$ 充分大，右侧第一项系数便可换成 $m^{-b}$。这里只把该项做到任意多项式精度。

## 两种极限中的同一符号和

沿用[符号和 (3)–(4)](../hole/trial.md#净荷在正负一间变动)的记号。先固定 $m$，令层间最小倍率趋于无穷。对 (1) 还令 $n/r_m\to\infty$，取 $f=1$。对 (2) 考虑 $\mathbb E_* f\cdot(\log r_1)^D\to\infty$ 的列。下文的 $o(1)$ 先按这种次序取极限。$P_m(t)$ 是对各层是否插入探针作展开的磁矩，转移层集合为 $T$，$\nu_T$ 是相应的正测度，$Y_{j,T}$ 为在当前迹上的两探针顺序差。由该符号和得
$$
 \begin{aligned}
 P_m(t)&=\prod_{j=1}^m (1-t d_j)+o(1),\qquad 0<c_1\le d_j\le C_1,\\
 P_m(t)&=\sum_T(4t)^{|T|}\int\prod_{j\notin T}(1-4tY_{j,T})\,d\nu_T+o(1).
 \end{aligned}                                                     \tag{3}
$$

对 (2) 直接用[任意倍率证明](../hole/scale.md#多壳条件命中的一致版本)。对 (1) 作如下核对。[中间唯一穿越 (1)](../hole/split.md)已允许远端 $b=a'$ 满足 $r_m/n\to0$、$g(2n)\gtrsim A_n$，同文最后的反射平方化给出 (3) 第一行所需的磁矩。第二行的[跨壳计数](../hole/carrier.md)只用[逐迹交替与前缀净荷 (2)、(4)–(5)](../hole/insertion.md)，这些是有限迹计数及物理 Wick 上界，不再需要任何旧读数的换根误差。具体地，最外一隙的权比 $g(2n)/A_{r_m}\lesssim r_m/n\to0$，每一条跨面腿至多 $C_\kappa g(2n)$。固定个数标签时跨面二点相对 $g(2n)$ 趋于一，由轴值夹逼及凸性即得。因此多跨间隙、逆序与其余例外仍为 $o(1)$。在 (1) 中 $\nu_\varnothing$ 本身就是真实根律，(2) 中则是它乘 $f/\mathbb E_* f$，无需对 $\lambda$ 作截断便能使用 (3)。

## 特殊层和多层的矩

第 $i$ 层的两个小盒记作 $D_i^x,D_i^y$，其位置分别是 $a-2r_i e_1,a-r_i e_1$ 加上半径 $h r_i$ 的小立方体，$h>0$ 固定充分小。写
$$
       m^z_{i,\lambda}=\frac{\sum_{u\in D_i^z} L_\lambda(u)}
                                  {|D_i^z| A_{r_i}},\qquad
       N_i=m^x_{i,\lambda}+m^y_{i,\lambda}\quad(z=x,y).
$$
在 $T=\varnothing$ 时 $\lambda$ 取真实根迹，因此 $|Y_{i,\varnothing}|\le N_i^2$，$N_i^*\ge c_h X_{r_i}N_i$。存在固定 $C_2,C_3$，使对每个固定偶数 $q\ge12$，
$$
 \begin{aligned}
 \int \prod_{i\in I} N_i^q\,d\nu_\varnothing
                   &\le (C_2 q)^{C_2 q|I|}+o(1),\\
 \int |Y_{j,T}|^q\prod_{i\in I}|Y_{i,T}|\,d\nu_T
                   &\le (C_2 q)^{C_2 q} C_3^{|I|+|T|}+o(1).
 \end{aligned}                                                     \tag{4}
$$
第一行 $I$ 任意，第二行 $j\notin T$、$I\subseteq\{1,\ldots,m\}\setminus(T\cup\{j\})$。常数与 $q,m$ 都无关，小阶可依赖这两个固定数。

第一行在 $I$ 中每层选一盒并在同一条根迹上插入 $q$ 枚标记，按 $(x+y)^q\le 2^{q-1}(x^q+y^q)$ 求和。第二行先在 $I$ 和转移层插入两枚标签，在特殊层 $j$ 用 $|Y_{j,T}|^q\le (m^x_{j,\lambda})^{2q}+(m^y_{j,\lambda})^{2q}$，此处 $\lambda$ 是当时的当前迹。两种情形均逐迹取交替符号，每个前缀标签数为奇数，选择数至多为二的总标签数次幂。不同轨迹的选择已由标记所落接合辨认，故按[逐迹交替计数](../hole/insertion.md#有符号读数与轨迹权)不另乘轨迹数。在这些估计中只需对全部可选几何的非负和作上界。

按[前缀净荷 (4)–(5)](../hole/insertion.md#每个前缀的净荷)，只须对每侧每个前缀都留下一个未配腿的 Wick 配对计主项。一个层中若有 $p$ 枚标签，进入时每侧只有一根未配腿，离开时仍只有一根，所以该层至多付 $((p+1)!)^2$，两枚标签的普通层只付固定常数。未配端的身份由此前的配对唯一确定。只要每个特殊层内的附加标签两两相距至少 $l$，该层全部上界相对其正常权重至多多付 $C^p(r_i/l)^{(3-1/2)p}$。两侧合起来至多 $p$ 对近对，$l=1$ 可允许重合。非主项按至少一个多跨的间隙付 $o(1)$，仍可保留各特殊层的这个放大因子。旧读数的相对误差由[多层统一版本](../hole/scale.md#多壳条件命中的一致版本)逐层保留同样的近对上界。

说明同时对多个特殊层分格时的常数。对每个有 $p\in\{q,2q\}$ 枚附加标签的层，按[同迹分格 (2)](../hole/carrier.md#额外质量的矩)，取整数 $P=\lceil(Cp)^{20}\rceil$ 为分格基数。最上层取边长 $s_0$ 为包住所需盒的最小 $P$ 幂，$s_0\le C P r_i$。在边长 $s>1$ 的一格中，令 $\mu$ 为选定迹在格与所需盒交集上的总份额。则
$$
       \mu^p\le (200p^2)^p\sum_{\rm 子格}\mu_{\rm 子格}^p+2H .
$$
$H$ 只计该格内相距至少 $s/P$ 的有序 $p$ 元组。理由是若没有质量超过 $\mu/(200p^2)$ 的子格，独立抽点时近对概率由每点至多 $27$ 个相邻子格控制。最底层允许重合。逐层展开，令 $s=s_0P^{-e}$，要求全部 $p$ 点同格的体积因子至多 $C^p(s/r_i)^{3(p-1)}$。与上段的近对放大相乘，连同展开系数至多为
$$
       (C P)^{C p}\left[(200p^2)^p P^{3-p/2}\right]^e .
$$
取 $C$ 充分大，该比值对 $p\ge12$ 至多 $1/2$。不同特殊层可直接将这些非负分格式相乘，每层单独支付体积比例和近对因子。故分格常数每个特殊层至多 $(Cp)^{C p}$。非主项和读数误差对固定 $m,q$ 先作相同的几何求和，仍是小阶。这证明 (4)。

## 负因子的代价与大层的截断

将 (3) 中每个 $1-4tY$ 换成正部。当原因子为负时，负部至多 $(4t|Y|)^q$。其余因子的绝对值及正部均至多 $1+4t|Y|$。逐个因子望远镜，按 (4) 展开求和，保留 $T=\varnothing$ 项得
$$
 \int\prod_{j=1}^m(1-4t Y_{j,\varnothing})_+\,d\nu_\varnothing
 \le e^{-c_1 m t}+(Cq)^{Cq}m t^q(1+C t)^m+o(1)                    \tag{5}
$$
对 $0<t\le1/(2C_1)$ 成立。$C$ 与 $q,m$ 无关。另由 (4) 第一行，固定 $p=12$，有
$$
 \begin{aligned}
 \int\prod_{j=1}^m(1+tN_j^p)\,d\nu_\varnothing
                         &\le (1+C_p t)^m+o(1),\\
 \nu_\varnothing(\max_j N_j>m^{1/(2p)})
                         &\le (C q)^{C q} m^{1-q/(2p)}+o(1).
 \end{aligned}                                                     \tag{6}
$$
这两行分别用多层固定阶矩和单层高矩。

取固定小常数 $\gamma>0$，令 $t=m^{-1+\gamma}$，$q$ 为不小于 $m^\gamma$ 的最小偶数，$m$ 取充分大。此处仍先固定 $m$ 再取几何极限。若 $C\gamma<1/(8p)$ 且 $\gamma<1/4$，则 (5) 第二项及 (6) 第二行的主项都至多 $e^{-c m^\gamma\log m}$，由取对数即得。以下丢去 $\max_j N_j>m^{1/(2p)}$ 的事件。于是 $tN_j^p\le1$、$4t|Y_{j,\varnothing}|\le 1/2$，由 (5)、(6) 有
$$
 \nu_\varnothing\left(\sum_j N_j^p>K m\ \text{或}\quad
                         \sum_j N_j^2< c_2 m\right)
                    \le C' e^{-c' m^\gamma}+o(1) .                 \tag{7}
$$
具体地保留事件上第一行乘积至少为 $\exp(\tfrac12 t\sum N_j^p)$，(5) 左侧的乘积至少为 $\exp(-8t\sum N_j^2)$。取固定 $K>2C_p+2$、$c_2<c_1/16$ 即可，包括刚才丢去的事件。全程没有把不同层读数视为独立变量。

在 (7) 的补集，对任意 $\theta_0>0$ 令 $J=\{j:N_j\ge\theta_0\}$，由 Hölder，
$$
          c_2 m\le \theta_0^2 m+(Km)^{2/p}|J|^{1-2/p}.
$$
先固定 $\theta_0^2<c_2/2$，则 $|J|\ge \xi m$，其中 $\xi>0$ 与 $m$ 无关。故 (1) 的事件在上述极限中概率至多为 (7) 的上界，取 $\theta=c_h\theta_0$。

在 (2) 中将整条根迹换成两根前缀，所添误差仍是 $o(1)$。若两个探针盒内有差异，则有从探针盒到截断壳的额外段，按[首次截断的切口估计](../hole/trial.md#选择试验次数)给出负幂小阶，除以 $\mathbb E_* f$ 后仍趋零。最后减小 $c$，使 $C'e^{-c'm^\gamma}<\tfrac12 e^{-c m^\gamma}$ 对充分大的 $m$ 成立。若 (1) 对任何有限 $d$ 均失败，可令最小间距、最小半径、$n$ 同时趋于无穷，违反 (7)。若 (2) 不成立，还可令误差常数趋于无穷，则违反 (2) 的列必有 $\mathbb E_*f\cdot(\log r_1)^D\to\infty$，同样矛盾。

## 不分离的权重列

在 (1) 的外端条件下，令 $p_{n,r}$ 是支在半径 $1\le r\le n$ 的全部下降纪录上的任意确定性概率权。若 $\max_r p_{n,r}\to0$，则
$$
 \limsup_{n\to\infty}\limsup_{\rm box}
    \mathbb P_*\left\{\sum_r p_{n,r}\,
        \mathbf1_{\{\sum_{x\in a+(Q_{3r}\setminus Q_{\lceil r/2\rceil-1})}
                          L_\lambda(x)\ge\theta X_r\}}
                     <\xi/2\right\}=0 .                            \tag{8}
$$
确实先固定 $m$ 独立抽取 $m$ 个半径。由最大点权趋零，任意两次抽到的半径比落在任一固定紧区间的概率趋零，抽到有界半径或距外端有界倍率的概率也趋零。由 (1) 的一致上界，抽中不足 $\xi m$ 个成功壳的概率上极限至多 $e^{-c m^\gamma}$。而在 (8) 的事件上抽到这么少成功壳的条件概率至少一半，由一次 Markov 不等式即可。再送 $m$ 至无穷得到 (8)。

(8) 允许每个指标都取相邻二进倍率，同时要求的是固定正比例。它按触面份额偏置选根，单独不能排除很少的点承担了大部分容量。
