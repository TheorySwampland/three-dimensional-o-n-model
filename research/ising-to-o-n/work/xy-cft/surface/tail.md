# 开迹的高次尾界只需分离矩和一次短边

**研究推导，待复核。** 写 $1<q<2$，$K$ 是三维空间中的固定紧盒。使用有限正测度 $\nu_-\le\nu_+$，无须归一，及非负随机测度 $M$，支于 $K$。以下界适用于网格上的量，所有 $\limsup_*$ 指固定的迭代上极限。记 $A=\limsup_*\nu_-(1)$。假设有 $B>0$ 使

$$
 \begin{aligned}
    \limsup_*\nu_+(1)&\le C B,\\
    \limsup_*\int\!\!
       \iint_{|x-y|\le\epsilon}dM(x)dM(y)\,d\nu_+
                &\le C B\epsilon^{3-q},\qquad 0<\epsilon<1.
 \end{aligned}                                                       \tag{1}
$$

另要求在 $n$ 点互距至少 $\epsilon$ 的区域内，$\limsup_*\int M^{\otimes n}\,d\nu_+$ 的总质量至多为以下密度在该区域的积分，

$$
           C_n B\sum_{\pi,\tau}
             \prod_{ij\in\pi} g(x_i,x_j)
             \prod_{ij\in\tau}g(x_i,x_j),
          \qquad g(x,y)=1+|x-y|^{-q},                               \tag{2}
$$

其中 $\pi,\tau$ 各为任意部分配对。只需经无限多阶的 $n$ 成立，可随 $n$ 更换 $C_n$。则对

$$
       2<p<p_*(q),\qquad
       p_*(q)=
       \begin{cases}
          \infty,&q\le3/2,\\
          2q/(2q-3),&3/2<q<2
       \end{cases}
$$

有

$$
       \boxed{\qquad
          \limsup_*\int M(K)\,d\nu_-
             \le C_p\, A^{1-1/p}B^{1/p}.
              \qquad}                                               \tag{3}
$$

特别，若 $A\lesssim r^q$ 且 $B\lesssim r^{-q}$，可取 $p$ 使右边为 $o(r)$。因为 $2q/(q-1)<p_*(q)$，恰用到 $q<2$。这个严格改进容许从带号测度传递一次空间导数。

## 只对分开的高阶矩付费

记 $Y=M(K)$。在 $Y>0$ 时独立按 $M/Y$ 抽 $n$ 个位置。两种情形中至少有一件成立。

1. 有一对距离不超过 $\epsilon$ 的概率至少 $1/2$，则 $\iint_{|x-y|\le\epsilon}dM(x)dM(y)\ge Y^2/(n(n-1))$。
2. 全部位置互距至少 $\epsilon$ 的概率至少 $1/2$，则互离部分的 $M^{\otimes n}$ 质量至少 $Y^n/2$。

给 $\gamma>\max(0,q-3/2)$，则 (2) 的积分至多 $C_{n,\gamma}B\,\epsilon^{-n\gamma}$。确实对两种配对使用 Cauchy，每一份平方的短边积分至多 $C_\gamma\epsilon^{-2\gamma}$，而边数至多 $n/2$。于是对 $L\ge2$，

$$
  \limsup_*\int Y\,\mathbf1_{Y>L}\,d\nu_+
      \le C_{n,\gamma} B
          \left(L^{-1}\epsilon^{3-q}
                     +L^{1-n}\epsilon^{-n\gamma}\right).
$$

取 $\gamma$ 充分接近下限，使 $(p-2)\gamma<3-q$。再取
$$
             (p-2)/(3-q)<b<1/\gamma,\qquad
                      \epsilon=L^{-b},\qquad n(1-b\gamma)>p .
$$
便得到 $C_p B L^{1-p}$ 的一阶尾界。因而
$$
      \limsup_*\int Y\,d\nu_-\le L A+C_p B L^{1-p}.
$$
当 $A>0$ 时取 $L=\max(2,(B/A)^{1/p})$，$A=0$ 时令 $L\to\infty$，得 (3)。这里先固定 $\epsilon,L$ 再取全部上极限，没把 (2) 用到网格中随格距缩小的间距。

## 在两层 XY 上使用

沿用[实色开迹删路](../endpoint/finite.md)。用角度 $\theta=\xi+\delta,\ \theta'=\xi-\delta$，取
$$
       U=\sqrt2\,e^{\mathrm i\xi}\cos\delta,\qquad
       V=\sqrt2\,e^{\mathrm i\xi}\sin\delta,\qquad O=\cos2\delta .
$$
允许 $U,V$ 和其共轭构成的有限点词，以及两层完全相同的任意背景整数荷表，后者只给 $\xi$ 偶荷。可另放指数 $\exp(\sum_i\lambda_i O_i)$。用 $Z_-$ 表这些插入的读数，$Z_+$ 表把所有 $V,\bar V$ 换成 $U,\bar U$，把所有 $\lambda_i$ 换成 $|\lambda_i|$ 后的读数。允许同乘正常数。则在同一份开迹数据上，存在正测度 $\nu_-\le\nu_+$ 和 $0\le m_i\le1$ 满足

$$
 \begin{aligned}
    \nu_\pm(1)&=Z_\pm(1),\\
    |Z_-(O_i)|&\le\int m_i\,d\nu_-,\\
    \int m_{i_1}\cdots m_{i_n}\,d\nu_+
                  &\le Z_+(O_{i_1}\cdots O_{i_n}) .
 \end{aligned}                                                      \tag{4}
$$

的确，在[一步删路](../endpoint/finite.md#一步删路)中，原来固定为第二色的端头与负剂量给出的第二色端头完全相同。每条开迹只需两端同色，全部改成第一色时保留所有许可的图，原有偶荷不改变配对奇偶。该文的 $m_i=1-t_i$ 给一阶带号式。全为第一色时可把 $O_i$ 换成 $m_i+t_iO_i^{\rm rem}$，展开任意多个，余图所有 $O$ 的乘积读数非负，由余下两份物理荷表的 Fourier 展开得到。这给 (4) 最后一行。二阶还可用[一次 Cauchy 的扣除式 (4)](../endpoint/finite.md#一次-cauchy-消去平方短边)，其中的 $-2G^2Z$ 正是去掉平方短边所需的一项。原有的相同偶荷仍只改变余图的整数荷表，不改变任何系数。

若 $b$ 为普通磁腿场单位，$a$ 为格距，可取
$$
           M=\sum_{i:\,ai\in K} a^3 b^2 m_i\,\delta_{ai}.
$$
对 $K$ 上有界的实窗 $f$，记 $Q(f)=\sum_i a^3 b^2 f(ai) O_i$。若上述两条矩条件成立，则由 (4) 和 (3) 得
$$
                \limsup_*|Z_-(Q(f))|
                    \le C_p\|f\|_\infty\, A^{1-1/p} B^{1/p}.
$$

比较[三点抽样的尾界](../endpoint/perturb.md#短对角和一阶尾)，此处把抽样数取到任意固定阶，同时在分离区分别积分两层的部分配对。未要求 $G^2$ 在紧集一致可积。
