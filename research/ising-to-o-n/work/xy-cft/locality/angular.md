# 任意非恒定光滑平面磁窗的有隙预测需要正幂个报告

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，假设[标准柱曲率](../../os/vector/twist.md)一致有界。取[两种好尺度](../screen/record.md#两种好尺度)中的同一组 $L=2^m$，$m$ 有严格正下密度。该组与下文窗无关。令
$$
        U_i(X_t)=(L X_L)^{-1/2}\sum_{z\in\mathbb Z^2}
                            f_i(z/L)\cdot s_{(t,z)}
$$
其中 $X_t$ 在函数参数处表时间 $t$ 的真整层，分母中的 $X_L$ 按[磁纪录](../../ward/density.md#磁纪录)表三维二点盒和。实二分量窗 $f_1,\ldots,f_q$ 光滑紧支、固定且线性独立。取任意非恒定 $C^1$ 函数 $h:\mathbb R^q\to[-1,1]$，一阶导数有界。置
$$
           F(X)=h(U(X)),\qquad R_t(X)=E[F(X_t)\mid X_0=X]=P^t F(X).
$$
存在 $d_0>0$、固定光滑紧支角型 $\phi_z=\xi(z/L)$，以及取值在 $[0,1]$ 的固定形状真面磁窗 $G=G(X)$，使所有 $0\le t\le d_0 L$ 的整数 $t$ 均有
$$
       \boxed{\qquad E[G D_\phi R_t]\ge c>0,\qquad
                              \operatorname{Var}R_t\ge c>0 .\qquad}  \tag{1}
$$
常数可以依赖窗和函数。与[总荷零的双磁窗](../screen/neutral.md)不同，允许 $F$ 在内部反射下也为偶，此时 $E[D_\phi R_t]=0$。例如可取同一磁窗两个分量平方和的任意非恒定有界平滑截断，使复合函数的一阶导数有界。这种窗连单独转动整朵窗的导数也为零。

## 乘上一枚面内检验

在角速度 $\phi$ 下写 $V_i=D_\phi U_i$，其窗为 $\xi J^\top f_i$，$J$ 是内部九十度转角。可选 $\xi$ 使原窗和这些新窗共 $2q$ 枚仍线性独立。事实上，先取 $q$ 个位置和相应的分量评价，使对原窗的矩阵可逆。由连续性，可在邻近取互异的另一组位置给出同样的可逆性，两组位置不交。令 $\xi$ 在首组为零，在第二组为一，第二组的分量方向同时施以 $J^\top$。两组评价给出的块矩阵可逆。

于是
$$
                  D_\phi F=\nabla h(U)\cdot V
$$
作为 $U,V$ 的连续函数，在某个开球内至少为固定正常数。取支于此球内的非零非负光滑截断 $G=g(U,V)$，最大值至多一。由[面窗密度在紧集上的下界](../screen/density.md#读数)，
$$
           E[G D_\phi F]\ge c_0,\qquad \operatorname{Var}F\ge c_0.  \tag{2}
$$
第二式用 $h$ 非恒定取两处。所用归一化与该文的平面自然方差单位可比，因[面方差式 (1)](../screen/cluster.md#磁量单位)及纪录 $X_r/X_L\le C(r/L)^{5/4}$。固定窗的二阶矩有界，故还得 $\|D_\phi G\|_2\le C$。

## 得分分尺度配对

$S$ 表真实层律沿 $D_\phi$ 的对数密度导数，取号使 $E D_\phi Z=-E[S Z]$。由[单缝得分 (5)](../screen/gauge.md#切向谱和信息)和[好尺度的缝预测 (4)](../screen/record.md#两种好尺度)，
$$
              \|S\|_2\le C\sqrt{\log(2L)},\qquad
                \|P^j S\|_2\le C(L/j)^{1/32}\quad (1\le j\le L).
                                                                    \tag{3}
$$
事实上切向流项的二阶范数有界。法向流在第一次预测时先按反射换成在过去的一条缝，$P^j$ 再传播 $j$ 步仍是该缝给定相距 $j$ 格的整层预测。

置 $\gamma=1/8$。由[单磁窗正规时间差](../../ward/density.md#单层接触)，对 $Z=F,G$，
$$
     \| Z(X_j)-Z(X_0)\|_2\le C(j/L)^\gamma\qquad(1\le j\le L).
$$
此处只用单磁窗二阶界和有界导数。若 $Z$ 换成 $P^t F$，左侧平方是
$2\langle P^tF,(1-P^j)P^tF\rangle$，故仍有此界。于是对 $W=G(R_t-F)$，由有界性及条件 Jensen，
$$
     \|W\|_2\le C(t/L)^\gamma,\qquad
          \|(1-P^j)W\|_2
                \le C\min\{(t/L)^\gamma,(j/L)^\gamma\}.
$$
将 $S$ 写作
$$
        (1-P)S+\sum_{\substack{1\le j<L\\j\text{ 二幂}}}
                         (1-P^j)P^j S + P^L S .
$$
对 $W$ 配对，把每项的 $1-P^j$ 送到 $W$ 端，用 (3) 即有
$$
       |E[S W]|\le C\left(
        \sqrt{\log(2L)} L^{-\gamma}
                   + (t/L)^{\gamma-1/32}\right)
            \le C'(t/L)^{3/32},\qquad 1\le t\le L.
$$
这是在**乘入** $G$ 后的估计，未把得分先预测再乘上 $G$。故
$$
   |E[G D_\phi (R_t-F)]|
      \le |E[S W]|+\|D_\phi G\|_2\|R_t-F\|_2
      \le C(t/L)^{3/32}.
$$
按 (2) 固定 $d_0$ 足够小，再用二阶连续性给方差下界，证明 (1)。

## 可逐次选行的下界

按[自适应单层与双层读数](../screen/query.md#逐次读数)的原设定，给定 $\operatorname{supp}\phi$ 的正比例距离以外两面真角和私有随机数后，还可逐次选择线性报告，新增独立标准高斯噪声。设 $k-1$ 为期望步数，$\alpha<1$ 如[面谱权](frequency.md#面内权重)，$\ell=\log(2L)$。对每份由这些资料给出的估计 $\widehat R$，
$$
         E|\widehat R-R_t|^2
              \ge \frac{c}{\ell+L^\alpha(k\ell)^{1-\alpha/2}} .
                                                                    \tag{4}
$$
固定行且不预读外角时可把 $k\ell$ 换成 $k$。由 (1) 取有界检验 $G$ 直接分部积分即可，具体以 $H=E[\widehat R\mid X,Y]$、$e=E|\widehat R-R_t|^2$，$Y$ 为相邻层，$D_\phi$ 同时作用于两层，则
$$
       c\le E|D_\phi H|+
              \sqrt e\,(\|D_\phi G\|_2+\|S_{X,Y}\|_2).
$$
$S_{X,Y}$ 是两层得分，第一项和得分按[查询得分估计](rotation.md#看到此前读数再选择方向)即得 (4)。

当 $t$ 为固定小正倍数的 $L$，以 $O(1/L)$ 精度估计真实有隙预测或相应[完整高斯缝的预测](gaussian.md#随切口参数的耗散)，都要求 $k\ge c L^{(1-\alpha)/(1-\alpha/2)}/\log(2L)$。后一种取 $Y$ 在 $F$ 的背侧。此处使用平方响应的有界见证 $G$，故没有[一般平方响应判据](rotation.md)中的额外对数幂。

## 多个时间的乘积

若在固定个时间 $0\le t_1\le\cdots\le t_n\le d_0 L$ 分别读
$h_i(U(X_{t_i}))$ 后取乘积，所用的各 $h_i$ 满足前述有界性及导数界，且 $h=\prod_i h_i$ 非恒定，则乘积的整层预测同样满足 (1)、(4)。可以在不同时间只使用部分窗。

事实上，设
$$
     \mathcal N_j(Q)=\|Q(X_j)-Q(X_0)\|_2 .
$$
对模至多一的函数乘积，$\mathcal N_j$ 至多为各项之和，对 $P^t$ 不增加。按[整层 Markov 性](../../ising-ii/plane.md)，乘积预测按时间逆序由这些乘法及正整数传播交替合成。因此其 $\mathcal N_j$ 至多为 $C_n(j/L)^{1/8}$，与 $h(U(X_0))$ 的二阶距离由逐项移回零层及条件 Jensen 至多为 $C_n(t_n/L)^{1/8}$。这正是上面得分分尺度配对所用的两个界，接下来的估计不变。
