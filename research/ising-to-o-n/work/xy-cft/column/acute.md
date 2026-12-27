# 给定任意次数后复相位曲率的对称比较

**有限图定理，研究推导待复核。** 铁磁 XY 任意有限图。采用[条件磁表的双份交替路](../operator/exchange.md#两份余表的共同表示)与[正权协方差序](loewner.md)。后者适用一般齐次实稳定表；下述复相位证明使用 XY 额外的交替路结构。

真实零偏移的锐角结论已有[全部边的相位 Hessian](../charge/acute.md)，并且上界常数可取一。[简单圈的复相位范围](../risk/tube.md)允许任意整荷和流偏移。这里保留给定任意类别精确枚数的条件表，在一般实偏移处取全纯函数的**偶部**，给出 (5) 的 $\cos d,\sec d$ 和 (6) 的全阶混合估计。实部取偶不需要原过程本身有反号对称。

## 真实方向

在每个位置给任意多个实磁场标签 $i$，强度 $w_i\ge0$，位置 $x_i$，方向 $\theta_i$。记
$$
  Z(\theta)=\int\exp\left[
       \sum_{ab}J_{ab}\cos(\varphi_a-\varphi_b)
                +\sum_i w_i\cos(\varphi_{x_i}-\theta_i)\right]d\varphi ,
  \qquad \mathcal T_\theta=-\nabla_\theta^2\log Z(\theta),
$$
其中 $J_{ab}\ge0$，积分用各点 Haar 概率。任取方向的实提升，$d=\max_i\theta_i-\min_i\theta_i<\pi/2$。则
$$
   \boxed{\qquad
      \cos d\,\mathcal T_0\ \preceq\,
             \mathcal T_\theta\ \preceq\,
                               \mathcal T_0 .
   \qquad}                                                          \tag{1}
$$
这是全部标签**同时**移动时的二次型比较。对齐曲率为
$$
     \mathcal T_0(f,f)
        =\tfrac12\sum_{i,j} w_i w_j
          K_w(x_i,x_j)(f_i-f_j)^2,\qquad
         K_w(x,y)=E_w[\sin\varphi_x\sin\varphi_y].
$$
见[横向配对](../operator/cover.md#逐位预测)。不要求场强的正下界。由连续性，$d=\pi/2$ 时仍有 $\mathcal T_\theta\succeq0$。

在此没有外加整荷及独立实偏移，故上界取[无源 Hessian 比较 (3)](../../continuity/cumulant.md#四阶张量)的较强形式。下文 (5) 单独给的是 $\sec d$ 倍上界和同一下界。

角压强还有不发散的上界。令 $0\le d\le\pi/2$，定义
$$
           c_-(d)=\frac{1-\cos d}{d^2},\qquad
           c_+(d)=\tfrac12 ,
$$
两者在零处均取 $1/2$。有
$$
       c_-(d)\mathcal T_0(\theta,\theta)
         \le \log\frac{Z(0)}{Z(\theta)}
         \le c_+(d)\mathcal T_0(\theta,\theta) .                          \tag{2}
$$
确实沿 $t\theta$ 用 (1) 积分两次，零处的一阶导数为零。端点用连续性即可。[同序角导数 (3)](../charge/pick.md#混合导数)已将这一项延到 $d\le\pi$。此处比较的是指定外部标签的相位，不含在内部任意独立改动所有边相位。

## 复权中的正实部

更一般地，使用有限图上的任意非负有向端活动度，可指定部分已读类的精确枚数，条件须有正概率。以下 $n_j$ 只读未固定的各类枚数，每类含一个标号 $\sigma_j=\pm1$。写 $Q_j=\sigma_j n_j$，$\mathcal Z(s)=E e^{s\cdot Q}$，并令
$$
               L_s=\nabla_s^2\log\mathcal Z(s) .
$$
实 $s$ 时即带权的净荷计数协方差。对任意实 $u,\phi$ 且 $d=\operatorname{osc}\phi<\pi/2$ 有
$$
       \mathcal Z(u+i\phi)\ne0,\qquad
                       \Re L_{u+i\phi}\succeq0 .                   \tag{3}
$$
实部按矩阵逐项取。

取两份独立同律的条件表，令 $\xi_1,\xi_2$ 为两份的枚数。给定无色交替路径及其两端的类别，$Q(\xi_1)+Q(\xi_2)$ 已确定。由[交替路式 (1)](../operator/exchange.md#两份余表的共同表示)，两份之差为
$$
               Q(\xi_1)-Q(\xi_2)=
                         \sum_\gamma \epsilon_\gamma(e_{a_\gamma}-e_{b_\gamma})
$$
的条件分布，$\epsilon_\gamma$ 为独立公平号。于是
$$
   |\mathcal Z(u+i\phi)|^2
      =E\left[
           e^{u\cdot(Q(\xi_1)+Q(\xi_2))}
                   \prod_\gamma\cos(\phi_{a_\gamma}-\phi_{b_\gamma})
         \right] .                                                  \tag{4}
$$
在固定图上所有计数有任意指数矩，故此式亦由有限匹配逼近传回。每个余弦为正，路径数有限，右侧严格正。作为 $u$ 的函数，它是一个正测度的 Laplace 变换，故其对数 Hessian 正半定。左侧取对数后对 $u$ 的 Hessian 恰为 $2\Re L_{u+i\phi}$，证 (3)。两端相同类的路径给因子一，零长路也按同一规则。这里正性来自**固定实角后**的两份共同展开，并非假定单份复权为概率。

## 从正实部到两个常数

给定任意实 $f$，设
$$
                  H(z)=L_{u+z\phi}(f,f).
$$
$d>0$ 时，它在 $|\Im z|<\pi/(2d)$ 全纯且实部非负，在实轴上为实数。若 $H(0)=0$，则恒零。否则对偶部 $(H(z)+H(-z))/2$ 使用带到圆盘的变量 $w=\tanh(dz/2)$。偶部除以 $H(0)$ 后是 $w^2$ 的全纯函数，实部为正且零点值为一。取 $z=i$，有 $w^2=-\tan^2(d/2)$，偶部的值为 $\Re H(i)$。由圆盘 Schwarz 不等式，
$$
       \frac{1-\tan^2(d/2)}{1+\tan^2(d/2)}
             \le\frac{\Re H(i)}{H(0)}
             \le\frac{1+\tan^2(d/2)}{1-\tan^2(d/2)} .
$$
因此
$$
     \boxed{\quad
           \cos d\,L_u\preceq\Re L_{u+i\phi}\preceq \sec d\,L_u,
          \qquad
              |\Im L_{u+i\phi}(f,f)|\le\tan d\,L_u(f,f).
     \quad}                                                        \tag{5}
$$
虚部上界来自原 $H/H(0)$ 的圆盘像，$z=i$ 处在中心 $\sec d$、半径 $\tan d$ 的圆盘内。若 $d=0$，所有未读净荷之和固定，故 $L$ 不变。由[正权比较 (7)](loewner.md#真正两号场端)，$L_u$ 与 $L_0$ 还可按 $e^{\pm\operatorname{osc}u}$ 两侧比较，常数与标记数、外场强度、图和指定枚数无关。

在最初的真实方向试验中，每个标签拆成两类正负号，活动度各为 $w_i/2$。在有向生成式中令同一位置表的两类都取 $\phi_j=-\theta_i$，$u=0$。沿真实的角速度 $f_i$ 同样复制，$\mathcal T_\theta(f,f)$ 恰是对应的 $L_{i\phi}(f,f)$，因为两次角微分带来负号。此值为实，故 (5) 给 (1) 的下界。

## 含内部边和给定散度的版本

在[简单圈相位范围 (1)](../risk/tube.md#相位范围)的记号中，固定可行散度 $q$，允许内部边两向任意正权、任意实流偏移 $t$，令 $d=d(a)<\pi/2$ 是该处所有顶点简单圈上的相位和的绝对上界。对任意实方向 $b$，函数 $H(w)=b^{\mathsf T} H_q(t+w a)b$ 在 $|\Im w|<\pi/(2d)$ 中已有非负实部，在实轴取实值。因此完整保留上节的偶部比较，得到
$$
           \cos d\ H_q(t)\preceq \Re H_q(t+\mathrm i a)
                     \preceq \sec d\ H_q(t).
$$
虚部也有同一 $\tan d$ 界。这里未要求 $a$ 来自外源，亦不要求反号不变。$d=0$ 时按该文的简单圈分解，协方差不变。

## 固定个外权导数

(5) 还给不随图增长的解析估计。对实权 $u$，任取两份实读数 $f,g$，及 $m$ 个实方向 $v_j$，
$$
   \left| \partial_{v_1}\cdots\partial_{v_m}
                               L_{u}(f,g)\right|
         \le C^{m+1}m!\sqrt{L_u(f,f)L_u(g,g)}
                                  \prod_{j=1}^m\operatorname{osc}v_j .      \tag{6}
$$
若有方向为常数则导数为零。否则先把方向平移定标到 $[0,1]$。在 $\sum_j |z_j|\le1$ 上，(5) 和 (2) 型[实权比较](loewner.md#定理)将实部、虚部的二次型都控在 $C L_u$ 内，故两份测试的混合值由对应的半范数乘积控制。取各变量半径 $1/m$ 的 Cauchy 公式及 $m^m\le e^m m!$ 即得。该式可直接传给有共同指数矩的有限支撑读数极限。它控制真实的净荷插入，特别允许 $f,g$ 的方差趋于零，不必先加正的独立噪声。
