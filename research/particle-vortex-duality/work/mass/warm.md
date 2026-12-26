# 指数长度内的两种通道

**研究推导，待复核。** 采用[有限前缀的二荷幂降](drift.md)及其引用的论证。三维最近邻自由 XY，$\xi=1/m(\beta)\to\infty$，$G,K,g_r,b_r,X_r,a_r$ 都在**当前热图**，$a=\lim e^{mn}H_n$ 仍表层谱原子，$\chi=\sum_xG(x)$。临界盒和另记 $X_r^c$。取任一 $1<p<2$ 使 $X_r^c\lesssim r^p$。以下 $\delta>0$ 为足够小的固定常数，可以在各式间缩小。

## 平方泡图和热磁场纪录

对每个 $2\le R\le\xi$ 置
$$
          A(R)=\max_{1\le s\le R}X_s/s^{3/2},\qquad
          \mathcal B_R=\sum_{Q_R}G^2 .
$$
有
$$
 \boxed{\qquad A(R)\gtrsim R^\delta,\qquad
     \mathcal B_R\gtrsim R^{2\delta},\qquad
     \sum_{Q_R}K\lesssim R^{-\delta'}\mathcal B_R\quad(\delta'>0).
 \qquad}                                                            \tag{1}
$$
并且某个固定 $c>0$ 使每个大 $R$ 在 $[R^c,R]$ 有一个普通纪录 $s$ 满足
$$
                 X_l/X_s\le(l/s)^{3/2+\delta/2}\quad(1\le l\le s).      \tag{2}
$$
这在任意热图序列上都可选择，不要求临界格距的预定非高斯列。

证明将[临界前缀计算](../../../ising-to-o-n/work/xy-cft/drift/record.md#全部前缀)保留到 $R\le\xi$。由[有限指数长度镜面](mirror.md#整个指数长度上的推论)及二进分壳，
$$
  R g_{3R}\sum_{k\le3R}k g_k\gtrsim1,\qquad
          \sum_{k\le3R}k g_k\lesssim\sqrt{R}A(R).
$$
第二式在 $R$ 以上只用固定倍率盒和比较。对面深度 $l\le R/8$ 应用[折叠首次停止 (2)](../../../ising-to-o-n/work/large-charge/foldcharge.md#有限尺度式)，这一步只需有限桥、有界最近邻强度及同温反射。取[严格二荷幂](drift.md#结论) $0<\epsilon<1/8$，得
$$
  1\lesssim A(R)^4\big[(l/R)^{1/2}+(R/l)^2 l^{-\epsilon}\big].
$$
选 $l=\lfloor R^{1-\epsilon/4}\rfloor$ 得 $\delta=\epsilon/32$。由 Cauchy 得 $\mathcal B_R\gtrsim A(R)^2$。在 $s\le R$ 最大化 $X_s/s^{3/2+\delta/2}$，其值至少为 $c_1 R^{\delta/2}$，用 $X_s\lesssim s^2$ 即得所需 $s$ 及 (2)。

再取 $h=\lfloor R^{\delta}\rfloor$。因 $g_k\lesssim(1+k)^{-1}$，小盒中的 $K\le G^2$ 至多和为 $C h$。外部用二进壳 $r\le |x|_\infty<2r$ 上 $K(x)\le b_r^2\lesssim r^{-2\epsilon}a_r^2$，得
$$
   \sum_{Q_R}K\lesssim h+h^{-2\epsilon}
          \sum_{r\le R}^{\rm dyad}X_r^2/r^3
                \lesssim h+h^{-2\epsilon}\mathcal B_R .
$$
末步对每个盒把 $X_r$ 分到过去各壳，在各壳用 Cauchy，所得卷积核为 $2^{-3j/2}$，取平方和即可。于是 (1) 成立。

在全格也有
$$
 \begin{aligned}
  \mathcal B&=\sum_x G(x)^2\gtrsim\xi^{2\delta},\\
  0\le\sum_{i,j,x}\operatorname{Cov}(s_0\cdot s_{e_i},s_x\cdot s_{x+e_j})
           &\lesssim\sum_x K(x)\lesssim\xi^{-\delta'}\mathcal B .
 \end{aligned}                                                       \tag{3}
$$
事实上 $\sum_{x_t=n}K(x)$ 有正转移谱，支撑在 $[0,e^{-2m}]$，因 $K(x)\le G(x)^2\le e^{-2m|x|_\infty}$。每轴几何尾给盒 $Q_{\lfloor\xi\rfloor}$ 以外的份额至多 $6e^{-2}<1$，可吸收。协方差取[邻键二荷上盖 (5)](../../../ising-to-o-n/work/embedding/energy.md#对邻边的结论)，其常数在此温带一致。

(2) 在所选 $s$ 上给出非零热磁极限子列，单位为 $(s^3 X_s)^{-1/2}$。任意固定正倍数的轴值与 $a_s$ 可比，小盒二点由 $C(|x|+s^{-1})^{-3/2+\delta/2}$ 控制，故局部平方可积且平方无集中。特别有[非零单流 Ward](../current/start.md#一条可直接使用的临界列)。这次选择容许 $s/\xi\to0$，磁单位也是当前的 $X_s$，没有由此给出 $1/\xi$ 格距上的临界磁单位非退化。

## 层谱原子和定温宽度

对整格或任意端层 $E,F$，$D(E)=\sum_E G$。缩小 $\delta$ 后
$$
 \boxed{\begin{aligned}
    \sum_{u\in E,v\in F} C_\beta(2o-u-v)
                 &\lesssim \xi^{-\delta}D(E)D(F),\\
              a&\gtrsim \xi^{2-p+\delta(p-1)},\\
   \xi^{\delta}m^2 a&\lesssim -m'(\beta)\lesssim \xi^{-\delta} a,
   \qquad 0\le\chi'(\beta)\lesssim \xi^{-\delta}\chi^2 .
 \end{aligned}}                                                       \tag{4}
$$
两式导数都按几乎处处理解。与[按逆温差的估计](plane.md)相比，这里在端层和的比值中取得了**真实指数长度**的负幂。

在 (2) 中取 $R=\lfloor\xi\rfloor$。由 $s\ge R^c$ 及[热图二荷幂](drift.md#结论)，取 $\rho=7/4$ 得
$$
       B_\rho(s)\lesssim s^{-\epsilon}a_s,\qquad
       G(y)\asymp a_s\quad(s/4\le |y|_\infty\le4s).
$$
首式用 (2) 控制每个 $a_l$ 再取最大值。故可在[整层估计的时间矩与最后离盒](plane.md#有限盒中的平面时间矩)中始终使用当前温度，格上盖为[同温多点包络](drift.md#有限距离需要的估计)，轴层平移费由 $ms\le1$ 统一。取矩阶 $k$ 使 $5/k<\epsilon/2$，同一论证给比值 $O(s^{-\epsilon/2})$。这证明 (4) 首式。层导数的两侧按[相同的积分与远端次序](plane.md#两个任意远端)，原子的加强再取[长桥 (2)](mirror.md#整个指数长度上的推论)，因为那里 $D\lesssim\xi^{-\delta}$。

若 $0<\mu_1<\mu_2$ 固定，以[唯一确定的温度](inversion.md)记 $b_i=\beta_R(\mu_i)$，则 $b_2<b_1$ 且
$$
 \boxed{\qquad
   \int_{b_2}^{b_1}\chi(\beta)\,d\beta\gtrsim_{\mu_1,\mu_2}R^\delta,
   \qquad b_1-b_2\gtrsim_{\mu_1,\mu_2}
       \frac{R^\delta}{\chi(b_1)}\gtrsim_{\mu_1,\mu_2}
       \frac{R^\delta}{X_R^c}.
 \qquad}                                                           \tag{5}
$$
确实 $a\le\chi\tanh(m/2)$ 给 $-m'/m\lesssim\xi^{-\delta}\chi$，在所示区间内 $\xi\asymp R$，左边积分为 $\log(\mu_2/\mu_1)$。最后用[几何尾及临界上盖](limit.md#同一格距和磁单位)。若 $\tau=\beta_\chi-\beta$，则还可写
$$
        \chi(\beta)\gtrsim\tau^{-p/(p-\delta)},
               \qquad m(\beta)\lesssim\tau^{1/(p-\delta)} .
$$
用 $\chi\lesssim\xi^p$ 代入 $\chi'$ 上界，再将 $\chi^{-1+\delta/p}$ 积至阈值即得。这里没有反向的质量幂律。
