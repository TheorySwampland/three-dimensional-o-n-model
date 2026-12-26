# 冻结弱侧的轴向指数质量与二荷时间上指数

研究推导，待复核。用[留盒开路的二荷费用](envelope.md)的三维模型、$N\ge2$、$\beta_*$、$X_l,F,g_l,b_l,m(l),q(l)$ 和冻结核。令
$$
     H_\gamma(x)=\pi K^r_\gamma(0,x),\qquad \gamma=\beta_*-\delta,\qquad
     p=\limsup_l\log_l(l^3 b_l),\qquad
     \bar m(\gamma)=\lim_{n\to\infty}-n^{-1}\log H_\gamma(n e_1).
$$
这是[先退火后取质量](tube.md#只看有限平层)。另以 $d_{D,\gamma}^r$ 表给定表后单位方向点积二点的负对数。真实记录来自 $\pi$。

## 每个半径的估计

对任意固定 $\epsilon>0$ 和全部充分大整数 $R$，$0\le\delta\le\beta_*/2$，
$$
 \boxed{\quad
     H_\gamma(R e_1)\ge c\,g_R e^{-C_\epsilon\delta R^\epsilon m(R)},
         \qquad
     \bar m(\gamma)
         \le C_\epsilon\frac{\log R+\delta R^\epsilon m(R)}R .
       \quad}                                                       \tag{1}
$$
若 $X_R-X_{\lfloor R/2\rfloor}\ge c_0 X_R$，还有
$$
     \boxed{\quad
       \bar m(\gamma)\le C_{c_0}\frac{\log R+\delta q(R)X_R}R .
       \quad}                                                       \tag{2}
$$
特别，由 $p\ge1$，选择 $2<\rho<3$，合用[三分之二尺度](mass.md#结论)，得
$$
    \bar m(\beta_*-\delta)
            \le C_\epsilon\,\delta^{\max(1/p,\,2/3)-\epsilon}.
                                                                    \tag{3}
$$
这里及下文即使质量已是零也成立。没有推断冻结图在弱侧的指数衰减。

在充分大二次幂 $R$，当 $0\le\delta\le c/\min(m(R),R^{3/2})$ 时，存在 $u>1,\xi>0$ 使
$$
  \boxed{\quad
      \sup_{|x|_\infty\le R}\|d_{Q_{10R},\gamma}^r(0,x)\|_{L^u(\pi)}
                                                        \le C R^{1-\xi}.
        \quad}                                                      \tag{4}
$$
因此对 $p<3/2$ 可以把[定表距离的温差范围](bridge.md#结论)扩大至 $\delta\le R^{-p-\epsilon}$。(3) 的质量指数并未在 (4) 的平均对数中取得。

## 用高阶矩覆盖指定轴点

在大偶周期取从 $0$ 到 $R e_1$ 的真实普通开路，按其总质量归一。固定 $R$ 后取周期极限上界，使用[触面反射](bridge.md#求盒和)的点窗版本，走出 $Q_{A R}$ 的比例至多 $C g_{(A-2)R}/g_R\le C'/A$，将 $A$ 取充分大的固定整数。后一不等式用[轴值的逐点尺度比较](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)。在 $D=Q_{A R}$ 内记普通桥的实际时间为 $T_D$。对任意固定 $k\ge1$，
$$
          \limsup_{\rm vol}\mathbb E_{0,R e_1} T_D^k
             \le C_k X_{AR} m(2AR+1)^k/g_R
             \le C_{k,A} R^4 m(R)^k .
$$
第一步把第二端点放大到 $D$ 求和，用[弱腿时间的全阶界 (1)](../../../ising-to-o-n/work/non-gaussianity/twoplane/weak.md#任意有限分量原图上一根弱腿的时间矩)，第二步用 $X_{AR}\lesssim_A R^2,\ g_R\gtrsim R^{-2}$ 及二荷轴值不增。因而取 $k>10/\epsilon$，有趋于一的概率 $T_D\le R^{\epsilon/2}m(R)$。

将实际时间换成盒内接合数，只须[各段同时的速度](../../../ising-to-o-n/work/non-gaussianity/replica/recordtime.md#所有段同时的速度)的基本计数。给定各色绝对值和边重数奇偶后，各色边数为有界参数的 Poisson 数给定奇偶，故以趋于一的概率 $D$ 内每点总接合数至多 $C\log R$。再给定配对，点内的时间份额用各接合的独立均值一指数数值和余量的独立 $\operatorname{Gamma}(N/2,1)$ 数值除以同点总和。以趋于一的概率每个分母至多 $C'\log R$，开路在盒内接合数若超过 $C'\log R$，它们的原始指数数值之和至少是接合数的一半。此段计数不需所引文的上指数假设。故归一质量中至少固定比例的路留在 $D$ 且步数至多 $C_\epsilon R^\epsilon m(R)$。用[逐表改弱 (3)](step.md#单边的费用)对两端固定的版本即得 (1) 首式，再用[退火质量上界核 (2)](tube.md#只看有限平层)得到次式。

为证 (2)，在[留盒的总步数](envelope.md#总步数)中取 $l=R$，只保留两端距在 $(R/2,R]$ 的开路。未删外路前质量至少为 $c R^3 X_R$，用内端在 $Q_R$ 及本节的盒和增长假设。取 $A$ 充分大，丢弃外路后仍有同阶质量。故同样用 Jensen，某个上述距离的位移 $x$ 满足 $H_\gamma(x)\gtrsim R^{-3}X_R e^{-C\delta q(R)X_R}$，再用同一质量上界核即可。

由[临界二荷的逐点下界](../../../ising-to-o-n/work/non-gaussianity/twoplane/current.md#结论)得 $p\ge1$。当 $\rho>2$ 时，$m(R)\le C_\eta R^{p+\eta}$ 对任意 $\eta>0$ 成立。在 (1) 把幂损失也取为 $\eta$，再令 $R$ 约为 $\delta^{-1/(p+2\eta)}$，即得 (3) 中的 $1/p$ 部分。

## 同一张表上的多个短连接

只须补 $\delta m(R)\le c$ 的情形。照[多尺度同时失败](bridge.md#多尺度同时失败)取 $n$ 个互异可用二进尺度 $l\in[R^{1/4},R]$，每档的两个非负窗 $f_l,g_l$ 在 $Q_{6R}$ 中，中心距至多 $l$，归一为盒指标除以 $\sqrt{l^3 X_l}$。令 $J_l$ 是在原温度、全格条件自由图上的两窗值，$J'_l$ 用 $Q_{10R}$ 内冻结弱侧自由图。则
$$
        0\le J'_l\le J_l,\qquad
        \pi(J_l-J'_l)\le C (l/R)^\sigma                             \tag{5}
$$
对某个 $\sigma>0$ 成立。确实，把两窗放大为共同 $2l$ 半径盒的指标，用[盒损失 (1)](envelope.md#留盒和全格)或其证明中对双窗的求和，截断半径取 $L$ 约为 $l(R/l)^\sigma$。在 $l/R$ 离零时直接用常数。其余范围在两个窗的共同中心周围使用半径 $L$ 的盒，得到
$$
   \pi(J_l-J'_l)
      \le C\left(\frac lL+\delta\theta_l X_l\frac L l\right)
      \le C\left((l/R)^\sigma+(l/R)^{3-\rho-\sigma}\right).
$$
只用 $m(l)/m(R)\le(l/R)^{3-\rho}$。取 $0<\sigma<\min(1,(3-\rho)/2)$ 即可。

只留较小的上取整半数尺度。由[条件二次式](../resample/determinant.md#结论)和原来的跨档交矩，除 $C e^{-c n}$ 的概率外，所留各档的 $J_l$ 之和至少为 $c_1 n$。由 (5)，损失和均值至多 $C 2^{-\sigma n/2}$。故除 $C e^{-c' n}$ 的概率以外，所留的 $J'_l$ 之和至少为 $c_1 n/2$。若各档均没有距离至多 $4\log R$ 的连接，该和至多 $C n/R^2$。这就给出[原联合下尾 (7)](bridge.md#多尺度同时失败)。后续格网合并只用这个下尾及固定边的对数矩，因而给出 (4)。
