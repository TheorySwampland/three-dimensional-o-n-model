# 倒向选择预测系数只用累积的平方跳差

**研究推导，待复核。** 取[删圈与 Schur 差](../schur/depletion.md#有限剂量的恒等式)的有限图及 $S,P,\alpha,q(s),V_s=V_{q(s)}$，从全一平方半径开始。另取包含 $S$ 及实磁窗 $h$ 支撑的有限点集，向这些坐标作限制的映射记为 $E$，维数为 $m$。这里用终时往回解的一条线性方程。只要删圈过程中磁核的补偿鞅在这些位置的算子范数小于剂量倒数的一个固定倍数，就可用硬预测上控实际损失。随后给出 $N=3,4$ 时只涉及初始角图的充分条件。

## 逐条删圈历史上的不等式

记 $B_s=\sum_{x\in S} B_x^{q(s)}$ 为当前一访矩阵之和，$D_s=V_sP^*P V_s-B_s$。由[一访和时间衰减](../traceaxis/active.md)，$D_s\succeq0$ 且
$$
           Z_s=V_s-V_0+\int_0^s B_u\,du
$$
为矩阵鞅。给定 $t>0$，则
$$
 \boxed{\quad
    \sup_{0\le s\le t}\|E Z_s E^*\|_{\rm op}\le\frac1{8t}
         \quad\Longrightarrow\quad
     V_t(h,h)\ \ge\
          (V_0^{-1}+2tP^*P)^{-1}(h,h)-\frac{\|h\|_2^2}{4t}.
       \quad}                                                       \tag{1}
$$
此处任意固定有限整数 $N\ge3$ 均可。

固定整条历史，取连续的倒向解
$$
      b_t=h,\qquad b'_s=P^* a_s,\qquad a_s=P V_s b_s
$$
于跳间。此节 $a_s$ 表线性系数。给定历史后系数有界且只有有限个跳，故能逐段求解。令 $Z_*=\sup_{s\le t}\|E Z_s E^*\|_{\rm op}$，$L^2=\int_0^t\|a_s\|_2^2 ds$。由 $b_s=h-\int_s^t P^*a_u du$，$b_s$ 全部支在所取坐标内。按有限变差分部积分，
$$
 \begin{aligned}
  V_t(h,h)
    &= V_0(b_0,b_0)+L^2+\int_0^t D_s(b_s,b_s)\,ds\\
    &\quad+Z_t(h,h)-2\int_0^t (a_s,P Z_s b_s)\,ds .
 \end{aligned}
$$
事实上 $dV_s=dZ_s-B_s ds$，显式微分 $b_s$ 给 $2L^2$，再用 $B_s(b_s,b_s)=\|a_s\|^2-D_s(b_s,b_s)$。末两项绝对值之和至多
$$
       Z_*\big(\|h\|_2^2+2\sqrt t\,\|h\|_2 L+t L^2\big)
           \le 2 Z_*(\|h\|_2^2+t L^2).
$$
其中双重积分用 $2\int_{s<u}\|a_s\|_2\|a_u\|_2 ds\,du\le tL^2$。在 (1) 的事件上，保留 $L^2/2\ge\|\int_0^t a_s ds\|_2^2/(2t)$，与 $V_0(b_0,b_0)$ 一起对 $\int_0^t a_s ds$ 取下确界即得 (1)。该倒向列无需适应已读历史。这里也没有把用到未来信息的鞅积分取均值当成零。

## 一个有界跳估计

在 $E$ 所选坐标上，写 $d\lambda_s(H)$ 为矩阵跳 $H=E\Delta V E^*$ 的当前强度，即各 $x\in S$ 的 $\alpha\,d\mu_{xx}^{q(s-)}$ 之和在此映射下的像。置
$$
    A_t=\int_0^t\!\int H^2\,d\lambda_s(H)\,ds,\qquad
    W_l=\mathbb E\!\sum_{0<s\le t}\|E\Delta V_s E^*\|_{\rm op}^{2l}.
$$
对任何 $\theta,v,y>0$ 和整数 $l\ge1$ 有
$$
 \boxed{\quad
   \Pr\{Z_*\ge 2y\}
      \le \Pr\{\|A_t\|_{\rm op}>v\}
            +2m e^{-\theta y+C\theta^2 v}
            +(\theta^{2l}+y^{-1}\theta^{2l-1}) W_l .
       \quad}                                                       \tag{2}
$$

为自足，记 $F(B)=\operatorname{tr}e^B$，$B$ 实对称。对实对称 $U$，
$$
       0\le F''(B)[U,U]\le \operatorname{tr}(U^2e^B).
$$
在 $B$ 的特征基中，每个 $U_{ij}^2$ 的系数为
$\int_0^1 e^{u b_i+(1-u)b_j}du\le(e^{b_i}+e^{b_j})/2$，由微分矩阵指数的级数即得。对 Hessian 作 Cauchy，并用 $U^4\preceq\|U\|_{\rm op}^2U^2$，有
$$
   \left|\frac d{ds}\operatorname{tr}(U^2 e^{B+s U})\right|
      =|F''(B+sU)[U^2,U]|
      \le\|U\|_{\rm op}\operatorname{tr}(U^2 e^{B+sU}).
$$
故在 $\|U\|_{\rm op}\le1$ 时，
$$
       F(B+U)-F(B)-F'(B)[U]\le C\operatorname{tr}(U^2 e^B).
$$

把 $\|H\|_{\rm op}>1/\theta$ 的跳及其补偿同时从 $E Z_sE^*$ 去掉，余下为 $Y_s$。上式对 $U=\pm\theta H$ 给出
$$
          \operatorname{tr}\exp(\pm\theta Y_s-C\theta^2 A_s)
$$
为非负超鞅。确实跳的线性项与补偿相消，余项至多为 $A_s$ 显式导数付出的量。固定有限图上跳率和每跳大小有界，可先局部化再用非负性。由于 $A_s$ 半正定非降，在 $\|A_t\|\le v$ 且 $\sup\|Y_s\|\ge y$ 时两份超鞅中一份的上确界至少为 $e^{\theta y-C\theta^2 v}$。两份初值均为 $m$。大跳发生的概率至多 $\theta^{2l} W_l$，其补偿的总变差期望至多 $\theta^{2l-1}W_l$。合并即得 (2)。

## 初始角图判据

取三维零场最近邻 $N=3,4$，[偶周期磁化率端点](../../continuity/endpoint.md)以及该温度的周期极限态。假设 W，取[薄带](../schur/strip.md#结论)的宽二荷纪录及共同子列，$3/2<\rho<2$。用 $d\to\infty,\ d/R\to0$、$S=\{|i_1|\le d\}\cap Q_{\lfloor MR\rfloor}$、$t=A/d$，$A,M$ 是固定充分大常数。$E$ 限制到 $Q_{\lfloor MR\rfloor}$，故 $m=O_M(R^3)$。

在[换根公式](root.md)取相同的删圈集 $S$，但在计算平方跳差时，**中间**的 $P^*P$ 换为 $E^*E$，即平方和改计整个盒。相应的 $\bar H_t$ 写为 $\bar H_{t,E}$，外侧限制仍为 $E$。具体写作
$$
  \bar H_{t,E}(a)=\alpha\sum_{i,k}
       \min\left\{\tfrac12 K^a(i,k),\,t\sum_{x\in S}R^a_{xik}\right\}
                                       M_i^a E^*E M_k^a .
$$
[初图投影](project.md)和[换根高矩 (3)](root.md#时间积分的高矩)逐字成立，因为 (1) 型的逐行估计可对任意行集求和，删圈和时间衰减始终只在 $S$ 上。由此
$$
        \mathbb E\|A_t\|_{\rm op}^l
            \le (C l)^l m\,\mathbb E_{\rho_{\mathbf1}}
                                  \|E\bar H_{t,E}(a)E^*\|_{\rm op}^l .
$$
$W_l$ 则由[单次大跳 (5)](root.md#单次大跳)上控。

因此，若对任意固定充分大的 $A,M$，可以取这样的一列 $d_R$ 和一个固定正整数 $l$ 使
$$
 \boxed{\quad
   (t\log R)^{2l}\,
     \mathbb E_{\rho_{\mathbf1}}
       \left[ m\,\|E\bar H_{t,E}(a)E^*\|_{\rm op}^l+Q_l(a,E,t)\right]
                         \longrightarrow0 ,
       \quad}                                                       \tag{3}
$$
则磁谱只含一枚质量。取限仍先热力学上极限再格距。事实上 (2) 中取
$$
       y=(16t)^{-1},\qquad
       \theta=96t\log R,\qquad v=\theta^{-2}.
$$
由 (3) 和 Markov 不等式，(1) 的事件概率趋于一。

说明为何这里可取 $\|h\|_2^2=o(t)$。把[镜像磁窗](../schur/strip.md#结论)中的 $f$ 在法向用非负光滑概率密度加厚到 $\epsilon R$ 层，$0<\epsilon<1/16$ 固定，记为 $f_\epsilon$，仍乘 $1/\sqrt{g_R}$，用 $h=f_\epsilon+\theta_0 f_\epsilon$，$\theta_0$ 表镜面反射。于是
$$
         \|h\|_2^2\lesssim_\epsilon 1/(R^3 g_R)=o(1/R)
$$
由 $b_R\lesssim g_R$ 和[超线性时间 (1)](../replica/speedlimit.md#结论)。$V_0(h,h)$ 一致有界。固定 $\epsilon$ 后将 (1) 取均值，坏事件上只用 $V_t(h,h)\ge0$，得到
$$
   \limsup_R\limsup_{\rm vol}
       \big[(V_0^{-1}+2tP^*P)^{-1}(h,h)-V_t^S(h,h)\big]\le0 .
                                                                   \tag{4}
$$
$V_t^S$ 是余图磁核的均值。

若谱有多种质量，令 $\mathcal B>\mathcal L$ 为[原面窗的两个极限](../onset/gap.md#硬命中至少收回线性预测)。加厚使磁范数误差随 $\epsilon\downarrow0$ 趋零，因 $\rho<2$ 及面上可积性。因此对带硬预测的上界用原面窗的 $4\mathcal L$ 加 $o_\epsilon(1)$，这是投影收缩。对真实桥的损失，仍在**加厚后的非负窗**上用[留盒的真实衰减](../schur/strip.md#真实带的衰减)。两跨面项全部进入薄带或出盒，同侧硬触面下界用[面势 (5)](../onset/gap.md#硬命中至少收回线性预测)，加厚后其极限线性投影也只变动 $o_\epsilon(1)$。出盒上界与每个触面项的存活比例仍分别为 $C/M$ 与 $C e^{-cA}$，常数可在小 $\epsilon$ 上一致选取。故 (4) 左侧括号的下极限至少为
$$
            2(\mathcal B-\mathcal L)-C(e^{-cA}+1/M)-o_\epsilon(1),
$$
其中软预测系数为 $2t$ 不影响硬预测上界。取足够大的 $A,M$ 和足够小的 $\epsilon$ 即矛盾。以上仅证明判据，还未从 W 推得 (3)。
