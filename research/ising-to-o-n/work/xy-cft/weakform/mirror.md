# 在两枚相反楔的固定制备上比较一个酉乘积

**条件定理，研究推导待复核。** 取三维零场自由 XY 于 $\beta_\chi$ 的 [W](../normalization.md)，沿用[热终点](heat.md)的 $H=P_u,\ Q=P_{y^2}$，$J_W$ 为右楔 $\mathcal M$ 的模共轭。固定 $0<\theta<1$，对 $b>0$ 取
$$
 \begin{gathered}
       a=(1-\theta)b,\qquad c=\theta b,\qquad
       r=b\,\theta/(1-\theta),\\
       Y_b=e^{iQ/b} e^{icH}e^{-2iQ/a}e^{icH}e^{iQ/b}.
 \end{gathered}
$$

## 固定测试

只对反楔中[有界紧支光滑制备](../pairball/moment.md#微分后的制备) $X$ 验
$$
    \boxed{\qquad
        \liminf_{b\downarrow0}\frac1b
          \langle X\Omega,(e^{2irH}-Y_b)J_W X^*\Omega\rangle
                                 \le0 .
         \qquad}                                                     \tag{1}
$$
括号中的两份配对都为非负实数。若 (1) 成立，则在[二进压强前缀均值有界](../entropy/mean.md)下有全阶磁矩共形。这里只测同一枚 $X$ 和它的反射，允许每枚沿不同的序列。没有从 W、压强条件或应力公式证明这个有号比较。

可直接取 $X$ 为反楔内紧支局域算子的庞加莱群光滑平均的复线性组合，支撑仍有紧余量。比较中不需要算子 $Y_b$ 的任何能量矩。另一个等价写法用
$$
  A_l=e^{-ilH}e^{-iQ/l},\quad
  \mathcal N_l=A_l\mathcal M A_l^*,\quad
  \Delta_l'=\Delta_{\mathcal N_l'},\quad y_b=A_b X\Omega .
$$
令 $\Delta'=\Delta_{\mathcal M'}$。则 (1) 就是
$$
       \liminf_{b\downarrow0}
        \frac{\|(\Delta_b')^{1/4}y_b\|^2-
              \|(\Delta_a')^{1/4}y_b\|^2}{2r}
                             \le H[(\Delta')^{1/4}X\Omega] .         \tag{2}
$$
$\mathcal N_l$ 为锥尖固定、截面在 $u=-l$ 的外楔交。这里 $y_b$ 随 $b$ 搬动，但输入 $X$ 固定。分子是嵌套反代数上的两个模半幂读数之差。

## 楔带中点

记 $T=-\log(1-\theta)$。令
$$
        U=U_b(T)=A_a^* A_b=e^{iQ/a}e^{-icH}e^{-iQ/b}.
$$
$U$ 将 $\mathcal M'$ 共轭到自身的子代数，见[两面楔和光面读数](focus.md#两面楔和光面读数)的 $g=0$。$e^{-irH}$ 也有相同性质。对任一保真空且有此性质的酉 $C$，有
$$
   \|(\Delta')^{1/4} C X\Omega\|^2
           =\langle X\Omega,C^*J_W C J_W\, J_W X^*\Omega\rangle ,
                                                                    \tag{3}
$$
由 $CXC^*\in\mathcal M'$ 和 Tomita 公式即得。代 $U$ 时 $C^*J_W C J_W=Y_b$，代 $e^{-irH}$ 时为 $e^{2irH}$。尤其两份都是实数。$X^*$ 必须和 $X$ 取自同一算子。

设 $v=(\Delta')^{1/4}X\Omega$。按[楔带中点](../action/radial.md#楔带中点)，
$$
         (\Delta')^{1/4} U X\Omega=E_b(T)v,\qquad
         (\Delta')^{1/4}e^{-irH} X\Omega=e^{-rH}v .
                                                                    \tag{4}
$$
为核对无界剖面，记右楔推进 $V_z=e^{izK}$，$V_{-i\pi/2}=(\Delta')^{1/4}$。实边的 $V_z U V_{-z}$ 为
$$
             e^{i e^{-z}Q/a}e^{-ic e^z H}e^{-i e^{-z}Q/b}.
$$
在 $-\pi<\Im z<0$，前两项为收缩，最右项先用有界 $Q$ 支撑测试，在实部的每个有界区间有一致上盖。因此配对的局部解析延拓和模条带中由内移取得的有界延拓相同。在中点给出[热乘积 (1)](heat.md#割线检验只用一个热终点的范数损失)，按稠密性识别为同一收缩。单个平移的中点直接由实边伸缩律给出。

(3)–(4) 推出 (1) 的分子是 $\|e^{-rH}v\|^2-\|E_b(T)v\|^2$。又 $(\Delta_l')^{1/4}=A_l(\Delta')^{1/4}A_l^*$，故 (2) 的分子为 $\|v\|^2-\|E_b(T)v\|^2$。对 $v\in\operatorname{Dom}\sqrt H$，$\|v\|^2-\|e^{-rH}v\|^2=2r H[v]+o(r)$。所以 (1)、(2) 与[热终点检验](heat.md#结论)完全等价。

## 中点输入是能量图核心

记 $\xi=X\Omega$。由[楔内高矩](../pairball/moment.md)，$\xi$ 和 $(\Delta')^{1/2}\xi=J_W X^*\Omega$ 都在 $V=\operatorname{Dom}\sqrt H\cap\operatorname{Dom}\sqrt Q$。故 $v$ 也在 $V$。确实分别取 $B=\sqrt H,\sqrt Q$，对 $\eta\in\operatorname{Dom}B$，将 $\langle B\eta,(\Delta')^z\xi\rangle$ 在 $0\le\Re z\le1/2$ 用三线定理。两边由 $B$ 的推进缩放，有 $C_\xi e^{\pi|\Im z|}\|\eta\|$ 上界，先乘 $e^{z^2}$ 即可。中点对 $\|\eta\|$ 一致有界，得所称图域。

这批 $\xi$ 在 $\operatorname{Dom}\sqrt H$ 图稠密，先用循环性和紧支光滑平均在原空间逼近，再作沿负 $u$ 的平移平均，见[割线的固定测试](focus.md#一个有限比值的检验)。为看 $v$ 的张成也图稠密，对每个 $\epsilon>0$ 写
$$
        e^{-\epsilon K^2}\xi
                =\big(e^{-\pi K/2-\epsilon K^2}\big)v .
$$
右侧乘子的 Fourier 核为有指数矩的高斯乘相位。因 $\|\sqrt H V_t v\|=e^{-t/2}\|\sqrt H v\|$，该向量在 $V_t v$ 的 $\sqrt H$ 图闭线性包中。每个 $V_t v$ 仍为同类中点输入。让 $\epsilon\downarrow0$，左侧是对 $\xi$ 的推进近似恒等平均，在 $\sqrt H$ 图中强收敛。于是[热终点判据](heat.md#结论)可用，证得所述共形推论。
