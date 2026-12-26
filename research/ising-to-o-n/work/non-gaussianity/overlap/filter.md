# 用预定磁窗检验弱报告下的三阶与四阶响应

**研究推导，待复核。** 承接[薄带复原](../onset/noisy.md)及[两次回归的四阶检验](../onset/pulse.md)。在常速同时观测时，有一组耗散恒等式只用**确定的线性磁窗**作全部外腿。无需给四阶累积量先扣随机的二次回归，也不用逆后验协方差。代价是在给定上界时还须控制两处非负损耗。

## 有限维恒等式

取有界实随机列 $q\in\mathbb R^n$ 及实平方可积 $U$，假定 $(q,U)$ 与 $(-q,-U)$ 同律。给出观测
$$
            dY_s=q\,ds+dB_s,\qquad 0\le s\le t ,
$$
$B$ 是独立标准布朗运动。用下标 $s$ 记给定报告至 $s$ 的条件期望、方差、协方差及联合累积量 $\kappa_s$。取任意**预定**列 $b$，记
$$
 \begin{aligned}
    U_s&=U-(t-s)b^\top q,\qquad C_s=\operatorname{Cov}_s(q,q),\\
    g_s&=\operatorname{Cov}_s(q,U_s)-b,\\
    H_s&=\kappa_s(U_s,q,q),\qquad J_s=\kappa_s(U_s,q,q,q),\\
    L_s&=\operatorname{Var}_s U_s+(t-s)\|b\|^2,\\
    P_s&=g_s^\top C_s g_s,\qquad
    D_s=\operatorname{tr}(C_s H_s^2)+g_s^\top C_s^2g_s .
 \end{aligned}
$$
重复的 $q$ 各有独立坐标下标，范数一律取全部有序坐标的平方和开根。特别 $H_s$ 是实对称矩阵。写
$$
             \Delta_b=L_0-\mathbb E\operatorname{Var}_t U.
$$
$L_0$ 是用 $b^\top Y_t$ 估计 $U$ 的平方误差。则有
$$
 \boxed{\begin{aligned}
    \Delta_b
      &=\int_0^t \mathbb E\|g_s\|^2\,ds,\\
    \Delta_b+2\int_0^t(t-s)\mathbb E P_s\,ds
      &= t\|g_0\|^2+\int_0^t(t-s)\mathbb E\|H_s\|^2\,ds,\\
    \Delta_b+3\int_0^t(t-s)\mathbb E P_s\,ds
       +\tfrac32\int_0^t(t-s)^2\mathbb E D_s\,ds
      &= t\|g_0\|^2+\tfrac12 t^2 P_0
          +\tfrac12\int_0^t(t-s)^2\mathbb E\|J_s\|^2\,ds .
 \end{aligned}}                                                     \tag{1}
$$
$P_s,D_s$ 逐样本非负。特别可取
$$
             b=(I+t C_0)^{-1}\operatorname{Cov}_0(q,U)
$$
使 $g_0=0$，此时 $\Delta_b$ 是最佳线性读数与全部报告的预测误差差值。也可取 $b=0$ 并保留初始两项，此时右侧的 $U_s=U$ 与报告时刻无关。

### 三阶漂移中的抵消

以 $dW_s=dY_s-\mathbb E_s q\,ds$ 表创新。写 $A_s=\kappa_s(q,q,q)$，$A_s(v)$ 表最后一个下标与 $v$ 收缩。下文省略下标。直接有
$$
 \begin{aligned}
      dC &= A(dW)-C^2\,ds,\\
      dg &= H\,dW-Cg\,ds,\\
      dH &= J(dW)-(C H+H C+A(g))\,ds,\\
      dL &= dM-\|g\|^2 ds ,
 \end{aligned}                                                     \tag{2}
$$
$M$ 为鞅。确实对任意有界读数 $D$，$d\mathbb E_s D=\operatorname{Cov}_s(D,q)\cdot dW$，由正似然的商法则，亦见[多项式回归](../positive/regression.md#回归的漂移与噪声)。取条件矩母函数的对数，噪声为倾斜后的条件均值与原条件均值之差，漂移为此差的负平方范数之半。对两枚或三枚标签求导，漂移中把标签分成两个非空组各作一次累积量再沿 $q$ 收缩。同一条标签 $U_s$ 随时刻变动的导数另给 $b^\top q$，正好将 $\operatorname{Cov}_s(q,U_s)$ 改为 $g$。对 $L$ 用方差的漂移 $-\|\operatorname{Cov}_s(q,U_s)\|^2$、换窗项及 $-\|b\|^2$。先截断 $U$ 可用矩母函数求导，再按二次均值放开。所有含 $U_s$ 的噪声系数在所用固定维数下至多是常数乘 $1+\mathbb E_s|U|$，取二次量的期望恒等式可直接由截断式收敛得到。

由 (2) 得
$$
 \begin{aligned}
 (\mathbb E\|g\|^2)' &=\mathbb E[\|H\|^2-2P],\\
 (\mathbb E\|H\|^2)' &=\mathbb E[\|J\|^2-4\operatorname{tr}(C H^2)
                                             -2(H,A(g))],\\
 (\mathbb E P)' &=\mathbb E[\operatorname{tr}(C H^2)
                              -3g^\top C^2g+2(H,A(g))].
 \end{aligned}
$$
最后一行的交叉项来自 $dC$ 与 $dg$ 的共同噪声，和上一行的三阶漂移完全抵消。故
$$
       (\mathbb E[\|H\|^2+P])'=\mathbb E[\|J\|^2-3D].
$$
初态 $H_0=0$ 由反号对称。逐次积分，分别用 $\|H\|^2-2P$ 和 $(\|H\|^2+P)-3P$，即得 (1)。

## 概率下界

令 $Z_s=\mathbb E_s(U-b^\top Y_t)$，则
$$
             Z_s=\mathbb E_s U_s-b^\top Y_s,\qquad dZ_s=g_s^\top dW_s .
$$
取任一停时 $\tau\le t$。对 $(t-s)\|g_s\|^2+(t-s)^2(\|H_s\|^2+P_s)/2$ 应用上面的漂移，舍去停止处及积分中的非负量，得到
$$
   \mathbb E Z_\tau^2\le t\|g_0\|^2+\tfrac12 t^2 P_0
         +\tfrac12\mathbb E\int_0^\tau(t-s)^2\|J_s\|^2 ds .         \tag{3}
$$
只用第一项 $(t-s)\|g_s\|^2$ 还得
$$
        \mathbb E Z_\tau^2\le t\|g_0\|^2+
                       \mathbb E\int_0^\tau(t-s)\|H_s\|^2 ds .
$$
因此在任何使初始项趋零、$\liminf\mathbb E Z_t^2>0$ 且 $Z_t^2$ 一致可积的图列上，分别有
$$
 \boxed{\quad
   \liminf\Pr\!\left\{\int_0^t(t-s)^2\|J_s\|^2ds\ge c\right\}>0,
   \qquad
   \liminf\Pr\!\left\{\int_0^t(t-s)\|H_s\|^2ds\ge c\right\}>0
           \quad}                                                  \tag{4}
$$
对某个固定 $c>0$ 成立。事实上在所测积分首次达到 $c$ 时停下，未达到取 $\tau=t$。若相应事件的概率趋零，则 $\mathbb E Z_t^2\le\mathbb E Z_\tau^2+o(1)$，与充分小的 $c$ 冲突。

## 真面上的预测

取三维零场最近邻球面模型，固定有限整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)取该温度的周期极限态。假定 W，沿[弱报告](../onset/noisy.md)的 $3/2<\rho<2$ 宽二荷纪录和共同子列，取该文 $U=X(f)$、$m$、$\mathcal B,\mathcal L$。用 $d\to\infty$、$d/R\to0$ 的薄带 $S$，$q$ 为其上 $\mathbf X_i=\sqrt2 s_i$ 的所有实坐标，$t=A/d$。令 $A,M\to\infty$ 充分慢，$M$ 为限定切向范围的倍数。报告 $Y_t/\sqrt t$ 就是该文的高斯报告。

取上面的确定最优 $b$。则
$$
       b^\top Y_t=\Pi_P U+o_{L^2}(1),\qquad
       Z_t=m-\Pi_P U+o_{L^2}(1).
$$
确实在初始图上 $b^\top Y_t$ 是 $U$ 在带内含噪读数的最佳线性预测。若去掉噪声、保留整条无限带的真自旋作线性预测，方差极限为 $\mathcal L$，由[薄带预测 (1)](../schur/strip.md#结论)；加上独立噪声坐标也不变。另一方面，[平面线性逼近](../onset/noisy.md#同时消去带内任意线性读数)给出能以消失噪声逼近 $\Pi_P U$ 的带内系数。上下夹住并用正交分解即得首式。次式用真实条件均值的薄带复原。该文还给出 $m-\Pi_P U$ 的高斯极限及二阶矩收敛，故 $Z_t^2$ 一致可积。

于是
$$
    \boxed{\qquad
       \mathcal B-\mathcal L
       \le \liminf_R \tfrac12\int_0^t(t-s)^2
          \mathbb E\|\kappa_s(U-(t-s)b^\top q,q,q,q)\|^2\,ds .
       \qquad}                                                     \tag{5}
$$
若谱有至少两种质量，(4) 亦成立。对固定个磁窗及其任意实线性组合，$b$ 随窗线性变动，(1)、(5) 均可读成矩阵次序。其中 $b^\top q$ 是预定的一份线性磁窗，在整个时间积分中保持不变，只有前面的系数随 $s$ 变化。无须估计随机后验的回归系数。这个方向还需要对右侧作上界。
