# 单层自旋的有限窗口可恢复非高斯迹的检验

**研究推导，待复核。** 三维临界自由 XY。取[单层磁场](contact.md)的一列 $R$，仍要求三维磁场 $\Phi_R$ 有指数 $1<p<2$ 的非高斯复返极限 $\Phi$，这里不要求 $B_R/A_R$ 收敛。令 $f\in C_c^\infty(\mathbb R^2)$ 非负、非零，$\rho\in C_c^\infty((1,2))$ 非负且积分为一。写 $\rho_d(t)=d^{-1}\rho(t/d)$，取单位方向 $e$，定义
$$
 \begin{aligned}
    U_{R,d}(f)&=e\cdot\Phi_R(\rho_d\otimes f),\\
    \mathcal F_{R,M}
       &=\sigma\{s_{(0,u)}:\ |u|_\infty\le MR\},\\
    Y_{R,d,M}(f)&=\mathbb E[U_{R,d}(f)\mid\mathcal F_{R,M}].
 \end{aligned}
$$
$M=\infty$ 指整张时间零平面。$Y_{R,d,M}$ 是真实格点单层的函数。定义使用原模型的条件期望，实际读取只用该层窗口，通常不等于加权自旋和。

## 固定形状的单层检验

存在固定 $d>0$ 和 $M<\infty$ 使
$$
 \boxed{\qquad
       \liminf_R
          \frac{-\kappa_4(Y_{R,d,M}(f))}
               {(\mathbb E Y_{R,d,M}(f)^2)^2}>0 .
 \qquad}                                                             \tag{1}
$$
可在任意给定的有限组窗上同时取得。更精确地，可取 $d_R\downarrow0$ 充分慢及任意 $M_R\to\infty$，使在任意固定的有限多测试上
$$
                 (\Phi_R,Y_{R,d_R,M_R})
                         \ \longrightarrow\ (\Phi,e\cdot\Phi_\Pi)   \tag{2}
$$
按联合分布及全部混合矩成立。$d_R$ 可为预选的可数个测试同时选取。本页结论包括[原线性窗口只有白噪声](contact.md#结论)的可能情形。

## 只用反射与窗口外误差

固定 $d\in(0,1/4)$。令 $\vartheta$ 为时间零反射。由[平面 Markov 性](../../ising-ii/plane.md)和反射对称性，
$$
    \mathbb E|U_{R,d}-Y_{R,d,\infty}|^2
             =\tfrac12\mathbb E|U_{R,d}-\vartheta U_{R,d}|^2 .
$$
由[有限镜面窗口 (1)](../mirror/window.md#结论)取 $k=0$，还可使
$$
         \limsup_{R\to\infty}
              \mathbb E|Y_{R,d,\infty}-Y_{R,d,M}|^2\le C_f/M         \tag{3}
$$
于 $M$ 充分大，$C_f$ 与 $d$ 无关。说明常数的一致性。该文的[绕开窗口 (5)](../mirror/window.md#穿过窗口与绕开窗口)只需估计两侧磁窗在距其至少 $MR/2$ 的六个面上的预测平方范数。将各面扩至整面后，每个反射二点至多为 $C g_{\lfloor MR/2\rfloor}\lesssim a_R/M$，用[轴值比较 (6)](../../continuity/prediction.md#逐点的尺度比较)。每个窗口格点权的总和至多 $C_f/\sqrt{a_R}$，因为对固定 $d$ 作 Riemann 求和时 $\rho_d$ 的积分为一。也可在 $d_RR\to\infty$ 时直接用此界。于是得到 (3)，未对 $\rho_d$ 作任何微分。

先送 $R$ 至无穷，再由[连续平面迹](../recurrence/trace.md#平面迹与分离构形)送 $d\downarrow0$，反射差的极限为零。具体地，平行位移 $u$ 的核始终被 $C(0,u)$ 上控，因为 $C$ 径向递减，故只沿法向作涂抹也有同一个极限。两项误差正交，由 (3) 得
$$
     \lim_{M\to\infty}\limsup_{d\downarrow0}\limsup_R
                       \mathbb E|U_{R,d}-Y_{R,d,M}|^2=0 .
$$
在同一次序下 $U_{R,d}$ 二阶矩有界，Wick 及条件 Jensen 给 $U,Y$ 的全部固定阶矩界。由插值，所有有限阶的误差亦趋零。联合收敛和 (2) 的对角选择随之成立，取 $d_RR\to\infty$。由迹的严格负四阶累积量，先选 $d$ 使连续涂抹矩和反射差达到给定精度，再选充分大的固定 $M$ 即有 (1)。

## 正下密度的有限组参数

给定一个 $f$，还能取有限多组固定 $(d_i,M_i)$ 以及 $\epsilon,c>0$，使
$$
  \liminf_{n\to\infty}\frac1n
     \#\left\{1\le j\le n:\ \exists i,\quad
        \mathbb E Y_{2^j,d_i,M_i}^2>\epsilon,\quad
        -\kappa_4(Y_{2^j,d_i,M_i})>\epsilon
                (\mathbb E Y_{2^j,d_i,M_i}^2)^2\right\}\ge c .       \tag{4}
$$
取任意前缀经验极限。由[全前缀下界 (1)](../recurrence/window.md#全部前缀上的频率与每个固定长度的过去窗口)，有统一正概率的非高斯严格指数表。对几乎每张这种表，(1) 的证明可固定 $d$ 为正有理数、$M$ 为正整数，在一整个开邻域内对充分大指标同时保持严格的方差下界和四阶亏损。确实 (3) 的上界只由几何给出，反射差和 $U_{R,d}$ 各固定阶矩是磁场表的连续坐标。也可沿趋向该表的任意违反列重复上面的比较。

枚举所有有理参数对，若 (4) 不成立，依次取前 $n$ 组、门槛 $1/n$，找到好点比例小于上述统一概率一半的趋长前缀。取其经验极限，选出前述开邻域的有限并使测度大于统一概率一半。它们用到有限份参数和正门槛，违反开集下极限。这证明 (4)。
