# 即使看过全部辅助桥再选时刻，终点预报也不改变

**研究推导，待复核。** 在[首根与响应的比值](ratio.md)中，停法尚不能先读辅助桥。这里对真实终端的预报去掉这个限制。把主桥按预报的落差分段。如果退出一段时出现大跳，额外首根必小，于是连跳以前的两份预报也接近。这一步要在原主桥预报下选时，而后在已知辅助桥的较大资料下用停时定理。

## 有限图结论

取[比值律](ratio.md#图与停法)的有限零场铁磁球面图列，固定有限整数 $N\ge2$。$V(f,f)=1$，$f\ge0$ 的四点亏损趋零，主桥 $w\to f$ 的起点响应 $V(w,f)>0$ 任意弱。另有固定 $k$ 条指定辅助桥 $\Gamma$，端窗在 $[0,f]$ 内。仍以 $\mathbb P$ 表整张共表测度除以 $V(w,f)$，$\mathbb P_0$ 为独自读主桥时的概率。

记 $\zeta$ 为主桥寿命，$\mathcal F_t$ 为主桥截至 $t$ 的真实历史，允许独立辅助随机数。$\mathcal G_t$ 再加入全部 $\Gamma$。令 $q_t$ 为只扣主桥至 $t$ 的表，$y_t$ 为当前点。对预定的任意 $0\le g\le f$，在 $t<\zeta$ 记
$$
 \begin{aligned}
       M_t&=\frac{V_{q_t}(y_t,g)}{V_{q_t}(y_t,f)},\\
       N_t&=\frac{V_{q_t-T^\Gamma}(y_t,g)}
                        {V_{q_t-T^\Gamma}(y_t,f)} .
 \end{aligned}
$$
读完后均置为 $g_I/f_I$，$I$ 是主桥真实终点。这两式分别是 $\mathbb P_0$ 下给出 $\mathcal F_t$ 和 $\mathbb P$ 下给出 $\mathcal G_t$ 后的条件终点预报。

则
$$
               \boxed{\quad
                 \int\sup_{t\ge0}|N_t-M_t|\,d\mathbb P\to0 .
                    \quad}                                         \tag{1}
$$
因而允许在看到整批辅助桥后再选时刻，也允许看到主桥全段后再取两份数值之差。$g$ 可随图改变，不能依赖 $\Gamma$。同一结果适用于 $|g|\le f$，作正负分解即可。以下可先将所有辅助桥放大到两端都取 $f$，不会改变两份预报的公式，只放大非负积分。此时 $\mathbb P$ 质量趋一，主桥边缘与 $\mathbb P_0$ 在总变差中相差趋零，由[末图桥表 (2)](../unmarked/extra/weak.md#结论)。

## 大跳只能发生在可换序的图

令 $D_t=N_t-M_t$，
$$
     a_t=(V_{q_t}(f,f)-1)_+,\qquad
     \Delta_t=V_{q_t}(f,f)^2-\langle X_f^4\rangle_{q_t}/3 ,
$$
实色含 $\sqrt2$ 及实际半径。对任意只用 $\mathcal F$ 的停时 $\tau$，
$$
                        \int |D_\tau|\,d\mathbb P\to0
                                                                    \tag{2}
$$
由[比值律 (1)](ratio.md#图与停法)。在 $\mathbb P_0$ 下，由[秩一方向](../spur/direction.md#结论)和[首根公式](../spur/single.md)得
$$
  \sup_{t\le\zeta}\Big(
      |V_{q_t}(g,f)-V(g,f)-a_t M_t|
                 +|\Delta_t-a_t^2|\Big)\xrightarrow{\Pr}0 .
$$
这里读完时可直接用末图恢复。$q_t,a_t$ 及 $V_{q_t}(g,f)$ 连续，$M_t$ 在两次步进之间连续，入步时取右值。因此对任意固定 $\delta>0$，
$$
        \sup_{\{0<t\le\zeta:\ |M_t-M_{t-}|\ge\delta\}}
                     (a_t+\Delta_t)\xrightarrow{\Pr}0 .             \tag{3}
$$
这也包括揭晓真实终点时的跳跃。空集上确界取零。

## 跳以前的差

对主桥自身的前缀，先不看 $\Gamma$，在 $t<\zeta$ 置
$$
       Y_t=\int |D_t|\,d\Pi_k^{q_t}(\Gamma),
           \qquad Z_t=\frac{V_{q_t-T^\Gamma}(y_t,f)}
                                  {V_{q_t}(y_t,f)} .
$$
$\Pi_k^q$ 是从 $q$ 开始的未归一辅助桥表，两端全用 $f$。终止时令 $Z_\zeta=1$。在任一 $\mathcal F$ 停时 $\tau\le\zeta$，给出主桥前缀和 $\Gamma$ 的联合边缘是
$$
                 d\mathbb P_0\, Z_\tau\,d\Pi_k^{q_\tau}.
                                                                    \tag{4}
$$
此处 $\mathbb P_0$ 只取主桥的停前资料，含该次步进或终止。由[多桥弱响应 (1)](../overlap/reopen.md#有限图的弱端)，在 $V_{q_t}(f,f)\le2$ 的图上逐份有
$$
            \int |Z_t-1|\,d\Pi_k^{q_t}
                                      \le C_k \Delta_t^{1/6}.       \tag{5}
$$
确实将 $f$ 按当前方差规范，恢复原单位的系数为 $V_{q_t}(f,f)^{k-1/3}$。$k=0$ 时结论本来成立，下文取 $k\ge1$。

对任意确定的 $b_R\downarrow0$，$R$ 在这里仅是图列编号，
$$
 \sup_{\{t<\zeta:\ V_{q_t}(f,f)<2,\ \Delta_t<b_R\}}
                               Y_t\xrightarrow{\Pr_0}0 .              \tag{6}
$$
否则在这些条件下用 $\mathcal F$ 选到 $Y_t$ 超过一固定门槛的停时，由 (4)、(5) 和 $|D_t|\le1$，将与 (2) 冲突。选择时可在有限图上用确定加密时间网，连同 $0$，取首次严格超限，不成功就读完。

为说明时间网足够，沿一条有限图主桥，$q_t$ 的各有效坐标都在正数紧区间，因终表逐点仍正。给定当前点，$Y_t$ 随表连续。可先截断辅助桥的步数，在[实际时间密度](../traceaxis/active.md#普通链的绝对时间)中用支配收敛，分母只在辅助已用尽某一半径的零测边界可能出问题。去掉截断时正质量总和是当前图的固定阶磁矩，连续，故截断逼近在紧集一致。于是 $Y_t$ 在入步时右连续，左值按跳前活动点及同一张 $q_t$ 计算。

由 (3) 可选 $b_R\downarrow0$ 足够慢，使所有 $\delta$ 大跳时的 $\Delta_t<b_R$ 和 $V_{q_t}(f,f)<2$ 同时以高概率成立。由于两项连续，(6) 也控制每个这种跳跃的 $Y_{t-}$。对任意 $\mathcal F$ 停时 $\tau\le\zeta$，只保留
$B_\tau=\{\tau>0,\ |M_\tau-M_{\tau-}|\ge\delta\}$，有
$$
               \boxed{\quad
                   \int_{B_\tau}|D_{\tau-}|\,d\mathbb P\to0 .
                      \quad}                                       \tag{7}
$$
事实上在 (4) 仍用跳**后**密度 $Z_\tau$，被积函数用跳前的 $|D_{\tau-}|$。按 $\Pi_k^{q_\tau}$ 积分后至多
$Y_{\tau-}+C_k b_R^{1/6}$，由 (5)。先在 $Y_{\tau-}$ 也低于任一给定门槛的好事件上使用。坏事件只读主桥，在 $\mathbb P$ 下的质量由主桥边缘总变差可丢去。令门槛趋零即得 (7)。这里没有假定跳前可预知下一步的落点。

## 在较大的资料中停下

固定 $0<\epsilon<1$，取 $\delta=\epsilon/10$。从零开始，以当前时刻 $u$ 的 $M_u$ 为中心，取 $v$ 为第一次 $|M_t-M_u|>\delta$ 的下确界或寿命，先到者为准。然后从 $v$ 重复。用通常的右连续资料。所有分点均为 $\mathcal F$ 停时，每个非终止的分点至少贡献 $\delta^2$ 的平方增量。$\mathbb P_0$ 下 $M$ 是 $[0,1]$ 值鞅，由平方增量正交，所需的段数依概率紧。于是 $\mathbb P$ 下亦然。

对固定编号的一个非空段 $[u,v]$，由 (2)、(7) 可放掉质量趋零的事件，使
$$
 \begin{cases}
     |N_v-M_u|\le3\delta ,& |M_v-M_{v-}|<\delta,\\
     |N_{v-}-M_u|\le2\delta ,& |M_v-M_{v-}|\ge\delta .
 \end{cases}                                                       \tag{8}
$$
第一行用 $|D_v|\le\delta$，第二行用 $|D_{v-}|\le\delta$，并且 $|M_{v-}-M_u|\le\delta$。

若 $[u,v)$ 内有 $|N_t-M_u|>8\delta$，可在 $\mathcal G$ 中于首次超限的下确界 $\sigma<v$ 停下，并选择符号 $e=\pm1$ 使 $e(N_\sigma-M_u)\ge8\delta$。在这次成功的事件 $H$ 上，接着取 $\tau$ 为 $e(N_t-M_u)<5\delta$ 的首次下确界，最迟取 $v$。按 (8)，好事件上必有 $e(N_\tau-M_u)\le5\delta$，第二行用的是在 $v$ 以前已降到门槛以下。因 $N$ 是 $\mathbb P$ 下关于 $\mathcal G$ 的有界鞅，
$$
   8\delta\,\mathbb P(H)
         \le\int_H e(N_\tau-M_u)\,d\mathbb P
         \le5\delta\,\mathbb P(H)+o(1).
$$
故段内 $|D_t|>\epsilon$ 的质量趋零。固定足够多段，再放开段数，得全程依测度收敛，因有界也得 (1)。

若主桥与若干辅助桥交错推进，给出其它桥的完整轨迹后，主桥的所选切口只要仍是关于 $\mathcal G$ 的停时，即可用 (1)。例如在给定当前联合前缀后，主桥真实终点读数 $g_I/f_I$ 的条件均值与**只扣主桥已走时间**的 $M_t$ 相差一次均值小量。确实再给出其它桥完整资料，条件均值变成 $N_t$，而 $M_t$ 由联合前缀可算，用条件 Jensen 即得。没有在这里把联合当前图上重新开的一条普通桥当成主桥续走。
