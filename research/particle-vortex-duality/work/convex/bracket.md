# 夹在热压强二阶差分之间的临界磁响应

**研究定理，推导待复核。** 原 GG 齐次处方，先取热力学与连续极限。沿任意单位方向 $n$ 记
$$
     g_t(h)=G(t,h n),\qquad a_t(b)=A(t,b n),\qquad
     \sigma(t)=c_e^2w_{t+},\qquad m(t)=h_*(t) .
$$
这里 $c_e=e/(2\pi)$，$w_{t+}$ 是右侧单侧真空的零质量留数，$h_*$ 是[恒源起压半宽](../current/width.md#结论)。$P$ 为无源热压强，共同的仿射中心在所有二阶差分中消去。下述比较只使用[联合凸性](constant.md#结论)、[零源的精确二次项](../guard/equality.md#结论)及[全旋转性](isotropy.md#结论)。

## 全局比较

写 $J_t(u)=P(t-u)+P(t+u)-2P(t)$，$u>0$。对一切 $b,h\ge0$，
$$
   \boxed{\begin{aligned}
        g_t(h)&\le \tfrac12 J_t(u)
              +\tfrac{c_e^2}4\big(2h-m(t-u)\big)_+^2,\\
        g_t(h)&\ge \tfrac14\sigma(t+u)h^2-J_{t+u}(u),\\
        a_t(b)&\ge \tfrac12 m(t-u)b
                         +\tfrac{b^2}{4c_e^2}-\tfrac12 J_t(u),\\
        a_t(b)&\le b^2/\sigma(t+u)+J_{t+u}(u).
   \end{aligned}}                                                  \tag{1}
$$
零留数时末式对 $b>0$ 作无穷大解释，$b=0$ 时直接读 $a_t(0)=0$。每行可单独优化 $u$。

特别，对于任意 $s<t$ 有
$$
         \boxed{\qquad
              m(s)^2\,\sigma(t)\le 4J_t(t-s).
               \qquad}                                           \tag{2}
$$
确实对 $p(t,h)=P(t)+g_t(h)$ 在 $(t-u,\min(2h,m(t-u)))$ 和 $(t+u,(2h-m(t-u))_+)$ 之间作中点比较。第一端的磁压强为零，另一端用 Maxwell 上界，即得首行。再对 $(t,h)$ 和 $(t+2u,0)$ 取中点，得
$$
              g_t(h)\ge 2g_{t+u}(h/2)-J_{t+u}(u)
                       \ge\tfrac14\sigma(t+u)h^2-J_{t+u}(u).
$$
用强凸下界的这一步对任意 $h$ 有效，无须知道小源余项沿热方向的一致性。两份磁上、下界取共轭即得后两行。在第二行取 $h=m(t)$ 即给 (2)。

## 允许扣去共同热曲率

更一般地，若在质量段 $I$ 有一元函数 $R$，使 $p(t,h)-R(t)$ 仍联合凸，则上面各式都可把 $J$ 改为 $P-R$ 的相应差分，只用到的点须落在 $I$。可用的条件还可局部化到所需的源带。例如对 $0\le h\le h_0$ 的上下界，只需覆盖 $0\le h\le2h_0$。这时作共轭还需核对优化位置在可用带内。

对 $s<t<u$，令 $\theta=(u-t)/(u-s)$，$P_0=P-R$，置
$$
             D=\theta P_0(s)+(1-\theta)P_0(u)-P_0(t).
$$

在全源带内有更灵活的两式，
$$
    \begin{aligned}
        g_t(h)&\le D+\frac{c_e^2}{2(1-\theta)}
                                      (h-\theta m(s))_+^2,\\
        g_s(h)&\ge \frac{\theta\sigma(t)}
                        {2[1-(1-\theta)\sigma(t)/c_e^2]}\,h^2
                          -D/\theta .                              \tag{3}
    \end{aligned}
$$
首式按同一凸组合证明。次式在质量 $s,u$ 分别放置源 $h,k$，中间使用
$$
       \theta g_s(h)
       \ge \frac{\sigma(t)}2\big(\theta h+(1-\theta)k\big)^2
                -\frac{c_e^2}2(1-\theta)k^2-D .
$$
对 $k$ 极大化得 (3)，分母因 $\sigma(t)\le c_e^2$ 严格为正。特别，在所有这样的三点处，
$$
         D\ \ge\
          \frac{\theta^2\,m(s)^2\sigma(t)}
                           {2[1-(1-\theta)\sigma(t)/c_e^2]} .
$$
不能任意扣掉无源热压强的二次 Taylor 项。充分条件是有限体积的热、磁总量协方差矩阵除以体积后，在热坐标上扣掉 $R''(t)$ 仍半正定，允许趋零的一致下界误差。沿直线积分再过极限即可。无条件可始终用 $R=0$。

## 端点跳跃与共存带

下述结果不作扣除。$P$ 在实轴处处有限凸，故 $J_t(u)=O_t(u)$，可微点给 $o_t(u)$，右侧三点差分 $J_{t+u}(u)=o_t(u)$ 在任意 $t$ 都成立。最后一条只用 $P(t+u)=P(t)+P'_+(t)u+o(u)$，包括热折点。因此由 (2)

* 若 $\sigma(t)>0$，则 $m(t-u)=O_t(\sqrt u)$。若 $P$ 在 $t$ 可微，则为 $o_t(\sqrt u)$。若 $J_t(u)=O_t(u^2)$，则为 $O_t(u)$。
* 若 $m(t)>0$，则 $\sigma(t+u)=o_t(u)$。若右侧有 $J_{t+u}(u)=O_t(u^2)$，则为 $O_t(u^2)$。
* 若 $\limsup_{u\downarrow0}\sigma(t+u)/u>0$，则 $m(t)=0$，即使 $P$ 在此质量有折点。因而若两阈值 $t_{\rm M},t_{\rm C}$ 相同，且右侧留数不以 $o(u)$ 起步，平台半宽在共同阈值处已经为零。若共同阈值处右留数严格为正，左侧半宽至少按第一点所列的速度趋零。

另有一条跨过任意 $s<t$ 的热斜率约束。任取 $b>0$ 和指定磁密度 $bn$ 下的[热斜率](slice.md#局部联合律) $r_\mu$，质量取 $t$。由 $q(t,b)=P(t)-a_t(b)$ 的热支撑及 $a_s(b)\ge m(s)b$，
$$
  (t-s)(r_\mu-P'_-(t))
   \ge m(s)b-a_t(b)
           -[P(s)-P(t)+(t-s)P'_-(t)] .
$$
对任意 $u>t$ 同理有
$$
   (u-t)(r_\mu-P'_+(t))
      \le a_t(b)-a_u(b)
           +P(u)-P(t)-(u-t)P'_+(t).
$$
这些量是[局部热场均值和随机序](domination.md#结论)中的同一热斜率。即使指定密度上的切态不唯一，两式仍对它们逐份成立。
