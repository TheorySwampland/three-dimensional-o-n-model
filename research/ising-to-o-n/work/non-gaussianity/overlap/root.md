# 换根后用一份二荷差支付整段平方跳差

**研究推导，待复核。** 接[逐次删圈](project.md)。保留原来的 $N=3,4$、有限图、$S,P,\alpha,q(s),a_s$、$\rho_q$ 及 $V,J,J^A,M_i^a,K^a$。这里用初始角图的一份二荷核之差控制固定磁窗，再用它的单调上界控制全部时刻的累积算子范数。常数至多损失一个随矩阵维数增长的对数。未将时间积分与算子范数交换。

## 给定初始角图

给定平方振幅表 $a$，在它的 XY 图按 $S$ 上的单位速率删圈，$a_s$ 是余表，$\mathbb E_a$ 对这份动力学取均值。另以 $d\mu^a_{ii}$ 表一条初图普通根闭迹，$T_k^\sigma$ 为在 $k$ 的实际时间。置
$$
   L_t^a(i,k)=\tfrac12 [K^a(i,k)-\mathbb E_a K^{a_t}(i,k)],\qquad
   H_t(a)=\alpha\sum_{i,k} L_t^a(i,k)\,M_i^a P^*P M_k^a .
$$
则
$$
 \boxed{\begin{aligned}
  L_t^a(i,k)
     &=\int T_k^\sigma(1-e^{-tT^\sigma(S)})\,d\mu^a_{ii}\\
     &=\sum_{x\in S}\int T_i^\sigma T_k^\sigma
            \frac{1-e^{-tT^\sigma(S)}}{T^\sigma(S)}\,d\mu^a_{xx},\\
            H_t(a)&=\int_0^t J_s^A(a)\,ds .
 \end{aligned}}                                                     \tag{1}
$$
在零分母处取连续值。$L_t^a,H_t(a)$ 均半正定且逐项非负。

首行用[一访及时间衰减 (5)–(6)](../traceaxis/active.md#普通链的绝对时间)，普通根桥带一枚 $k$ 的时间标记正是 $K^a(i,k)/2$。次行可另乘任意只依赖总时间表 $T^\sigma$ 的有界非负函数。事实上，把根为 $x$ 的闭迹在 $i$ 的所选时刻分成 $x\to i$ 和 $i\to x$，互换两段，改成根为 $i$ 的闭迹在 $x$ 选一个时刻。两条指定桥的共同时间密度对调不变。即使 $x=i$ 或 $k$ 与已有点重合，仍成立。对 $x$ 求和即抵消分母。后两式和正性由定义与根闭迹上的平方得到。

故[平方跳差 (2)](project.md#多次删圈)给任意预定实列 $h$ 以
$$
          \int_0^t\mathbb E J(q(s))(h,h)\,ds
                  \le C\,\mathbb E_{\rho_{\mathbf1}} H_t(a)(|h|,|h|).
                                                                    \tag{2}
$$
特别是同一对 $i,k$ 的费用至多 $K^a(i,k)/2$，还可取 $t\sum_{x\in S}R^a_{xik}$ 与之较小，$R$ 见[三点界](project.md#算子范数)。第二种上界在极短的根闭迹处有用。

## 时间积分的高矩

用 (1) 的两种上界定义
$$
    \bar H_t(a)=\alpha\sum_{i,k}
       \min\left\{\tfrac12 K^a(i,k),\,t\sum_{x\in S}R^a_{xik}\right\}
                                       M_i^a P^*P M_k^a .
$$
该矩阵随 $a$ 逐项不减。令 $E$ 表任意非空坐标集上的限制，维数为 $m$。例如可取 $P$ 或恒等。对任意整数 $l\ge1$ 都有
$$
 \boxed{\quad
   \left(\mathbb E\left\|E\left(\int_0^t J(q(s))\,ds\right)
                                           E^*\right\|_{\rm op}^l\right)^{1/l}
    \le C l\,m^{1/l}
      \left(\mathbb E_{\rho_{\mathbf1}}
                       \|E \bar H_t(a) E^*\|_{\rm op}^l\right)^{1/l}.
        \quad}                                                     \tag{3}
$$
这里 $C$ 同样只依赖分量数和入射边强和。特别可取 $l=\lceil\log(2m)\rceil$。这里没有假设 $L_t^a$ 本身随振幅逐项不减。

令 $\mathcal F_s$ 是至 $s$ 的无色删圈历史，定义连续非降矩阵
$$
       A_v=\int_0^v E\,\mathbb E[J_0^A(a_s)\mid\mathcal F_s]\,E^* ds .
$$
此处和以下的非降同时指逐项及半正定次序。给定 $\mathcal F_s$ 后 $a_s$ 服从 $\rho_{q(s)}$，由[当前表的比较 (3)](project.md#多次删圈)，(3) 左边的随机范数逐样本至多 $C\|A_t\|_{\rm op}$。这是先对每个实列用绝对值，再取上确界，不要求 $J$ 的非对角元非负。

对每个 $v\le t$ 有逐项上界
$$
     \mathbb E[A_t-A_v\mid\mathcal F_v]
           \le \mathbb E[E\bar H_t(a_0) E^*\mid\mathcal F_v].           \tag{4}
$$
为证先对余下每个 $s$ 用塔式法则消去内层投影，再给定完整的有色历史到 $v$。在 $J_0^A(a_s)$ 中把两份 $M_i^{a_s}$ 都放大到 $M_i^{a_0}$。剩下的时间系数给定 $a_v$ 后在 $[v,t]$ 积分，由 (1) 及时间衰减，正是 $L^{a_v}_{t-v}(i,k)$。再以这两种单调上界的较小值控制，用 $a_v\le a_0$ 即得 (4)。

对 $l\ge2$，利用 $\operatorname{tr}d(A_v^l)=l\operatorname{tr}(A_v^{l-1}d A_v)$ 以及 $A_0=0$，有
$$
 \begin{aligned}
   \mathbb E\operatorname{tr} A_t^l
    &=l\,\mathbb E\int_0^t \operatorname{tr}[(A_t-A_v)d(A_v^{l-1})]\\
    &\le l\,\mathbb E\operatorname{tr}
                           [E\bar H_t(a_0)E^* A_t^{l-1}].
 \end{aligned}
$$
第一行是将 $A_v^{l-1}$ 也写为从零起的积分并交换次序。第二行用 (4)，因为 $d(A_v^{l-1})/dv$ 适应 $\mathcal F_v$ 且逐项非负，毋须为半正定。固定有限图上各项有界。用 $A_t$ 非负特征值的 Hölder 不等式，最后一行至多
$$
   l\,m^{1/l}
       \|\|E\bar H_t(a_0)E^*\|_{\rm op}\|_{L^l}
            (\mathbb E\operatorname{tr} A_t^l)^{1-1/l}.
$$
$l=1$ 直接对 (4) 在 $v=0$ 取迹。结合 $\|A_t\|_{\rm op}^l\le\operatorname{tr} A_t^l$ 即得 (3)。

## 单次大跳

同一份初图上定义
$$
     Q_l(a,E,t)=\alpha\sum_{x\in S}\int
         \operatorname{tr}\big[(E D^a(\sigma)E^*)^{2l}\big]\,
          \frac{1-e^{-tT^\sigma(S)}}{T^\sigma(S)}\,d\mu_{xx}^a .
$$
对任意整数 $l\ge1$，有
$$
    \boxed{\quad
       \mathbb E\!\sum_{0<s\le t}
               \|E\Delta V_s E^*\|_{\rm op}^{2l}
                  \le (Cl)^{2l}\mathbb E_{\rho_{\mathbf1}} Q_l(a,E,t) .
         \quad}                                                     \tag{5}
$$
$\Delta V_s$ 只在实际跳时非零。这里不必将矩阵元或有限方向逐一作并集界。

按[一条桥](project.md#一条桥)的联合概率，在一条当前根闭迹上写 $B_v=E W_{[0,v]} E^*$ 和 $C_v=E D^a_{[0,v]}E^*$，下标表示左侧只积至路径实际时间 $v$，右侧只用截至此时的时间表。取 $p=2l$。两者均实对称且逐项非负非降，$B_v$ 适应无色桥前缀，$\dot B_v$ 逐项不超过 $C\mathbb E[\dot C_v\mid\mathcal H_v]$。故
$$
 \begin{aligned}
   \mathbb E\operatorname{tr}(B_\zeta^p)
     &=p\,\mathbb E\int\operatorname{tr}(B_v^{p-1}\dot B_v)\,dv\\
     &\le Cp\,\mathbb E\int\operatorname{tr}(B_v^{p-1}\dot C_v)\,dv
      \le Cp\,\mathbb E\operatorname{tr}(B_\zeta^{p-1} C_\zeta).
 \end{aligned}
$$
最后一步逐项放大。对 $B_\zeta$ 取特征基，按绝对值和 Hölder 估计，$C_\zeta$ 在该基的对角元绝对值的 $p$ 次和至多 $\operatorname{tr}(C_\zeta^p)$，由其谱分解及 Jensen 即得。因此
$$
          \mathbb E\operatorname{tr}(B_\zeta^p)
                    \le (Cp)^p\mathbb E\operatorname{tr}(C_\zeta^p).
$$
$E\Delta V E^*$ 的算子范数不超过 $B_\zeta$ 的算子范数。将桥恢复质量，在删圈过程沿时间对各根强度积分，即得实际跳的期望总和上界。右侧先把 $D^{a_s}$ 放大成 $D^{a_0}$，因迹按矩阵元展开非负，再同 (2) 用初图时间衰减积分。这样得到 (5) 的 $Q_l$。即使单次大跳读数在见到整条根闭迹以后才选方向，所用矩仍是同一次初图实验的迹。

(3)、(5) 控制补偿鞅所需的两个量。[倒向线性方程](control.md)说明怎样使用这两式而免于对每个时刻分别估算 $J$ 的算子范数。
