# 强键固定时，改变其余参数的场比较

研究推导，待复核。任意有限 $N\ge3$，偶周期，[两块作用](cut.md)，$t>0$ 为活动正场，$M(t)=E_t X_0$。写 $b$ 为共同键方向，即 $\gamma,\kappa$ 同增，$\lambda=(\kappa,u,h)$ 的三个方向均保持 $\gamma$ 不动。取参数紧段，$\gamma$ 有正底。对任意单位方向 $e$ 有
$$
 \boxed{\qquad
     |\partial_{\lambda,e}M|^2\le C\,\frac Mt\,\partial_t M ,
         \qquad
     |\partial_b M|^2\le C t^{-2/3}\partial_t M .
                \qquad}                                             \tag{1}
$$
只在用到共同键方向时要求 $\kappa$ 也有正底。以上公式均可先在有限周期使用。对两组参数 $\xi,\xi'$，令
$$
       B=|\gamma'-\gamma|,\qquad
       d=|(\kappa'-\gamma')-(\kappa-\gamma)|+|u'-u|+|h'-h| .
$$
对 $0<t<s\le1$，
$$
 \boxed{\begin{aligned}
    M_{\xi'}(t)&\le M_\xi(s)
                +C\left(\frac{B^2}{s^{5/3}-t^{5/3}}
                              +\frac{d^2}{s^2-t^2}\right),
                                             && s>t ,\\
    M_{\xi'}(t)&\le M_\xi(s)
                 \exp\left(C\frac{d^2}{s^2-t^2}\right), && B=0 .
 \end{aligned}}                                                     \tag{2}
$$
当 $t=0$ 时，(2) 对体磁化右导数成立。没有用键的单调性。

## 证明

设 $A$ 为相应被动参数的总作用导数，单点势用 $1-|Q|^2$ 表示，故 $\|\partial_{Q_i} A\|\le C$。由[分部平方 (2)](cost.md#两次分部多留一项)，取 $\alpha=0$，只保留 $\sum_i t m_i |w_i|^2$，未用易面隙。于是
$$
        |E(A\mathcal L\psi)|^2
           \le E(\mathcal L\psi)^2 E\sum_i m_i|\partial_{Q_i} A|^2/t .
$$
用像稠密性，得到 $V^{-1}\operatorname{Var} A\le C M/t$。这里 $m_i$ 是给定被动坐标后的均值，$E m_i=M$。与总活动磁化作 Cauchy，再用[两组键同步改变](shared.md)，得到 (1)。同理对任意有界一阶导数的固定被动局部测试和成立。正场还由同一投影平方有 $0\le\partial_t M\le M/t$。因此压强在 $t>0$ 一阶导数均可过体极限，内部可直接用这些二阶界和割线。$M$ 在参数边界也由活动场割线得到。

将参数沿直线从 $\xi'$ 移到 $\xi$，用 $r\in[t,s]$ 表当前活动场。对于这段线的任一参数化 $\xi(r)$，记 $\dot B,\dot d$ 为共同部分和其余部分的速度大小。由 (1) 和 $M\le1$，
$$
          \frac{d}{dr} M_{\xi(r)}(r)
                \ge -C(\dot B^2 r^{-2/3}+\dot d^2/r).
$$
同一条直线可取速率正比于 $r$。这时第二项的积分至多 $C d^2/(s^2-t^2)$，第一项至多
$$
         C B^2\,(s^{7/3}-t^{7/3})/(s^2-t^2)^2
                      \le C' B^2/(s^{5/3}-t^{5/3}) .
$$
全程保持强弱次序。若 $B=0$，改用 $\log M$，由 (1) 得
$$
     |\partial_{\lambda,e}\log M|^2\le C r^{-1}\partial_r\log M ,
$$
同样积分给第二行。这一步 $M>0$ 由条件圆周单点场的下界即可。先在有限周期积分，再传体极限，最后送 $t\downarrow0$。
