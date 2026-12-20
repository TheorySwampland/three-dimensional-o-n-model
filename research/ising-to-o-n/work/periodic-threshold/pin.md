# 梯度淬火磁化的强场外推

## 结论

继续使用[独立高斯边噪声](quenched.md)的三维单位球面模型。对任意固定 $N\ge2$，$0\le\beta\le B_0$，$0<\sigma\le\sigma_0$，有仅依赖 $N,B_0,\sigma_0$ 的 $c,C>0$ 使
$$
          \boxed{\quad
              m(h)\le C\exp\{-c\sigma\sqrt{\log(1/h)}\}
                    \quad(0<h\le1/2).
          \quad}                                                    \tag{1}
$$
特别地，对每个 $p>0$，
$$
              \int_0^{1/2}m(h)^p\,\frac{dh}{h}\le C_p/\sigma^2 .
$$
这是对固定噪声均方根的弱场估计，不能直接取无噪声极限。

## 一　固定场下先送体积

只需在淬火压强 $p$ 的正可微点 $h$ 证明。沿二进周期边长写 $\bar X=V^{-1}\sum_i X_i$，给定噪声后的热平均为 $\langle\ \rangle_h$。有
$$
                 \mathbb E\langle|\bar X-m(h)|\rangle_h\to0 .
$$
事实上，每个固定场的 $V^{-1}\log Z_L$ 刻画为期望加上趋于零的随机项，因[全局方差的证明](quenched.md#一旋转时保留每条边两端的角差)给方差 $O(\sigma^2/V)$。对任意 $\epsilon>0$ 先取 $\delta>0$ 足够小，使 $p$ 在 $h$ 与 $h\pm\delta$ 的两斜率均在 $m(h)\pm\epsilon/2$ 内。以趋于一的概率，真实的两斜率均在 $m(h)\pm3\epsilon/4$ 内。在该事件上用 $\pm\delta$ 的场移位控制两侧尾概率，得
$\langle\mathbf1_{\{|\bar X-m(h)|>\epsilon\}}\rangle_h\le2e^{-\delta\epsilon V/4}$。再由有界性即得。负场对应均值为 $-m(h)$。

对每个固定 $\lambda>0$，定义
$$
 B_L(\lambda)=\mathbb E\left[\log\langle e^{\lambda X_0}\rangle_h
                         -\log\langle e^{-\lambda X_0}\rangle_h\right].
$$
沿用[移位量 $D_L$](quenched.md#三去掉低次的移位密度比)，有
$$
                  D_L(\lambda)=-2\lambda m(h)+B_L(\lambda)+o_L(1).
                                                                         \tag{2}
$$
这是将 $\lambda(X_0-\bar X)$ 中的 $\bar X$ 在两支下分别换为其极限值。固定 $\lambda$ 后，指数因子上下界严格正且有限，对数误差由上一段的均值误差乘仅依赖 $\lambda$ 的常数控制。第二支的单点项再用自旋与噪声共同反号。后文对每个 $h$ 只取有限多个固定值 $\lambda$，在这些值上先送 $L\to\infty$，不要求该处误差对任意大的 $\lambda$ 同时趋零。

## 二　单点的逆场多项式

给定环境，原点的密度相对球面先验有形式
$$
          f(s)=\int e^{a\cdot s}\,d\pi(a),\qquad |a|\le b ,
          \qquad b=6\beta+1+\sigma|(\nabla^*\eta)_0| .
$$
确实给定其余全部自旋后就是这种指数权，把各自的归一化分母并入有限正测度 $\pi$。$b$ 仅依赖原点相邻六条边的环境，有统一高斯尾。对任意 $\lambda>0$，
$$
   \left|\log\frac{\int e^{\lambda X}f(s)d\omega(s)}
                       {\int e^{-\lambda X}f(s)d\omega(s)}\right|\le4b ,
                                                                         \tag{3}
$$
由 $e^{-2b}\le f\le e^{2b}$ 即得。

固定一个足够大的数 $D>2$。下面证明存在 $\delta,c_1,c_2>0$，可依赖 $D,N$，使 $T$ 充分大、$b\le\delta\sqrt T$ 时，对每个 $0\le k\le c_1 T$，(3) 中对数本身可在 $\lambda\ge T$ 上一致写为
$$
                      P_k(1/\lambda)+O(D^{-k}+e^{-c_2T}) ,             \tag{4}
$$
其中 $P_k$ 是次数至多 $k$ 的实多项式，系数允许依赖 $f,T$。误差常数不依赖 $f$。

写 $\nu=(N-1)/2$，$a_1=a\cdot e_1$，$a_\perp=a-a_1 e_1$。在分子积分中取 $z=1-X$，积分掉其余 $N-1$ 个坐标的共同方向，得到
$$
 c_N e^\lambda \int_0^2 e^{-\lambda z} z^{\nu-1} A(z)\,dz,\qquad
 A(z)=(2-z)^{\nu-1}\int e^{a_1(1-z)}
      \Phi_{N-1}(|a_\perp|\sqrt{z(2-z)})\,d\pi(a).
$$
$\Phi_d(q)$ 是 $d$ 维单位球面第一轴的单点配分，$d=1$ 时为双曲余弦。它是偶整函数，故平方根没有分支问题。$(2-z)^{\nu-1}$ 取在零点附近为正的分支。设 $A(z)/A(0)=\sum_{n\ge0}c_n z^n$。对 $|z|=r\le1$，
$$
    |A(z)/A(0)|\le C_N e^{C_N b\sqrt r},\qquad
    |c_n|\le C_N^n\big[1+(b/n)^{2n}\big]\quad(n\ge1).                \tag{5}
$$
第一式直接按 $\pi$ 积分，以 $|e^{a_1(1-z)}|\le e^{a_1}e^{br}$。第二式用 Cauchy，取 $r=\min(1,n^2/b^2)$，$b=0$ 时取一。

令 $M=\lfloor c_1 T\rfloor$。将 Laplace 积分除以 $A(0)\Gamma(\nu)\lambda^{-\nu}$，则
$$
     \frac{\int_0^2 e^{-\lambda z} z^{\nu-1}A(z)\,dz}
                         {A(0)\Gamma(\nu)\lambda^{-\nu}}
                =Q(1/\lambda)+O(e^{-c_2 T}),
      \qquad Q(w)=\sum_{n=0}^M c_n(\nu)_n w^n .                    \tag{6}
$$
为核对余项，在 $0\le z\le1/2$ 用半径一的 Cauchy 上界，尾部至多 $C e^{C b}z^{M+1}$，积分后至多
$C e^{C b}(C(M+1)/\lambda)^{M+1}$。在 $1/2\le z\le2$，有 $A(z)/A(0)\le C e^{C b}(2-z)^{\nu-1}$，对任何 $\nu>0$ 可积。把各多项式项的积分补到整个半轴，补出的尾部之和至多
$$
        C e^{C b-\lambda/4}\sum_{n=0}^M(\nu)_n(2/\lambda)^n,
$$
这里在 $z\ge1/2$ 用 $e^{-\lambda z}\le e^{-\lambda/4}e^{-\lambda z/2}$。选 $c_1$ 足够小，由 $b\le\delta\sqrt T$ 得到 (6)。

还要保证取对数后的有效半径。对 $|w|\le D/T$，由 (5)，第 $n\ge1$ 项的模至多
$$
     \left(\frac{C_N D n}{T}\right)^n+
     \left(\frac{C_N D b^2}{n T}\right)^n .
$$
继续减小 $c_1,\delta$，两项对 $1\le n\le M$ 求和至多 $1/2$。故 $\log Q(w)$ 取零点值零的支，在该盘内一致有界。其 Taylor 式截到 $k$ 后，在 $|w|\le1/T$ 误差为 $O(D^{-k})$。对原积分的分母反转 $a_1$ 即有相同结论。两者取对数相减，公共项 $\lambda-\nu\log\lambda$ 等消失，两个 $A(0)$ 的对数差只给常数项。这就证明了 (4)。

在 $b>\delta\sqrt T$ 的坏环境上，整项改用零多项式，期望误差由 (3) 至多为 $C e^{-c_3 T}$，$c_3>0$ 在所取参数范围上一致。故对于每个 $L$，存在次数至多 $k$ 的多项式 $P_{k,L}$ 使
$$
          B_L(\lambda)=P_{k,L}(1/\lambda)+O(D^{-k}+e^{-c_4T})
                                     \qquad(\lambda\ge T).           \tag{7}
$$
系数是上述显式多项式的期望，在好环境上各个固定阶系数均一致有界，$c_4>0$。

## 三　只外推一个常数项

在 $T\le\lambda\le2T$，由[移位比较 (6)](quenched.md#三去掉低次的移位密度比)、(2) 和 (7)，置 $x=T/\lambda$，有次数至多 $k+1$ 的多项式
$$
 Q_L(x)=-\tfrac32 T m(h)
           +x\left(P_{k,L}(x/T)-\tfrac18 P_{k,L}(x/(2T))\right).
$$
在 $[1/2,1]$ 内任意预先选定的有限节点上，同时有
$$
 |Q_L(x)|\le C\left[e^{C T^2/\sigma^2}h^{1/28}
                         +D^{-k}+e^{-c_4 T}\right]+o_L(1).
$$
若次数至多 $n$ 的多项式在该区间的 $n+1$ 个等距点 $x_j=1/2+j/(2n)$ 上有界，则其在零的值至多为节点上界乘 $A^n$，其中可取 $A=4\exp(1)$。由 Lagrange 公式，每个基多项式在零的绝对值至多 $(2n)^n/[j!(n-j)!]$，求和即得。取 $n=k+1$，先送体积至无穷，再得
$$
            T m(h)\le C A^{k+1}
             \left[e^{C T^2/\sigma^2}h^{1/28}+D^{-k}+e^{-c_4 T}\right].
$$
一开始就取 $D>A^2$，再取 $k=\lfloor\epsilon T\rfloor$，固定 $0<\epsilon<c_1$ 使 $\epsilon\log A<c_4/2$。最后取 $T=c_5\sigma\sqrt{\log(1/h)}$，$c_5$ 充分小。右边在 $T$ 大时至多 $C e^{-c T}$。若 $T$ 有界，直接用 $m(h)\le1$。可微点向右逼近给全部正场，证得 (1)。
