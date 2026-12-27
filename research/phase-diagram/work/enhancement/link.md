# 分离相遇在两处有历史的真表尺度上的代价

研究推导，待复核。采用[带终点窗的单根](aperture.md)及[两种历史](altitude.md)的全部条件。$D_j$ 取条件亏损
$$
  f_R=\mathbf1_{Q_R}/|Q_R|,\qquad
  A_R=E X(f_R)^2,\quad
  d_a(f)=-\kappa_{4,a}(X(f))/3,\quad
  D_j=\lambda d_a(f_R)/A_R^2,\qquad R=2^j .
$$
$X$ 为活动第一实色，$d_a$ 在给定半径的全格角图中读取。$A_R\asymp u_R$，由位置非负、平移及固定倍盒和比较。按内部旋转，此亏损正是[同表两桥](suture.md)的量换同窗方差单位。由[四窗乘积界 (1)](../../../ising-to-o-n/work/xy-cft/virial/four.md#不同方向可以各自付费)先逐条件图再 Hölder，
$$
       0<D_j\le C,\quad
             z_j=-\log_2 D_j,\qquad |z_j-z_{j-1}|\le C .           \tag{1}
$$
逐点非负部分给大盒的下界，反向把大盒盖以有限多座小盒，按该式上估各个交叉项。对任一给定平移的盒，$\lambda d_a$ 相同。上界用[角二点全部正矩](unit.md#结论)，严格正用单格亏损。下文可统一把 $z_j$ 加一个固定量使其非负。

## 结论

固定整数 $h$ 及 $M<\infty,\ d_*>0$。对 $N/h\le i<j\le N$，$J_i,J_j\le M,\ D_j\ge d_*$，记[历史包络](refocus.md#保留在平移表中的量)为 $V_i$。有
$$
   \boxed{\quad
     x_j-x_i\ge\tfrac32(j-i)+\tfrac14(V_j-V_i)-3a_i-C_{h,M,d_*}.
       \quad}                                                       \tag{2}
$$
该式不带随 $i,j$ 增加的次幂误差。由 $J_j$ 有界及[同窗四阶判别](suture.md#结论)，在根的磁场非高斯时可读到 $D_j$ 的统一正下界，允许先依样本选择一个足够大的固定倍数，再由 (1) 回到本档。与[近纪录的两端比较](../../../ising-to-o-n/work/xy-cft/aperture/record.md#两个有普通历史的端点)相比，二荷比仅保留四分之一，这是在同一张表上同时读到两个不同的命中权后插值所致。

## 两个任意弱端

取 $r=2^i,\ R=2^j,\ t=B r$，$B$ 取[两次线性化 (2)](aperture.md#分母与结论)的固定数。只须考虑 $t/R$ 足够小，因 $v$ 有界且[端点见证 (1)](aperture.md#分母与结论)给 $a_i$ 一致下界。在任一张好表上，读有限角图，考察中心 $w_0$，两外端 $x,y$ 均到它的距离在 $[\delta R,CR]$ 中，$\delta,C$ 固定，所用的足够大固定倍 $t$ 盒完整。以下各盒默认以 $w_0$ 为中心，记 $F$ 为 $Q_{3t}$ 的均匀概率。

将 $x$ 至 $y$ 的普通链在首次进入 $Q_{B_0t}$ 时切开，$B_0$ 足够大固定。记入口 $w$，不含余段的前缀权 $d\beta$，余图用上标 $p$。置
$$
    P'=\nu^p_{wy}\{\text{命中 }Q_t\},\quad
    M'=G^p(w,F)G^p(y,F),\quad T'=C^p(w+y-F-F).
$$
有
$$
     P'\lesssim 2^{2a_i}M'/g_r,\qquad
       M'\lesssim G^p(w,y)g_r,\qquad
          (M')^2\lesssim T' G^p(w,y)g_r .                          \tag{3}
$$
第一项直接用 (2) 所引两次线性化，且 $g_r\asymp u_t$。为证第二项，用[真损失证明内的弱端下盖](sprout.md#由乘积给一访下界)于这座 $t$ 盒内 $F$ 的一座正比例内胞，得到各核心点上 $G^p(w,[l])\gtrsim G^p(w,F),\ G^p(y,[l])\gtrsim G^p(y,F)$。这里 $[l]$ 的普通端因子分母只用于这张图中的运算。$t$ 在固定倍率下仍有统一的原历史，故核心行 $\operatorname{av}_{l'}G^p([l],[l'])\lesssim g_r$。由[零背景反平均值 (3)](collapse.md#核心行与局部二荷)，目标 $y$，仅在此胞的核心点取中间平均，即得第二项。最后由[两副本乘积下界及普通 Wick](../../../ising-to-o-n/work/xy-cft/recurrent/stopping.md#剩余响应与后半路)得
$$
       (M')^2\le C T'[G^p(w,y)G^p(F,F)+M'] .
$$
实际端半径可以吸入各端窗，$G^p(F,F)\lesssim g_r$ 由宏观窗上盖，得第三项。

在各份前缀上积分用 Cauchy。$G^p(w,y)$ 重拼到原链命中 $Q_{B_0 t}$，而 $T'$ 重拼到完整 $C(x+y-F-F)$，因 $x$ 所在链必终于 $F$ 的一枚标签，必有这次入口，见[三份重拼](../../../ising-to-o-n/work/xy-cft/recurrent/relay.md#首入的精确公式)。故
$$
 \begin{aligned}
   \nu_{xy}\{\text{命中 }Q_t\}^2
       &\lesssim \frac{2^{4a_i}}{g_r}\,
            \nu_{xy}\{\text{命中 }Q_{B_0 t}\}\ C(x+y-F-F)\\
       &\lesssim \frac{2^{6a_i}}{g_r^2}
               G(x,F')G(y,F')\, C(x+y-F-F) .                       \tag{4}
 \end{aligned}
$$
$F'$ 是 $Q_{3B_0 t}$ 的均匀概率，$B_0$ 可取二次幂。后一行直接以 $B_0 B$ 为倍率再用两次线性化，需事先让 $Q_{10B_0 t}$ 完整且 $x,y$ 在外。

## 只在均值处读二荷比

将 (4) 右边三项补到整表自由图。两项普通二点的所有固定阶范数至多 $C g_R$，因端距上下可比于 $R$ 且 $J_j$ 有界。最后的 $T=C_a(x+y-F-F)$ 有 $\|T\|_p\lesssim_p g_R^2$，由普通配对及[同一条件正矩](unit.md#结论)。而
$$
                \lambda T\lesssim g_R^2\,d_R/d_r,\qquad d_R=b_R/g_R .
$$
用[单团合并 (5)](../../../ising-to-o-n/work/non-gaussianity/onset/fuse.md#团平均与逐点界)，因为 $G_0(x,\cdot)\asymp g_R$ 在足够大固定倍的 $t$ 盒中。所余的真二荷三点用[历史的三点上盖](history.md#适用于两块不等强的格点输入) $C b_R g_R$。固定倍率 $d_t\asymp d_r$。该论证不需要 $x,y$ 互离。两普通项与 $T^{1/2}$ 用 Hölder，另一个 $T^{1/2}$ 用该均值，得
$$
      \lambda\left[\mathbf1_{\mathcal E_N}
                   \nu_{xy}\{\text{命中 }Q_t\}^2\right]
           \lesssim 2^{6a_i}(g_R/g_r)^2\,g_R^2(d_R/d_r)^{1/2}.       \tag{5}
$$

## 同表的相遇

取[两根独立桥的分离相遇](suture.md#先不指定交点)。在 $D_j\ge d_*$、$J_j\le M$ 下，有只依赖这些常数的 $C,\delta$，使两桥在 $Q_{C R}$ 内有一个距全部四端至少 $2\delta R$ 的公共格点，且两条链均不出 $Q_{C R}$，质量下界为正。每枚端权用 $f_R/\sqrt{g_R}$，常数等价。先在周期上作极限下盖，再将两份条件角图同时删到 $Q_{(C+2)R}$ 自由盒，保留步列的权只增。有限图的该事件积分连续有界，故传到 $\lambda$。若 $C$ 很大，两次线性化所用的中心仍在[放宽的中心域](aperture.md)内。舍去 $\mathcal E_N$ 的补集不影响下界，因两根桥总质量有一致二阶矩。

以 $O((R/t)^3)$ 座 $Q_t$ 覆盖该截面区域，仅保留每根桥的端到对应中心均至少 $\delta R$ 的部分。此处 $t/R$ 已依 $C,\delta$ 充分小。对各座盒，给定表后用两桥独立，端窗和的平方用 Cauchy 与 (5)，再对盒求和。故
$$
           1\lesssim (R/r)^3\,2^{6a_i}
                       (g_R/g_r)^2 (d_R/d_r)^{1/2}.
$$
用 $g_r\asymp u_r,\ g_R\asymp u_R$ 和 $V_i+\log_2 d_r,\ V_j+\log_2 d_R$ 均有界，取对数即为 (2)。
