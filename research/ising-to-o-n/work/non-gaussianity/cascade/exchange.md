# 四阶量的成对交换与靠近浅点的测量

**研究推导，待复核。** 沿用[两枚未来点](response.md)的一份后验和尺度 $t,v$。这里取 $v\le t/32$，$\theta$ 为任意固定数，
$$
       1/3<\theta<1/2,\qquad z=v^\theta,\qquad
       d_\theta=(3\theta-1)/2-20\eta>0 .
$$
深点 $i$、浅点 $j$ 满足[分离条件 (4)](response.md#两枚未来点)，$k$ 是活跃点，$\kappa_{ijk}=\operatorname{cum}_s(q_i,q_j,q_k)$。定义
$$
    \mathcal E_{t,v}^{\rm near}=
     \frac1{Y^2}\sum_{i,j}
       \mathbb E\int_{D(j,v)}
           \sum_{\substack{k\in J_s\\|j'-k'|_\infty\le zR}}
                \lambda_k\,|\kappa_{ijk}|^2\,ds .
$$
$D(j,v)$ 是该文中 $vR\le 1\vee(j_1-k_1)<2vR,\ k_1\le j_1$ 的时段。此量是从这些测量获得的振幅协方差鞅二次变差。则有
$$
        \boxed{\qquad
              \mathcal E_{t,v}^{\rm near}
                         \lesssim \tau t^{-3} v^{d_\theta}.
              \qquad}                                               \tag{1}
$$
例如 $\theta=2/5$ 时可取 $d_\theta=1/10-20\eta$。这里需要的正幂是 $v$ 的幂，允许在 $t$ 上付出固定的负幂。

## 交换量

在任一时刻取两份独立后验，记号用[截断 (9)](response.md#截断一枚未来点)。四个实读数的交换量为
$$
 \begin{aligned}
     T(P,W;Q,U)&=\tfrac12\mathbb E_s[\Delta P\,\Delta W\,Q^+ U^+]\\
       &=\operatorname{cum}_s(P,W,Q,U)
                    +2\operatorname{Cov}_s(P,W)\operatorname{Cov}_s(Q,U)
         = T(Q,U;P,W).
 \end{aligned}                                                       \tag{2}
$$
等式只用逐个中心化再展开。若 $Q,U$ 为振幅的线性读数，且 $P,W$ 也为振幅的线性读数，则
$$
           |T(P,W;Q,U)|\le
                   \mathbb E_s Z_{\overline Q\,\overline U}
                                               |P^+W^+| ,
                 \qquad
           \mathbb E_s Z_{\overline Q\,\overline U}
                        =\operatorname{Cov}_s(\overline Q,\overline U).
                                                                   \tag{3}
$$
其中 $Z_{\overline Q\,\overline U}$ 是 $\Delta\overline Q\,\Delta\overline U/2$ 在所有需要的振幅无序对上的投影。给定无序对后 $P^+,W^+$ 已知，故 (3) 用了交换后的次序。

取[两种平均](response.md#两枚未来点) $A_i,A_j$，并固定活跃点 $k$。令 $J$ 是该时刻全部允许的浅点集，含上式的切向限制。对每个 $j\in J$ 取 $\epsilon_j=\operatorname{sgn}K_{A_i A_j k}$，则由 Cauchy
$$
   \left(\sum_{j\in J}|K_{A_i A_j k}|\right)^2
      \le c_{\overline A_i k}\!
             \sum_{j,l\in J}|T(\overline A_i,q_k; A_j,A_l)| .         \tag{4}
$$
事实上左边开方后，至多是 $\mathbb E_s Z_{\overline A_i k}|\sum_j\epsilon_j A_j^+|$。平方后仍在 $Z_{\overline A_i k}$ 下取第二因子的平方，展开即得。这里未对从同一时刻的历史选出的符号组作固定方向的矩估计。

## 每一对浅点上先对活跃点取绝对和

固定 $i,j,l$。两枚浅点都可用时，活跃点的时间区间是 $D(j,v)\cap D(l,v)$，长至多 $2vR$，切向位置在两个固定方块的交内。以下对该范围内的 $k$ 积分求和，省略限制。设
$$
        C^0_{jl}=\operatorname{Cov}_0(\overline A_j,\overline A_l),
                \quad m=bv^{-\rho-2\eta},
                \quad m_i=bt^{-\rho}v^{-2\eta},
                \quad M=n b v^{1-\eta}z .
$$
有
$$
     \mathbb E\int \sum_{k\in J_s}
           |T(\overline A_i,q_k; A_j,A_l)|\,ds
       \lesssim m_i M \big[
             v^{-2\eta}C^0_{jl}+b^2 v^4+\tau v^\gamma m^2\big].
                                                                   \tag{5}
$$

证明取[有符号累加 (3)](response.md#一段内的平方积分)的 $W_s$，符号为当前 (5) 中 $T$ 的符号，只在允许的活跃点上累加。观察
$T_s=T(\overline A_i,W_s;A_j,A_l)$。由于 $W_s$ 的系数是绝对连续的，按系数微分恰给 (5) 左边的被积函数。对冻结的四个读数，(2) 中的四阶累积量的漂移是
$$
       -\sum_k\lambda_k\sum_{B\mid B^c}
          \operatorname{cum}_s(L_B,q_k)
          \operatorname{cum}_s(L_{B^c},q_k),
$$
取四个有标号槽的无序非平凡二分，$L_B$ 表其中的读数列。可在后验对数矩母函数的漂移
$-\tfrac12\sum_k\lambda_k(\widehat q_k^{\,\rm tilt}-\widehat q_k)^2$
中取四次混合微分，角标 $\rm tilt$ 表按四个读数临时作指数倾斜。两个协方差之积的漂移也是上述形式的两项乘积，或另乘一个不带 $q_k$ 的协方差。由[平方积分 (2)、(3)](response.md#一段内的平方积分)，Cauchy 后每项绝对积分均值至多 $C\tau v^\gamma m_i M m^2$。额外协方差用时间极大值和 Hölder。所有过程均先固定 $R$，鞅项可积。这里尚未对 $j,l$ 求和，符号只需对单独一对浅点形成。

最后 $T_s$ 初值为零。末值的绝对均值用 (3)，
$\mathbb E Z_{\overline A_j\,\overline A_l}\le C^0_{jl}$，
因为两枚绝对权平均的协方差是非负超鞅。其任意固定阶范数至多 $C_p m^2$，直接在两份副本上用条件 Jensen 和[平均的矩 (5)](response.md#两枚未来点)。而 $P^+,W^+$ 的相应范数分别至多 $C_p m_i,C_p M$。在 $|P^+ W^+|>m_i M v^{-2\eta}$ 上按充分高的固定阶作 Hölder 与 Markov，费用不超过 $C m_i M b^2v^4$。其余部分直接按 $C^0_{jl}$ 支付，得到 (5)。

## 合并

固定 $i$，随 $j,l$ 和测量位置 $k$ 求和。可能的 $(j,l)$ 至多 $C n^2 t v z^2$ 对，且
$$
                  \sum_{j,l} C^0_{jl}
                             \lesssim n^2 b^2 t v^{1-2\eta}.
$$
确实 $j$ 有 $O(nt)$ 种，$l$ 在相隔至多 $2vR$ 的层内。先验在扩大的盒内满足
$0\le C_{ab}(0)\lesssim b^2 (R/(1+|a-b|_\infty))^{2\rho}$，由[空带内的四张量](../discovery/tilt/pair.md#点对选择)同样的反射证明，短距离用包络，重合用有界性。对 $l$ 的振幅核作二维壳及厚度求和得 $O(Yv^{1-2\eta})$；两份绝对权平均各自有有界总权，且均为浅点核的平移。由 (5) 得
$$
 \begin{aligned}
     \mathbb E\int\sum_{k}\sum_{j,l\in J}
                         |T(\overline A_i,q_k;A_j,A_l)|\,ds
       &\lesssim n^3 b^4 t^{-\eta}
               \left(v^{2-7\eta}z+\tau v^{1-14\eta}z^3\right)\\
       &\lesssim n^3 b^4 t^{-\eta} v^{1+3\theta-14\eta}.
 \end{aligned}
$$
第二行用 $\theta<1/2$。另一方面，凡有 $j$ 可用，$k$ 距 $i$ 的法向间距为 $tR$ 量级。仍用非负超鞅及薄层内求和，
$$
          \mathbb E\int\sum_{k:\,J\ne\varnothing}
                     c_{\overline A_i k}\,ds
                              \lesssim n b^2 t^{1-2\eta}.
$$
注意 $J$ 在这两式中都只按固定的几何限制选择。由 (4) 及积分 Cauchy，
$$
         \mathbb E\int\sum_k\sum_{j\in J}|K_{A_i A_j k}|\,ds
                 \lesssim n^2 b^3 t^{1/2-3\eta/2}
                                 v^{(1+3\theta)/2-7\eta}.
                                                                   \tag{6}
$$

把[浅点的截断 (9)](response.md#截断一枚未来点)用于 $P=A_i,Q=A_j$。在 $|K_{A_i A_j k}|\ge 2|e_k|$ 的部分，
$$
  \lambda_k |K_{A_i A_j k}|
       \lesssim b v^{-\rho-3\eta}\lambda_k c_{\overline A_i k}
       \lesssim b v^{-\rho-3\eta}\frac{\tau}{n t^3 v^{3\eta}}.
$$
末步用[整个加厚盒的行和 (1)](response.md#设置)和深点平均的最大权。乘以 (6)，再对深点求和，除以 $Y^2$ 后的上界为
$$
        C\tau t^{-5/2-3\eta/2} v^{(3\theta-1)/2-14\eta}.
$$
余下部分的平方由 (9) 中的误差支付。最后由[平滑误差 (6)](response.md#两枚未来点)换回真实点，每对的平方积分只多 $O(\tau b^4 v^{10})$。合并即得 (1)。
