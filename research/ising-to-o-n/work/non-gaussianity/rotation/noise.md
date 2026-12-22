# 计数平方中的两个正交项

**研究推导，待复核。** 在[再放大的磁投影](wick.md)的条件下，仍用单一 Yukawa 核及紧支 $q$。在原图按 $tX_f$ 抽到振幅 $a$ 后，独立于给定这些振幅时的物理自旋，再按[双角权](current.md#给定同一份边计数)抽 $n$。置
$$
 \begin{gathered}
         d_0=\theta-q,\quad D=f d_0^2,\quad d=D/p,\quad
         b=2a_0|\nabla q|^2,\quad a_0=1/(4\pi c),\\
   \Xi_t(r)=\frac{N(r)-\mathbb E_n N(r)}{t},\qquad
             U_t=[V_n(\theta)-N(d_0^2)]_n .
 \end{gathered}
$$
$[\,]_n$ 表减去给定 $a$ 时的计数均值，$\mathbb E$ 对原图和计数共同取平均。以下沿先热力学、格距，再送 $t\to\infty$ 的共同聚点取极限。$r,s$ 是实光滑固定表，$k$ 为支在 $\{f>0\}$ 内的实光滑紧支磁窗。

## 两个投影

$\Xi_t$ 趋于协方差为 $2fp\,dx$ 的实白噪声，与原来的中心磁场联合矩分解。计数误差满足
$$
 \boxed{\begin{aligned}
     \lim\mathbb E U_t\Xi_t(r)\Xi_t(s)
         &=-4 G(fr d_0,fs d_0),\\
     \lim\mathbb E U_t\Xi_t(r)x_k
         &=4\int fr d_0\,(q p_k-G*(q k)).
 \end{aligned}}                                                       \tag{1}
$$
特别地，写 $\|v\|_*^2=(v,v)_{G^2}$，则
$$
       \boxed{\qquad
          \liminf\tfrac12\mathbb E U_t^2
                       \ge \|d\|_*^2+2(d,b)_{G^2} .
               \qquad}                                              \tag{2}
$$
左端在同一顺序有一致上界，见[固定场强的平方等式](rate.md#固定场强的平方等式)。

给定 $a$，$N$ 的对数母函数通过源边耦合乘指数给出，即角图相对配分的对数乘二。固定阶累积量中，同一根磁腿上所有计数导数合并。只有一根磁腿的项是 $2t\widehat X_{fr_1\cdots r_j}$，有两根以上时，$t$ 的幂与[条件纵向中心量](../longitudinal/conditional.md#条件累积量的次数限制)的定标抵消，各固定阶均有一致范数。除以 $t^j$ 后，$j=2$ 只剩 $2\int fp r_1r_2$，其余 $j>2$ 均趋零。于是给定 $a$ 的计数矩在固定有限次范数趋于白噪声矩。用给定 $a$ 后的独立性即可与原图磁场同读。

### 两根计数

写 $K_F$ 为在条件图按 $tX_F$ 扭转源边 $\theta$ 时的流方差，记
$$
      H_F=K_F-t\langle X_{F d_0^2}\rangle_{a,F}.
$$
改变 $F$ 时 $\theta,d_0$ 不变，计数表和给定它的平衡方向规则也不变。按[双角的均值 (2)](current.md#给定同一份边计数)和源边微分，
$$
     \mathbb E_n U_t\Xi_t(r)\Xi_t(s)
         =2t^{-2}\partial_z\partial_w H_{f e^{zr+ws}}\big|_{0}.
$$
这是第三累积量，因三个计数读数均已中心化。由[换场及导数](../longitudinal/change.md#结论)，$H_F/t^2$ 的极限和前两阶导数由
$$
    \int Fp(\theta^2-d_0^2)
        -\langle F\theta,(I+G(F-f)/p)^{-1}G F\theta\rangle
$$
给出。其在 $F=f$ 的一次导数为零，二次导数在 $fr,fs$ 方向给 $-2 G(fr d_0,fs d_0)$。这证明首式。

### 一根计数与一枚纵磁窗

同理 $\mathbb E_n U_t\Xi_t(r)=2t^{-1}\partial_z H_{f e^{zr}}|_0$。因此与 $x_k$ 的配对等于下式同 $m_k=\widehat x_k$ 的配对乘二，
$$
    \widehat X_{fr(\theta^2-d_0^2)}
         -2t C_a(h,fr\theta)
         -t^2\operatorname{cum}_a(X_{fr},Y_h,Y_h)
         + t\operatorname{Cov}_a(X_{fr},X_{A-D}),
                  \qquad A=f\theta^2 .
$$
末项为 $o(1)$，按 $S$ 的条件矩可见。第一项给 $\int fr(2\theta q-q^2)p_k$。第二项用[横向响应的投影](../longitudinal/response.md#条件三阶响应)给 $-2\int fr\theta\,G*(q k)$。第三项按[磁二次投影 (4)](wick.md#两个纵向测试)，给
$$
                  -\int fr p_k q^2+2G(kq,fr q).
$$
这里 (4) 只需 $fr$ 支在 $\{f>0\}$ 内。先将 $r$ 限在这里，则得到 (1) 第二式；一般 $r$ 按白噪声范数截断，由 $U_t$ 的二阶界和高次计数矩控制，撤销截断即可。总和乘二正是所需的结果。

## 正交项的范数

两根白噪声对应的中心二次项写成 $1/2$ 乘双重 Wick 积分时，核为
$$
            -\,\frac{d_0(x)d_0(y)G(x-y)}{p(x)p(y)} .
$$
参照测度为 $2fp\,dx$，所以此项平方范数为 $2\|d\|_*^2$。一根白噪声与一枚纵窗对应的项可写作
$$
       \int \Xi(dx)\,\frac{2d_0(x)}{p(x)}
                    X^\circ[(q(x)-q(\cdot))G(x-\cdot)] .
$$
用的是[磁能量读数](energy.md#磁线性投影的记法)。括号内的势可以用支在 $\{f>0\}$ 内的磁窗生成，因为在 $f(x)>0$ 时它的 $L$ 像作为分布支在 $\{x\}\cup\operatorname{supp}q$ 内，取紧支平滑逼近即可。其能量为
$$
       a_0\int |\nabla q(y)|^2G(x-y)^2\,dy
                  =\tfrac12\int b(y)G(x-y)^2\,dy .
$$
确实展开能量，含有 $G$ 的导数和杀死项的部分按 $L G_x=\delta_x$ 积分分部为零，因乘子为 $(q(x)-q(y))^2$。也可先挖去半径 $\epsilon$ 的小球，内边界项为 $O(\epsilon)$，无穷远边界趋零。故这一项平方范数为 $4(d,b)_{G^2}$。两项正交。所有投影可先用有限个乘积窗取二次型的不等式，再按上述有限范数作逼近，不需要假定 $U_t^2$ 在分布极限无质量损失。即得 (2)。
