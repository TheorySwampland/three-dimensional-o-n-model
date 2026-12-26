# 零场角流面和严格小于磁二点一个幂

**研究推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，不假设全格距磁场极限。采用[六种法向](normal.md)的角流协方差 $L_{ij}(x)$、整壳上界 $D_R$、点积二点 $G(x)$ 和 $X_R=\sum_{Q_R}G$。$n$ 是任一带号坐标向量或两个不同带号坐标向量之和。则存在固定 $\epsilon>0$，对 $R\ge2$ 有
$$
 \boxed{\begin{aligned}
   \sum_{n\cdot x=R}|n^{\mathsf T}L(x)n|
      &\lesssim R^{-\epsilon}G(2Rn/|n|_2^2),\\
   R^5 D_R+\sum_{r\le R,\ r\ {\rm 二进}} r^5 D_r
      &\lesssim R^{-\epsilon}X_R .
 \end{aligned}}                                                       \tag{1}
$$
对边中点约定的谱，任一固定多重指标 $\gamma$、$R=\lfloor1/|k|_\infty\rfloor\ge2$，还有
$$
      \boxed{\qquad
             \|\partial_k^\gamma\widehat L(k)\|
                 \lesssim_\gamma R^{|\gamma|-2-\epsilon}X_R .
        \qquad}                                                       \tag{2}
$$
可取同一充分小的正幂。特别若有非零全格距磁极限，$G(Re_1)=R^{-2\Delta+o(1)}$，则 $D_R\lesssim R^{-2-2\Delta-\epsilon'}$、$\|\widehat L(k)\|\lesssim |k|^{2\Delta-1+\epsilon'}$，取某个 $\epsilon'>0$。

## 从触面的条件平方到完整一层

在过原点的镜面 $S$ 作单份折叠，取 $n\cdot x_0=R$。沿用[折叠向前流 (2)](normal.md#坐标面与对角面) $A_n(x)$。对 $x\in x_0+Q_H$ 分别使用[逐副本方向界 (1)](../../infrared/sharpness/terminal.md#单图上的界)。对每枚内部副本 $e$，与所有面邻副本的方向相关绝对值和至多 $2(p_e^\alpha)^2$；面邻副本在对应方向只出现一次。由[从边到点 (1)](seam.md#从边到点)，$p_e^\alpha\le 2r_x$。因此
$$
        \sum_{z\in S}|\langle A_n(x)A_n(z)\rangle|
            \lesssim \limsup_{\rm box}\mathbb E[m_x r_x^2].
$$
应用于整个 $x$ 窗时先在同一有限图对有限多个 $z$ 求和、在 $x$ 上求平均，再取极限。由[短块条件平方 (1)](spacing.md#短块上的平方)，$H=\lfloor R^\lambda\rfloor$，$0<\lambda<1/10$，得到
$$
    \operatorname{Av}_{x\in x_0+Q_H}
          \sum_{z\in S}|\langle A_n(x)A_n(z)\rangle|
           \lesssim R^{-\epsilon_1}G(2Rn/|n|_2^2).
$$
展开折叠流，平移到 $x_0$，并用[零阶谱的反射差分](../../infrared/decay.md#空间正则化)。对每个 $z$，与 $4n^{\mathsf T}L(x_0-z)n$ 的误差至多 $C H |x_0-z|_\infty^{-4}$。其和为 $O(H/R^2)$。由[浅层下界 (2)](../drift/shallow.md#反射下界中浅层权的严格幂降)，$G(2Rn/|n|_2^2)\gtrsim R^{-2+\kappa}$，$\kappa>0$。先取 $\lambda<\kappa/2$，就得到 (1) 第一行。

## 二进壳的权

按[先看对角元](normal.md#先看对角元)用上述面和，$D_r^*$ 表固定倍率邻域上的整壳最大值。对 $1/r\le\delta\le1/16$ 有
$$
              D_r\le C \delta^{-2}r^{-2-\epsilon_1'}
                               g(\lfloor c r\rfloor)
                     +C\delta D_r^* .
$$
具体是在所选法向满足 $|n\cdot x|\gtrsim r$ 的层上作半径 $\delta r$ 平均；固定倍率邻域提供一步差分 $C D_r^*/r$。由各法向相加减控制任一对角元，再沿最大位移坐标作反射 Cauchy 控制所有元。$\epsilon_1'>0$ 取 (1) 第一行已得的幂。由[整壳的先验界](normal.md)及[滑动红外](../../infrared/scale.md)，$D_r^*\lesssim X_r/r^5$，同时 $g(\lfloor cr\rfloor)\lesssim X_r/r^3$。取 $\delta$ 为 $r^{-\epsilon_1'/3}$ 的小固定倍，得到 $r^5 D_r\lesssim r^{-\epsilon_2}X_r$。半径小于 $R^{1/4}$ 时用 $X_r\lesssim r^2$、$X_R\gtrsim R$，较大时直接对 $r^{-\epsilon_2}$ 几何求和，得到 (1) 第二行。

最后按[远壳振荡与近壳常数项](spectrum.md)作壳分割。对 $r>R$ 用 $|\gamma|+1$ 次差分，得到
$$
        C_\gamma R^{|\gamma|+1}
                   \sum_{r>R,\ r\ {\rm 二进}} r^2 D_r^*
               \lesssim_\gamma R^{|\gamma|-2-\epsilon} X_R
$$
由 $X_r\lesssim(r/R)^2 X_R$。近壳用 (1) 第二行，零阶以同模长的轴向 Ward 零点相减，一阶用中点反演。于是得 (2)。这些结论尚不蕴含 $D_R=O(R^{-4})$ 或标准柱曲率有界。
