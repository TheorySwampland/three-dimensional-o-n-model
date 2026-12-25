# 从周期转移选出自由磁场的低能向量

**研究推导，待复核。** 取三维近邻零场铁磁 XY 在自由磁化率端点 $\beta_\chi$ 的全格自由态 $\mu$，不识别两个临界参数。以 $p$ 表无限体积每点对数配分函数，记
$$
   \Pi_n=\log Z(n,n,n)-p n^3
$$
为三轴都取周期时的立方体余项。目标是在周期横截面的真实转移上逼近自由态的磁词。周期平移不变向量的标度极限是否等于自由极限可以暂时搁置。

## 整个三维块的比较

取偶数 $n=2r\ge8$，$\nu_n$ 为周期立方体 Gibbs 律。对任意边长 $r$ 的整格立方体 $Q$，
$$
             D(\mu_Q\Vert(\nu_n)_Q)\le14\Pi_n .                         \tag{1}
$$
这里 $Q$ 包含三维体内**所有**经典自旋。$\Pi_n$ 有限即有此式，无需跨尺度一致有界。

证明采用[条带的四指标重排](../../ising-ii/thermal.md#周期条带分解)，把可见变量改为全体自旋。取边长 $L=kn$ 的大周期立方体，令
$$
       \Psi(s)=Z_L^{-1/2}
           \exp\!\left(\frac{\beta}{2}\sum_{ij}s_i\cdot s_j\right)
$$
为整份经典律的平方根。沿任一坐标切时，每条跨口边作 $\beta/2$ 的实 Gram 分解，层中全部自旋 $u$ 留作矩阵乘积的物理指标。以 $A_u$ 表一层的实对称矩阵，省略归一因子。两份同层自旋相等后相乘，$E=\int A_u\otimes A_u\,du$ 的非零谱就是通常 $\beta$ 的层转移谱。这里所有跨口边的两份 $\beta/2$ 合为 $\beta$，层内边也有同一性质。

在周期方向读 $k$ 个宽 $r$ 的条带，均留宽 $r$ 的空隙。由所引条带公式 (4)，约化态相对 $k$ 份参考态乘积的夹心二阶相对熵至多
$$
         2k\log\operatorname{Tr}(E/\|E\|)^n .
$$
每份参考态在所切方向取周期 $2r$，其它方向不变，再在其中读该条带。取对角测量得到真实经典律的同一二阶界。也可全程先用有限单点分割，再细化到连续自旋。固定有限几何上核与正配分函数收敛，相对熵用下半连续性，右端热迹用 Hilbert–Schmidt 收敛。

横截面为 $b,c$，$b,c\ge n$ 时，Schatten 范数单调性沿三轴分别使用给出
$$
  \log\operatorname{Tr}(E/\|E\|)^n
   \le \log Z(n,b,c)-pnbc
   \le \frac{bc}{n^2}\Pi_n .                                            \tag{2}
$$
第一步用了 $\log\|E\|\ge pbc$，可先令纵长趋于无穷，再放大两横长。三次切分的横截面依次为 $L,L$，$n,L$，$n,n$，每步在对应乘积态上操作，各步总二阶代价至多 $2k^3\Pi_n$。各态都限制到最后 $k^3$ 个小立方体的并。用
$$
 D(P\Vert R)\le 2D(P\Vert S)+D_2(S\Vert R)
$$
两次，总相对熵至多 $(4+2+1)2k^3\Pi_n$。相对乘积态的熵支配各边缘相对熵之和。平移不变性给出任一小立方体的界。最后令 $k\to\infty$，用[平移不变态分类](../../continuity/state.md)下周期律对自由态的固定窗口收敛和下半连续性得 (1)。这里也可选任意同一周期逼近得到的局部极限。

## 有界读数的选择定理

格距 $a\downarrow0$ 时允许只沿给定子列。取一列偶数 $n$，假设
$$
              an\longrightarrow\infty,\qquad
              \Pi_n/(an)\longrightarrow0 .                             \tag{3}
$$
取空间 $n\times n$ 周期的时间转移 $A=K/\|K\|$，$H_a=-a^{-1}\log A$。若 $F$ 是时间 $[0,l]$ 内的有界自旋读数，记 $K_l(F)$ 为在 $A^l$ 的路径积分中插入 $F$ 所得的算子，故
$$
       |K_l(F)(u,v)|\le \|F\|_\infty A^l(u,v).
$$
特别地 $\|K_l(F)\|\le\|F\|_\infty$。这里端面变量也是路径的一部分。

设 $F_{i,a}$ 是可数多组读数，模至多一，第 $i$ 组在固定的有界物理窗口内，时间 $[0,l_{i,a}]$。对每个 $i$，取间隔 $q_{i,a}>l_{i,a}$，$a q_{i,a}$ 有固定正的上下界。若 $\tau_t$ 表轴向平移，假设
$$
 \lim_{M\to\infty}\limsup_{a\downarrow0}
 \mu\left|\frac1M\sum_{j=0}^{M-1}F_{i,a}\circ\tau_{jq_{i,a}}-f_i\right|^2=0 ,
 \qquad |f_i|\le1 .                                                     \tag{4}
$$
则存在周期整面上的**单个正单位向量** $w_a$，满足
$$
 \begin{aligned}
 &\|{\bf1}_{(\epsilon,\infty)}(H_a)w_a\|\longrightarrow0
             &&\text{对每个 }\epsilon>0,\\
 &\langle w_a,K_{l_{i,a}}(F_{i,a})w_a\rangle\longrightarrow f_i
             &&\text{对每个 }i .                                       \tag{5}
 \end{aligned}
$$
允许将 $w_a$ 改为支在 $H_a\le\epsilon_a$ 的单位向量，$\epsilon_a\downarrow0$ 足够慢。这时不要求逐点非负。

**证明。** 固定有限个读数和 $M$。设 $G_i$ 为 (4) 内的时间均值，取
$$
         B=\sum_i c_i|G_i-f_i|^2,\qquad
              c_i>0,\quad\sum_i c_i=1/4 .
$$
于是 $0\le B\le1$。把 $B$ 放在长 $\ell=O(1/a)$ 步的单元的中段，左右各留至少 $\ell/4$ 步空白。可令 $\ell$ 为四的倍数且 $a\ell$ 有正下界。置 $X=K_\ell(e^{-B})$，$m=\lfloor r/\ell\rfloor$。在 $Q$ 内按时间连续摆放 $m$ 份。由 (1) 的相对熵变分式，
$$
 \frac{\operatorname{Tr}(X^m A^{n-m\ell})}{\operatorname{Tr}A^n}
   =\nu_n\!\left(e^{-\sum_{j<m}B\circ\tau_{j\ell}}\right)
   \ge e^{-14\Pi_n-m\mu B}.
$$
另一方面，$\operatorname{Tr} A^n\ge1$，且
$\log\operatorname{Tr} A^{n-m\ell}\le 4\Pi_{n/2}$。
为避免在相邻尺度另作假设，可将剩余段换成长度 $n$，具体如下。先取时间周期 $2n$、横截面 $n,n$，在其中放置同样的 $m$ 份。对三维小块 (1) 的证明改用时间条带长 $n$、间隙 $n$，两条空间轴仍各取长 $r$、间隙 $r$。从周期边长 $L$ 为 $2n$ 的倍数的立方体出发，最后小块数为 $L^3/(2n^3)$。由 (2) 和时间、横向的同一单调性，每步总二阶代价至多小块数的 $4\Pi_n$ 倍，故 (1) 右端改为 $28\Pi_n$ 足够。这时 $\operatorname{Tr} A^{2n-m\ell}\le e^{\Pi_n}$，从而
$$
               1\ge\|X\|\ge
                   \exp(-29\Pi_n/m-\mu B).                             \tag{6}
$$
选择非负单位向量 $u,v$ 使 $\langle u,Xv\rangle\ge1-\delta$，$\delta$ 比 (6) 所给的范数亏损稍大即可，因 $X$ 有非负核。由 $X\le A^\ell$ 的逐点比较，
$$
     \langle u,A^\ell v\rangle\ge1-\delta,\qquad
     \langle u,K_\ell(1-e^{-B})v\rangle\le\delta .
$$
因此 $\|u-v\|\le C\sqrt\delta$，且对 $0\le j\le\ell$ 有
$\|(1-A^j)u\|+\|(1-A^j)v\|\le C\sqrt\delta$。这直接由
$\|u-A^\ell v\|^2\le2\delta$ 和
$1-\|A^\ell v\|^2\le2\delta$ 及对称式得到。又因 $B\le 2(1-e^{-B})$，用 $u,v$ 作端面权的路径测度下，$G_i$ 与 $f_i$ 之差的积分绝对值至多 $(2\delta/c_i)^{1/2}$。把每次读数两端的空时间步去掉并以 $v$ 同时作两端，只付 $O(\sqrt\delta)$。遂得
$$
    |\langle v,K_{l_{i,a}}(F_{i,a})v\rangle-f_i|
        \le C(1+c_i^{-1/2})\sqrt\delta,\qquad
    \|{\bf1}_{(\epsilon,\infty)}(H_a)v\|^2
        \le\frac{2\delta}{1-e^{-2\epsilon a\ell}} .
$$
对给定有限表先以 (4) 选 $M$，再用 (3) 使 $\Pi_n/m$ 趋零，最后对精度和表长取对角列。可始终取 $a\ell\ge1$。这证明 (5)，并说明单个向量无需附加平移标号。

## 两种极限的次序

* 若能任取大周期，$\Pi_n=o(n)$ 已足以为每个固定 $a$ 找到 (3) 的大 $n$。此时只得到 (5)，不能据此调用要求固定几何比例的[条带传播](../energy/slab.md)。
* 若需要先固定每个物理周期 $K=an$，再令格距趋零，充分条件是有 $K_j\to\infty$ 和各自的任意细格距，使 $\Pi_n\le\eta_j K_j$，$\eta_j\downarrow0$。可令 $an\to K_j$，并要求 $n$ 是由该几何指定的固定整数的倍数。选好 $K_j$ 后才取该几何传播估计所需的细格距，最后对角。(2) 的单调性允许把周期向上取整到该倍数，代价因子趋一。若有[二进平均有界](../entropy/mean.md)及全格距磁场收敛，可对每一 $K_j$ 取余项有界的任意大二进 $n$ 和 $a=K_j/n$。给定一条稀疏磁子列时，平均有界本身不保证这些尺度落在该子列上。

(5) 提供的是选中向量上的有界磁读数。它既不声称整个周期 Gibbs 态有同样的极限，也没有把真自由态的量子熵估计改写成该向量上的熵估计。
