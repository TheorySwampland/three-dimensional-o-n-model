# 给定振幅后，符号磁矩对稀疏删点及逐点双向位移的稳定性

**有限图推导，待复核。** 不用 W。给定一根实轴的振幅，在原条件 Ising 图中任意小幅增减各点平方振幅，或者以小概率把每点任意重置，含把它删去。下面给出统一的二阶代价。相比[削弱边强](edge.md)不需要圈表，可以增大边强，允许总扰动的二阶范数比 $R^{3/2}/m_R$ 大很多。

## 有限图结论

任意有限零场铁磁 $O(N)$ 图，$N\ge2$ 固定，顶点最大度 $D$，每点边强之和至多 $J_*$。自旋为单位向量 $s_i$，取实轴 $X$ 的平方 $a_i=(s_i^X)^2$，其余轴暂不读。给定 $a$ 后取符号 $\sigma_i$ 的零场 Ising 图，耦合为 $J_{ij}\sqrt{a_i a_j}$。固定 $2k$ 个非负磁窗，用
$$
      K(a)=\left\langle
           \prod_{\ell=1}^{2k}\sum_i f_{\ell i}\sqrt{a_i}\,\sigma_i
                     \right\rangle_a .
$$
对任意 $a\in[0,1]^V$ 均可用同一公式。各端规范已计入 $f_{\ell i}$。以下 $\|\cdot\|_p$ 在原图的真实振幅律 $\nu$ 上取。给每个点一枚独立作用于自身的随机更新 $x\mapsto Y_i(x)\in[0,1]$，满足
$$
        \sup_{0\le x\le1}\mathbb E|Y_i(x)-x|\le\epsilon_i .
$$
用 $b_i=Y_i(a_i)$。存在仅依赖 $N,D,J_*,k$ 的常数 $C,c>0$，使
$$
 \boxed{\qquad
     \mathbb E|K(b)-K(a)|\le
        C\left(\exp(C\|\epsilon\|_{\ell^2}^2)-1\right)^{1/2}\|K\|_2
                 \qquad(\|\epsilon\|_\infty\le c).
        \qquad}                                                     \tag{1}
$$
特别 $\|\epsilon\|_{\ell^2}\le c$ 时右侧可换成 $C\|\epsilon\|_{\ell^2}\|K\|_2$。这里的更新只改条件图，未向 $\nu$ 施加权重。

* 若 $|b_i-a_i|\le\epsilon_i$ 逐点确定成立，则由 Griffiths 递增性，(1) 左边可先对全部这样的 $b$ 取上确界。可在看到整张振幅以后再选 $b$。
* 若先在点 $i$ 以概率 $\epsilon_i$ 独立选点，选中后任意重置这些点，(1) 左边也可在给定 $a$ 和选中集合后对所有重置同时取上确界。特别包括删掉全部选中点。只删与其相接的若干条边而不减磁端也在同一上下界内。
* 多个有号磁窗乘积的改变量，可用每个窗改为非负包络后的增、减两端的差支配。确实逐项展开，每个磁端单项式均非负递增。

下面先给一个仅用局部性的有号替换引理，再证明单点比较及 (1)。

## 有号的点替换仍给正概率密度

以 $\pi$ 表各点独立的均匀球面先验，$P(s)d\pi(s)$ 是原球面 Gibbs 律。记 $d\pi_i$ 为一处先验。允许给每点一份有号密度 $d_i(s_i)$，满足 $\int d_i\,d\pi_i=0$，$|d_i|\le1$。取实数 $\lambda_i$，对有界函数定义
$$
   (\mathcal U_i F)(s)
        =F(s)+\lambda_i\int d_i(u)F(s^{i=u})\,d\pi_i(u).
$$
这些算子在不同点交换。单个算子未必保非负。对任意 $\Lambda\subseteq V$，记
$$
    Z_\Lambda(s)=
     \frac{(\prod_{i\in\Lambda}\mathcal U_i)^*P(s)}{P(s)}
$$
其中伴随按 $\pi$ 取。只要 $\max|\lambda_i|$ 充分小，就对每个 $\Lambda$ 有
$$
 \boxed{\begin{aligned}
      Z_\Lambda&>0,\qquad
          \mathbb E_P Z_\Lambda=1,\\
      \mathbb E_P Z_\Lambda^2&\le
                             \exp(C\sum_{i\in\Lambda}\lambda_i^2).
 \end{aligned}}                                                     \tag{2}
$$
引理中的常数只需 $D,J_*$。每一步只处理平方范数有限的有限图。不需要关于体积的一致正密度下界。

展开得
$$
       Z_\Lambda=\sum_{S\subseteq\Lambda}\lambda_S g_S,\qquad
       g_S(s)=\prod_{i\in S}d_i(s_i)
            \int\frac{P(s^{S=u})}{P(s)}\,d\pi_S(u).
$$
$\lambda_S=\prod_{i\in S}\lambda_i$，空集项为一。$|g_S|\le B^{|S|}$，可取 $B=e^{2J_*}$。$g_S$ 按 $S$ 的诱导子图的连通分量分解成乘积，因为对不同分量改自旋时没有共同的边作用。写 $g_i=g_{\{i\}}$，则 $\mathbb E_P[g_i\mid s_{V\setminus\{i\}}]=0$，且 $g_i$ 只读本点和相邻点。

记 $N[C]$ 为点集 $C$ 及其所有邻点。对 $i\in\Lambda$，按包含 $i$ 的连通分量分开，
$$
  Z_\Lambda= Z_{\Lambda\setminus\{i\}}
         +\sum_{\substack{i\in C\subseteq\Lambda\\ C\ {\rm 连通}}}
                  \lambda_C g_C Z_{\Lambda\setminus N[C]} .
$$
归纳证明每个比 $Z_\Lambda/Z_{\Lambda\setminus\{i\}}$ 为正且离一不超过 $C_0|\lambda_i|$。事实上对真子集的比已知在 $[1/2,3/2]$ 中，则除以 $Z_{\Lambda\setminus\{i\}}$ 后，末项中的两个 $Z$ 比至多 $2^{(D+1)|C|}$。含 $i$ 的 $m$ 点连通集数至多 $(D+1)^{2m}$，按生成树往返遍历即可。取 $\max|\lambda_j|$ 充分小，级数和至多 $C_0|\lambda_i|\le1/2$，常数与归纳层数无关。

上述和中 $|C|\ge2$ 的项必包含 $i$ 的一个邻点，提出其 $|\lambda_j|$ 再求和。单点项中 $Z_{\Lambda\setminus N[i]}/Z_{\Lambda\setminus\{i\}}$ 与一的差由归纳所得比值逐个相乘，至多 $C\sum_{j\sim i}|\lambda_j|$。故
$$
 \left|\frac{Z_\Lambda}{Z_{\Lambda\setminus\{i\}}}
                          -1-\lambda_i g_i\right|
            \le C|\lambda_i|\sum_{j\sim i,\ j\in\Lambda}|\lambda_j|.
$$
依次删去所有点，取对数就有
$$
          \left|\log Z_\Lambda-\sum_{i\in\Lambda}\lambda_i g_i\right|
                         \le C\sum_{i\in\Lambda}\lambda_i^2 .        \tag{3}
$$
将图作至多 $D+1$ 色的合法点着色。每色内给定其余各点后，$g_i$ 彼此独立、均值为零且一致有界，故相应部分的指数矩由有界变量的高斯界控制。对有限种颜色用 Hölder 即得
$\mathbb E_P\exp(2\sum\lambda_i g_i)\le\exp(C\sum\lambda_i^2)$。与 (3) 合用得 (2)，均值为一来自 $\mathcal U_i1=1$。特别还有任意固定正负次矩界，不需要 $P$ 自身有任何混合性质。

## 单点的比较只用两个固定区间

固定 $i$ 外全部振幅在任意值。写
$$
          u(x)=K(a^{i=x}),\qquad L=u(1)-u(0)\ge0 .
$$
有与图大小无关的
$$
                       \sup_{[0,1]} |u'(x)|\le C_1 L .              \tag{4}
$$
用[固定范围的展开 (9)](quenched.md#有限能量给出的局部符号上界)在单点上即可。具体地，将该点所有边的双曲余弦约去，令 $t_j=\tanh(J_{ij}\sqrt{x a_j})$。分母及分子都按边子集 $S$ 展开。分母在 $[1,2^D]$ 内，只用偶数条相邻边。分子扣去 $u(0)$ 乘分母以后，每项为非负系数乘
$$
                       x^{l/2}\prod_{j\in S}t_j ,
$$
其中 $0\le l\le 2k$ 是本点的磁腿数，$l+|S|$ 为正偶数。无本点磁腿时系数非负来自外图的 Griffiths 协方差，有本点磁腿时只用符号矩非负。每项在 $[0,1]$ 上的值和一阶导数的绝对值均至多该项在 $x=1$ 处的值乘 $C_{D,k}$。这由
$\tanh(b\sqrt x)\le b\sqrt x$、导数至多 $b/(2\sqrt x)$ 和 $\tanh b\ge c_{J_*} b$ 得到，零点按连续延拓。分母的一阶导数也一致有界。商法则给 (4)。

取 $\eta>0$ 充分小，使 $2 C_1\eta<1/2$。对一处先验 $\pi_i$，分别条件于 $a_i\le\eta$ 与 $a_i\ge1-\eta$，记两份平均为 $\mathcal B_-,\mathcal B_+$。两事件概率只依赖 $N,\eta$，均严格正。由 (4)，
$$
     (\mathcal B_+-\mathcal B_-)u\ge L/2 .
$$
故给定 $x$，任何所述更新都有
$$
   |\mathbb E u(Y_i(x))-u(x)|
                \le 2 C_1\epsilon_i
                              (\mathcal B_+-\mathcal B_-)u .         \tag{5}
$$
此式的右边是固定的有号替换，两个区间与其它振幅的数值无关。

## 同时替换

用 $\mathcal T_i$ 表对一个坐标取实际更新的期望。将 (5) 右边的有号测度除以它相对 $\pi_i$ 的密度上界，对正负两个方向分别取 $\lambda_i=\pm C_2\epsilon_i$，使
$$
        \mathcal U_i^- K\le\mathcal T_i K\le\mathcal U_i^+ K .
$$
这只对当前的 $K$ 族成立，不把 $\mathcal U_i^\pm$ 当作点态正算子。先让其它一批点按原目标算子 $\mathcal T_j$ 更新，(5) 仍可逐次应用，因为可固定这些实际更新后的数值。再将已换成 $\mathcal U_j^+$ 的一批点移到原律上作伴随，由 (2) 后者仍是一份正概率。因此沿任意次序逐点比较都有
$$
        \mathbb E_P\prod_i\mathcal U_i^- K
          \le \mathbb E_P\prod_i\mathcal T_i K
          \le \mathbb E_P\prod_i\mathcal U_i^+ K .
$$
两端减 $\mathbb E_P K$ 后的绝对值至多
$\|K\|_2(\exp(C\|\epsilon\|_{\ell^2}^2)-1)^{1/2}$，由 (2) 和 Cauchy 得到。将实际更新分别改成与原值取大、取小，按递增性两份的期望差上控 (1) 左边，这就证明 (1)。两个特别版本同理使用逐坐标最大、最小可能值。

## 一致的高阶矩和磁窗应用

上述结论对 $K^p$ 也成立，$p$ 为正整数。单点比较 (4) 左边改用 $u^p$ 时，因 $u\ge0$ 且不减，
$$
    (u^p)'\le p C_1 u(1)^{p-1}[u(1)-u(0)]
                  \le p C_1 [u(1)^p-u(0)^p] .
$$
故只要原来各阶矩一致有界，$\|\epsilon\|_{\ell^2}\to0$ 时，(1) 左边的差在任意固定有限阶平均范数下也趋零。非负两数的差的 $p$ 次幂不超过它们的 $p$ 次幂之差的绝对值即可。

例如在三维周期端点的通常磁窗上，给出整张单轴振幅后，支在一个边长 $O(R)$ 盒内的任意 $\epsilon_i=o(R^{-3/2})$ 一致位移，或独立选点概率 $o(R^{-3/2})$ 的任意重置，均不改变条件磁矩的极限。这里仅需原磁矩界，**无需 W**。如果把每个相邻边的耦合独立于此表地或看过此表后乘以位于 $[1-\epsilon,1+\epsilon]$ 的数，$\epsilon=o(R^{-3/2})$，也有同样结论。下界用该盒及一层邻点的振幅同时改为 $(1-\epsilon)a_i$。上界允许改为 $(1+\epsilon)a_i$，证明中只须将单点函数的区间扩张到 $[0,2]$。公式 (4) 右边仍用 $u(1)-u(0)$，相同的逐项界在 $[0,2]$ 内只改固定常数，且邻点振幅也可位于该区间。对磁端显式因子也随之同向比较。这样亦涵盖负向和正向的[边强变化](edge.md#结论)。

上面的比较不要求在更新后的振幅上重新赋予真实球面律。若要保持所有颜色共同的单位长度，改变一个条件符号图和在全图上改参数重抽仍是两个不同的操作。
