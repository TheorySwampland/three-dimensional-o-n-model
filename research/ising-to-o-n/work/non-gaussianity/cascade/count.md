# 每个目标只保留头一段异常响应

**研究推导，待复核。** 沿用[两个开关](switch.md)的周期磁化率端点 $\beta_*$ 及 $N=3,4$，也可用于该页的 XY 选择。本页给出[稀疏累加](sparse.md)的另一种归约。只按单个目标计数。二阶范数有直接的幂增益。要把它带回开关测量，还缺少高阶尾的估计。

## 稀疏累加

固定 $0<\delta<1/4$，$0<\xi<1/4$，取
$$
  0<\eta<\min(10^{-6},\delta/20,\xi/1000),\qquad
               \rho=1+\eta,\quad \gamma=1-3\eta.
$$
沿 $b_l\lesssim (R/l)^\rho b_R$ 的二荷纪录，取[开关时钟 (2)](switch.md#一份时钟)的 $p=8$，$\omega_k=Y\lambda_k/\tau$。设 $v$ 为法向距离档，$B$ 是某个对齐 $vR$ 面时间块的确定子段，$r=|B|/(vR)$。令
$$
 \begin{gathered}
      W_B=\int_B\sum_{k\in J_s}a_k(s)q_k\,ds,\quad
           |a_k|\le1,\quad a_k\text{ 可预测},\qquad
             M=n b v^{1-\eta},\\
     \int_B\sum_{k\in J_s}\frac{|a_k|^2}{\lambda_k}\,ds
                   \le \frac{n^2 b^2}{\tau} v^{2-\delta}
                      \qquad\text{逐路径}.
 \end{gathered}                                                       \tag{1}
$$
零速率处系数取零，$W_B^\circ$ 表减去 $B$ 末的后验均值。用[顺序时钟的伴随估计](../discovery/tilt/clock.md#伴随估计)直接有
$$
  \boxed{\quad
        \|W_B^\circ\|_2\lesssim
                   M v^{(1-\delta-\eta)/2} r^{\gamma/2},
       \qquad \|W_B^\circ\|_p\lesssim_p M r^{1-\eta}
                         \quad(2\le p<\infty).
       \quad}                                                        \tag{2}
$$
第一式在该页的对偶积分中取 $x_k=a_k/\sqrt{\lambda_k}$。本子段的时钟上界为 $C\tau(vr)^\gamma$，见[左右兄弟段](weight.md#一段中的浅点与有符号累加)。以各自时刻的后验均值中心化以后，再减去段末条件均值只会减小二阶范数。第二式由[整层高矩](response.md#一段内的平方积分)。若另有
$$
              \|W_B^\circ\|_p\lesssim_p M v^\xi
                         \qquad(2\le p<\infty)                      \tag{3}
$$
对下节指定的系数成立，则排除 $D/\tau\to0,\ \tau\to0$。这里 $D$ 是开关实验所用的磁四阶亏损。**(3) 仍待证。** 直接在 (2) 的两界间插值只能给随 $p$ 变小的指数。

## 只用每个目标的初始次数

取 $\theta=1/4,\ a=\delta/4$。对每个未来目标 $j$，令 $I_{jk}$ 为[开关检验 (3)](switch.md#一份时钟)中相应的三个条件，即法向距离档 $v$、切向距离大于 $R v^\theta$、$C_{jk}\ge b^2 v^{-1+a}$。记
$$
  N_j(s)=\int_0^s\sum_{k\in J_y}\omega_k(y)^{3/4} I_{jk}(y)\,dy,
     \qquad L_{jk}(s)=I_{jk}(s)\mathbf1_{\{N_j(s)<n v^{2-\delta}\}} .
$$
每档分别起算。初始薄层行和及非负超鞅性给
$$
    \mathbb E N_j(\mathrm{end})
       \lesssim n v^{2-2\eta-a},\qquad
    \Pr\{L_{jk}\ne I_{jk}\text{ 曾发生}\}
       \lesssim v^{\delta-a-2\eta}.
$$
概率左端允许任意 $k$。对所有 $v\le v_0$ 相加，只要 $v_0$ 取得足够小，被删掉任何一次的目标的期望比例就任意小。因此对任意充分小固定 $u_0>0$，若 $D/\tau,\tau\to0$，由[几乎每个目标的费用](switch.md#每个目标的恢复费用)，仍有
$$
      \liminf \frac1Y\sum_{v\le v_0}\sum_{P}
            \mathbb E\int\sum_{j,k}\lambda_k L_{jk}
                                        |K_{P q_j k}|^2\,ds>0.        \tag{4}
$$
$P$ 遍历两个开关。

(3) 实际只需对以下系数及其绝对值成立。在[两枚浅点的平均和交换量](sparse.md#两种限制)中，取
$$
           a_k=\omega_k^{7/8} L_{jk}L_{lk}
                           \operatorname{sgn}T(P,q_k;A_j,A_l)
$$
及对一个确定子段的限制。它满足 (1)，因
$$
        \int_B\sum_k |a_k|^2/\lambda_k
                 \le (Y/\tau)N_j(\text{截断时刻}).
$$
亦有 $\int_B\sum|a_k|\le n v^{2-\delta}$。

## 代回四阶量

若 (3) 成立，与 (2) 第二式按 $1/4,3/4$ 取几何平均，得到每个固定阶上的 $C_p g M r^{2/3}$，其中 $g=v^{\xi/4}$。因此可逐项使用[稀疏系数的漂移估计](sparse.md#在各项保留小因子)。该处 (1) 的假设只用于获得这个中心化矩界，其后只须系数有界、可预测、矩界也适用于绝对系数。由此
$$
 \mathbb E\int\sum_k |a_k|\,|T(P,q_k;A_j,A_l)|\,ds
    \lesssim_\eta M v^{-40\eta}
                     (v^{\xi/8}+\tau v^\gamma)(C_*+b^2),
       \qquad C_*=\operatorname{Cov}_0(\overline A_j,\overline A_l).
$$
对 $j,l$ 求和，沿[开关求和](switch.md#深点换成一个开关)取 $z=1$，并只取 $L_{jk}=1$ 的目标。因 $\sum_{j,l}(C_*+b^2)\lesssim n^2 b^2 v^{1-2\eta}$，Cauchy 以后得到
$$
       \mathbb E\int\sum_{j,k}\omega_k^{7/8}L_{jk}|K_{P A_j k}|\,ds
              \lesssim_\eta n^2 b^2 v^{1-23\eta+\xi/16}.
$$
再用[开关截断与平滑误差](common.md#回到磁创新)，(4) 每档贡献至多 $C_\eta \tau v^{\xi/16-30\eta}$。该幂为正，与 (4) 矛盾。

## 必须有一段厚尾

因此沿 $D/\tau,\tau\to0$，可以再取趋零的档 $v$、一对确定目标和子段，在上面的系数或其绝对值中取一份，得到某个固定 $p<\infty$ 使
$$
                \frac{\|W_B^\circ\|_p}{M v^\xi}\to\infty .
$$
$v$ 必须趋零，由 (2) 第二式。沿再取的子列有
$$
         v^A \le \Pr\{|W_B^\circ|> M v^\xi\}
                   \lesssim v^{1-\delta-\eta-2\xi}                  \tag{5}
$$
对某个固定 $A$ 成立。事实上上界用 (2)，下界在阈值外用 $2p$ 阶与 Cauchy，取 $A>2p\xi$ 即可。这份必要条件没有要求先证每个位置对的高次矩。下一页用[小场下的一点振幅](field.md)直接限制 (5) 可以出现的法向档。
