# 任意分量的两组涂抹磁词

在[两辅助自旋](ghost.md)的模型及记号下，取两组一共 $p+q$ 条标签。第 $i$ 条腿是
$$
 X_i=\sum_x u_{i,x}\cdot s_x,\qquad u_{i,x}\in\mathbb R^N,\qquad
 h_i(x)=|u_{i,x}|,\qquad \sigma_i^2=G_{h_i h_i}.
$$
各组有自己的腿集 $A,B$，$|A|=p,|B|=q$。假定无零腿并置
$$
 \delta=\max_{i\in A,j\in B}
    \frac{G_{h_i h_j}}{\sigma_i\sigma_j},\qquad
 F=\prod_{i\in A}X_i,\quad H=\prod_{i\in B}X_i .
$$

**结论。** 取 $2\le N<\infty$，有限铁磁球面图的大小、度数、耦合以及各腿支撑都任意。若 $p,q$ 均为奇数，则
$$
 |\operatorname{Cov}(F,H)|\le C_{N,p,q}\,\delta\prod_i\sigma_i.
 \tag{1}
$$
若 $p,q$ 均为正偶数，则
$$
 \boxed{
 |\operatorname{Cov}(F,H)|
 \le C_{N,p,q}\,\delta\,[\log(e/\delta)]^{p+q-4}\prod_i\sigma_i .
 }
 \tag{2}
$$
在 $\delta=0$ 时取连续延拓值零。奇偶不同的协方差为零。结论可传到固定支撑下的局部极限。在有矩收敛的场极限中，分量测试及其模的二点有相同极限时也可直接传递。这里每腿的函数可任意取号及方向。(2) 的证明使用腿间乘积结构。一般不分解的联合核在[奇组界](ghost.md)中允许，但本页没有对其标量部分给出 (2)。

对 $N\le4$，已有[更强的偶组比较](../os/vector/cluster.md)。这里主要用处是任意分量数，尤其 $p=q=2$ 的线性界不损失对数。尚未将一般偶组的 $\delta$ 提高为 $\delta^2$。

## 旋转不变的部分

先将每一腿都除以 $\sigma_i$，下文 $\sigma_i=1$。取 $f=\sum_{i\in A} h_i$、$g=\sum_{j\in B} h_j$，则
$$
 1\le \sigma_f\le p,\qquad 1\le\sigma_g\le q,\qquad
 G_{fg}\le p q\,\delta .
$$
两奇组 (1) 即为[跨组开放链界](ghost.md#按跨组路径条数计数)。两偶组中，分别对两组的所有腿作独立共转的 Haar 平均，记所得函数为 $\bar F,\bar H$。无跨组开放链的配对不变，其余配对在旋转前后均至多为方向全同的配对权，所以同一个界给
$$
 |\mathbb E F H-\mathbb E\bar F\bar H|\le C_{N,p,q}\delta^2 .
 \tag{3}
$$
边缘均值不变。每条腿先按固定基展开为至多 $N$ 个实标量权的单分量读数。依正交群的配对不变量，Haar 平均的每个有限阶张量均为 Kronecker 配对张量的线性组合。系数只须依赖 $N$ 和阶数，即使配对线性相关也可固定一组基，参见[两窗密度比较](../continuity/window.md#配对张量的下界)。实标量权再拆成正负部。因此只须证明 (2) 对两组分别为 $p/2,q/2$ 个点积
$$
 C(a,b)=S_a\cdot S_b,\qquad S_a=\sum_x a_x s_x
$$
的乘积成立，其中每个 $a,b$ 均非负并受原组相应的腿包络控制。

## 小的稠密耦合

把两组点积标签记为 $C_1,\ldots,C_m$，第一组有 $m_1=p/2$ 个，第二组有 $m_2=q/2$ 个，$m=m_1+m_2$。对 $0\le t_\ell\le c$ 施加
$$
 \exp\Big(\sum_{\ell=1}^m t_\ell C_\ell\Big).
$$
这是铁磁扰动，重合顶点的点积只是常数。记归一化后的期望及协方差下标为 $t$。由[半圆插值的零场界](../ising-ii/semicircle.md#逐点停止给出任意向量扰动)，每个 $S_a$ 的单分量为次高斯，参数至多一。用 $|C(a,b)|\le (|S_a|^2+|S_b|^2)/2$ 和 Hölder，对充分小的 $c=c(N,m)>0$ 有
$$
 \mathbb E\exp(4c\sum |C_\ell|)\le C_{N,m}.
$$
非负 $t$ 时分母由 Jensen 及各点积均值非负而至少为一。故所有扰动后的上述各腿二阶矩一致有界。

取所有点积的腿为有限列表。令 $d_t$ 是跨组单分量二点的最大值。由于各腿非负、扰动后仍为铁磁图，[四腿比较](../continuity/cut.md#两个交叉配对)的证明可逐点求和，根号乘积用 Cauchy–Schwarz。亦可直接对非负前两腿用[双重支配的半正定式](rigidity.md#有限图上的双重支配)。因此[两窗比较](../continuity/window.md#两条边的协方差)式 (2) 在这些涂抹点积上仍可用，具体有
$$
 |\operatorname{Cov}_t(C_\ell,C_j)|\le C_{N,m} d_t
       \quad(\ell,j\text{ 分属两组}),
 \qquad
 |\operatorname{Cov}_t(C(a,b),C_\ell)|\le C_{N,m}d_t
       \quad(a,b\text{ 分属两组}) .
 \tag{4}
$$
第二式中 $\ell$ 任意。确实第二式三种四腿配对都含至少一个跨组对，根号和的平方因而为 $O(d_t)$。第一式的两个跨组配对至多 $O(d_t^2)$，内部配对与两个内部二点之积的差至多 $O(d_t)$。以上只需 $d_t$ 有界，不要求已知它很小。

沿线段 $rt$ 从 $r=0$ 积分到一，对每个跨组 $G_{ab}$ 用 (4) 第二式，再取最大值和 Grönwall，得到
$$
 d_t\le C_{N,m}\delta.
 \tag{5}
$$

## 端点取导数

对全部 $m$ 个标签的任一子集 $I$，令 $V_I,W_I$ 分别为这个子集内两组点积的和。写
$$
 B_I(z)=z^{-2}\operatorname{Cov}(e^{z V_I},e^{z W_I}).
$$
零点为可去奇点。小耦合指数矩界给 $|z|\le2c$ 内 $|B_I(z)|\le C_{N,m}$。对实 $0\le z\le c$，以两个参数对数配分函数
$\log\mathbb E e^{x V_I+y W_I}$ 在 $[0,z]^2$ 上积分混合二阶导数，由 (4) 第一式及 (5) 得
$$
 \big|\log\mathbb E e^{z V_I+z W_I}
   -\log\mathbb E e^{z V_I}-\log\mathbb E e^{z W_I}\big|
 \le C_{N,m}\delta z^2 .
$$
故此实区间上 $|B_I(z)|\le C_{N,m}\delta$。

若 $\delta>0$，取 $n=\lceil\log_2(1/\delta)\rceil+m$。在 $[0,c]$ 上 $B_I$ 的 $n$ 次 Taylor 多项式以 $O_{N,m}(2^{-n})$ 的一致误差逼近它，且保留了原点的 $m-2$ 阶导数。逐次用实区间 Markov 多项式不等式，每次求导的一致范数代价至多 $2n^2/c$，所以
$$
 \left|[z^{m-2}] B_I(z)\right|\le C_{N,m}\delta[\log(e/\delta)]^{2m-4}.
$$
若 $\delta=0$，实区间上恒为零。对所有子集以 $(-1)^{m-|I|}$ 交替相加，未使用全部标签的项抵消；总次数是 $m$，故每个保留项恰用每个标签一次，排列数抵消指数阶乘。左侧未取绝对值的系数交替和恰为两组点积乘积的协方差。这证明 (2)。
