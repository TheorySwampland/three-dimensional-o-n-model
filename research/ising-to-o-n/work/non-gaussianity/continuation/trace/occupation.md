# 非主方向的次数只有两个尺度

**研究推导，待复核。** 采用[双层极点](../planes/pressure.md#假设与尺度)的假设。固定 $N=3,4$，三维方窗满足二点平方尾条件，$\eta=d^{1/4}\to0$。仍用该页的 $Y,M,v,K,W,U,D,F$，其中 $W$ 是两层的内积，$U=M\cdot M'$，$M=\sum v_iY_i$。取定 $F$ 收敛的子列，可再取子列使非主特征值 $\ell_{j,R}\to l_j$ 在 $\ell^2(j\ge2)$ 成立，以及[矩阵极限及磁化](../modes/rank.md#结论)成立。设
$$
  \tau=\eta^2,\qquad P=I-vv^{\mathsf T},\qquad
  T=\tau\sum_i Y_i{Y'_i}^{\mathsf T},\quad V=\eta M,\quad V'=\eta M' .
$$
矩阵测度用未归一化单位 $(\eta/D)^N e^W$。下文也用 $T,V$ 表示极限变量。在联合极限 $\mu=\mu_*+\rho$ 上，
$$
     S=\operatorname{tr}T,\qquad H=S-|V|^2\ge0 .
$$
主项为 $T=uu^{\mathsf T},V=u$，$u$ 上的密度为 $(2\pi)^{-N/2}F(|u|^2)$。额外正测度 $\rho$ 集中在 $H>0$。确实由 $T-VV^{\mathsf T}\succeq0$，$H=0$ 必有秩至多一，而[额外质量的秩](../planes/pressure.md#额外质量的秩)排除了此事。$\mu$ 下 $S>0$ 几乎处处。

## 正次数测度

在每个窗的 $\{(n,m):0\le m\le n\}$ 上放未归一质量
$$
 \gamma_R(n,m)=(\eta/D)^N
         \frac{\mathbb E[U^{n-m}(W-U)^m]}{(n-m)!\,m!}.             \tag{1}
$$
虽然 $W-U$ 可为负，(1) 的每一项都非负。把 $Y$ 拼成空间乘颜色的实向量，$G_n=\mathbb E[Y^{\otimes n}]$。分子恰为对 $G_n$ 的前 $n-m$ 个空间槽施加 $vv^{\mathsf T}$、后 $m$ 个施加 $P$ 后的范数平方，颜色槽保持恒等。故 $m$ 是非主空间方向的次数，$n$ 是总次数。奇数 $n$ 没有质量。$\sum\gamma_R=(\eta/D)^N\mathbb E e^W$，且归一化后的 $n$ 与[交替圈](blocks.md#交替圈)的总次数同律。这里没有把非主方向圈在实空间里逐条标出。

定义整数随机变量 $B$，其母函数为
$$
     \mathbb E z^B
      =\prod_{j\ge2}\left(\frac{1-l_j^2}{1-z^2 l_j^2}\right)^{N/2}.
                                                                    \tag{2}
$$
这是独立的负二项变量之和乘二。次谱隙和平方尾保证总均值有限，并有某个大于一的收敛半径。记 $\overline{\mathbb N}_0$ 为非负整数加一点 $\infty$ 的紧化。

**结论。** 把 (1) 推到 $(\tau n,\tau m,m)\in[0,\infty)^2\times\overline{\mathbb N}_0$，则
$$
 \boxed{\quad
  \gamma_R\ \Longrightarrow\
    \int \operatorname{Law}(S,0,B)\,d\mu_*
        +\int \delta_{(S,H,\infty)}\,d\rho .
 \quad}                                                          \tag{3}
$$
第一项中先固定 $S$，$B$ 独立抽取。特别地，
$$
  \lim_{\epsilon\downarrow0}\lim_{J\to\infty}\limsup_R
                   \gamma_R\{J<m\le\epsilon n\}=0 .               \tag{4}
$$
这也说明，若存在额外质量，它只能来自非主次数占总次数的正比例。即使每个固定非主方向的贡献都消失，也不能把 $m$ 作为有界次数处理。

## 两个尺度的证明

第一步，$(\tau n,\tau m)$ 在 (1) 下的极限就是 $\mu$ 下 $(S,H)$ 的律。对 $a,b$ 在零附近，两变量母函数为
$$
 \int \exp\left\{
       \frac{e^{\tau a}-1}{\tau}\operatorname{tr} T+
       \frac{e^{\tau(a+b)}-e^{\tau a}}{\tau}
            (\operatorname{tr}T-V\cdot V')\right\}\,d\mu_R .
$$
这里 $\mu_R$ 为实际的未归一双层测度。指数的一致可积性也可不使用 $V$ 的指数矩。将指数乘二并还原 $e^W$，所用空间耦合矩阵在 $v$ 和 $v^\perp$ 上的系数分别为 $2e^{\tau a}-1$ 和 $2e^{\tau(a+b)}-1$。在小固定邻域两者均介于零和 $1+c\tau$，故由 (1) 非负性及[略超极点上界](../planes/pressure.md#矩阵极限)得有界积分。由 $V'=V$ 的联合极限及母函数唯一性即得第一步。

第二步，计算 $m$ 保持有限的部分。对固定 $0<z<1,\ a\ge0$ 有
$$
 \sum_{n,m}\gamma_R(n,m)e^{-a\tau n}z^m=
 \frac{\eta^N\mathbb E e^U}{D^N}\,
 \mathbb E_{U}\exp\left\{(e^{-a\tau}-1)U+
                         z e^{-a\tau}(W-U)\right\},              \tag{5}
$$
$\mathbb E_U$ 为按 $e^U$ 归一的律。由[主模辅助场与非主涨落](../../../dimer-hit/transverse.md#余模式的实场逼近)及[极点稿主项](../planes/pressure.md#矩阵极限)，
$$
   \eta^N\mathbb E e^U\to\mu_*(1),\qquad
   (\tau U,W-U)\Longrightarrow
       \left(|u|^2,\ \mathcal R=\sum_{j\ge2}l_j G_j\cdot G'_j\right).
$$
这里 $u$ 用 $\mu_*$ 的归一化律，所有 $G_j,G'_j$ 是独立标准 $N$ 维高斯且独立于 $u$。取 $p>1$ 使 $pz<1$，将 (5) 的指数乘 $p$ 并还原 $e^U$，空间系数为 $1+p(e^{-a\tau}-1)$ 及 $pz e^{-a\tau}$，最终都在 $[0,1]$。由 (1)，该 $p$ 阶矩至多 $\mathbb E e^W/\mathbb E e^U=O(1)$。因此 (5) 趋于
$$
                \mu_*(e^{-aS})\,\mathbb E z^B ,
$$
因为 $\mathbb E e^{z\mathcal R}=\prod_{j\ge2}(1-z^2l_j^2)^{-N/2}$，而 $D^N\to\prod_{j\ge2}(1-l_j^2)^{-N/2}$。

对任意联合弱极限，按 $z^\infty=0$，(5) 已由幂级数和 Laplace 变换唯一性精确识别它在所有有限 $m$ 处的质量，此时 $\tau m$ 的极限为零。该部分总质量恰等于第一步中 $H=0$ 的全部质量，余下即得 (3)。以闭集 $m\ge J,\ \tau m\le\epsilon\tau n$ 取上极限，先令 $J\to\infty$ 再令 $\epsilon\downarrow0$，由 $\rho(H=0)=0$ 得 (4)。

## 逐个总次数都有纯主模质量

还可去掉对 $n$ 的平均，保留下述一侧界。记 $\mathbb P_R$ 为 $\gamma_R$ 归一化所得概率。对每个固定 $A>0$，存在 $c_A>0$，对所有充分大窗口和所有 $0\le n\le A/\tau$ 的偶数，
$$
                \mathbb P_R(m=0\mid n)\ge c_A .                  \tag{6}
$$
事实上，写 $n=2q$ 和 $a_q=(N/2)_q/q!$，其中 $(N/2)_q$ 是上升阶乘。由[点积比较 (1)–(2)](../../../dimer-hit/vector.md#任意阶点积比较)的逐阶证明，先换一层高斯，再换第二层，得到
$$
   \frac{\mathbb E W^{2q}}{(2q)!}
       \le [z^{2q}]\prod_{j\ge1}(1-z^2\ell_{j,R}^2)^{-N/2}
       \le a_q D^N.
$$
末步因为主模系数 $a_q$ 不减，余下各项非负且在 $z=1$ 处求和为 $D^N$。

另一方面，由各向同性把 $M$ 各阶矩与标准高斯向量比较，
$$
  \frac{\mathbb E U^{2q}}{(2q)!}
      =a_q b_q^2,\qquad b_q=\frac{\mathbb E (M^1)^{2q}}{(2q-1)!!}.
$$
确实 $M$ 的 $2q$ 阶矩张量等于标准高斯对应张量乘 $b_q$，再取平方范数即可。单轴乘积可写成
$\mathbb E e^{tM^1}=e^{p_0 t^2/2}\prod_{i\ge1}(1+p_i t^2/2)$，其中 $\sum_{i\ge0}p_i=1$，$\sum_{i\ge1}p_i^2=\eta^4$，参见[单轴零点](../../../continuity/cone-source.md#实铁磁图)及[乘积单位](../../../dimer-hit/transport.md#补偿线性源)。允许的高斯项也可由无原子质量表示。因此 $b_q$ 是 $q$ 次独立抽样不重复命中任一正编号原子的概率，随 $q$ 不增。

把抽样次数换成均值 $2q$ 的 Poisson 变量 $J$。则
$$
   b_q+\Pr(J<q)\ \ge\ \mathbb E b_J
     =\prod_{i\ge1}(1+2qp_i)e^{-2qp_i}
     \ge e^{-2q^2\eta^4}\ge e^{-A^2/2}.
$$
对充分大的 $q$，左边第二项至多为最后常数的一半。其余有限个 $q$ 用并集界 $b_q\ge 1-\binom q2\eta^4$。故比值 $b_q^2/D^N$ 有正底，证得 (6)。

同样的抽样还给出更精确的系数渐近式。
$$
         b_q^2= F(2q\tau)+o(1)
           \quad \text{在 }0\le2q\tau\le A\text{ 上一致}.           \tag{7}
$$
令 $J$ 改为均值 $q$ 的 Poisson 变量。用同一列样本耦合，两个次数的不碰撞概率相差至多
$\eta^4\mathbb E|\binom J2-\binom q2|\lesssim \eta^4(q^{3/2}+q)$，在所示范围趋零。另一方面 $\mathbb E b_J=e^{-q}\mathbb E e^{\sqrt{2q}M^1}$，正是[大场剖面](../planes/pressure.md#假设与尺度)的读数，平方即给结论。实轴上的收敛在紧段一致，也可用各窗的剖面随半径单调而极限连续得到。

## 余迹等价于一个条件方差问题

空表置 $m/n=0$。对固定剖面 $F$，有
$$
 \boxed{\quad
  \frac{\eta^N}{D^N}\mathbb E e^W\ \longrightarrow\ \mu_*(1)
   \quad\Longleftrightarrow\quad
  \mathbb E_R\left[\operatorname{Var}_R(m/n\mid n)\right]\to0 .
 \quad}                                                           \tag{8}
$$
确实，在 $n\le A/\tau$ 时，由 (6) 对独立抽取的两份条件样本使用差平方公式，
$$
       \operatorname{Var}_R(m/n\mid n)
                \ge c_A\,\mathbb E_R[(m/n)^2\mid n] .
$$
较大的次数由 $\tau n$ 紧性去掉。由 (3) 及 $S>0$，$m/n$ 的每个子列极限正是相应归一化联合极限下的 $H/S$。故 (8) 两边都等价于排除额外质量。这里可从方差小推出均值小，是因为在每个相关总次数下都有一块实在的质量恰位于零。

## 检验多项式在一附近的复零点

对偶数 $n>0$ 定义
$$
   Q_{n,R}(z)=
     \frac{\mathbb E[(U+z(W-U))^n]}{\mathbb E W^n},\qquad
   r_{n,R}=\inf\{|z-1|:Q_{n,R}(z)=0\}.
$$
分子指对括号的 $n$ 次幂取期望。无根取 $+\infty$，空表也约定 $n r_{n,R}=+\infty$。$Q_{n,R}$ 是 $m$ 给定 $n$ 的概率母函数，系数只用原单层 $n$ 阶磁矩张量的投影范数平方。下列条件也与 (8) 左边等价：
$$
               n r_{n,R}\longrightarrow+\infty
                     \quad\text{于总次数律的概率}.                 \tag{9}
$$
这不是单轴 Lee–Yang 根，变量 $z$ 作用在两个空间子空间之间的相对权重上。

若精确压力成立，则 $\mathbb E_R(m/n)\to0$。固定 $C>0$，$|z-1|\le C/n$ 时
$$
 |Q_{n,R}(z)-1|\le C e^C\,\mathbb E_R[m/n\mid n]
$$
由 $z^m-1$ 提取 $z-1$ 即得，所以 (9) 成立。

反之，对固定 $L>0$，若 $n\ge 2L$ 且 $nr_{n,R}>2L$，则
$Q_{n,R}(e^{w/n})$ 在 $|w|<L$ 无零点，因为 $|e^{w/n}-1|\le2L/n$。取原点为零的对数 $f(w)$，有 $\operatorname{Re}f(w)\le L$，这是 $0\le m/n\le1$ 的直接结果。对 $L-f$ 的实部在任意半径 $u<L$ 的圆周作 Fourier 展开，非负性使二阶 Fourier 系数的模不超过平均值 $L$，故 $|f''(0)|\le4L/u^2$。令 $u\uparrow L$ 得
$$
            \operatorname{Var}_R(m/n\mid n)\le 4/L .
$$
因 $n\to\infty$ 于概率，由 (9) 再送 $L\to\infty$ 即得 (8)。

还有只用**次数计数测度**的等价形式。对每个 $0<a<A<\infty$ 及 $C>0$ 要求
$$
     \tau\,\#\{n\text{ 正偶数}:a\le\tau n\le A,\ n r_{n,R}\le C\}
                 \ \longrightarrow\ 0 .                           \tag{10}
$$
由 (6) 的证明，区间内的每个偶数的真实总次数概率与 $\tau$ 可比，因 $a_{n/2}\asymp n^{N/2-1}$ 且 $\mathbb E e^W\asymp\eta^{-N}$。区间外由 $\tau n$ 的各极限在零无原子且紧来处理。因此 (10) 与 (9) 等价。它允许有零点靠近一的异常次数，只要求这类次数的比例趋零。

**局限。** (3) 无条件消去中间次数，但仍允许 $m$ 占 $n$ 的正比例。需要排除 (10) 中正比例次数的复根靠近一。因多项式系数非负直接可得的无根扇形只有角宽 $O(1/n)$，并未证明 (9)。即使 (8) 闭合，仍需独立的原图压力估计才能反驳单层高斯假设。

## 总次数只取两倍平方数也足够

可以将 (10) 中的全部总次数换成间距越来越大的确定序列。令 $n_j=2j^2$，$j=1,2,\ldots$。与精确压力等价的条件是对每个 $0<a<A<\infty,\ C>0$ 都有
$$
       \boxed{\quad
       \eta\,\#\{j:a\le\tau n_j\le A,\ n_j r_{n_j,R}\le C\}
               \longrightarrow0 .
       \quad}                                                      \tag{11}
$$
因而一个固定正尺度区间只须检验 $O(1/\eta)$ 个多项式，原来有 $O(1/\eta^2)$ 个。这一步需要总次数之间的比较，单靠一般概率母函数的正系数并不够。

设 $n\ge2$ 为偶数，记
$$
     e_n=\mathbb E_R\left[\frac{m(m-1)}{n(n-1)}\,\middle|\, n\right]
      =\frac{\mathbb E[W^{n-2}(W-U)^2]}{\mathbb E W^n}.
$$
等式由对 $Q_{n,R}$ 二次求导得到，故 $0\le e_n\le1$。与 $\mathbb E_R[(m/n)^2\mid n]$ 的差至多 $1/(n-1)$。由 (6)、(8)–(10) 的证明，对全体偶数检验 (10) 等价于
$\tau\sum_{a\le\tau n\le A} e_n\to0$ 对每个这样的区间成立。同理在平方序列上，(11) 等价于 $\eta\sum_{a\le\tau n_j\le A} e_{n_j}\to0$。这两个等价只需要各自的归一化计数测度有界，因检验的量有界且远离零次数。

若 $l<n<u$ 为偶数，三者均落在放宽的区间 $a/2\le\tau l,\tau u\le2A$ 内且 $u-l\le C_1\sqrt n$，则
$$
            e_n\le C_{a,A,C_1}(e_l+e_u).                           \tag{12}
$$
事实上在非负测度 $(W-U)^2\,d(\nu\otimes\nu)$ 上对 $|W|^{n-2}$ 用 Hölder，分子由两端分子的加权几何平均控制，权按 $n$ 在 $l,u$ 间的位置线性插值。分母在放宽区间上与 $n!\,n^{N/2-1}$ 可比，见 (6) 的证明。对该参考序列取对数，步长二的一阶差在 $[l,u]$ 内的变化至多 $C(u-l)/n$，直接用相邻阶乘之比即可。因此弦与中间值的差至多 $C(u-l)^2/n$，指数化并用算术平均代替几何平均即得 (12)。

以相邻两倍平方数夹住各偶数，(12) 求和后给
$$
   \tau\sum_{a\le\tau n\le A} e_n
      \le C_{a,A}\eta\sum_{a/2\le\tau n_j\le2A}e_{n_j}
$$
对充分大窗口成立，因为每段长度 $O(1/\eta)$。反向，对每个 $n_j$ 分别在 $(n_{j-1},n_j)$ 和 $(n_j,n_{j+1})$ 各任选一个偶数作端点，在 (12) 中取平均。两段各有 $\asymp 1/\eta$ 个偶数，且求和时覆盖次数至多二。得到
$$
     \eta\sum_{a\le\tau n_j\le A}e_{n_j}
        \le C_{a,A}\tau\sum_{a/2\le\tau n\le2A} e_n .
$$
这就证明了 (11)。不需要逐个固定 $j$ 的收敛，也不能将这里的平方序列稀释为几何序列而保持上述弦误差有界。
