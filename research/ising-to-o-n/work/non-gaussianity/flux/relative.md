# 全报告高斯化的分方与角导数

**研究推导，待复核。** 仍用[有限方形](../nullcone/local.md#定量的有限区域条件)中真实的外界 $\sigma$ 及独立标准正态噪声报告 $Y$，允许[逐点双报告](extra.md)。不要求精度随机。给定外界和系数后 $p$ 为记录律。$L$ 为二进边长，$n\asymp L^2$ 为实坐标数。令
$$
       S=S_p,\qquad A=DS
$$
为[对称收缩](map.md)及其导数。$\gamma$ 为同维标准高斯，$J$ 在各份报告上同时转动同一内部平面。

## 直接使用小方真空的收缩

取任意二进 $1\le r\le L$，将方形等分为 $r$ 方。在各块 $D$ 上只取原真空边缘 $q_D$，对其高斯化。不固定任何外界，勿将真空边缘换成自由盒律。将这些收缩直和成 $R$，写 $B=DR$。则
$$
   \boxed{\qquad
    \mathbb E\left[
        |S(Y)-R(Y)|^2+
        \|(A(Y)-B(Y))A(Y)^{-1/2}\|_{\rm HS}^2
         \right]
               \lesssim \frac{L^2}r\log^3(2r).
     \qquad}                                                       \tag{1}
$$
期望包括真外界。这里两份导数都取在**同一真实记录**上，比较中保留了大伸长方向上的权。相对[沿收缩流的近似](ode.md#逆矩阵沿真实流的空间压缩)，(1) 的分块矩阵只依赖各块自身报告，不用沿整盒轨道取值。

确实 $R$ 正好将 $q=\bigotimes_D q_D$ 送到 $\gamma$。任取小方次序，按链式公式
$$
     \mathbb E_\sigma D(p\Vert q)
         =\sum_D I(Y_D;\sigma,Y_{\text{先前小方}})
         \le\sum_D I(T_D;\sigma,T_{\text{其余小方}}),
$$
$T_D$ 为该块两层真自旋。第二步用给定自旋后报告为独立通道。每项至多 $C r\log^3(2r)$，由[边缘变薄的隔离层](wall.md#边缘变薄的隔离层)对两层同时使用，如[逐位积分](extra.md#逐位积分)。故 (1) 由[相对导数界 (3)](map.md#与另一收缩比较)直接得到。

## 角变化

固定任意一步外界。用 $\mathscr R=e^{\theta J}$，定义
$$
       S_\theta(y)=\mathscr R^{-1}S(\mathscr R y),\qquad
       A_\theta(y)=\mathscr R^{-1} A(\mathscr R y)\mathscr R.
$$
$S_\theta$ 正好将 $p(\mathscr R y)\,dy$ 送往标准高斯。置
$$
       U(y)=A(y)Jy-JS(y),\qquad
       s_p(y)=-Jy\cdot\nabla\log p(y).
$$
则对所有实 $\theta$，
$$
       \mathbb E_p[|S_\theta-S|^2+
                     \|(A_\theta-A)A^{-1/2}\|_{\rm HS}^2]
          \le C\theta^2 L\log(2L),
                                                                    \tag{2}
$$
并有弱导数及
$$
   \boxed{\qquad
        \mathbb E_p\left[|U|^2+
                      \|A^{-1/2}(D U)A^{-1/2}\|_{\rm HS}^2\right]
               \le\mathbb E_p s_p^2\le C L\log(2L) .
           \qquad}                                                   \tag{3}
$$

先由[单侧延拓](speed.md#单侧几何延拓)的转速，从两层同时向盒的两侧延拓，外界为零。共同旋转两层 $\theta$ 相对原律的熵，至多为把盒内各点按上述角表旋转的熵。单边能量 Taylor 余项至多 $C\theta^2$ 乘相应转速差的平方，所有一次项之和的期望为零，由旋转分部得出。总费用至多 $C\theta^2 L\log(2L)$。各点报告使用旋转等变的噪声核，故熵仍有同一上界，代入[相对导数界 (3)](map.md#与另一收缩比较)得 (2)。

对于固定盒，$p$ 是光滑正密度，位移有界，故可在积分内求两次角导数，
$$
       D(p(y)\Vert p(\mathscr R y))
                      =\tfrac12\theta^2\mathbb E_p s_p^2+o(\theta^2).
$$
另由两层的真实得分方差界 $\mathbb E_p s_p^2\le C L\log(2L)$。从 (2) 知 $(S_\theta-S)/\theta$ 在每个紧球的 $W^{1,2}$ 范数有界，极限是 $U$，故 $U$ 有弱导数。此外几乎处处
$$
                   \lim_{\theta\to0}\frac{A_\theta-A}{\theta}=D U
$$
在角变量上用绝对连续代表理解。说明这个取限。对任一球，$A_\theta$ 作为角和空间的联合函数，关于角的差商有局部平方一致界，由 (2)、旋转的变量代换及 $p$ 在球内的正下界得到。因而角方向有平方可积弱导数。其值为
$\mathscr R^{-1}(D U)(\mathscr R y)\mathscr R$，由对 $S_\theta$ 先作角导数再作空间导数。可先对几乎处处的角起点使用其一维绝对连续版本，再旋转变量把该起点换回零。

在[相对熵的矩阵式 (2)](map.md#与另一收缩比较)对 $A^{-1/2} A_\theta A^{-1/2}$ 的矩阵项乘 $2/\theta^2$。逐点由 $x-1-\log x$ 在一处的二阶展开得到 $\|A^{-1/2}(D U)A^{-1/2}\|_{\rm HS}^2$。可选同时与代表相符的一列角度趋于零。用 Fatou、非负性和上式的熵展开，得到 (3)。

## 加权的速度

置 $H(y)=Jy\cdot S(y)$，则 $\nabla H=U$。有
$$
       \mathbb E_p H^2\lesssim L^2,\qquad
       \mathbb E_p[U^{\mathsf T} A^{-1} U]
                   \lesssim L^{3/2}\sqrt{\log(2L)} .
                                                                    \tag{4}
$$
第一项由[正则输运中的角度投影 (4)](convex.md#角度的两个投影)及 $S_\lambda\to S$。第二项可直接对光滑有界向量测试 $v$ 用
$$
        U^{\mathsf T}A^{-1}U=\sup_v(2U\cdot v-v^{\mathsf T}A v)
$$
的积分版本。正则回归的导数在紧集上以分布收敛且一致有界，导数一次出现的配对可以通过极限。先取光滑紧支测试，最后用相对于 $p$ 的平方逼近及截断取上确界。代入[两向误差 (2)](convex.md#耦合与结论)即得。

(3) 比 (4) 的第二项多控制一阶导数，所计的量不同。特别正向的普通平方需要 $|A^{-1}U|^2$，不能把 (4) 的一次逆矩阵改成两次。此处也未用 (1) 的矩阵估计乘上模长为 $L$ 阶的整张随机记录。
