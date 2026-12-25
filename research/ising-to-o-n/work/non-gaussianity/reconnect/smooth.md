# 由空间平均控制整层之间的任意插入

**研究推导，待复核。** 三维最近邻铁磁单位球面，任意固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)的全格平移不变态。以下把[两张整面之间的单点预测](../stair/separated.md#在同一侧另给一份远处读数)推广到任意带内读数，并去掉距离的小幂。不需要向外的磁幂律。代价是两端的矩阶不同，故没有由此控制两端都取二阶的算子范数。

## 结论

写 $\xi_t$ 为 $x_1=t$ 的整层，$T$ 为[整层转移](../../ising-ii/plane.md#整层-markov-性)，$U_2,U_3$ 为层内的两根单位平移。设 $1<p<q<\infty$，令
$$
      \frac1r=\frac1p-\frac1q,\qquad
           M=\max\{p/(p-1),q\},\qquad
      Q_d=\{i:\|i\|_\infty\le d\}.
$$
任取 $F\in L^r$，只读 $0\le x_1\le w$ 内的自旋，允许 $w=0$。用两端整层上相同的概率空间，定义
$$
 \begin{aligned}
 A g(\xi_0)&=\mathbb E[F g(\xi_w)\mid\xi_0],\\
 B_d&=\sup_{0\le c_i\le d^{-3}}
                    \left\|\sum_{i\in Q_d}c_i\tau_i F\right\|_r
                      \qquad(d\ge1).
 \end{aligned}
$$
对 $i=(h,u)$，$U^u=U_2^{u_2}U_3^{u_3}$，令
$$
        A_d(i)=T^{d+h}U^u A U^{-u}T^{d-h}.
$$
它是在固定两端 $\xi_{-d},\xi_{w+d}$ 之间插入 $\tau_i F$ 的条件转移，前提是 $|h|\le d$。对任意 $k$ 次单位坐标格差 $\nabla^k$，正反方向可以混用，有
$$
 \boxed{\quad
       \|\nabla^k A_d(i)\|_{L^q\to L^p}
            \le C M^{12}
                 \left(\frac{C(k+1)M^4}{d}\right)^k B_d .
       \quad}                                                      \tag{1}
$$
要求格差所涉位置全部满足 $|h|\le d/4$，包括 $k=0$ 的情形。各位置只须按固定的 $d$ 使用同一条带，层厚 $w$ 任意。下面给出矩阶依赖的证明。

## 法向的一阶差

写 $2\le a<\infty$，内积计算中第二个位置共轭。先证
$$
             \|(I-T)T^l\|_{a\to a}
                         \le C a^4/(1+l),\qquad l\ge0.              \tag{2}
$$
只用 $T$ 是可逆 Markov 链的转移，且在二阶空间有 $0\le T\le I$。这里可逆指相邻两层的联合律对称。

设 $\|f\|_a=1$，$Jf=|f|^{a-2}f$，$V f=|f|^{a/2-1}f$，并写
$$
          z=\langle T f,Jf\rangle,\qquad
          t=\langle T V f,V f\rangle\in[0,1].
$$
对 $|\lambda|=1$ 有
$$
   |\operatorname{Im} z|\le C a(1-\operatorname{Re} z),\qquad
   1-\operatorname{Re}(\bar\lambda z)
             \ge (9a)^{-1}\big[1-\operatorname{Re}(\bar\lambda t)\big].\tag{3}
$$
确实对两个复数 $u,v$ 取 $E=(u-v)\overline{(Ju-Jv)}$，用齐次性及交换化到 $u=1,\ v=s e^{\mathrm i\alpha},\ 0\le s\le1$。则
$$
 \begin{aligned}
   \operatorname{Re} E
       &=(1-s)(1-s^{a-1})+(s+s^{a-1})(1-\cos\alpha),\\
   |\operatorname{Im} E|
       &=s(1-s^{a-2})|\sin\alpha|
                    \le C a\,\operatorname{Re}E .
 \end{aligned}
$$
末步用 $1-s^{a-2}\le a(1-s)$ 和平方和。取 $u=f(\xi_0),v=f(\xi_1)$ 并按对称的相邻两层积分得到 (3) 第一式。

对第二式另用单侧比较
$$
 |v|^a+(a-1)|u|^a-a\operatorname{Re}(v\overline{Ju})
                              \ge \tfrac19 |Vu-Vv|^2 .
$$
$u=0$ 时直接，余下缩放至 $u=1$，写 $v=s e^{\mathrm i\alpha}$，此时 $s$ 可以任意大。径向部分 $s^a+a-1-as$ 由 $s^{a/2}$ 的凸性至少为 $(s^{a/2}-1)^2$。若 $s^{a/2}\le2s$，角向部分 $a s(1-\cos\alpha)$ 至少是目标平方中角向部分的一半。否则 $s^{a/2}>2$，仅径向部分就至少为 $(1+s^{a/2})^2/9$。取 $u=f(\xi_0),v=\bar\lambda f(\xi_1)$，积分并利用 $\|Vf\|_2=1$，得到 (3) 第二式，常数还可多取一个二倍。

令 $\lambda=e^{\mathrm i\theta}$，$0<|\theta|\le\pi$。当 $|\theta|\le c/a$，由 (3) 第一式有 $|\lambda-z|\gtrsim |\theta|/a$。具体地，
$$
 |\sin\theta|\le(1+C a)|\lambda-z|+C a(1-\cos\theta),
$$
取 $c$ 足够小即可。其余情形由第二式得 $|\lambda-z|\gtrsim\theta^2/a$。因此
$$
        \|(\lambda-T)f\|_a\ge|\lambda-z|
                                  \gtrsim|\theta|/a^2 .
$$
先从单位圆外沿半径逼近，此下界在宽度 $c'|\theta|/a^2$ 内保持一半。借 Neumann 级数，预解集一直延到圆内同阶宽度。取小的固定 $c''>0$，沿
$$
    \zeta=(1+\epsilon-c''|\theta|/a^2)e^{\mathrm i\theta},
             \qquad \epsilon=(l+2)^{-1}
$$
有 $\|(I-T)(\zeta-T)^{-1}\|_{a\to a}\lesssim a^2$。在刚才的宽度内用 $(I-T)(\zeta-T)^{-1}=I+(1-\zeta)(\zeta-T)^{-1}$，在更外处用收缩性给 $\|(\zeta-T)^{-1}\|\le (|\zeta|-1)^{-1}$ 即可。此曲线包住谱，乘 $\zeta^l$ 作 Cauchy 积分就得 (2)，因 $\int_{-\pi}^{\pi}|\zeta|^l\,d\theta\lesssim a^2/(1+l)$。

## 切向的一阶差

仍取 $a\ge2$，$U$ 为任一切向单位平移。则
$$
                \|(I-U)T^l\|_{a\to a}\le C a/(1+l).              \tag{4}
$$
确实在 $U$ 的频率 $\eta$ 上取光滑二进分割，以 $u=2^{-j}$、$j\ge0$ 标记 $|\eta|\asymp u$ 的各片，在最高一片平滑延伸至圆周另一端。相应于 $(1-e^{\mathrm i\eta})$ 乘上这一片的 Fourier 系数之绝对和为 $O(u)$，因为第 $m$ 个系数经两次分部至多 $C u^2(1+u|m|)^{-2}$。故与 $T^l$ 合成的乘子在无穷范数上仍为 $O(u)$。在二阶上由[联合谱锥](../../ward/flux/cone.md#联合谱的下界)则为 $O(u e^{-c l u})$。插值得到 $O(u e^{-2c l u/a})$，求和即 (4)。零频率处原乘子为零。

由伴随对偶，(2)、(4) 均适用于 $1<a<2$，只须将右侧的 $a$ 换成 $a/(a-1)$。(4) 也允许切向反移。

## 在较小的空档上吸收

写 $C_d=\|T^d A T^d\|_{q\to p}$。由条件期望及 Hölder，有 $C_d\le\|F\|_r$。令 $d'=\lfloor d/2\rfloor$，$d\ge2$，则
$$
           A_d(i)=T^{d-d'+h} U^u
                           A_{d'}(0) U^{-u} T^{d-d'-h}.
$$
对两端各用 (2)、(4)。只要 $|h|\le d/4$，就有
$$
     \|\nabla^k A_d(i)\|_{q\to p}
             \le \left(\frac{C(k+1)M^4}{d}\right)^k C_{d'} .       \tag{5}
$$
这里按离散 Leibniz 在两端分配格差。每端若有 $m$ 枚差分，留下最低时间幂至少 $d/4$，这来自所有格差位置的假设。将该幂平均分给 $m$ 枚差分，至少各有 $\lfloor d/(4m)\rfloor$ 步。每枚法向差给 $I-T$，每枚切向差给 $I-U_j^{\pm1}$，无差的一端只须收缩性。至多 $2^k$ 项的和已计入绝对常数的 $k$ 次幂。

令 $\delta=c M^{-4}<1/8$。取 $i$ 在 $Q_{\lfloor\delta d\rfloor}$ 上的均匀概率，用 (5) 的一次式沿坐标望远镜，有
$$
             C_d\le C\delta^{-3} B_d+C\delta M^4 C_{d'} .
$$
第一项是平均后的带内插入，由 Hölder 给出，包括 $\lfloor\delta d\rfloor=0$ 时。因 $B_{d'}\le(d/d')^3 B_d\le27 B_d$，取绝对常数 $c$ 足够小，利用 $C_1\le B_1$ 归纳得 $C_d\le C M^{12} B_d$。代回 (5) 即得 (1)。$d=1$ 时直接展开至多 $2^k$ 项即可。

## 一个带两处空档的单点

令 $z=s^1+\mathrm i s^2$，$X=\sqrt2 s^1$，$Q$ 为固定无迹对称二次型，写
$$
        X_d^{\rm sum}=\sum_{i\in Q_d}\mathbb E z_0\bar z_i,
        \qquad Y_d=\sum_{i\in Q_d}\mathbb E z_0^2\bar z_i^2 .
$$
在 (1) 中取 $F=X_0$ 或 $F=Q(s_0)$，可分别用
$$
 \begin{aligned}
         B_d(X_0)&\le C\sqrt r\, (X_d^{\rm sum}/d^3)^{1/2},\\
         B_d(Q(s_0))&\le C_{N,r,Q}(Y_d/d^3)^{1/2}.
 \end{aligned}                                                     \tag{6}
$$
第一式由[平面场的高斯上界 (3)](../../longitudinal-zero/angle.md#相差至多四十五度时的压强)同向特例，以及非负二点求和。具体地，$Q_d$ 平分为至多八个直径至多 $d$ 的格盒，在每盒用上限 $d^{-3}$ 求和给方差 $O(X_d^{\rm sum}/d^3)$，再用三角不等式。第二式在[荷二自身的矩界](../../large-charge/tensorhardy.md#结论)取 $\|c\|_2=O(d^{-3/2})$ 即得。$r<2$ 时均可用二阶。

若有[荷二的线性矩 (1)](../slow/axisbound.md#结论)中的 $b_l\le C_0 b_R(R/l)^\rho$，$1\le l\le R$，$1<\rho<3/2$，则 $d\le R$ 时还可用
$$
             B_d(Q(s_0))\le C r^C b_R(R/d)^\rho .                  \tag{7}
$$
确实半径 $d$ 盒内按距离求和给该处的 $H_{Q_d}\lesssim d^3 b_R^2(R/d)^{2\rho}$。

例如 $p\ge2$，$G$ 是 $x_1\ge2d$ 上任意函数，$F$ 取上述单点之一，则
$$
   \left\|\mathbb E\left[(\nabla^k\tau_{d e_1}F)\,G
                                  \mid\xi_0\right]\right\|_p
            \le C_k p^{12+4k}d^{-k} B_d\,\|G\|_{2p}
                       \qquad(d\ge4k,\ d\ge1),                     \tag{8}
$$
此处 $B_d$ 取 $r=2p$。先把 $G$ 投到 $\xi_{2d}$，再取 (1) 中 $w=0,\ q=2p$ 即成。用 (6) 第一式或 (7) 时，右边的总系数只随 $p$ 多项式增长。即使 $k=0$，在此仍是有空档的同侧附加读数，不能直接用于靠近插入点或跨过两处空档的资料。
