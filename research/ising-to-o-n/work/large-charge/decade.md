# 任意尺度的正场响应与增压上界

取三维临界最近邻 XY 模型，$\beta=\beta_\chi$。按[固定层数比较](shift.md)，$s_N$ 是长 $N$、两端全固定的角曲率在自由横截面趋于全平面后的单位面积极限。记 $K_h(x)$ 为全格齐次纵场 $h>0$ 下的自由态横向核，
$$
 V_h(t)=h^2\sum_x K_h(x)(1-\cos(t x_1)),\qquad
 \rho(h)=\tfrac12 V_h''(0).
$$
令 $g(\mu)=\sup_R |B_R|^{-1}\sup_{q\in\mathbb Z}(\mu q-E_q(R))$，荷能取题设真实传递核、自由侧壁。下文常数只依赖模型。

## 相邻长度的对数代价

对足够大的整数 $N$，置
$$
 L_N=1+\log(s_{\lfloor N/2\rfloor}/s_N).
$$
有同时适用于全部 $h>0$ 的估计
$$
 \boxed{\displaystyle N V_h(1/N)\ge c
       \min\left\{\frac{s_N}{L_N},\frac{h^2N^2}{L_N^3}\right\}.}         \tag{1}
$$
比值的损失只涉及半长与全长，不要求此前全部尺度的上界。特别是，题设 $\mathcal T_R$ 取 $N=2R+2$，有
$$
 \mathcal T_R\le C L_N N^3 V_{L_N\sqrt{\mathcal T_R}/N^2}(1/N)
             \le C L_N^3 N^3 V_{\sqrt{\mathcal T_R}/N^2}(1/N).          \tag{2}
$$

证明先记录
$$
 c/N^2\le s_N\le\beta_\chi/N.                                          \tag{3}
$$
上界由角差均摊。下界用[临界串联下界 (4)](../lee/series.md)取 $R=N$，再把同一横截面自由柱平铺于任意大截面，补边只增大曲率，故 $s_N\ge s_{2N+2}\ge \mathcal T_N/(8N+1)^2$。单调性由[固定中间层](slab.md)得到。这是本页使用 $\beta_\chi$ 的步骤。

令 $k=\lceil 2L_N\rceil$，$d=\lfloor N/(40k)\rfloor$。由 (3)，$k=O(\log N)$，因而 $d\asymp N/L_N$。从最大的不超过 $N$ 的偶数起，每次向下减 $10d$，共走 $k$ 步。全段均在 $[N/2,N]$ 内，每个上端 $n$ 都有 $n\ge20d$。至少一步满足 $s_{n-10d}\le 2s_n$，否则总比值大于 $2^k>e^{L_N-1}$。对该步用[固定层数比较 (2)](shift.md)，得
$$
 d V_h(1/d)\ge c\min\{s_N,h^2d^2\}.
$$
由轴向谱单调性及 $1-\cos(ju)\le j^2(1-\cos u)$，取 $j=\lceil N/d\rceil$ 可得 $V_h(1/d)\le j^2 V_h(1/N)$，因 $j/N\le2<\pi$。代入证明 (1)。又 $\mathcal T_R\le(8R+1)^2 s_N$，在 (1) 取 $h=L_N\sqrt{\mathcal T_R}/N^2$，再用 $V_h(t)/h^2$ 不增，即得 (2)。

## 化学势无须取纪录

对任意充分小的 $\mu>0$，置 $G=g(\mu)$，$N=\lfloor1/\mu\rfloor$。则
$$
 \boxed{\displaystyle
 V_h(\mu)\ge c\min\left\{\frac{G}{L_N},\,\frac{h^2}{\mu L_N^3}\right\},
 \qquad
 G\le C L_N V_{L_N\sqrt{\mu G}}(\mu)
   \le C L_N^3 V_{\sqrt{\mu G}}(\mu).}                                 \tag{4}
$$
确实，由[平板压强 (4)、(6)](slab.md)，$G\le s_N(\cosh(N\mu)-1)/N\le C s_N/N$。又 $\mu\le 1/N\le2\mu$，故 $V_h(1/N)\le4V_h(\mu)$。代入 (1) 可得第一式，取 $h=L_N\sqrt{\mu G}$ 即得第二式，$G=0$ 时只读第一式，后式按零场极限解释。这里 $L_N$ 在 $G>0$ 时也可替换为 $C(1+\log_+(\mu^2/G))$，由 $s_{\lfloor N/2\rfloor}\le C/N$ 即知。因 $g$ 偶，负参数以 $|\mu|$ 处理。

## 所有小场的改进

有一致估计
$$
 \boxed{\displaystyle
 \rho(h)\ge \frac{V_h(\sqrt h)}h\ge
       \frac{c\sqrt h}{\log^{3/2}(1/h)}\qquad(0<h<h_0).}                \tag{5}
$$
令 $b=\log(1/h)$，取 $N=\lceil\sqrt{b/h}\rceil$。由 (3)，$L_N\le Cb$。在 (1) 证明中直接取 $k=\lceil C_0 b\rceil$，固定 $C_0$ 足够大以保证 $k\ge2 L_N$。这时 $d\asymp 1/\sqrt{bh}$，对选出的一步有
$$
 V_h(1/d)\ge c\min\{1/(d N^2),h^2 d\}\ge c h^{3/2}/\sqrt b.
$$
直接比较频率 $1/d$ 和 $\sqrt h$，取 $j=\lceil1/(d\sqrt h)\rceil$，得 $V_h(1/d)\le j^2 V_h(\sqrt h)\le C b V_h(\sqrt h)$，证明下界。上界 $V_h(t)\le t^2\rho(h)$ 来自 $1-\cos x\le x^2/2$。

这把[原全尺度下界](lower.md)的 $\exp[-C\log(1/h)/\log\log(1/h)]$ 损失换成了对数幂。(4) 给出了任意小化学势的上界，但没有排除在增压纪录上 $V_{\sqrt{\mu G}}(\mu)\gtrsim G\gg\mu^3$。这仍是该方向对主问题的缺口。
