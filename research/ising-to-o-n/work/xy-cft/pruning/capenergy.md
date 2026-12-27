# 三次点贴面时只保留远处局部能量

**固定共形聚点上的推导，待复核。** 用[真实图的一阶变分](first.md)、[远记录的局部能量 (4)](../membrane/chain.md#正型的两份条件副本)和[贴面张量估计](../pulse/tensor.md)。本页针对一对乘积型测试。点位附近的能量项可以积分到任意小的负幂，远处能量仍须另估。

## 能量乘子

在中面真磁芽 $X$ 上用实 Hilbert 空间，$H\ge0$ 是热平移生成元，$\mathscr E=\operatorname{Dom}H^{1/2}$。沿用法向速度 $v$ 的局部能量型 $Q_v$ 和 $Q_1(f,f)=\|H^{1/2}f\|_2^2$。取实光滑 $0\le v\le1$，先允许紧支、常数及其线性组合。令 $f,g,w\in L^\infty(X)\cap\mathscr E$，定义
$$
     \Gamma_v(f,g)[w]=Q_v(f,gw)+Q_v(g,fw)-Q_v(fg,w).
$$
有
$$
 \begin{aligned}
      0\le\Gamma_v(f,f)[w]&\le\Gamma_1(f,f)[w]\qquad(w\ge0),\\
      |\Gamma_v(f,g)[w]|&\le
           \sqrt{\Gamma_v(f,f)[|w|]\Gamma_v(g,g)[|w|]},\\
      \Gamma_v(f,f)[1]&=2Q_v(f,f).
 \end{aligned}                                                     \tag{1}
$$
事实上按[条件重抽式](../membrane/chain.md#正型的两份条件副本)，给定图 $z=t v(x)$ 的真芽，将中面记录独立重抽为 $X'$，用 $\delta f=f(X)-f(X')$。普通热步给出有界形式域的乘积封闭及 Lipschitz 截断封闭。将三项展开有
$$
       \Gamma_v(f,g)[w]
           =\lim_{t\downarrow0}(4t)^{-1}
                    E[\delta f\,\delta g\,(w(X)+w(X'))].
$$
非负性和 Cauchy 即得。上界先对两份非负紧支速度的差使用线性。再用递增趋于一的紧支速度穷竭，按[总能量无逃逸](mass.md)得 $Q_1$。这一穷竭对任意 $u\in\mathscr E$ 都成立，因为热正距制备在形式范数稠密，各非负速度小于一时 $Q_v$ 一致受 $Q_1$ 上盖。故对紧支速度与常数的组合，有界实 $w$ 的 $\Gamma_v$ 在速度上是有号测度，$f=g,w\ge0$ 时为正测度。

## 不要求点态有界

取三次实标量初级的正侧插入
$$
             \psi_s=P_X Z(0,s),\qquad 0<s\le1 .
$$
点测量用半径 $s/4$ 的真球面代表，[有限能量层的全部矩](../modulus/hole.md#固定小球中的精确代表)给 $\|\psi_s\|_p\le C_p s^{-3}$，任意固定有限 $p$。把点由高度 $s/2$ 推进到 $s$ 即得
$$
            \psi_s'=-H\psi_s,\qquad \|H\psi_s\|_2\le C s^{-4}.
$$
若 $f,g\in L^\infty\cap\operatorname{Dom}H$，可按双边截断定义 $\Gamma_v(f,g)[\psi_s]$。任给 $\epsilon>0$ 和 $A>0$，记 $M=s^{-3-\epsilon}$，$[x]_M=(-M)\vee(x\wedge M)$，则
$$
      \left|\Gamma_v(f,g)[\psi_s]-
                 \Gamma_v(f,g)[[\psi_s]_M]\right|
                       \le C_{\epsilon,A,f,g} s^A.                  \tag{2}
$$
常数一致于 $0\le v\le1$，不含 $v$ 的导数。

为证，取 $L\ge M$，$u=(\psi_s-M)_+\wedge L$ 或 $u=(-\psi_s-M)_+\wedge L$。任意大的 $k$ 有
$$
   \|u\|_2\le C_k s^{-3+\epsilon k},\qquad
      Q_1(u,u)\le |Q_1(u,\psi_s)|\le C s^{-4}\|u\|_2 .
$$
第二式因正部截断单调且一阶 Lipschitz，在热步差平方公式上逐样本成立，负部取反号即可。故
$$
      0\le\Gamma_1(f,f)[u]
       \le 2\|f\|_\infty\|H f\|_2\|u\|_2
                        +Q_1(f^2,f^2)^{1/2}Q_1(u,u)^{1/2}.
$$
与 (1) 合用，$k$ 任意大，故可求截断极限且有 (2)。同一估计对两个 $L$ 间的差成立，也说明取 $\psi_s$ 的正、负部后各自给速度上的有限测度。这个延拓不需要断言 $\psi_s f$ 仍在形式域内。

## 近区的两次方

以下取 $f=P_X F$，$g=P_X G$，$F,G$ 是正侧固定紧支光滑磁窗的有界光滑函数，离面有正隙，各阶导数至多多项式增长。$f,g$ 有全部热能量矩。平面平移各阶导数也都在形式域，因可在窗与面之间留固定热步。于是
$$
               Q_v(f,f)\le C_f\int v(x)\,d^2x,\qquad v\ge0 .
$$
具体可用[光滑密度的证明](first.md#正性密度和连续性)。对平移 $y$ 作用于 $f$ 等同于平移速度测度，固定各阶平移导数的测度全变差由 $Q_1$ 控制。平滑卷积后用二维 Sobolev 上界，令卷积半径趋零即可。故在 $0\le v\le1$ 且 $v$ 支在半径 $r\le1$ 的盘内时，(1)–(2) 给
$$
      \boxed{\qquad
          |\Gamma_v(f,g)[\psi_s]|
                    \le C_\epsilon s^{-3-\epsilon}r^2+C_{\epsilon,A}s^A .
               \qquad}                                             \tag{3}
$$
特别 $r\le C s$ 时只付 $O_\epsilon(s^{-1-\epsilon})$。

## 只剩远区的配对

写 $B_s(f,g)=E[\psi_s fg]$。有精确等式
$$
         \partial_s B_s(f,g)=
           \Gamma_1(f,g)[\psi_s]-B_s(Hf,g)-B_s(f,Hg).              \tag{4}
$$
在 $v=1$，定义中的前两项用 $Hf,Hg$ 直接配对，最后一项用 $H\psi_s$。确切地，截断后的 $\psi_s$ 由上节估计在形式域收敛到 $\psi_s$，故 (4) 成立。$Hf$ 是将 $F$ 的全部窗同时向上平移后的普通一阶导数取负再给定 $X$，仍有正隙和任意有限矩。$Hg$ 同样。因而[双侧贴面估计](return.md#中面反演)及其局部版本给
$$
            |B_s(Hf,g)|+|B_s(f,Hg)|\le C s^{-1+\gamma}              \tag{5}
$$
某个 $\gamma>0$。这里只需把一侧镜射，给定真面后两侧独立。

固定实光滑径向 $0\le v_*\le1$，单位盘内取一、二倍盘外为零，置 $v_s(x)=v_*(x/s)$。对 $0<t<1/4$ 积分得
$$
  \boxed{\quad
     B_t(f,g)=-\int_t^{1/4}\Gamma_{1-v_s}(f,g)[\psi_s]\,ds
                                    +O_\epsilon(t^{-\epsilon}) .
         \quad}                                                    \tag{6}
$$
积分中速度随 $s$ 选取，不对它求导。近区用 (3)，两个热导数项用 (5)。若 $B_t$ 有固定阶负幂发散，则 (6) 中的远区积分必有同一首项。这里没有证明远区项本身有较小上界。即使它也为任意小负幂量级，还需辨认有界项，才能用于[球面式的零阶部分](../modulus/flatten.md#只保留零阶的条件)。
