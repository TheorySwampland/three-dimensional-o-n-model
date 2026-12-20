# 以停止似然的重叠排除额外预测

采用[停止估计](stop.md)的全部记号，$T>0,B>C_0,M>1$ 固定。目标 $H_R$ 为自旋的实读数，满足

* $H_R^2$ 在 $\nu$ 下一致可积。
* 与所有有限组二进小盒上的归一化信号平均，$H_R$ 有联合极限。该极限中 $H$ 中心化，且独立于整组信号。

则有
$$
                   \boxed{\qquad
                        \mathbb E|\mu_\tau H_R|^2\longrightarrow0 .
                   \qquad}                                            \tag{1}
$$
此处不预设有限窗信号对于任意源的三维次高斯不等式。证明利用两份自旋的似然积，先在**有界重叠**上取极限，再对极限高斯信号使用指数矩。停止不能简单扔掉，因其依赖全部已经看见的记录。

## 二进坐标与重叠

把信号 $u_{x,b}$ 等距嵌入
$\mathcal H=L^2([0,1)^3;\mathbb R^{\mathcal B})$，在每格上乘 $R^{3/2}$ 作常量。记 $P_l$ 为边长 $2^{-l}$ 的二进小盒内取平均的正交投影，$Q_l=I-P_l$。$u^{[l]}=P_lu$ 以各小盒的归一化指示函数为基，其 $A,b$ 坐标为
$$
                \frac{2^{3l/2}}{R^{5/2}\sqrt{a_b}}
                             \sum_{x\in RA}(P_{b,x}-a_b).
$$
这些有限组坐标按[全尺度联合极限](moment.md#联合极限)趋于同一组中心高斯坐标 $\xi^{[l]}$。协方差算子 $\mathcal A$ 的核是固定矩阵乘 $1/(4\pi|y-z|)$，因此 Hilbert–Schmidt。这里并不把 $\xi$ 本身当成 $\mathcal H$ 值随机变量。

取两份自旋 $s,s'$，以撇号标注第二份。写
$$
         q_R=\langle u,u'\rangle,\qquad
         q_{R,l}=\langle P_lu,P_lu'\rangle .
$$
在独立原律 $\nu\otimes\nu$ 下，
$$
             \lim_{l\to\infty}\limsup_R
                     \mathbb E_{\nu\otimes\nu}|q_R-q_{R,l}|^2=0.       \tag{2}
$$
事实上以 $\Gamma$ 记 $u$ 的原律协方差，左侧极限内的量为 $\|Q_l\Gamma Q_l\|_{\rm HS}^2$。由[原格谱界](line.md#局部读数的空间反射)和分量 Cauchy，
$$
              0\preceq\Gamma\preceq
                     C R^{-2}(L_{\rm lat}^{-1}|_{C_R\times C_R})
                                         \otimes I_{\mathcal B},
$$
$L_{\rm lat}$ 为三维正格点 Laplace 算子。右边等距嵌入后的核在平方可积意义下收敛，见[格林核的高频估计](sparse.md#消去高频)。对两个正矩阵同时左右压缩后仍有矩阵序，正矩阵的 Hilbert–Schmidt 范数随该序不减，故有 (2)。同一证明适用于 $Z_i/R$ 在任何固定放大盒上的独立重叠。

记 $\pi$ 为两份独立的极限坐标连同目标 $H,H'$ 的分布。$q_l=\langle\xi^{[l]},\xi'^{[l]}\rangle$ 在 $L^2(\pi)$ 下收敛到一个实随机变量 $q$，因 $\mathcal A$ 为 Hilbert–Schmidt。故原律下 $(H_R,H_R',u^{[l]},u'^{[l]},q_R)$ 的联合极限为对应的 $(H,H',\xi^{[l]},\xi'^{[l]},q)$，对全部 $l$ 同时成立。此处和下文坐标列用可数乘积拓扑。

## 高斯极限上的指数估计

取固定的 $l_0$ 充分大，使 $8T\|Q_{l_0}\mathcal A Q_{l_0}\|_{\rm HS}<1/2$。对 $l\ge l_0$，差 $q_l-q_{l_0}$ 是两份高斯坐标在 $P_l-P_{l_0}$ 上的内积。记该子空间上的压缩协方差为 $\mathcal A_l$，直接逐特征方向积分得
$$
       \mathbb E_\pi e^{v(q_l-q_{l_0})}
           =\det(1-v^2\mathcal A_l^2)^{-1/2}
                            \quad (|v|\le8T).
$$
因压缩后的 Hilbert–Schmidt 范数一致充分小，右边一致有界，对 $q-q_{l_0}$ 用 Fatou。故对任意固定 $K$，在
$$
           \|\xi^{[l_0]}\|,\ \|\xi'^{[l_0]}\|\le K
$$
的限制下，$e^{8T|q_l|}$ 和 $e^{8T|q|}$ 的积分一致有界。不要求低坐标与高坐标相互独立。

## 似然积在停止时刻的恒等式

在两份自旋及同一份参考记录上定义有限正测度
$$
 d\rho_R=L_{s,\tau}L_{s',\tau}\,d\nu(s)d\nu(s')d\gamma(\omega)
        =D_\tau^2\,d\gamma(\omega)\,d\mu_\tau(s)d\mu_\tau(s').
$$
从[停止估计 (2)–(3)](stop.md#记录及停止)可知总质量至多为 $M/\eta$，$q_R$ 在此测度下有一致二阶界。任一单份自旋的边缘均由 $(M/\eta)\nu$ 支配，因 $D_\tau\,d\gamma$ 下抽取后验样本恢复原律。故可对
$$
       (H_R,H_R',(u^{[l]},u'^{[l]})_{l\ge0},q_R,r_R),\qquad
                       r_R=\tau/R\in[0,T]
$$
取弱收敛子列，记极限正测度为 $\rho$，末一变量写 $r$。

对给定两份自旋，每步两份似然乘子的参考期望为
$$
                R^{-3}\sum_{x,b}\frac{P_{b,x}(s)P_{b,x}(s')}{a_b}
                                  = 1+q_R/R >0.
$$
于是 $L_{s,k}L_{s',k}/(1+q_R/R)^k$ 对参考记录是均值一的鞅。用有界停止，对于任意仅依赖两份自旋的有界函数 $h$ 有
$$
        \int h(1+q_R/R)^{L-\tau}\,d\rho_R
               =\int h(1+q_R/R)^L\,d(\nu\otimes\nu).                  \tag{3}
$$
先取 $h$ 为上述坐标中除 $r_R$ 外有限多个坐标的有界连续函数，再乘 $q_R$ 的连续紧支截断。此时两幂在截断上分别一致趋于 $e^{(T-r_R)q_R}$ 和 $e^{Tq_R}$。传极限后，由有限坐标定测度，在所有有界 $q$ 的带上，得到精确测度恒等式
$$
         \int e^{(T-r)q}\,\rho(d\zeta,dr)= e^{Tq}\,\pi(d\zeta),         \tag{4}
$$
其中 $\zeta$ 汇总除 $r$ 外的变量，包含 $q$。按可数个带拼接，(4) 作为正测度等式在全空间成立。特别地，$\rho$ 的 $\zeta$ 边缘满足
$$
                     \rho_\zeta\le \max(1,e^{Tq})\,\pi .               \tag{5}
$$
确实 $e^{(T-r)q}\ge\min(1,e^{Tq})$。因而在 $\rho$ 下 $q$ 仍是有限维投影重叠 $q_l$ 的依测度极限。这一步没有在格点上抽掉任何无界似然的尾部。

## 正定核消去补偿因子

先取有界连续函数 $f$，并取连续紧支截断 $0\le\chi\le1$。记
$$
   A_R=(f(H_R)-\nu f(H_R))\chi(\|u^{[l_0]}\|),\qquad
   A=(f(H)-\mathbb E_\pi f(H))\chi(\|\xi^{[l_0]}\|).
$$
对应第二份为 $A_R',A'$。由目标与全部高斯信号独立，及低坐标截断下的指数估计，(4) 给
$$
                  \int AA'e^{(T-r)q}\,d\rho
                   =\int AA'e^{Tq}\,d\pi=0 .                         \tag{6}
$$
要点是
$$
                 \int AA'e^{(T-r)q}\,d\rho\ \ge\
                         \int AA'\,d\rho\ \ge 0 .                     \tag{7}
$$
因 $\rho$ 的定义涉及停止和极限，需要说明保号的传递。

固定 $l\ge l_0$，再给 $A_R$ 乘一份 $\|u^{[l]}\|$ 的连续紧支截断，得到 $\widetilde A_R$。任意整数 $k\ge0$ 有
$$
 \begin{aligned}
  \int\widetilde A_R\widetilde A_R'
                  (T-r_R)^k q_{R,l}^k\,d\rho_R
   &=\int D_\tau^2(T-r_R)^k
       \left\|\mu_\tau\!\left(\widetilde A_R(u^{[l]})^{\otimes k}\right)
                                      \right\|^2 d\gamma\ge0 .
 \end{aligned}
$$
这仅用给定记录后两份后验条件独立，以及 $T-r_R\ge0$。被积函数对弱收敛所涉及的坐标有界连续，所以传到 $\rho$。再放掉第二份截断，用 (5) 和低坐标截断下的指数界即可。各阶除以 $k!$ 求和，得
$$
             \int AA'e^{(T-r)q_l}\,d\rho\ge\int AA'\,d\rho\ge0.
$$
所用级数绝对可积，且 $l\to\infty$ 可在积分中取极限。具体地，在 $A A'$ 的支撑上，(5) 将 $e^{2T|q_l|}$ 的积分控制为 $\pi$ 下 $e^{T|q|+2T|q_l|}$ 的积分，后者由 Cauchy 和前述 $8T$ 指数界一致控制。结合 $q_l\to q$ 依测度收敛即得 (7)。

因此对每个所取子列都有
$$
              \lim_R\int D_\tau^2(\mu_\tau A_R)^2\,d\gamma
                               =\int AA'\,d\rho=0.
$$
这就给出全列收敛。用 Cauchy 得真实律下 $\mathbb E|\mu_\tau A_R|\to0$，有界性给出二阶收敛。保持 $l_0$ 固定并令 $\chi$ 在越来越大的球上为一，由低坐标紧性及条件期望收缩可去掉截断。最后以连续截断的恒等函数作 $f$，用 $H_R^2$ 一致可积及 $\nu H_R\to0$，即得 (1)。
