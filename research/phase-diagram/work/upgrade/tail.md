# 卷积有界的活动键可传递固定温差

研究推导，待复核。取[活动星记号](moment.md)，三维偶周期，$N=3,4$，被动块仅最近邻，强度 $K$ 在固定正紧区间。活动块给非负平移不变核 $J$，行和有统一上界。写 $\Pi$ 为高场 $h$ 与零场的每点压强差。

## 离开最近邻的一族完整结论

令 $J=\gamma p$，$\gamma$ 在正紧区间，非负偶核 $p$ 可和，$p(0)=0$。假定在格上有某个 $B$ 使
$$
                         p*p\le B(p+\delta_0).                     \tag{1}
$$
例如 $p(x)=\mathbf1_{x\ne0}(1+|x|_1)^{-a}$，$a>3$，因为组成 $x$ 的两段至少一段长度不小于 $|x|_1/2$。周期上先叠加平移复本再去掉对角，(1) 的常数仍一致。

令 $M_p(\gamma,K,0)$ 为体压强在 $h=0$ 处的右导数。若 $K_1>K_0>0$，则存在 $c>0$ 使
$$
  \boxed{\qquad
   M_p(\beta+b,K_1,0)\le e^{Cb}M_p(\beta,K_0,0),
        \qquad 0\le b\le c(K_1-K_0)
      \qquad}                                                      \tag{2}
$$
限于指定参数范围。特别有固定右区间上的零磁化传递。

有限周期上 $L=2\gamma\partial_\gamma\Pi$，$D=\Delta a_0$。由[活动星第一次数矩 (1)](moment.md#一步和两步)与 (1) 有
$$
          L^2\le C D(D+L+h\partial_h\Pi),
          \qquad L\le C(D+h\partial_h\Pi).
$$
对每条被动边，[两圆周比较 (2)](../enhancement/passive.md#不动活动平面的上尾比较)或[单符号比较](../loading/sign.md#一个符号怎样入球)给 $-\Delta(Q_i\cdot Q_j)\ge c D_i$，故
$$
            \partial_\gamma\Pi\le C(-\partial_K\Pi+h\partial_h\Pi).
$$
此处只用单坐标的密度界和表的格条件，所以允许活动核行和有界但度数增长。沿 $\gamma$ 增加 $b$ 同时将 $K$ 增加 $C b$，把场从 $h e^{Cb}$ 降到 $h$，则 $\Pi$ 不增。再用 $K$ 的单调性可到 $K_1$。先取体积极限，除以 $h$ 后令其趋零即得 (2)。体压强极限可先截断到固定作用程，每点的误差由核的一范数尾控制。

## 最近邻与有尾键之间

令 $n$ 为最近邻示性核，$p$ 取上节幂核，另以参数 $\delta\ge0$ 置 $J=\gamma n+\delta p$，记 $M(\gamma,K,\delta,h)$。最近邻的 $\delta=0$ 也包含在以下微分式内。对 $\delta$ 有固定上界时，由 $J*J\le C(p+\delta_0)$，
$$
     (\partial_\gamma\Pi+\delta\partial_\delta\Pi)^2
       \le C(-\partial_K\Pi)
                (-\partial_K\Pi+\partial_\delta\Pi+h\partial_h\Pi).
                                                                    \tag{3}
$$
所以对任意给定 $s=K_1-K_0>0$，充分小的 $b>0$ 有
$$
 \boxed{\qquad
 M(\beta+b,K_1,0,0)
       \le e^{C b^2/s} M(\beta,K_0,C b^2/s,0).
       \qquad}                                                       \tag{4}
$$
确实对 $u=s/b$ 大于固定常数时，(3) 及 Young 给
$$
       \partial_\gamma\Pi \le u(-\partial_K\Pi)
                      +(C/u)(\partial_\delta\Pi+h\partial_h\Pi).
$$
沿 $\gamma$ 增加 $b$ 时 $K$ 以速度 $u$ 增加，$\delta$ 以速度 $C/u$ 下降至零，场的对数以同一速度下降，积分即可。若把 $p$ 单独换为有界的二步核，只沿 $\delta=0$ 有 (3) 的直接二步形式，对正 $\delta$ 仍需再控制三、四步。故 (4) 的证明取上述幂核，或取 $p(x)=\mathbf1_{x\ne0} e^{-\alpha |x|_1}(1+|x|_1)^{-a}$，$\alpha>0,\ a>3$，同样满足 (1)。

对纯最近邻只需[两步最大响应](moment.md#三维最近邻)的 $A_2\le C(A+hM)$，便可按 (2) 原证明传递。上式 (4) 给出另一个方向，若在较低被动强度下加入某个固定正的有尾键仍无序，则同样足够。这里没有由未加尾的零磁化推出加尾后零磁化。(2) 中的常数也不能直接取成 $\delta\downarrow0$ 时一致。
