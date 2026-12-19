# 用独立热核打开两层钉扎

在三维最近邻铁磁 XY 模型中，考虑[单温平板判据](../large-charge/slab.md)的对齐压强 $d_n$ 及剩余力 $\Pi_n=d_n-d_{n+1}$。这里只使用零角的固定端和零偏移的普通整数流。以下给出两个非负项的精确分解。第一项已经有足够衰减，第二项是不同端点的混合四阶累积量，尚未闭合。

## 两组热核

取有限自由柱 $\{-m,\ldots,n+m\}\times B_R$，$n\ge2,m\ge1$，侧壁自由，$M=|B_R|$。在两内层 $L=\{0\}\times B_R$、$H=\{n\}\times B_R$ 的每个格点分别乘一份热核
$$
 P_t(\theta)=\sum_{q\in\mathbb Z}e^{-t q^2/2}e^{\mathrm i q\theta},
 \qquad P_s(\theta)=\sum_{q\in\mathbb Z}e^{-s q^2/2}e^{\mathrm i q\theta}.
$$
角度均相对于零，用概率 Haar 测度。$t=0$ 是固定到零角，$t=\infty$ 是不施加任何权。记配分函数为 $Z(t,s)$。在普通整数流上，允许两内层的各点有净出量 $q_i$，其余点守恒，权为
$$
 \prod_e I_{k_e}(\beta)\,
 \exp\!\left[-\tfrac t2\sum_{i\in L}q_i^2
             -\tfrac s2\sum_{j\in H}q_j^2\right].
$$
相对于归一化的这个流律记
$$
 C_{ij}=\mathbb E(q_iq_j),\qquad
 U_{ij}=\kappa(q_i,q_i,q_j,q_j)
       =\operatorname{Cov}(q_i^2,q_j^2)-2C_{ij}^2 .
$$
各净量均值为零。令 $\mathcal D=\log[Z(0,0)Z(\infty,\infty)/(Z(0,\infty) Z(\infty,0))]$。有
$$
\boxed{\quad
\mathcal D=\int_0^\infty\!\int_0^\infty
 \sum_{i\in L,j\in H}\left(\tfrac12 C_{ij}^2+\tfrac14 U_{ij}\right)dt\,ds ,
\quad C_{ij}\le0,\quad U_{ij}\ge0.\quad}
\tag{1}
$$

先在正有限 $t,s$ 上说明符号。每份热核可由一条 $k$ 段的独立格路实现为极限，场点接到一个专用的固定零角标签，路上边强 $k/t$ 或 $k/s$。消去角无关因子后，净量 $q$ 的系数为 $[I_q(k/t)/I_0(k/t)]^k\to e^{-t q^2/2}$。这是单边角集中给出的 $I_q(u)/I_0(u)=1-q^2/(2u)+o(u^{-1})$，可在角积分中取 $v=\sqrt u\theta$ 用高斯支配得到。所有以 $q_i$ 为变量的固定次多项式矩由原有限图的 Bessel 级数支配，所以可以直接取极限。

对两份独立的有向流，给定合并后的无向带标号重图，和方向与差方向独立且同为内部平衡的均匀定向。内部各点独立均匀配对，标签处不配对。记 $R_{ij}$ 为和方向的标签净流乘积的条件均值。因各开迹可独立反向，$-R_{ij}$ 正是连通 $i,j$ 两个标签的开迹数的条件均值，故 $2C_{ij}=\mathbb E R_{ij}\le0$。由[整数电流的四阶正性](../continuity/cumulant.md#四阶张量)，
$$
 U_{ij}=\tfrac12\operatorname{Var}R_{ij},\qquad
 \tfrac12 C_{ij}^2+\tfrac14 U_{ij}=\tfrac18\mathbb E R_{ij}^2 .
 \tag{2}
$$
这些是每次格路逼近的等式，右侧的期望取极限即可，无须指定极限中的无限长路。最后用
$\partial_t\partial_s\log Z=\frac14\sum_{i,j}\operatorname{Cov}(q_i^2,q_j^2)$
在矩形内积分，再扩大至第一象限，得到 (1)。有限图角核极限和流权的极限均由绝对收敛保证。

## 均值平方项的尺度

取 $0<\beta\le\beta_m$。对所有 $t,s>0$ 有
$$
 \sum_{i\in L,j\in H}|C_{ij}|\le t_n(R),\qquad
 |C_{ij}|\le C_\beta e^{-(t+s)/2} g(n-2),
 \tag{3}
$$
其中 $t_n(R)$ 是同一自由横截面上长度 $n$、两端固定时的总角曲率，$g(r)=\langle s_0\cdot s_{r e_1}\rangle$ 为全格自由态读数。

第一式因为左边就是两组标签的相对角曲率。在格路逼近上，沿两组格路另给 $L,H$ 层的原顶点分别加无限强的同角度场，按[相位 Rayleigh 单调性](../lee/phase/rayleigh.md)只会增大曲率。此时两侧额外半柱与格路对相对角都没有贡献，剩余恰为 $t_n(R)$。先取场极限再令格路增长。

第二式保留每个标签的响应。把第 $i$ 个热核中心角单独改变，导数的插入可取为
$$
 B_i(\theta)=-P_t'(\theta_i)/P_t(\theta_i).
$$
若 $t\ge1$，则 $|B_i|\le C e^{-t/2}|Y_i|$，其中 $Y_i=\sin\theta_i$。分子用 $|\sin k\theta|\le k|\sin\theta|$，分母由 $P_1$ 的严格正最小值与热核半群给出下界。若 $t<1$，在配分积分中对 $\theta_i$ 分部积分，可改用
$$
 B_i=-\beta\sum_{x\sim i}\sin(\theta_i-\theta_x).
$$
两边使用的 $B$ 可以分别选择。由于 $n\ge2$，两个标签不是相邻点，故分部积分不会作用到另一个插入。两次微分给 $-C_{ij}=\langle B_i B_j\rangle$。

记 $X_i=\cos\theta_i$。固定所有 $X$ 后，$Y$ 的符号服从零场铁磁 Ising，故任意 $|b(X)|\le1$ 满足 $|\langle b(X)Y_uY_v\rangle|\le\langle Y_uY_v\rangle$。热核是角度余弦的函数，以上两个表达均可逐项使用该比较。在格路逼近上由[正场横向比较](../lee/response.md)有 $\langle Y_uY_v\rangle\le G_{\rm 柱}(u,v)/2$。确实放开全部标签场后，新增格路都是只与一个原点相接的自由枝，对原图自由边缘没有影响。送至热核极限，再由全格自由态增边与位置比较，$u,v$ 距 $i,j$ 各至多一格时 $G_{\rm 柱}(u,v)\le g(n-2)$。这证明 (3)。

合并两式并积分，得到
$$
\frac{1}{2M}\int_0^\infty\!\int_0^\infty
  \sum_{i\in L,j\in H}C_{ij}^2\,dt\,ds
 \le C_\beta g(n-2)\frac{t_n(R)}M
 \le C_\beta g(n-2)s_n.
 \tag{4}
$$
这里 $s_n$ 为横向热力学极限，下界由平铺给出的 $s_n\ge t_n(R)/M$。用红外上界和 $s_n\le\beta/n$，右侧是 $O(n^{-2})$。再用[零磁化区刚度](../continuity/onset.md)的 $n s_n\to0$，它实际上是 $o(n^{-2})$。

## 对剩余力的意义

定义
$$
\mathcal U_n=\limsup_{R\to\infty}\limsup_{m\to\infty}
\frac1{4M}\int_0^\infty\!\int_0^\infty
  \sum_{i\in L,j\in H} U_{ij}\,dt\,ds .
$$
取上极限无需假定内部可交换任何极限和积分。固定 $R,n$ 后先让 $m\to\infty$，层间正传递算子的首态投影使 $\mathcal D$ 趋于
$$
\log\frac{K^n(\mathbf0,\mathbf0)}
                {\lambda_0^n\psi_0(\mathbf0)^2}.
$$
具体地，在平稳柱层密度为 $\psi_0^2$，两层联合密度为 $\lambda_0^{-n}\psi_0(x)K^n(x,y)\psi_0(y)$，在 $x=y=\mathbf0$ 取联合与边缘乘积的比即可。再取 $R\to\infty$ 得 $\mathcal D/M\to d_n$。由 (1)、(4)，
$$
 \boxed{\qquad 0\le\mathcal U_n\le d_n
          \le\mathcal U_n+C_\beta g(n-2)s_n.\qquad}
 \tag{5}
$$
故 $\sup_n n^3\Pi_n<\infty$ 等价于 $\sup_n n^2\mathcal U_n<\infty$。确实 $d_n=\sum_{j\ge n}\Pi_j$，且 $\Pi_n$ 非负递减，故一边求和、另一边用 $\Pi_n\le C d_{\lfloor n/2\rfloor}/n$ 即得。这里没有证明所需的累积量上界。由 (2) 可知，剩下的是给定重数后跨两层标签的连接读数的方差，不是全部开迹的方差。

## 两端分散与角曲率的导数

仍取 (1) 的有限柱。写 $W_{ij}=-R_{ij}$，$i\in L,j\in H$，$r_i=\sum_j W_{ij}$、$c_j=\sum_i W_{ij}$，以及
$$
 S(t,s)=\mathbb E\left(\sum_{i\in L}q_i\right)^2
       =-\sum_{i\in L,j\in H}C_{ij}.
$$
下文含 $W$ 的各个二阶矩都先按格路逼近求，再取极限。由四阶张量等式，这些极限存在。直接微分给出矩阵恒等式
$$
 -\partial_s C_{LL}=\tfrac14\mathbb E W W^{\mathsf T},\qquad
 -\partial_t C_{HH}=\tfrac14\mathbb E W^{\mathsf T}W .               \tag{6}
$$
例如第一式左边的 $i,k$ 项为 $\tfrac12\sum_j\operatorname{Cov}(q_iq_k,q_j^2)$。展开时的 $2 C_{ij} C_{kj}$ 正好补上条件二阶读数的均值积。由于总电荷为零，取常数向量得
$$
 -4\partial_s S=\mathbb E\sum_j c_j^2,\qquad
 -4\partial_t S=\mathbb E\sum_i r_i^2 .                               \tag{7}
$$
定义
$$
 N(t,s)=\frac{\min\{\mathbb E\sum_i r_i^2,\mathbb E\sum_j c_j^2\}}
              {\mathbb E\sum_{i,j} W_{ij}^2}\ge1 .
$$
若分母为零，取 $N=\infty$。这个量反映两个方向中较弱的分散。例如 $\mathbb E\sum W_{ij}^2/\mathbb E\sum_i r_i^2$ 可以先按 $r_i^2$ 偏置抽取重图和行，再从该行归一化的 $W_{ij}$ 独立取两个列号，表示两列号相同的概率。这里的端点权是给定重图后开迹数的条件均值。

由 (2)、(7)，(1) 的被积函数为
$$
 \frac1{2N(t,s)}\min\{-\partial_t S,-\partial_s S\}.               \tag{8}
$$
若 $T\ge1$，将 $[0,T]^2$ 上还满足 $S(t,s)\ge\delta S(0,0)$ 的部分记为 $A$，$0<\delta<1$。在 $A$ 以外的正方形内只用 $N\ge1$。固定 $s$ 后，$S$ 关于 $t$ 不增，故低于门槛的那段上 $-\partial_t S$ 的积分至多为 $\delta S(0,0)$。在 $t>T$ 上 (8) 的积分至多为 $\frac12\int_0^\infty S(T,s)\,ds$，$s>T$ 同理。对 $t\ge1$ 有
$$
 S(t,s)\le\sum_{i\in L} C_{ii}\le C M e^{-t/2}.
$$
第一步用同侧非对角元也非正。第二步固定其余所有热核，去掉 $i$ 处热核，剩余配分函数插入 $e^{\mathrm i q\theta_i}$ 的模至多为未插入时的配分函数。各系数非负，分母保留 $q=0$ 一项即可。交换两端亦然。因 $S(0,0)=t_n(R)$，合并得
$$
 \boxed{\quad
 \frac{\mathcal D}M\le \frac{T s_n}2
       \left(\delta+\sup_A N^{-1}\right)+ C(T+1)e^{-T/2} .\quad}     \tag{9}
$$

例如设 $\rho=0$，$x_n=n^2s_n$。在 $x_n$ 的全部充分大二进严格纪录处，对距离 $n/16$ 的柱用 $T=8\log n$、$\delta=(\log n)^{-3}$。若对某个 $\epsilon>0$ 有
$$
 \limsup_{R\to\infty}\limsup_{m\to\infty}\ \sup_A N^{-1}
 \le \frac{C}{(\log n)^2 (\log\log n)^{3+\epsilon}},                 \tag{10}
$$
则 $\sup_n x_n<\infty$。确实 $s_{n/16}\le256s_n$，$x_n\le\beta n$，将 (9) 代入[临界纪录判据](../large-charge/record.md)即可。只需证明平均列号或行号的碰撞上界，且只要求角曲率尚未退到阈值以下的两热核参数。这里未得到 (10)。与[移动一层的碰撞公式](../ising-ii/force.md)相比，(10) 允许慢得多的分散，但必须控制两端均逐点打开时的碰撞。
