# 把角势的一阶变化改写为同心的两次插入

**条件推导，待复核。** 目标是补[有限长度单调性](ascent.md)之后的无穷长度问题。设实际段趋于一份三维临界 XY 伸缩不动场 $P$，原格速度为 $v(t)$，取其径向态的单位。希望控制 $\int |v|^2\,dt$，即使 $\int |v|\,dt$ 没有上界。这里给出一组所需的局部等式及在其下的正二次系数。直接的微扰论对照是 [Klebanov、Pufu、Safdi 第 3 节式 (27)–(33)](https://arxiv.org/pdf/1105.4598#page=10)。该文的作用量变形和微扰级数在此不作输入。

## 用随格长变化的磁单位开球

先作连续位置的微分。$\mathfrak a(t)$ 为实正磁单位，$h(t)=-\partial_t\log\mathfrak a(t)$，$d(t)=3-h(t)$。原场在空间密度中以
$$
                 f_\omega(z)=\frac{e^{-3\omega(z)}}{\mathfrak a(\omega(z))}
                                                                    \tag{1}
$$
加源。记 $W(\omega)=\log Z(f_\omega)$，取绝对空间坐标。令
$$
       H_\omega(x)=-\frac{\delta W}{\delta\omega(x)},\qquad
       K_\omega(y,x)=\frac{\delta A_\omega(y)}{\delta\omega(x)}
$$
其中 $A_\omega$ 待取作一份按局部磁单位扣除后的应力迹。形式上 $H_\omega=d(\omega)f_\omega\langle X\rangle_{f_\omega}$。只要求 $A$ 满足关于整体伸缩的一次 Ward 式
$$
      W'(\omega)[1-z\cdot\nabla\omega]=\int A_\omega(y)\,dy .        \tag{2}
$$
还要在一份中心窗方向上作一次微分。源的参数为
$$
     \omega_{t,s}(z)=t+\log D_s(e^{-t}z),\qquad
     D_s(x)=1+s|x|^2/4,\qquad t\in\mathbb R,\quad s>0 .
$$
这正是球半径 $s^{-1/2}$ 在以 $e^t$ 为长度单位的立体图上给出的密度。特意选的是 $\mathfrak a(t+\log D_s)$，使交换两个点时共同使用同一函数 $\mathfrak a$。写
$$
      H(t,s)=e^{3t} H_{\omega_{t,s}}(0),\qquad
      A(t,s)=e^{3t} A_{\omega_{t,s}}(0).
$$
置 $V=2\pi^2$，定义 $\mathcal P$ 为沿 $s$ 的有限部
$$
   \mathcal P f=\frac V2\operatorname{FP}\int_0^\infty f(s)s^{-5/2}\,ds .
                                                                    \tag{3}
$$
在零端扣 $f(0)+s f'(0)$ 所给的两项发散，具体从 $s=\epsilon$ 起算时，在乘 $V/2$ 以前扣 $\frac23 f(0)\epsilon^{-3/2}+2f'(0)\epsilon^{-1/2}$。所需其它一次有限部均按实际列明的幂扣除。若 $\mathfrak a(t)$ 为不动场的齐次磁单位，则 $H=d M_P(s)$，由[球面压强 (3)、(9)](../hitting/sphere.md)及[整圈 (1)](loop.md)，有 $-\mathcal P H=m(P)$。

## 对调两个位置的时间

将 (2) 沿 $\omega$ 改动中心 $0$。因
$\partial_t\omega_{t,s}=1-z\cdot\nabla\omega_{t,s}$，方向自身的微分另给 $-3H_\omega(0)$，故
$$
        -\partial_t H(t,s)=
        \int e^{6t} K_{\omega_{t,s}}(e^t x,0)\,dx.                  \tag{4}
$$
另一方面有不需 Ward 式的恒等式
$$
   \int e^{6t}K_{\omega_{t,s}}(0,-e^t x)\,dx
                  =(\partial_t+2s\partial_s-3) A(t,s).             \tag{5}
$$
确实 $(\partial_t+2s\partial_s)\omega_{t,s}=1$。这两式允许用中心窗取极限，要求在非对角以外的局部项按相同的给定定义。

写 $\lambda_s(x)=\log D_s(x)$，令
$$
 \begin{aligned}
  k(t,s,x)&=e^{6t} K_{\omega_{t,s}}(0,-e^t x),\\
  B(t,s)&=\int dx\int_t^{t+\lambda_s(x)} k(u,s,x)\,du,\\
  C(t,s)&=\int\left[
       e^{6t}K_{\omega_{t,s}}(e^t x,0)
                     -k(t+\lambda_s(x),s,x)\right]dx .
 \end{aligned}                                                       \tag{6}
$$
则 (4)、(5) 给
$$
    -\partial_t H
      =(\partial_t+2s\partial_s-3)A+\partial_t B+C.                 \tag{7}
$$
特别，在对 $s$ 的两端有相应幂次余量、无 $s^{3/2}$ 边界项且微分与有限部相容时
$$
          \boxed{\qquad
             \partial_t[-\mathcal P(H+A+B)]=\mathcal P C .
                \qquad}                                             \tag{8}
$$
这里 $\mathcal P[(2s\partial_s-3)A]=0$，直接在带截断的积分上用分部积分。若使用积分版本，只需把 (4)–(7) 在有界时间段上相加，移动上下端正好给两份 $B$ 的差。先移的是实际时间，不要求 $A$ 在伸缩下是齐次的三次标量。

## 差额只需固定插入点的特殊共形移动

记 $t'=t+\lambda_s(x)$，$y=e^t x$，取
$$
   b=\frac{s e^{-t} x}{4D_s(x)},\quad
   g(z)=y+\frac{z-b|z|^2}{1-2b\cdot z+|b|^2|z|^2},\quad
   \ell(z)=(1-2b\cdot z+|b|^2|z|^2)^{-1}.
$$
有
$$
 \begin{gathered}
          g(0)=y,\qquad g(-e^{t'}x)=0,\qquad
          \ell(0)=1,\qquad \ell(-e^{t'}x)=D_s(x)^{-2},\\
       \omega_{t,s}(g(z))-\log\ell(z)=\omega_{t',s}(z).            \tag{9}
 \end{gathered}
$$
这些由分母配方得到。对任意函数 $\omega$ 记
$(g_*\omega)(g(z))=\omega(z)+\log\ell(z)$。则 (6) 的最后一式被积函数恰为
$$
      e^{6t'}\left.
       \frac{\delta}{\delta\omega(-e^{t'}x)}
                [A_{g_*\omega}(y)-A_\omega(0)]
                    \right|_{\omega=\omega_{t',s}} .               \tag{10}
$$
第一份微分的体积倍率是 $\ell(-e^{t'}x)^3=e^{6t-6t'}$。相切处的 $A$ 没有长度变化。若 $K$ 含对角的局部项，(10) 先在 $x\ne0$ 计算，另须在对角验证两侧截断相合。平移 $y$ 后，(10) 中只余固定 $0$ 且导数为恒等的特殊共形变换。

## 需要的二阶输入

在一份趋于不动场的实际段上，设 $a(t)$ 控制无迹应力的散度且趋零。沿子列速度除以 $a(t)$ 给同一份维三标量初级 $U$，范数为从径向态读出的范数。要使 (8) 有正系数，只须在这种段上证明如下识别。

* 第一阶的 (4) 和 (5) 已配好所有单腿与单位接触项，带时间端点差的 (8) 精确到 $o(a^2)$ 和原格可积余项。两份端点改正 $\mathcal P(A+B)$ 为 $O(a)$。
* 在 $A_{g_*\omega}(y)-A_\omega(0)$ 中，除以 $a^2$ 后的极限，作一次 $\omega$ 变分时等于
  $$
            \operatorname{FP}\int \log\ell(z)\,
                    C_{P,U,\omega}(0,z)\,dz .                     \tag{11}
  $$
  这里 $C$ 是**有源下**的两枚 $U$ 扣除单腿接触后的连通配对，非仅为真空核。只要求微分后相等，独立于源的纯接触常数无妨。可用 $g$ 的特殊共形一参数流，若每步对 $A$ 的改动等于积分一枚应力迹乘无穷小对数倍率，则由共形场的换元将各步累加，正得 $\log\ell$。这一步必须控制标记处的二次接触和微小球内的误差，不能从一次三次响应直接推断。
* 余项在对调两点、作一阶源变分及积分 $s^{-5/2}ds$ 时保持，须容许按 (3) 扣掉小 $s$ 的两幂。对固定的 $x,s$，$v(t')/a(t)$ 与 $v(t)/a(t)$ 有同样的极限，见[三次速度方程 (1)](../extended/history.md#结论)及[截断版](../extended/truncate.md)。

在这些条件下，[球面对称化](coefficient.md)给出
$$
          \frac{\mathcal P C(t,\cdot)}{a(t)^2}
                      \longrightarrow \frac{\pi^4}{3}\|U\|^2.       \tag{12}
$$
这能够把原来的 $o(a)$ 控制提高到有号的二阶，针对真实长度无穷的访问。上述原格输入尚须建立，并未由本页证明实际平方速度可积。
