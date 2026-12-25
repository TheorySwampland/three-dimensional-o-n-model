# 只在正半空间用随高度递减的杀死率

**研究推导，待复核。** 这里单独处理[宽纪录](../tensor/apply.md#结论)上的参考过程。写
$$
       \alpha\widehat G(\xi)=1/\psi(|\xi|^2),\qquad
       \Phi(r)=1/\psi(r^{-2}),\qquad \Phi(0)=0
$$
如[半盒测试](../slow/ball.md#结论)。$\psi$ 是 Bernstein 函数，允许 $\kappa=\psi(0+)>0$。在本页 $\psi(+\infty)=+\infty$，由 Stieltjes 表示和 $\widehat G$ 没有常数项可得。写 $G_v$ 为加杀死率 $v$ 后的势核，过程自身的势核是 $\alpha G_v$。这一页也适用于别的具有相同表示的核。

## 结论

给定平面 $x_1=0$ 上的紧区 $K$ 和任意 $0<\sigma<1/2$。固定充分小的 $r_0\in(0,1)$。存在常数 $M$，使对 $0<d<r_0$，只要 $v_d\ge0$ 且
$$
            v_d(x)\ \ge\ \frac{M}{\Phi(x_1)}
      \quad\big(d\le x_1\le r_0,\ \operatorname{dist}(x,K)\le r_0\big),
                                                                    \tag{1}
$$
那么对于任意非负光滑紧支 $w$，
$$
       \boxed{\qquad
        (G_{v_d} w)(x)\ \le C_{\sigma,w}\Phi(d)^\sigma
              \qquad\big(\operatorname{dist}(x,K)\le d\big).
                    \qquad}                                        \tag{2}
$$
因而可用一份光滑紧支势，支在 $x_1>d/2$，上界为 $M/\Phi(x_1)$。比起在整个上半盒使用 $M/\Phi(d)$，这个选择在远离面的地方代价较低。证明只用对称独立增量、$\Phi$ 单调及
$$
               \Phi(b)/\Phi(a)\le (b/a)^2\qquad(0<a<b).
                                                                    \tag{3}
$$
(3) 由 $\psi$ 的凹性即得，无需每个内尺度都有同样的幂增长。

## 位移和单段生存

去掉死亡率 $\kappa$，记从零出发的过程为 $Z_t$。它是以独立递增过程 $S_t$ 换时的三维布朗运动，布朗运动的生成元为 $\Delta$，$S$ 的 Laplace 指数为 $\psi-\kappa$。可取 $r_0$ 使 $\kappa\Phi(r_0)\le1/4$。记
$$
             H(x)=\Phi(|x|)\wedge\Phi(r_0).
$$
对 $0<b\le r_0$，
$$
     \Pr\{\sup_{s\le t}|Z_s|\ge b\}\le C\min(1,t/\Phi(b)).
                                                                    \tag{4}
$$
确实条件于 $S_t$，连续布朗运动到该时刻的最大位移平方的条件均值至多 $C S_t$。再用 $\min(1,S_t/b^2)\lesssim1-e^{-S_t/b^2}$ 即得。于是对任意 $0<\nu<1$，$\mathbb E H(Z_t)^\nu\le C_\nu t^\nu$，由尾积分直接得到。

以下以任意 $y\in K$ 为原点，写 $X_s=x+Z_s$，此处 $x$ 为相对坐标。固定一个大数 $B\ge4$，取 $M=B^4$，考虑
$$
           \Phi(d)\le T,\qquad B^4T<\Phi(r_0).
$$
令 $U_s=\int_0^s v_d(y+X_\ell)\,d\ell$。当 $H(x)\le BT$，记 $L=T+H(x)$。则
$$
       \mathbb E_x e^{-U_s}\lesssim
                     \min(1,\sqrt{L/s})\qquad(0<s\le BT),           \tag{5}
$$
常数不依赖 $B$。事实上令 $\Phi(b)=B^4T$，由 (3) 有 $|x|\le b/2$。先去掉 $X$ 在该时段离开半径 $b$ 的情形，按 (4) 费用 $O(B^{-3})$。留在球中时，$X^1\ge d$ 就有 $v_d\ge1/T$。

以速率 $1/(4L)$ 的独立 Poisson 钟观察第一坐标。因此 (5) 左边除去上述费用后，至多是从 $x$ 出发到时刻 $s$ 的全部观察值均低于 $d$ 的概率。只需考虑 $s\ge8L$。除去 $O(e^{-cs/L})$ 的概率，已有 $n=\lfloor s/(8L)\rfloor$ 次观察，这由 Poisson 分布的指数矩得到。放开钟数限制，取头 $n$ 个观察时刻。相邻观察之间的法向增量独立同分布、对称且无原子，后者因 $\psi(+\infty)=+\infty$ 而任一正时刻 $S_t>0$ 几乎必然。

写 $a=d+|x|$，则 $\Phi(a)\le4L$ 且 $a<r_0$。单步法向增量低于 $-a$ 的概率有统一正下界。确实若 $E$ 为均值 $4L$ 的指数时间，
$$
            \mathbb E e^{-S_E/a^2}
               =\frac1{1+4L(\psi(a^{-2})-\kappa)}\le4/7.
$$
故 $S_E\ge c a^2$ 有统一正概率，再用一维高斯分布即可。这时在上述 $n$ 个增量**以前**另放一个独立增量，若它低于 $-a$ 且原来 $n$ 个观测都低于 $d$，则由零起算的全部 $n+1$ 个部分和严格为负。按[最大位置分解](floor.md#参考过程确有这个增量)，概率为 $4^{-n-1}\binom{2n+2}{n+1}\lesssim n^{-1/2}$。除去头一步的正常数即得 (5)。

## 按时间放大

取 $\sigma<\nu<1/2$，令 $W_T(x)=1+(H(x)/T)^\nu$。由 (3)，径向函数 $H(x)^\nu/|x|$ 不增，而 $H(x)^\nu$ 不减，故 $H^\nu$ 次可加。对 $s=(B-1)T$ 有
$$
       \mathbb E_x[e^{-U_s}W_{BT}(X_s)]
                         \le C_\nu B^{-\nu} W_T(x).                 \tag{6}
$$
若 $H(x)>BT$，直接去掉 $e^{-U_s}$，由次可加性和 (4) 下的矩界即得。否则把 $(0,s]$ 分为 $(s/2^j,2s/2^j]$，$j\ge1$，对 $H^\nu$ 用次可加性并由右连续回到零时刻。在第 $j$ 段增量的一项只保留此前的衰减，用独立增量及 (5)，得到
$$
 \begin{aligned}
       \mathbb E_x[e^{-U_s}H(X_s)^\nu]
         &\le H(x)^\nu+
             C_\nu\sum_{j\ge1}(s/2^j)^\nu
                     \min(1,\sqrt{L/(s/2^j)})\\
         &\lesssim_\nu L^\nu .
 \end{aligned}
$$
在 $s/2^j=L$ 两边分别求等比级数即可。这与 (5) 在整段的估计合起来证明 (6)。

现在固定 $B$ 充分大使 $C_\nu B^{-\nu}\le B^{-\sigma}$。令 $T_j=B^j\Phi(d)$，从 $|x|\le d$ 出发，依次使用 (6)，每段用时 $T_{j+1}-T_j$。记 $n$ 为首个 $B^4 T_n\ge\Phi(r_0)$ 的指标。对 $0\le j\le n$，
$$
          \mathbb E_x e^{-U_{T_j-T_0}}\le 2 B^{-j\sigma}.
$$
求 $w$ 的势时，第 $j$ 段至多付 $2\|w\|_\infty B^{-j\sigma}T_{j+1}$，还可忽略原死亡率。至 $T_n-T_0$ 后的剩余势至多付 $2\alpha\|G*w\|_\infty B^{-n\sigma}$，这里保留原死亡率。因为 $T_n$ 介于两个固定正常数之间，总和是 $O(\Phi(d)^\sigma)$，即得 (2)。
