# 保留两根空轴时的壳上旋转与预测代价

**研究推导，待复核。** 取[两片薄壳](../onset/shell.md)的三维零场最近邻单位球面，固定有限 $N\ge3$，偶周期磁化率端点先取该温度的周期热力学极限。不用 W。在共同留出两根未测色轴时，读出一根实轴即可作反射旋转检验。因而也适用于 $N=3$。当 $R^3g_R b_R$ 有负幂上界时，少测两轴要付出比全色报告高一个幂次的代价。

## 报告与界

取一条[宽二荷纪录](../twoplane/regular.md) $3/2<\rho<2$，$g_R$ 是轴距 $R$ 的平衡复二点，$b_R^2$ 是同距二荷。左边一组壳围绕零点，右边整组是左组平移反射所得的镜像。用 $\theta$ 表关于 $i_1=R/2$ 的格面或半格面反射。各壳都在自己中心的 $Q_{R/4}$ 内，每壳至多有 $C R^2d$ 个点，$d\ge1$。不要求两个测试用同一半径。

选 $1\le m\le N-2$。各壳只观测前 $m$ 根实轴。先以概率 $\pi$ 逐点独立入选，入选点上给
$$
          Y_i=\sqrt a\,(s_i^1,\ldots,s_i^m)+\xi_i ,
               \qquad t=\pi a.
$$
各壳和两侧的噪声、掩膜彼此独立，噪声为标准高斯。$\pi=1$ 也可。$F_A$ 是左壳 $A$ 的实读数，可依赖掩膜，对高斯报告光滑有界且一阶导有界，要求在全部第一轴报告同时变号时为奇。对未入选的点补零导数，$D_1$ 只取第一轴导数。按给定概率权 $\sigma$ 设
$$
  F=\int F_A\,d\sigma(A),\qquad
  J=\iint\mathbb E[\|D_1F_A\|^2\|D_1(\theta F_B)\|^2]\,
                                                 d\sigma(A)d\sigma(B).
$$
右侧每个 $\theta F_B$ 使用右壳自己的报告。则
$$
   \boxed{\quad
       0\le\mathbb E[F\,\theta F]\le
               C t R^2 d\, (g_R b_R)^{1/3}\sqrt J .
           \quad}                                                   \tag{1}
$$
对任意左侧自旋的实测试 $U$，由反射 Cauchy 还可把中项换成
$|\mathbb E[F\,\theta U]|^2/\mathbb E[U\,\theta U]$，只取分母非零时。一般左侧位置集只要与镜像相隔 $\asymp R$，也可把 $C R^2d$ 换成其点数上界。

## 先对整个平均作反射

先对噪声和掩膜平均，以 $\bar F_A,\bar F$ 表只依赖真自旋的读数。两侧独立抽样，故 $\mathbb E[F\,\theta F]=\mathbb E[\bar F\,\theta\bar F]$。对噪声取平均后，在真自旋函数上用反射内积 $\langle A,B\rangle_\theta=\mathbb E[(\operatorname{conj}A)\,\theta B]$。

令 $e=m+1$，$R_\phi$ 同时转动第 $1,e$ 两轴，取第一坐标的导数为原来的第 $e$ 坐标，$\mathcal D$ 为无穷小生成元。旋转保持反射内积，与空间反射交换。$\bar F(R_{180^\circ}s)=-\bar F(s)$，故模去反射零范数以后，圆周分解只含奇频率。由每个频率的平方至少一，
$$
       \mathbb E[\bar F\,\theta\bar F]\le
                 \mathbb E[(\mathcal D\bar F)\,\theta(\mathcal D\bar F)] .
                                                                    \tag{2}
$$
也可对 $\phi$ 的 Fourier 级数作 Parseval，再用反射正性逐频率比较。这里用的是整份平均的反射平方。展开以后 $A,B$ 可独立选择。

在给出一份掩膜后先对 $\xi$ 平均，记 $I_i$ 为入选指示，则
$$
         \mathcal D\bar F_A=
                  \sqrt a\,\mathbb E_{I,\xi}
                   \sum_{i\in A} I_i s_i^e\,\partial_{i,1}F_A .
$$
令 $e'=m+2$，给出整个图上除 $e,e'$ 两根轴以外的所有自旋坐标。剩下两轴在每点的平方模 $p_i$ 已知，角度条件律是边强 $J_{ij}\sqrt{p_i p_j}$ 的 XY 图。写
$$
       K_{ij}=\mathbb E[s_i^e s_j^e\mid\text{所给的全部坐标}]
             =\tfrac12\sqrt{p_ip_j}\,
                     \widehat{\cos(\varphi_i-\varphi_j)}\ge0 .
$$
帽号为条件角度期望。在 (2) 右侧展开两壳后，可把两份 $s_i^e,s_j^e$ 的乘积换成 $K_{ij}$，因为一阶导只读前 $m$ 轴和报告随机性。可先在充分大的有限偶周期图上计算，无需无限图上的条件角度唯一性。

## 两份角矩

对 $i\in A,j\in\theta B$，按[同一角图的和差比较](../continuation/budget/response.md#同一张角图上的递推)，
$$
          16 K_{ij}^4\le p_i^2 p_j^2
                    \widehat{\cos(2\varphi_i-2\varphi_j)}
               \le p_i p_j\widehat{\cos(2\varphi_i-2\varphi_j)} .
$$
平均右边就是原图的平衡二荷。结合一次矩与[固定倍率的分离上界](../twoplane/envelope.md#二荷纪录处的普通轴值)，
$$
             \mathbb E K_{ij}\lesssim g_R,\qquad
             \mathbb E K_{ij}^4\lesssim b_R^2,\qquad
             \mathbb E K_{ij}^2\lesssim(g_R b_R)^{2/3}.              \tag{3}
$$
于是对给定两壳，在右侧的导数乘积上用 Cauchy，矩阵 $I_i K_{ij} I_j$ 的 Hilbert–Schmidt 范数平方在期望下至多 $C\pi^2(R^2d)^2 (g_R b_R)^{2/3}$。再对 $A,B$ 用 Cauchy，得 (1)。各步在给定 $R$ 后只需有限支撑的原图量，先送周期趋于无穷即得结论。

也可把 $K_{ij}$ 条件平均到现有的两壳报告。按[横向端点式](../transport/identity.md#读数的导数)的同一配对，所得恰为 $\frac12 V_{ij}r_{ij}$，$V_{ij}=2\mathbb E s_i^e s_j^e$，$r_{ij}$ 为[删桥后报告密度](../onset/shell.md#两片相距正比例距离的薄壳)在少测两轴时的版本。事实上删去的桥取第 $e$ 轴，报告测试的所有磁腿均在其余轴。对多项式逐项抽出普通桥，再在闭球上逼近连续函数即可。因而 (3) 的全部上界也适用于这份密度乘初始二点的积。不需要把 $r_{ij}$ 和梯度当作独立变量。

## 预测一枚带内磁窗

仍用[两片薄壳](../onset/shell.md#先把报告做一半)的 $n\asymp R/d$ 片壳、$d=\lceil C_1\log R/t\rceil$ 和厚度条件。$U$ 取所引稿中第一中心的内窗向量经径向截断后的一枚第一轴读数。取固定截断足够大，则 $U$ 有界，$\mathbb E[U\theta U]\ge c>0$。记
$$
       M_A=\mathbb E[U\mid A\text{ 外侧的真自旋}],\qquad
       T_A=\mathbb E[U\mid A\text{ 的半精度报告及掩膜}] .
$$
半精度是把 $a$ 换成 $a/2$，保留原入选率。以下 $\|\cdot\|_2$ 是真实联合概率的二阶范数。则
$$
 \boxed{\qquad
   \left\|\sum_A |T_A-M_A|^2\right\|_2
      \ \ge\
      c\min\left\{ n,\,
              \frac{1}{R d (g_R b_R)^{1/3}\log R}\right\}.
      \qquad}                                                       \tag{4}
$$
全色报告的左边按所引稿 (3) 有常数上界。因此若 $R d(g_R b_R)^{1/3}\log R\to0$ 且 $n\to\infty$，两份代价严格分开。例如沿 $g_R b_R\le R^{-3-\epsilon}$ 的纪录，可同时用 $t=R^{-\delta}$ 和 $0<\delta<\epsilon/3$。这里比较的是一组壳的累计代价，单壳的误差不必有固定正底。

为证在精度 $a$ 的报告上以 $F_A$ 表先补独立标准高斯 $\xi'$、将 $(Y+\xi')/\sqrt2$ 输入半精度预测器再按 $\xi'$ 取平均。该读数关于第一轴是奇的，固定掩膜时可用实际高斯密度比定义处处光滑的版本。令 (4) 左侧为 $L$。由[平滑后的一阶估计](../onset/shell.md#对两边同时作平滑)，
$$
           \|D_1 F_A\|^2
                  \le \mathbb E_{\xi'}|T_A((Y+\xi')/\sqrt2)-M_A|^2.
$$
用所有左壳独立的 $\xi'$，再条件 Jensen 及左右两组的 Cauchy，等权时 $\sqrt J\le L/n$。同时
$$
          \left\| F-\frac1n\sum_A M_A\right\|_2^2\le L/n .
$$
每份 $M_A$ 与 $\theta U$ 的期望乘积都是 $\mathbb E U\theta U$，因为 $\theta U$ 位于其外侧。故若 $L/n$ 小于某个固定正常数，(1) 的测试版给 $1\lesssim tR^2d(g_R b_R)^{1/3}L/n$，整理即得 (4)。

这里尚未从全色报告的低梯度中构造出少测两轴后仍有这份梯度上界的预测器。特别是把全色预测器对未测轴作**后验**平均时，求导还会作用于平均所用的条件律。
