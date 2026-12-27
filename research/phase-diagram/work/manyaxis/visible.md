# 用真实分量数调临界均场时，给出一根列后多出一个随机质量

**研究推导，待复核。** 接[单层均场升图](mean.md)与[不读自旋的递推](hierarchy.md)。以下 $N=d+1$ 是真实图的分量数，$d\ge2$。先给出整根列 $z$，隐藏部分是真正的 $d$ 维角图。本页计算一个精确的极限变换。它只针对确定的二次测试矩阵，对整个真实图的后验取平均。

## 需要的五个数

固定非零非负窗 $p$、$P=pp^{\mathsf T}$ 和实对称 $A$。$W,Q$ 是全图[双线性式](mean.md)。$Q_z$ 在给定 $z$ 后只读两根不同的隐藏列。写
$$
 \begin{gathered}
   Z=\sum_i p_i s_i,\qquad k=E Z_1^2,\qquad
          \Delta=-Q(P,P)>0,\qquad z=(s_i^1)_i,\quad
          k_z=E[Z_2^2\mid z],\\
   w=W(A,A),\quad q=E Q_z(A,A),\quad
   x=\frac{E Q_z(A,P)}{\sqrt\Delta},\quad
   R=1+\frac{\operatorname{Var} k_z}{\Delta},\quad
   y=\frac{W(A,P)}{\sqrt\Delta}.
 \end{gathered}
$$
因两根隐藏列的四次乘积可直接取总平均，
$E W_z=W$，$E[-Q_z(P,P)]=R\Delta$。特别 $R\ge1$。$y$ 只用于选择集体校正系数，后四阶式一旦选好校正量就不再用它。

取 $M$ 份独立原图，依[一次提升](mean.md#取许多独立副本再作小的全连接)加入
$\beta_M|\sum_j Z^{(j)}|^2/(2M)$，
$$
          \beta_M^{-1}=k+T\sqrt\Delta/\sqrt M,\qquad T>0.
$$
下一磁窗为[集体窗](hierarchy.md#可供下一层使用的非负窗)
$Z'=\Delta^{1/4}\sum_j Z^{(j)}/(\sqrt2\,k M^{3/4})$。在[均场式 (5)](mean.md#用集体测试抵消无迹部分)中将分子 $W(A,P)$ 换成 $W(A,P)-u\sqrt\Delta$，$u$ 为任意有号实数。

## 一步极限

取 $Y\in\mathbb R^N$，密度正比于
$\exp(-T|Y|^2-|Y|^4/2)$。定义
$$
  \begin{gathered}
     b=E Y_2^2 Y_3^2,\qquad
     \delta=(E Y_2^2)^2-b,\qquad
     h=|Y_{\rm hid}|^2,\qquad r=R-1,\\
     \xi=-Y_1^2+r h+\sqrt r\,G,\qquad G\sim N(0,1)
                                     \text{ 独立于 }Y,\\
     v= E\operatorname{Var}(h\mid \xi).
  \end{gathered}
$$
若 $r=0$ 可按同一式读 $\xi=-Y_1^2$。$\delta>0$ 在充分大的 $T$ 下由[大参数展开](hierarchy.md#大-t-时的系数)成立。给定 $\xi$ 后，$h$ 的密度正比于
$$
                     h^{d/2-1}e^{-(T-\xi)h-Rh^2/2},\qquad h>0.     \tag{1}
$$
确实在 $r>0$ 时将高斯似然乘回，含 $Y_1$ 和 $h$ 的交叉项消去。$r=0$ 直接固定 $Y_1^2$ 即可。

当 $M\to\infty$，新图的四个核心数趋于
$$
 \boxed{\begin{aligned}
     w'&=w+4b u^2,\qquad
     R'\delta=\frac{2b}{d}-\frac{v}{d^2},\\
     q'&=q+v x^2+4u x v/d-4R'\delta u^2,\\
     x'&=\frac{x v/d-2u R'\delta}{\sqrt\delta}.
      \end{aligned}}                                               \tag{2}
$$
另外 $\Delta'\to\delta,\ y'\to2u b/\sqrt\delta$。如[层层递推](hierarchy.md#可供下一层使用的非负窗)，这些变换可以用于有限图测试状态的闭包。参数 $R$ 和 $\xi$ 的出现区分了先给出可见列与直接改用较少分量两种操作。

## 质量的分布

先用完整 $N$ 维的高斯辅助场 $H$，记
$Y_M=\Delta^{1/4}M^{1/4}H/\sqrt2$。给定该场后，各份独立，按 $e^{H\cdot Z}$ 改权。$Y_M$ 连同所有固定阶矩趋于上述 $Y$。设
$$
              \xi_M=\frac1{\sqrt{M\Delta}}
                               \sum_{j=1}^M(k_{z_j}-k),
$$
$z_j$ 为第 $j$ 份的可见列。给定辅助场后，
$$
 E_H k_z=k+\tfrac12\left[
      -\Delta H_1^2+\operatorname{Var}(k_z)|H_{\rm hid}|^2
                          \right]+O(|H|^4).
$$
确实 $\operatorname{Cov}(k_z,Z_1^2)=Q(P,P)$，因为 $Z_1$ 已由 $z$ 决定。与任一隐藏 $Z_i^2$ 的协方差则为 $\operatorname{Var}(k_z)$。奇次及混合二次项由反号消去。固定原图下 $k_z$ 有界，其条件方差趋于原方差。于是条件中心极限定理给 $(Y_M,\xi_M)\Rightarrow(Y,\xi)$，可在 $Y_M$ 的任一紧集上一致取特征函数展开，再去截断。任一有界的单份 $z$ 函数在各份上的经验均值同样趋于其原图期望。

## 给出全部可见列的真实后验

记 $\mathcal O$ 为 $M$ 份的全部 $z_j$。给定 $\mathcal O$ 后，隐藏辅助场的条件密度正比于
$$
      \exp\{-M\beta_M^{-1}|H_{\rm hid}|^2/2\}
                     \prod_{j=1}^M E\big[e^{H_{\rm hid}\cdot Z_{\rm hid}}
                                                      \mid z_j\big].
$$
这是全体可见列的后验，原图的可见场指数不含隐藏变量。令
$h_M=|(Y_M)_{\rm hid}|^2$，按固定紧半径展开各项对数，所得 $h_M$ 密度形状为
$$
    h_M^{d/2-1}\exp\left\{-(T-\xi_M)h_M
       -\frac{\sum_j[-Q_{z_j}(P,P)]}{2M\Delta}h_M^2+o(1)\right\}.
$$
四阶系数由给定 $z_j$ 后的旋转不变性计算，六阶余项一致，因为 $Z$ 有界。经验系数趋于 $R/2$。因此在任何固定紧区间截断并归一后的条件律上，(1) 以 $\xi_M$ 为参数给出渐近相同的一阶、二阶矩。对 $\xi_M$ 可先限制在任意紧集。去掉 $h_M$ 截断的条件尾误差在概率上可由无条件任意高矩和 Markov 控制，条件矩的高次积分由 Jensen 一致有界。于是
$$
            E\operatorname{Var}(h_M\mid\mathcal O)\longrightarrow v .
$$
这一步只用两变量的弱收敛是不够的，所以保留了全体可见列给定后的密度推导。

## 校正后的读数

在给定 $\mathcal O$ 和 $H_{\rm hid}$ 后，各份隐藏图仍独立，按各自的 $Z_{\rm hid}$ 作实场改权。仿照[一次校正](mean.md#用集体测试抵消无迹部分)，去掉一份只读 $\mathcal O$ 的标量矩阵，新测试在隐藏块上的矩阵读数为
$$
       B_M+x h_M I_d+
               2u (Y_M)_{\rm hid}(Y_M)_{\rm hid}^{\mathsf T}
                                      +o_{L^2}(1).
$$
这里 $B_M$ 为各份在该条件下中心化后的测试和除以 $\sqrt M$，其协方差在平均后趋于原图条件协方差的平均。具体地，单份条件二次项分别用 $Q_z(A,P)/2$ 和 $W_z(A,P)$，它们的经验均值趋于 $x\sqrt\Delta/2$ 和 $W(A,P)$。有限图内 Taylor 余项同样一致；辅助场有全部所需矩，故可作二阶均值替换。新磁窗在隐藏块仍以四阶均值逼近 $(Y_M)_{\rm hid}$。

因此新图平均条件负四阶
$$
     E[-Q_{z'}(P',P')]\longrightarrow
         \frac{E[h^2]-v}{d^2}-b
        =\frac{2b}{d}-\frac{v}{d^2}
$$
用到 $E h^2=d(d+2)b$。标量项 $x h_M I_d$ 给条件同轴和异轴的协方差各增加 $x^2 v$，与一个磁窗平方交叉给 $x v/d$。无迹项及集体窗的四阶矩依球面旋转计算，得到全部 (2)。特别，这里的 $q'$ 没有包含第一层单独知道 $z$ 后已确定的均值波动。
