# 稀疏单点权的淬火变分式

取三维最近邻铁磁球面自旋，$2\le N<\infty$，固定 $0<\beta<\infty$。记 $\mathcal E_\beta$ 为零场平移遍历 Gibbs 态的集合。它是紧集。事实上[尾平凡与反射](glue.md)及[最大相关界](maximal.md)使其所有成员具有统一的局部混合率，此性质保留到弱极限。

给定连续实单点势 $V$ 和有限多个严格正连续单点权 $W_j$，选常数 $c_j\ge0$。在每个点 $i$ 独立选标记 $\omega_i$，标记 $j$ 的概率为 $s c_j$，其余概率取空标记 $0$，$W_0=1$。新权为
$$
 \prod_i e^{s V(s_i)} W_{\omega_i}(s_i).
$$
这里 $s>0$ 是稀疏参数，$s_i$ 是自旋。令 $p(s)$ 为单位体积的淬火压强，先固定标记取对数、再平均，$p(0)$ 为原零场压强。自由盒与偶周期盒给相同极限，由期望对数配分的切盒误差是表面积阶即可。

**定理。** 有
$$
 \boxed{\quad
 \lim_{s\downarrow0}\frac{p(s)-p(0)}s
  =\max_{\nu\in\mathcal E_\beta}
      \left\{\nu(V)+\sum_j c_j\log\nu(W_j)\right\} .
 \quad}                                                             \tag{1}
$$
对数必须在每个纯态上分别计算。若允许先把不同态混合再取对数，右侧可能增大。本定理不要求改动仍给出铁磁图。维数三在下面用于让一个中间盒同时含许多标记且相对熵代价可忽略。

## 孤立标记与下界

固定 $R$，记 $Q_R=[-R,R]^3$ 中的格点。对标记 $j$ 设
$$
 C_{R,j}=\gamma_{Q_R}(W_j(s_0)),
$$
即原零场 Gibbs 核在 $Q_R$ 上给出的条件期望，它只读外邻层。有 $0<b\le C_{R,j},W_j\le B$，可取 $b\le1\le B$。下文各点的平移用下标 $i$ 表示。若一个非空标记与其余非空标记的最大范数距离超过 $4R+4$，称为孤立。非孤立标记的每点平均数量为 $O_R(s^2)$。

对任意 $\nu\in\mathcal E_\beta$，在大盒用 $\nu$ 的边缘作零场参考，边界误差按单位体积可忽略。删除非孤立标记，删除孤立标记各自 $Q_R$ 内的 $sV$ 势，忽略离边界不足 $2R+2$ 的标记，前两种删除的单位体积期望代价是 $O_R(s^2)$，最后一项在体积极限消失。给定这些孤立盒以外的自旋，各标记可独立积分，变成 $C_{R,j,i}$。其余因子用 Jensen 得
$$
 p(s)-p(0)\ge s\nu(V)+s\sum_j c_j\,\nu(\log C_{R,j})-O_R(s^2).
$$
先送 $s\downarrow0$，再由尾平凡及反向鞅收敛送 $R\to\infty$ 得所需下界。

## 用真实有标记态估计上界

取偶周期大立方体 $\Lambda$，记原律为 $\mu_0$，给定标记后的真正规范化自旋律为 $\mu_\omega$，对标记与该律依序平均记为 $\mathbb E$。定义
$$
 D_\omega=\prod_{i\ {\rm 孤立}}
      \frac{W_{\omega_i}(s_i)}{C_{R,\omega_i,i}} .
$$
只对非空孤立标记作乘积。由原 Gibbs 条件律恰有 $\mu_0(D_\omega)=1$。以 $D_\omega\mu_0$ 为比较概率，使用 $\mu_\omega$ 对它的相对熵非负，或在 $\mu_\omega$ 下对密度比用 Jensen，得到有限图单位体积上界
$$
 p_\Lambda(s)-p_\Lambda(0)
 \le s\,\mathbb E V(s_0)+
     \sum_j \mathbb E[\mathbf1_{\{\omega_0=j\}}\log C_{R,j}]
     +O_R(s^2).                                                       \tag{2}
$$
标记平均保平移，非孤立项只用一致有界性。特别地右边的条件期望虽然用原模型的核，外部自旋却按真实有标记律测量。

对于自旋的任意非负函数 $F$，不显含标记，单点改变 $\omega_0$ 时自旋密度比至多 $(B/b)^2$，从而
$$
 \mathbb E[\mathbf1_{\{\omega_0=j\}} F]
 \le (B/b)^2 s c_j\,\mathbb E F .                                     \tag{3}
$$
这使真实律下的小误差在除以稀疏概率后仍可控制。它尚不足以用无条件均值精确替代标记点处的均值。

## 两个盒平均

给定 $j$，令 $U_{a,i}=|Q_a|^{-1}\sum_{x\in i+Q_a}W_j(s_x)$，中间尺度取 $k=\lfloor s^{-2/5}\rfloor$。下面证明
$$
 \lim_{a\to\infty}\limsup_{s\downarrow0}\limsup_{|\Lambda|\to\infty}
      \mathbb E|U_{a,0}-U_{k,0}|^2=0 .                                  \tag{4}
$$
先对单点多项式证明。原周期律下由[单点多项式的高斯支配](../embedding/polynomial.md#周期格反射)，盒平均差向量 $Z=T W_j$ 具有次高斯协方差上界 $B_T=C_j T\mathcal L^{-1}T^{\mathsf T}$，$\mathcal L$ 为正的周期 Laplace 算子。$T$ 杀死常量。对 $a\le k$，其 Fourier 乘子至多 $C\min(1,k|p|)$，故 $\|B_T\|\le C_j k^2$。又 $\operatorname{tr}B_T\le C_j|\Lambda|/a$，因为 $0<|p|\le1/a$ 上对 $C_j |p|^{-2}$ 求和，其余频率以 $C_j a^2$ 乘两个盒核的平方和，用 Parseval 即得。

取 $t=c_j'/k^2$ 使 $2t\|B_T\|\le1/2$。引入独立标准高斯向量把平方指数线性化，得
$$
 \log\mu_0(e^{t|Z|^2})\le-\tfrac12\log\det(I-2t B_T)
                          \le 2t\operatorname{tr} B_T .
$$
另一方面 $\mathbb E_\omega D(\mu_\omega\Vert\mu_0)\le Cs|\Lambda|$，只用改动的对数上界及标记数的一阶矩。相对熵不等式和平移不变性给
$$
 \mathbb E |U_{a,0}-U_{k,0}|^2\le C_j/a+C_j s k^2 .
$$
固定精度用单点多项式一致逼近连续 $W_j$，即可得到 (4)。不要求逼近时 $C_j$ 一致。

## 去掉抽点偏差

在 (2) 中沿任一趋零列取偶周期盒，足够大使两压强热力学误差为 $o(s)$，边长远大于 $k$。过子列设自旋边缘趋于 $\zeta$。这是原零场平移不变 Gibbs 态，因为任一固定窗遇到标记的概率趋零，均匀势一致消失。记其遍历分解为 $\int \nu\,d\Gamma(\nu)$。由反向鞅和均值遍历定理，$C_{R,j}$ 和 $U_{a,0}$ 分别在 $R,a\to\infty$ 时趋于所属分量的 $\nu(W_j)$，在 $L^1(\zeta)$ 中成立，因为[尾事件就是不变事件](glue.md)。

在 $s^{-1}\mathbb E[\mathbf1_{\{\omega_0=j\}}\log C_{R,j}]$ 里先把 $C_{R,j}$ 换成 $U_{a,0}$。由 (3) 和对数在 $[b,B]$ 上 Lipschitz，误差上极限至多是 $C_j\zeta(|C_{R,j}-U_{a,0}|)$。再换成 $U_{k,0}$，由同一比较及 (4)，误差上极限随 $a\to\infty$ 消失。现在取整数 $d=\lfloor s^{-11/30}\rfloor$，满足 $s d^3\to\infty$、$d/k\to0$。由平均后的平移不变性和两个 $k$ 盒的边界差，
$$
 \frac1s\mathbb E[\mathbf1_{\{\omega_0=j\}}\log U_{k,0}]
 =\mathbb E\left[\frac{\#\{i\in Q_d:\omega_i=j\}}{s|Q_d|}
                  \log U_{k,0}\right]+O_j(d/k).
$$
标记数的归一化比值由独立性在 $L^1$ 中趋于 $c_j$，对数一致有界。即使两者相关，也可把该比值换成 $c_j$。再用 (4) 把 $U_{k,0}$ 换回 $U_{a,0}$，按先 $s$ 后 $R,a$ 的极限得
$$
 \lim_{R\to\infty}\limsup_{s\downarrow0}
 \left|\frac1s\mathbb E[\mathbf1_{\{\omega_0=j\}}\log C_{R,j}]
             - c_j\int\log\nu(W_j)\,d\Gamma(\nu)\right|=0
$$
（内层沿所选子列）。由 (2) 得上极限至多为
$\int(\nu(V)+\sum_j c_j\log\nu(W_j))\,d\Gamma(\nu)$，证得 (1)，且 $\Gamma$ 支在最大化态中。

这给[固定一个磁化坐标后的支撑函数](../embedding/association/constraint.md)的另一条证明。只需在 (1) 取 $V=\lambda X+\delta Y$，$W_j=e^{V_j(Y)}$，$V_j$ 为凹多项式。此时 $N\ge4$ 的条件纵横比较和 Ward 等式使每个固定标记图的压强对 $\lambda^2$ 凹。非负线性组合及逐点极限保凹性。在这一用途上无需另行分析给定标记时的自旋态纯性。
