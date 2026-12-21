# 相隔两个窗的占时命中与反读判据

**研究推导，待复核。** 用[未动标记](mark.md)的假设和记号。设 $s\ge1$，$Q_{Ls}$ 内的所有边保持原临界值，$w$ 在其外，$L$ 足够大。取 $B=x+Q_r$，$|x|\le 2s$。令
$$
     I_x=\{t:\ c_1s\le |x-t|\le s\},\qquad
     1\le r\le c_1 s/8 .
$$
$c_1$ 取足够小的固定正数。写 $\Pi_{I_x}=\sum_{t\in I_x}\mu_{wt}$，$h(B)=\sum_{u\in B}h_u$，定义
$$
                 D_x=\frac{X_s}{X_r} h(B),\qquad
                 \kappa=\frac{q_s}{q_r}.
$$
外端到内区的响应允许随图任意减小。若 $h(B)=0$，该连通内区的响应全部为零，不需要作任何除法。

## 一个终点窗上的时间矩

对每个固定 $p\ge1$，有
$$
  \int T_B\,d\Pi_{I_x}\ \gtrsim\ \kappa m_r D_x,\qquad
  \int T_B^p\,d\Pi_{I_x}\ \lesssim_p\ m_r^p D_x .                    \tag{1}
$$
因而对 $p>1$ 有模型常数 $c_2>0$ 使
$$
  \boxed{\quad
   c_p\kappa^{p/(p-1)} D_x
          \le \Pi_{I_x}\{T_B\ge c_2\kappa m_r\,g_s/g_r\}
          \lesssim (\kappa g_s/g_r)^{-1}D_x.
       \quad}                                                       \tag{2}
$$
为证明第一式的下界，取 $y\in B$，在[近端下界 (4)](mark.md#在同一个点换腿)用 $s/2$，其终点仍在 $I_x$。这里先固定 (4) 中的壳比例，再取更小的 $c_1$。对 $y$ 求和得到 $c\,m_s h(B)$，正与第一式可比。上界在[相对矩 (3)](power.md)中把 $t\in I_x$ 都求和，$s$ 换成 $c_1 s/2$，由固定倍率比较得到。

由[内盒平均值下界 (2)](../interior/trial.md#一条相反方向的平均值不等式)的同一证明，
$$
             h(I_x)\le C (s/r)^3 h(B)
                            \lesssim (g_r/g_s)D_x .
$$
因此选 $c_2$ 足够小，(2) 门槛以下对一次矩的贡献不超过 (1) 下界的一半。对剩余项用 $p$ 次矩和 Hölder，便得 (2) 左端。上界为 Markov。这里没有以 $D_x$ 代替 $\Pi_{I_x}(1)$，否则会丢掉门槛里的 $g_s/g_r$。

取小盒比例 $r/s$ 固定，先令 $s\to\infty$，再减小比例。由[荷比传递 (2)](../spectrum/transfer.md#只在起点作假设)及[普通二点与荷二的区间比较](../spectrum/transfer.md#普通二点与荷二的区间比较)，$\kappa$ 有不依赖比例的正上下界。原因是 $r$ 满足该文 (1)，固定倍率取整可再用固定倍内的尺度比较。所以 (2) 尤其给出真实命中的下界 $cD_x$，不付振幅。另一方面，达到固定正比例 $m_r$ 的命中上界也至多 $C D_x$，直接由 (1) 即得。

## 首达时的当前行和

以下判据有关原始步列，只要求有限图，若干结论不再需要 W。在 $w$ 出发首次到达 $B$ 时停止，尚未读本次时间及终止选择。记活动点 $u$，各处剩余半径 $p$，未代入终端的正测度 $\nu$。对任一目标集 $V$ 写
$$
         L_\gamma(V)=\sum_{z\in V}p_u p_z\,G^{pJp}_{uz},
      \qquad U_d(\gamma)=L_\gamma(u+Q_d).
$$
由[停时换端](../clock/active.md#截止到任一前缀)，有精确式
$$
 \begin{aligned}
        \int L_\gamma(I_x)\,d\nu
                       &=\Pi_{I_x}\{\gamma\cap B\ne\varnothing\},\\
        \int L_\gamma(B)\,d\nu &= h(B),\qquad
        \int U_r(\gamma)\,d\nu\le h(x+Q_{2r}).
 \end{aligned}                                                      \tag{3}
$$
第一式的 $p_z$ 必须保留，因外部终点可能曾经过。第二式所有终点均必达到 $B$。第三式先把随机目标集放大到固定集合，可放开触及限制。

设 $\eta>0$。只要在这些当前图上
$$
                U_{2s}(\gamma)\le C(s/r)^{3-\eta}U_r(\gamma),        \tag{4}
$$
便由 (3) 得到对 $x\in Q_{2s}$ 的相对命中估计
$$
 \frac1{s^3}\sum_{x\in Q_{2s}}
                    \Pi_{I_x}\{\gamma\cap(x+Q_r)\ne\varnothing\}
                 \lesssim (r/s)^\eta h(Q_{4s}).
                                                                    \tag{5}
$$
确实每个目标只在 $O(r^3)$ 个放大盒内。这也适用于更小的分离窗。若仍有全尺度普通二点比较及完整大盒，则 $h(Q_{4s})$ 至多为任一固定正比例内窗实际质量的常数倍。已有的[任意削弱图行和 (3)](../interior/mean.md#从另一端开始)对 (4) 给出指数 $3/2$，但还带普通振幅的六次方。

一个更弱的判据只对 $B$ 内真终点作试验。在 $\Pi_B/h(B)$ 下，(3) 给出
$$
  \frac{\Pi_{I_x}\{\gamma\cap B\ne\varnothing\}}{h(B)}
         =\mathbb E_{\Pi_B/h(B)}
                            \frac{L_\gamma(I_x)}{L_\gamma(B)}.       \tag{6}
$$
这是因为所读历史的密度正是 $L_\gamma(B)\,d\nu/h(B)$，且 $u\in B$ 未动，故分母至少为一。若能将右端压到 $C X_s/X_r$，则上面的真实命中下界已达到正确量级。由 (6)，只须在这些**到达终点盒**的试验中控制一个比值的均值，不必为每张已削弱的图证明 (4)。

## 晚钟很短的部分

设
$$
           Z=\frac{X_r L_\gamma(I_x)}{X_s L_\gamma(B)} .
$$
由 (1) 还有一个带时间的无条件限制。记 $V_p(\gamma)$ 是在 $I_x$ 端的后续桥中，$T_B/m_r$ 的条件 $p$ 次矩，终端按 $L_\gamma$ 的权选择。若 $L_\gamma(I_x)=0$ 取零。对所有 $p\ge1$，
$$
            \mathbb E_{\Pi_B/h(B)} Z V_p\le C_p,\qquad
            \mathbb E_{\Pi_B/h(B)} Z V_1\ge c\kappa .             \tag{7}
$$
这是在 (6) 里保留时间标记，因首达前 $T_B=0$。特别在 $V_1\ge\epsilon$ 的首段上已经有 $\mathbb E[Z;V_1\ge\epsilon]\le C/\epsilon$。若 $Z$ 的均值发散，则按 $Z$ 再偏置并归一后，任意固定阶的后续盒内定标时间矩都趋零。本文尚未排除这种首段，也没有证明无振幅的 (4)。
