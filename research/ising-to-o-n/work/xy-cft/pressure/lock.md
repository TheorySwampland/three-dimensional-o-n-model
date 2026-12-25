# 大曲率下的慢角度变量和磁化响应

采用[固定端柱的双角实验](../charge/report.md)及其[端点扣除](../charge/subtraction.md)。假设三维 $\beta_\chi$ 自由 XY 具有非零全格距磁极限，$1/2<\Delta\le3/4$，且有一列标准柱曲率纪录 $T=T_R\to\infty$。以下讨论这一假设的必要后果，待复核。

柱长 $2R+2$，横截面 $[-4R,4R]^2$，侧壁自由。两端标记 $A,B\in\{1,-1\}$ 分别确定端角 $A\alpha,B\alpha$，等权后与内部自旋一同作 Gibbs 归一。采用[一臂增益](../charge/soft.md)的 $\theta=(1-\delta)/2$，
$$
       \alpha=T^{-1/2+\rho},\qquad 0<2\rho<\delta,\qquad
       0<6\gamma<\delta-2\rho,\qquad \kappa=\delta-2\rho-6\gamma .
$$
在离两端至少 $cR$ 的整个中段 $D$ 逐点观测
$$
      Y_t(i)=t\,s_i/\sqrt{X_R}+W_t(i),\qquad t_*=T^\gamma .
$$
Brownian 运动均独立。固定 $t$ 除以 $\sqrt t$ 后就是原有报告。

## 一　精度可以增长

有
$$
 \boxed{\qquad
  \Pr(A\ne B)\le C e^{-c'T^{2\rho}},\qquad
  \mathbb E|\mathbb E[A\mid Y_{t_*}]|^2\le C T^{-\kappa}.
 \qquad}                                                            \tag{1}
$$
第一式由[两种端角的权重](../charge/report.md#两个端标)。为证第二式，需要明写匹配相对熵对精度的依赖。对两端同为零角的柱，仍用[同图撤场参考](../charge/subtraction.md)，$1\le t\le3t_*$ 时有
$$
              D_{\rm match}(t)\le C t^4 T^{2\theta}.
$$
事实上取 $2\Delta<p<2$，在重叠估计中用
$r=\lfloor c_1R t^{-1/(3-p)}\rfloor$，$c_1$ 固定充分小。因 $T\le C R$ 且 $\gamma<1/6$，$r\to\infty$。正则变化给 $X_r/X_R\le C(r/R)^{3-p}$，故 $2t X_r/X_R$ 足够小。[双层小盒磁化 (3)](../charge/difference.md#小盒内真实的双层磁化)将各点均值上界换为 $C a_r T^\theta$。该项对重叠的贡献至多
$$
          C(t/X_R)R^3 a_r^2 T^{2\theta}
                     \le C t^{3/(3-p)}T^{2\theta},
$$
因 $a_r^2/a_R^2\le C(R/r)^p$。四次迹余项至多 $Ct^4$，匹配时第三次迹和磁化项至多 $Ct^3(1+T^{2\theta})$，平方迹照原式抵消。这给所需界。

[旋转 Fisher 界](rotation.md)给 $I_J(t_*)\le C t_*^6 T^{2\theta}$。两同号报告律 $P_+,P_-$ 为该律旋转 $\pm\alpha$，故密度平方根的二阶距离至多 $\alpha\sqrt{I_J(t_*)}$，沿旋转对密度平方根积分即得。只在同号条件下，标记后验均值的平方期望为
$$
        \frac12\int\frac{(dP_+-dP_-)^2}{dP_++dP_-}
             \le\int(\sqrt{dP_+}-\sqrt{dP_-})^2 .
$$
再给是否同号只会增大预测平方，在异号情形取一，即证 (1)。交换 $A,B$ 也成立。

## 二　不依赖报告的慢变量

固定中段内一段长 $c_2 R$ 的完整柱段 $H$。可选一个光滑实函数 $g_R$，只依赖 $H$ 中真角，不依赖 $Y$，且 $|g_R|\le1$，满足
$$
 \boxed{\begin{aligned}
   \mathbb E|g_R-A|^2+\mathbb E|g_R-B|^2
       &\le C e^{-c'T^{2\rho}},\\
   \mathbb E\mathcal D_{Y_{t_*}}(g_R)
       &\le C R^{-2}e^{-c'T^{2\rho}},\\
   \mathbb E\operatorname{Var}(g_R\mid Y_{t_*})
       &\ge1-C T^{-\kappa}.
 \end{aligned}}                                                     \tag{2}
$$
$\mathcal D_y$ 是给定记录后，针对**不再给出两个端标**的 $H$ 上真实边缘的角扩散或单点热浴能量。每点单位速率。可选 $g_R$ 对两端轴的共同反射 $\theta_i\mapsto-\theta_i$ 为奇。

在没有给定 $Y$ 的原始柱上，以检验 $A$ 按[活动切口](diffusion.md#二活动切口的精确能量)构造 $g_R$。任何这些切口 $U$ 都使 $A-U-B$ 成链，故
$$
       \mathbb E\operatorname{Var}(A\mid U)
           =\mathbb E\operatorname{Var}(A\mid U,B)
           \le\mathbb E(A-B)^2 .
$$
单个真分隔层也可作 $U$。因此每项逼近 $A$ 的平方代价至多式 (1) 的异号概率乘四。撤去辅助噪声及对切口取平均不增加损失。另一方面，能量望远镜和 $q_0-q_m$ 至多 $1-q_m\le\mathbb E(A-B)^2$，因为最后一层也分隔。于是无条件转动能量已经有 (2) 的小量。对转动能量再按 $Y$ 取平均不改变其值，单点热浴能量只会减小。最后一行由前两项预测结论及 (1)。反射对称化可在定义中直接保留。

因而不仅有两端预测，给定增长的真实观测后，仍有一个**预先固定**的慢变量。特别地，即使固定 $t_*$ 的全部报告几乎肯定没有完全恢复微观自旋，也不够说明 (2) 中的量能一直保持。若能对这种先验预定函数证明在给定 $Y_{t_*}$ 后的平均弱 Poincaré 不等式
$$
         \mathbb E\operatorname{Var}(g\mid Y_{t_*})
            \le C R^2 T^C\,\mathbb E\mathcal D_{Y_{t_*}}(g)+o(1)
$$
一致于 $|g|\le1$，就排除了无界纪录。式 (2) 允许这里有任意固定 $T$ 的幂损失。这一不等式未证明。

## 三　两个端标的响应在何处重叠

对原始报告沿时间增加，条件均值鞅给
$$
  \frac1{X_R}\int_0^{t_*}\sum_{i\in D}
         \mathbb E|\operatorname{Cov}(A,s_i\mid Y_t)|^2\,dt
                                 \le C T^{-\kappa},                  \tag{3}
$$
$A$ 也可换为 $B$ 或 $g_R$。这是以单点预测的一阶响应读取 (1)、(2)。

另一方面，固定 $t\le t_*$，在 $H$ 中任取两相邻截面间的完整割边表。对 $e=(i,j)$ 记 $M_e=\sqrt{\beta_\chi}(s_i+s_j)$，另作独立报告 $U_l=lM+N_l$，$0\le l\le1$。记
$$
     a_e(l)=\operatorname{Cov}(A,M_e\mid Y_t,U_l),\qquad
     b_e(l)=\operatorname{Cov}(B,M_e\mid Y_t,U_l).
$$
则对每一道切口都有
$$
 \begin{aligned}
  \int_0^1\sum_e\mathbb E[a_e(l)\cdot b_e(l)]\,dl
       &=\mathbb E\operatorname{Cov}(A,B\mid Y_t)
                                    \ge 1-C T^{-\kappa},\\
  \int_0^1\sum_e\mathbb E|a_e(l)-b_e(l)|^2\,dl
       &\le C e^{-c'T^{2\rho}} .                                    \tag{4}
 \end{aligned}
$$
第一行是两个条件均值鞅的乘积公式，终端协方差在给定 $Y_t,U_1$ 后由精确消边为零。第二行用差的鞅等距和 $\mathbb E(A-B)^2$。因此真正的两端响应在**每一张**活动割面随精度增加时都必须几乎一致，并且积分后具有常量级的重合。这里没有给定任何振幅。

(3)、(4) 之间仍差从整片弱观测到较强单面的比较。它们使用原二元端标的真实分布，与[固定振幅的倒交比](../channel/odds.md)中先固定四种端角分别算磁化的顺序不同。
