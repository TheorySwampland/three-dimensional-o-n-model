# 低剂量盒上的同阶加权高斯原函数

**研究推导，待复核。** 对[自然尺度盒数](../exit/chamber.md)的低精度终点，有一项不损失积分指数的改进。它允许把[减去响应后的二阶余差](absorb.md)直接送过原函数。这里 $m$ 表自然盒数，和粗探针半径无关。

## 条件及结论

设 $\gamma$ 是 $\mathbb R^n$ 上的标准高斯，$\mu=f\gamma$，$f$ 光滑正，$\nabla\log f=g$。取 $m\ge1$，假设对每个固定 $A$ 有
$$
    \boxed{\qquad
      \int (f^A+f^{-A})\,d\gamma+\int e^{A|g|^2}\,d\mu
                                               \le e^{C_A m}.
    \qquad}                                                        \tag{1}
$$
实际只需其中充分大的固定 $A$。令 $\mathcal L=\Delta-y\cdot\nabla$ 是作用于系数的 Ornstein–Uhlenbeck 生成元，$d_\gamma^*=\sum_i\iota_i(y_i-\partial_i)$ 为普通高斯下的外微分伴随。对次数 $j\ge1$ 置
$$
                  K_j=d_\gamma^*(j-\mathcal L)^{-1}.
$$
对任意固定的 $j$ 有
$$
 \boxed{\qquad
   \omega=d K_j\omega+K_{j+1}d\omega,\qquad
           \|K_j\omega\|_{L^2(\mu)}\le C_j e^{C_jm}\|\omega\|_{L^2(\mu)} .
   \qquad}                                                        \tag{2}
$$
系数按正交外积基的平方和计。常数与总维数无关。第一式在分布意义下成立，只需 $\omega,d\omega$ 都二阶可积。对多项式增长类也可直接用[高斯旋转](../exit/chamber.md#高斯旋转不损失坐标数)的普通光滑表达。

在 $Y=X+Z$ 的报告律中，$g(Y)=\mathbb E[X\mid Y]$；$X$ 在此已经含实际振幅。在[低剂量盒](../exit/chamber.md#自然尺度盒数)中，(1) 的前两项由该文给出。最后一项可由放大精度的密度矩直接推出。在 $Y$ 之外加读 $V=\sqrt b X+\xi$，$\xi$ 为独立标准高斯，联合密度对 $\gamma\otimes\gamma$ 的二阶矩就是精度乘 $1+b$ 后的二阶矩。给定 $Y$ 后，$V$ 的条件密度相对 $\gamma$ 记为 $h_Y$。对标准高斯的相对熵至少是条件均值平方的一半，故
$$
      \tfrac b2 |g(Y)|^2
          \le \int h_Y\log h_Y\,d\gamma
          \le \log\int h_Y^2\,d\gamma .
$$
第二式由 Jensen。取 $b=4A$，于是
$$
       \int e^{A|g|^2}d\mu
         \le\int f(Y)\|h_Y\|_2\,d\gamma(Y)
         \le\| f(Y)h_Y(V)\|_{L^2(\gamma\otimes\gamma)}
         \le e^{C_A m}.
$$
这里只用了同一报告设计放大一个固定的精度常数。该论证也适用于分组精度的版本。

## 把对数密度梯度放在能量内

对任意光滑紧支的向量值 $u$，有
$$
          \int |g|^2 |u|^2\,d\mu
            \le \sigma\int|\nabla u|^2\,d\mu+
                               C_\sigma m\int |u|^2\,d\mu           \tag{3}
$$
其中 $\sigma>0$ 可任意小。设 $\|u\|_{L^2(\mu)}=1$，左侧记为 $I$。用熵变分公式、(1) 以及标准高斯对数 Sobolev 不等式，
$$
 \begin{aligned}
       A I&\le \operatorname{Ent}_\mu(|u|^2)+C_A m \\
           &\le \operatorname{Ent}_\gamma(f |u|^2)
                     +\int |u|^2|\log f|\,d\mu+C_A m,\\
       \int |u|^2|\log f|\,d\mu
           &\le \tfrac12\operatorname{Ent}_\mu(|u|^2)+C m,\\
       \operatorname{Ent}_\gamma(f |u|^2)
           &\le 2\int|\nabla(\sqrt f\,u)|^2\,d\gamma
            \le 4\int|\nabla u|^2\,d\mu+I .
 \end{aligned}
$$
第二行第一项的负对数密度不可直接删去，第三行由 (1) 的正负矩控制。合并后取充分大的 $A$ 即得 (3)。向量值情形仅需对模使用标量不等式，因为 $|\nabla|u||\le|\nabla u|$。由截断 (3) 延拓到有有限一阶能量的函数。

## 热流和逆算子

令 $P_s=e^{s\mathcal L}$。先取紧支光滑输入 $\omega$，按系数求导并用 (3)，
$$
 \begin{aligned}
     \tfrac12 \frac d{ds}\|P_s\omega\|_{L^2(\mu)}^2
       &=-\|\nabla P_s\omega\|_{L^2(\mu)}^2
            -\int\langle P_s\omega,g\cdot\nabla P_s\omega\rangle\,d\mu\\
       &\le -\tfrac12\|\nabla P_s\omega\|_{L^2(\mu)}^2+
                                          C m\|P_s\omega\|_{L^2(\mu)}^2 .
 \end{aligned}
$$
因此 $0\le s\le1$ 时范数至多付 $e^{Cm}$。$s\ge1$ 时转入普通高斯，使用超收缩，
$$
   \|P_s\omega\|_{L^2(\mu)}
      \le e^{C m}\|P_s\omega\|_{L^4(\gamma)}
      \le e^{C m}\|\omega\|_{L^{3/2}(\gamma)}
      \le e^{C' m}\|\omega\|_{L^2(\mu)} .
$$
确实 $e^{-2}\le (3/2-1)/(4-1)$，向量模被纯量热流上盖。两端的换测度用 (1)。因此
$$
            U=(j-\mathcal L)^{-1}\omega
                          =\int_0^\infty e^{-js}P_s\omega\,ds
$$
有 $\|U\|_{L^2(\mu)}\le e^{C m}\|\omega\|_{L^2(\mu)}$。再以 $U$ 测 $(j-\mathcal L)U=\omega$，和上面的分部积分相同，得
$$
          \|\nabla U\|_{L^2(\mu)}^2+
             \|\,|g|U\|_{L^2(\mu)}^2
                       \le e^{C' m}\|\omega\|_{L^2(\mu)}^2 .          \tag{4}
$$
紧支光滑输入时各阶导数由热流公式即可在紧集上一致控制，$(1)$ 还给出多项式尾的可积性，因而以上分部积分均可先在大球截断。

在 $j$ 形式上有 $d d_\gamma^*+d_\gamma^*d=j-\mathcal L$，由 $\partial_i y_k-y_k\partial_i=\delta_{ik}$ 和外乘、内乘的反对易关系直接展开。因此
$$
  \sqrt f\,d_\gamma^*U=d_\gamma^*(\sqrt f\,U)+\tfrac12\iota_g(\sqrt f\,U),
       \qquad
  \|d_\gamma^*V\|_{L^2(\gamma)}^2
            \le \|\nabla V\|_{L^2(\gamma)}^2+j\|V\|_{L^2(\gamma)}^2 .
$$
对 $V=\sqrt f\,U$ 用 (4)，即得 (2) 的范数界。第一式同伦恒等式由 $d(j-\mathcal L)=(j+1-\mathcal L)d$ 得到。在热流中换元 $e^{-s}=\cos\theta$，对附加高斯分部积分可见 $K_j$ 正是[低精度高斯旋转](../exit/chamber.md#高斯旋转不损失坐标数)的算子。因此可以同时使用该文变指数的估计和 (2)。最后以紧支光滑输入在图范数中逼近，或直接对多项式增长类用同一公式。

## 在吸收中的费用

若 $D$ 是原短表距离，$m\le C_0\log\log(1/D)$，则 (2) 的总代价为 $\log(1/D)$ 的固定幂。这一版本的误差项可在二阶直接用 $D_*$ 乘对数的任意负幂，不需要把 $D_*$ 改为 $D_*^{1-\delta}$。若还需以有限枚固定磁窗乘子检验输出，可先用 (2) 再用高阶界截尾，见[对数幂损失](logarithm.md#一个实变量)。这里仍未把原函数的代价从自然盒数的指数减为其多项式。
