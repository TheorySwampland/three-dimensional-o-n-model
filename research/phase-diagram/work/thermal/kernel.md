# 能量谱的撤场与零场比热

三维最近邻单位球面，有限整数 $N\ge2$，$J$ 为有序集内任一紧区间。记 $E_j(x)=s_x\cdot s_{x+\mathbf e_j}$，$j=1,2,3$，正场态为 $\mu_h$，$h=0$ 用沿固定纵轴 $T$ 的纯态。以下依赖[混合累积量](cascade.md)，为研究推导，待复核。

## 结论

记 $G_{jl,h}(x)=\operatorname{Cov}_{\mu_h}(E_j(0),E_l(x))$，$\widehat G$ 用格点 Fourier 变换，不附加边中点相位。在 $J$ 和充分小 $h\ge0$ 上，对任意 $0<b<1$ 一致有
$$
  \boxed{\begin{aligned}
     |G_{jl,h}(x)|&\le C_b(1+|x|)^{-3-b},\\
     \|\widehat G_h-\widehat G_0\|_\infty&\le C_b h^{b/2},\\
     \|\widehat G_h\|_{C^b}&\le C_b .
  \end{aligned}}                                                    \tag{1}
$$
特别地，
$$
              \boxed{\quad
            p_{\beta\beta}(\beta,0)=\sum_{j,l=1}^3\sum_x G_{jl,0}(x).
                    \quad}                                         \tag{2}
$$
这识别了[有序相能量白噪声](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/energy.md)的总方差和真实零场压强的温度曲率。该文建立零场的绝对可和性与高斯极限时尚未使用 (2)。

## 频率的一致连续模

先取 $h>0$。由[累积量表 (1)、(3)](cascade.md#记号与结论)的两份相反频率能量，$\widehat G_h$ 一致收敛到一个连续函数，误差为 $C_b R^{-b}$，$R=h^{-1/2}$。每一固定位置的系数由正场撤场后的局部收敛得到，故极限的 Fourier 系数正是 $G_{jl,0}$。要从这里得到空间的统一点态界，还需先保留频率方向的正则性。

对任意固定次数 $d\ge1$ 和 $\epsilon>0$，
$$
                  \|\partial_k^d\widehat G_h\|_\infty
                               \le C_{d,\epsilon}R^{d+\epsilon}.
                                                                  \tag{3}
$$
这里及下文可在每轴分别求导。按[不变局部量的方差界](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md)和[空间正则化 (3)](../../../ising-to-o-n/work/infrared/decay.md#空间正则化)在零次消失时的证明，$|G_{jl,h}(x)|\le C(1+|x|)^{-3}$，也见[轴向求和](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/energy.md#一轴向求和)末段。该论证对齐次场同样适用，因为空间反射和方差算子界保留。距离至多 $R^{1+\epsilon/(2d)}$ 的部分逐项求导即足够。更远处由[互信息和位移尾](cascade.md#体量与有限图)处理，任意固定次位置幂都付得起，故得 (3)。

取 $b<b_1<1$。在 $\widehat G_h-\widehat G_{h/4}$ 上用 $C_{b_1}R^{-b_1}$ 和 (3) 的高阶差商，得其一阶导数至多 $C_\epsilon R^{1-b_1+\epsilon}$，例如步长取 $R^{-1-b_1/d}$ 再取 $d$ 充分大。对频率差 $u$，每档改变量故至多
$$
              C_\epsilon\min(R^{-b_1},|u|R^{1-b_1+\epsilon}).
$$
相邻档的比值在 $[1,2]$ 之间时同样成立。由固定小场出发，在 $R\asymp |u|^{-1}$ 两侧分别求和，即得 (1) 后两行。

## 空间衰减与比热

对 $x$ 远离零，应用上述[空间正则化的差分及小盒平均](../../../ising-to-o-n/work/infrared/decay.md#空间正则化)，指数取 $3+b$。所引论证用反射正性和固定支撑的有界性控制格步差，在此将正负方向的 $E_j$ 都列入有限读数表即可。说明频率零处的常数项。设 $r=|x|_\infty$，$f$ 为边长不超过 $2\delta r$ 的归一化光滑小盒权，$\delta>0$ 固定充分小。两端平移平均后的协方差等于
$$
     \int e^{\mathrm i k\cdot x} |\widehat f(k)|^2
       \big(\widehat G_{jl,h}(k)-\widehat G_{jl,h}(0)\big)\,d\lambda(k)
$$
取相应的 Fourier 符号。常数项消去是因为两个小盒分离。绝对值由 (1) 末行及离散梯度插值控制在 $C_b(\delta r)^{-3-b}$。所引证明中用来控制方向翻转的其它谱只多固定的格步相位，仍有同一模。令
$$
      D(u)=\sup_{|x|_\infty\le u}(1+|x|_\infty)^{3+b}
                                    \max_{j,l}|G_{jl,h}(x)| .
$$
格步差估计给 $D(u)\le C_{b,\delta}+C_b\delta D(C_0 u)$，选 $C_b\delta C_0^{3+b}<1/2$ 后迭代，得到 (1) 首行。严格零场也可直接取局部极限。最后 (2) 由正场的能量协方差公式和[比热的撤场](derivative.md#比热和导数连续模)得到。

## 固定窗的协方差

以下记录一个可用于非标量测试的版本。设 $F$ 为固定窗的光滑读数，六阶以内范数一致有界。以 $D_a$ 表示共同旋转 $D_a z_b=\delta_{ab}T,\ D_aT=-z_a$。若在所用齐次场下
$$
                 \mu_h D_a F=\mu_h D_a D_b F=0
                                           \quad\text{对所有 }a,b ,
$$
则对每个 $0<b<1$，
$$
  \boxed{\quad
       |\operatorname{Cov}_{\mu_h}(E_j(x),F)|
                    \le C_{F,b}(1+|x|)^{-3-b/2}.
          \quad}                                                    \tag{4}
$$
常数对 $J$、小场和所用固定窗上的一致范数界统一。由[两阶旋转 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md)，任一尺度 $r$ 的平移平均的标准差至多 $C r^{-3/2}\sqrt{\log(2+r)}$。空间反射和转轴置换不改变两阶相消。将 $F$ 的有限个空间镜像列在一起，按[两端小盒平均和反射差分](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/tail.md#二去掉平均)对其自协方差及交叉协方差同时处理。对任意 $\epsilon>0$，两端平均值的协方差至多 $C_\epsilon (\delta r)^{-3+\epsilon}$，同一迭代给固定间距 $r$ 的界 $C_\epsilon r^{-3+\epsilon}$。在分隔 $E_j(x),F$ 的坐标镜面作反射 Cauchy，能量自反射项用 (1) 的 $b_1>b$，另一项取 $\epsilon<b_1-b$，得到 (4)。

特别固定 $n$ 时取
$$
          F_{n,x}=\tfrac12\big(|\overline s_{x+B_n}|^2-
                                  |\overline s_{x+B_{2n}}|^2\big).
$$
对该共同正交不变量，(4) 给出
$$
         \sqrt n\,K_0(U,X_n)
                  =\sum_{j=1}^3\sum_x\operatorname{Cov}_{\mu_0}
                                            (E_j(x),F_{n,0}) .
$$
因为 $D_n=\sum_x F_{n,x}$，固定 $n$ 的右端可由正场逐项撤场。由零场分类，右端在任一平移不变零场 Gibbs 态相同。在[磁化导数 (3)](derivative.md#结论)中，先对每个 $n$ 求此空间和，再按 $n$ 求和；这里没有对绝对值的空间和给出可按 $n$ 再求和的上界。
