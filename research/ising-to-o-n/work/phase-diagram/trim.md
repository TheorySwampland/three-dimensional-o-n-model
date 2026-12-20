# Q1　真实绝对值环境中的临界点和删点余量

固定 $N\ge3$，取 $0<\alpha<\theta$ 在一个正紧区间 $J$ 内，$\Delta=\theta-\alpha$。在 $\alpha$ 取磁化 $m_\alpha e_Y$ 的平移遍历态 $\nu$，其中 $m_t=m_*(t)$，$m_\alpha>0$。以正交轴 $X$ 定义真实记录 $r_i=|X_i|$。只条件于这一个轴的绝对值，无额外观测。

给定 $0\le u_i\le1$，以 $\langle\cdot\rangle^+_{t,u}$ 表示全格耦合 $t u_i u_j$ 的铁磁符号模型正极限，定义
$$
                 M_i(t,u)=u_i\langle\sigma_i\rangle^+_{t,u}.
$$
先取独立于 $r$ 的独立同分布删点标记 $B_i$，概率为 $p$。令
$$
       u_i=(1-B_i)\,\mathbf1_{\{r_i>\tau\}}\,(r_i-\delta)_+ .
$$

**定理。** 有 $c,C>0$ 只依赖 $N,J$。若 $p,\delta,\tau\ge0$ 且
$$
                       p+\delta+\tau^3\le c\Delta,                   \tag{1}
$$
则对几乎每份 $(r,B)$，
$$
  \boxed{\qquad
       \lim_{L\to\infty}\frac1{|\Lambda_L|}
               \sum_{i\in\Lambda_L}M_i(\theta,u)
                          \ge C\Delta m_\alpha .
       \qquad}                                                      \tag{2}
$$
$\Lambda_L$ 为以零为中心的增长立方体。特别在原记录 $r$ 上，正边界盒平均开始有序的临界逆温几乎处处恰为 $\alpha$，临界点本身无序。若增大逆温，即使同时删掉所有 $r_i\le c'\Delta^{1/3}$ 的点、作小的统一减法、再独立删点，仍有定量的正磁化。

## 一　条件正边界读数

先允许任意原磁化方向 $v$。有
$$
                  \mathbb E_{\nu_\alpha^v}M_0(\alpha,r)
                                      =m_\alpha |v_X| .              \tag{3}
$$
给定其余各轴 $u_i^\perp$，即给定 $r_i$，纵向符号的 DLR 规格只用 $r$ 和外部符号。正负极限夹住所有条件均值，故左侧至少为右侧。上界见[典型记录涨落](fluctuation.md#五固定单轴绝对值及相图含义)的向量指数矩方法。具体地，以 $A$ 表示盒内按真实外振幅、全正外符号计算的 $r_i\sigma_i$ 均值的空间平均，以 $D$ 表示原横向向量的空间平均。固定横向全部自旋，将盒外符号换正的条件密度比至多为 $\exp(C|\partial\Lambda|)$。对任意单位向量 $d$，在正边界符号测度中用 Jensen 后还原真实外符号，再用 DLR 去掉边界，得
$$
 \mathbb E e^{q|\Lambda|d\cdot(A,D)}
    \le e^{C'|\partial\Lambda|}\, Z_{\Lambda,\alpha}(q)/Z_{\Lambda,\alpha}(0),
$$
其中 $Z$ 为自由盒均匀场配分，$q>0$。利用压强右导数 $m_\alpha$，在可数稠密方向上得 $\limsup |(A,D)|\le m_\alpha$ 几乎处处。由 $D\to m_\alpha v_\perp$，$\limsup A\le m_\alpha |v_X|$。又 $A$ 支配盒内全格正极限的均值，取期望即得 (3)。

对任何平稳遍历的有界非负振幅环境，同一盒的正边界平均几乎处处趋于 $\mathbb E M_0$。下界用全格正极限与遍历定理。上界对距边界大于 $l$ 的点用该点半径 $l$ 的正边界上界，再令 $l\to\infty$。
这里外振幅用真实值或统一最大值都行。后一极限也相同，因为任意增大盒的局部极限满足原规格，且支配最大 Gibbs 态。均值的期望结论由有界收敛得到。

## 二　单点响应在小振幅处至少消失一次

在有限盒 $\Lambda$，逆温固定为 $\alpha$，外部振幅固定为一，外符号全正。内部暂用非负振幅 $z$，允许大于一但有统一上界 $D_0$。写
$$
     F(z)=\frac1{|\Lambda|}\sum_{j\in\Lambda} z_j
                    \langle\sigma_j\rangle_z,\qquad
     D_i(z)=\partial_{z_i} F(z)
$$
及符号配分 $Z(z)$。当只动第 $i$ 点时，
$$
        Z(z)^2 D_i(z)\ \text{是关于 $z_i$ 的非负系数奇幂级数}.       \tag{4}
$$
事实上对显式振幅的导数，乘配分平方后是两个普通符号和的乘积，展开边、场指数的系数非负。其余各项为非负单项式乘一个符号单项式协方差。协方差乘 $Z^2$ 后，取双副本，在两份符号和、差变量中展开两次观测差和两份相互作用之和，系数均非负。对独立均匀的双份符号积分，和与差的任意混合单项式均值均非负，因有一个变量必为零，剩下奇次项消失。这是符号 Griffiths 证明在未归一化量上的使用。最后改变 $z_i$ 的符号并同时换掉 $\sigma_i$ 的符号，$Z,F$ 均不变，因此 (4) 只有奇幂。

单点改动时至多六条边变化，故两份 $Z^2$ 的比值至多为只依赖 $D_0,J$ 的 $K$。从而保持其它振幅不变时，
$$
           0\le D_i(x)\le K(x/y) D_i(y),
                    \qquad 0\le x\le y\le D_0,\ y>0 .              \tag{5}
$$
这里不需要归一化的导数本身单调。

## 三　插值

写 $\epsilon=\sqrt{\theta/\alpha}-1$，在 $J$ 上它与 $\Delta$ 双向可比。令 $0<\phi\le1/8$。沿 $0\le s\le1$ 取
$$
             z_i(s)=(1-s)(r_i+\phi)+s(1+\epsilon) u_i .
$$
以下期望含 $r,B$ 两者，$D_i$ 均在 $z(s)$ 处计算。令 $W_i=\mathbb E[r_i D_i]$，有
$$
 \mathbb E D_i\le K_1 W_i,\quad
 \mathbb E[B_i r_i D_i]\le K_1 p W_i,\quad
 \mathbb E[\mathbf1_{r_i\le\tau}r_iD_i]
                           \le K_1(\tau^3+\phi\tau^2)W_i .          \tag{6}
$$
这些常数与 $s,\Lambda$ 无关。先将 $p,\delta,\tau$ 均限制为至多 $1/8$。固定其它点的原振幅及删点标记，$r_i$ 的条件律相对球面绝对坐标先验的密度在 $e^{\pm12\sup J}$ 之间。先按原自旋的单点 DLR 得到这个界，再对其余信息取条件期望即可。故近零有一致有界的密度（$N\ge3$），且 $r_i\ge3/4,\ B_i=0$ 的条件概率至少为固定 $b>0$。

当 $r_i\le1/2$ 时，$z_i(s)$ 不超过上述好事件中的任一个值，且后者至少为 $5/8$。因此由 (5)，$D_i$ 不超过好事件上条件平均导数的 $C(r_i+\phi)$ 倍。对 $r_i\le\tau$ 乘 $r_i$ 再积分即给第三式。对 $r_i\le1/2$ 直接积分，余下用 $D_i\le2r_iD_i$，给第一式。第二式先固定全部 $r$ 与其它删点，$B_i=1$ 只降低本点振幅，由 (5) 及 $p\le1/8$ 即得。第三式的三次幂中，除了小振幅区间的长度及显式 $r_i$，还用到了 (4) 在零点消失。

沿插值求导，因
$$
   \dot z_i \ge \epsilon r_i-\phi-
      (1+\epsilon)(\delta+B_i r_i+\mathbf1_{r_i\le\tau}r_i),
$$
故
$$
     \frac d{ds}\mathbb E F(z(s))\ge
           [\epsilon-K_2(\phi+\delta+p+\tau^3)]\sum_i W_i .          \tag{7}
$$
这只在有限盒求导，用到的自旋和参数都有界。取 $\phi=c_0\Delta$，再将 (1) 中的常数选小，使右侧非负。

## 四　整体转动与极限

将原态朝 $X$ 方向转动 $\phi$，新振幅逐点满足 $r_i^\phi\le r_i+\phi$。由 (4) 及 (7)，
$$
       \mathbb E F((1+\epsilon)u)
                  \ge\mathbb E F(r+\phi)\ge\mathbb E F(r^\phi).
$$
右端由 (3) 趋于 $m_\alpha\sin\phi$。左端内部边已为 $\theta u_i u_j$，外边界相当于在 $\theta$ 用 $1/(1+\epsilon)$ 的外振幅，可再提高到一。
除以 $1+\epsilon$ 再取盒极限，得到
$$
        \mathbb E M_0(\theta,u)\ge
                        \sqrt{\alpha/\theta}\,m_\alpha\sin\phi .
$$
原振幅与独立删点的联合律平稳遍历，故得 (2)。在 $\alpha$ 时未删改的原记录由 (3) 给零，向左由符号单调性仍为零。取可数稠密的 $\theta$ 再用单调性，即得同一份记录几乎处处的临界点。

## 五　真实变温还要比较的量

若 $r'$ 来自 $\theta$ 下某个平移遍历态，并存在某个耦合使几乎处处全格 $r'_i\ge u_i$，则
$$
                 m_\theta\ge C\Delta m_\alpha .
$$
确实两边用正边界的逐点单调性、遍历平均和 (3) 即可，不要求整个耦合平移不变。还可只要求
$$
         \liminf_{L\to\infty}\frac1{|\Lambda_L|}
              \sum_{i\in\Lambda_L}(u_i-r'_i)_+=0                   \tag{8}
$$
以正概率成立。为见此，取外振幅一的正边界，在 $\theta$ 对 $q\sum r'_i\sigma_i$ 取条件指数矩。把盒内 $r'$ 改成 $\max(r',u)$，两份指数矩的对数差至多为
$(12\theta+q)\sum_i(u_i-r'_i)_+$，逐边计算分子、分母即可。改后用 Jensen 与正边界单调性，下界为 $q$ 乘 $u$ 的盒内正边界磁化总和。改前用第一节去边界的估计、Markov 和 Borel–Cantelli，其每点对数上极限至多 $p_\theta(q)-p_\theta(0)$。在 (8) 的子列上比较，再取有理 $q\downarrow0$ 即证。

更弱地，(8) 只需沿某一列盒存在有限盒耦合，以不消失的概率使平均缺额趋零。因为两侧的好事件在各自边缘下概率趋一。以上没有从单点振幅分布或删点密度推断耦合存在，特别是 (1) 的独立删点不能任意替换为同密度的相关坏点。