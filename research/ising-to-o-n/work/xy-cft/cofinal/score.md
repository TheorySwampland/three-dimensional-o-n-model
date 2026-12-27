# 正距互信息的一阶向量由同一物理网决定

**研究推导，待复核。** 令 $\mathcal A,\mathcal B$ 是[严格类空分离的两端](experiment.md)，真空为 $\Omega$。本页只需两件事。其一，实际互信息 $I$ 是有限矩阵试验的上确界，且等于正规联合态对真空边缘乘积的相对熵。其二，任一有限试验的联合态由 $K$ 倍某产品态上盖，$K$ 有统一选取。可用[实时间留白的上盖 (5)](first.md#正离物理片给出统一产品上盖)。允许一侧为完整外部，另一侧有界并有正距。下文不要求物理空间等于磁空间。

## 同一线性读数

一份试验由到两侧代数的保幺完全正映射的乘积 $\Phi$ 给出。记输出联合矩阵态为 $f$，边缘乘积 $g=f_A\otimes f_B$，有
$$
     H_f=\log f-\log g,\qquad I_f=D(f\Vert g),\qquad
                           \delta=I-I_f\ge0 .
$$
对数在支撑上取，补角取零。取这份试验的任一 Stinespring 等距 $V:\mathcal K\to\mathcal L$，在 $\mathcal L$ 上把输入矩阵写成 $Z$，所以 $\Phi(Z)=V^* ZV$。则有一根**不依赖试验**的物理向量 $G\perp\Omega$，使
$$
 \boxed{\quad
   \|(H_f-I_f)V\Omega-VG\|^2
          \le C\delta\,[1+\log K+\log_+(1/\delta)]
                     \qquad(0\le\delta\le1).
       \quad}                                                       \tag{1}
$$
$\delta=0$ 时右侧按零读取。特别压回来的 $\Phi(H_f-I_f)\Omega$ 强趋于 $G$，$\|G\|\le C(1+\log K)$。允许趋近上确界的试验没有嵌套关系。若在式中把 $\delta$ 放开到一般非负值，平方根右边另加 $C\delta$ 仍成立。

## 真实边缘乘积的相对谱

写 $p_\lambda,q_\mu$ 为 $f,g$ 的正本征值的谱投影。对
$$
      \mathbb P(\lambda,\mu)=\lambda\operatorname{Tr}p_\lambda q_\mu,
                  \qquad L=\log(\lambda/\mu),
$$
有
$$
         \mathbb P(L<-u)\le e^{-u},\qquad
         \mathbb P(L>\log K+u)\le C e^{-u/3}\qquad(u>0).
                                                                    \tag{2}
$$
联合支撑在边缘乘积支撑内，故总质量为一。第一式用 $E e^{-L}\le1$。证明第二式时不可直接把产品上盖 $f\le K a\otimes b$ 中的 $a,b$ 换成真实边缘。

对 $t>0$ 令
$$
       X_A=f_A^{1/2}(f_A+e^{-t}a)^{-1/2},\qquad
       X_B=f_B^{1/2}(f_B+e^{-t}b)^{-1/2},\qquad X=X_A\otimes X_B .
$$
在核上逆根取零。两者均为收缩且 $X_A a X_A^*\le e^t f_A$，另一端同理。用 $Y=(f_A+e^{-t}a)^{1/2}$ 及 $X_A Y=f_A^{1/2}$，
$$
        \|(1-X_A) f_A^{1/2}\|_2^2
           \le\|Y-f_A^{1/2}\|_2^2\le e^{-t}.
$$
末式由平方根单调性及展开平方成立。故
$$
          \|(1-X) f^{1/2}\|_2\le2e^{-t/2},\qquad
                     X f X^*\le K e^{2t}g .
$$
对 $L>v$ 的项，把 $q_\mu p_\lambda$ 拆成中间插 $1-X$ 及插 $X$ 的两份。第一份的平方和乘 $\lambda$ 至多 $4e^{-t}$。第二份用
$$
 \begin{aligned}
   \sum_{\lambda,\mu:\ \mu<e^{-v}\lambda}
          \lambda\|q_\mu Xp_\lambda\|_2^2
       &\le e^{-v}\sum_{\lambda}\lambda^2
                                       \|g^{-1/2}X p_\lambda\|_2^2\\
       &\le e^{-v} K e^{2t}\sum_\lambda\lambda\operatorname{Tr} p_\lambda .
 \end{aligned}
$$
最后只用 $\|g^{-1/2}X f^{1/2}\|^2\le K e^{2t}$。取 $v=\log K+u,\ t=u/3$ 得 (2)。两张谱表无须对易。

## 同一份预解读数

取 $t\in\mathbb R,\ u=e^t$，用[相对熵二次式 (3)](../action/information.md#相对熵二次式)记物理上确界 $Q_u$，有限输出的上确界为 $Q_u^f$。在输出上取
$$
                Z_u=\sum_{\lambda,\mu}
                         \frac{\lambda}{\lambda+u\mu}\,p_\lambda q_\mu .
$$
这解 $f Z_u+u Z_u g=f$，故取到上确界。物理侧在两槽实 Hilbert 空间取闭包
$$
  \mathcal T_u
    =\overline{\{(A^*\Omega,\sqrt u A\Omega_{\otimes}):
                                A\in\mathcal A\odot\mathcal B\}} .
$$
第一槽对 $A$ 用物理乘积表示，第二槽用两份独立真空 $\Omega_\otimes$。令 $R_t$ 为 $(\Omega,0)$ 正交投到 $\mathcal T_u$ 后的第一槽。两槽图在参数改变时只乘一张有界可逆的对角阵，故投影范数连续。例如在固定的原图上用该阵的平方作压缩，此压缩正且局部一致可逆，解最小平方即可。投影向量的平方范数就是 $Q_u$，由有界强星稠密性可只用上述代数张量。

将输出的 $Z_u$ 经 $\Phi$ 输入这份极值式。两槽均用完全正 Schwarz。第一槽所丢平方正好是
$\|(1-VV^*)Z_u^* V\Omega\|^2$，另一槽也丢非负量，因为乘积映射在两份独立真空上给出 $g$。同时 $\|\Phi(Z_u)^*\Omega-R_t\|^2$ 由物理图内离极值的误差上盖，故
$$
          \|Z_u^*V\Omega-V R_t\|^2\le Q_u-Q_u^f,
       \qquad
          \int_{\mathbb R}\|Z_{e^t}^*V\Omega-VR_t\|^2\,dt\le\delta .
                                                                    \tag{3}
$$
同一个 $\Phi(Z_u)$ 在两种表示中分别运算。此处的上界是**完整等距像**上的差，因而也排除了独立辅助中可能残留的一阶量。

## 积分和两端

令 $l(t)=(1+e^t)^{-1}$。在向量 $V\Omega$ 上，$q_\mu p_\lambda V\Omega$ 两两正交，平方范数正好是 (2) 的联合权。于是
$$
 \begin{aligned}
   H_f V\Omega&=\int_{\mathbb R}
                        (Z_{e^t}^*-l(t)) V\Omega\,dt,\\
   \|(Z_{e^t}^*-l(t)) V\Omega\|^2
                     &= E|l(t-L)-l(t)|^2 .
 \end{aligned}
$$
第一式逐项用 $\int[l(t-L)-l(t)]dt=L$。当 $|t|>\log K$ 时，第二式由 (2) 上盖为 $C\exp[-c(|t|-\log K)]$。正侧在 $L=(t+\log K)/2$ 分开估计，负侧在 $L=t/2$ 分开。由 (3) 或者在每个 $t$ 用[上确界的点态取等 (2)](transfer.md#大参数的一阶变分)，同一指数上盖适用于 $\|R_t-l(t)\Omega\|^2$。例如取 $\delta$ 可和的一列试验，(3) 给几乎处处的结论，再用连续性。

因此可在物理空间定义
$$
             G=\int_{\mathbb R}[R_t-l(t)\Omega]\,dt-I\Omega .
$$
因 $\langle\Omega,R_t\rangle=Q_u$ 而 $G\perp\Omega$。这里投影先给实部，虚部为零可在工作空间用 $A\mapsto iA$ 的驻点式，或用 (3) 和输出上 $\langle V\Omega,Z_u^* V\Omega\rangle=Q_u^f$ 取极限。取 $T=C_0[1+\log K+\log_+(1/\delta)]$，在 $[-T,T]$ 用 (3) 及 Cauchy，外部用两份指数尾。取足够大的 $C_0$，遂得 (1)。

## 跨场的强收敛

在[跨聚点的共同等距](family.md#一个共同的嵌入)下，取[严格类空的有限片](experiment.md#试验和结论)中任意分组为两端，则
$$
                               [G_i]=JG.                             \tag{4}
$$
先在极限场上选 $\delta$ 任意小的固定阶数试验，在各层作其有限表强实现。两端的单项均可强星实现，乘积在真空上也可强实现，故矩阵态收敛。由[分组的互信息极限 (2)](experiment.md#试验和结论)，这些试验离各层上确界的误差趋于 $\delta$。两端各可有若干不共面的片。统一留白及有界外框给出[同一产品上盖常数 (5)](first.md#正离物理片给出统一产品上盖)。

固定阶数时，先把联合及两边缘的对数在小正数 $\eta$ 处截断，三项均由连续函数演算传递。去掉截断时，压回真空的平方误差由完全正 Schwarz 至多付每槽维数乘 $\sup_{0\le x<\eta}x\log^2(x/\eta)$，趋于零。因此各固定有限输出的一阶向量压回后确实强收敛。再在 (1) 令 $\delta\downarrow0$，得 (4)。同样证明适用于一端为整外部、另一端为紧内正离有界片的[曲边极限](arc.md#结论)，用[精确对偶](exact.md)及开集强实现。整体运动同时搬动 $G$，由两槽图或 (1) 即可看出。

## 一阶响应和空间平均

令 $A\in(\mathcal A\vee\mathcal B)'$ 为收缩，$|\epsilon|<1/4$ 为实数，置 $\Omega_\epsilon=(1+\epsilon A)\Omega/\|(1+\epsilon A)\Omega\|$。对这一扰动下的有限试验互信息上确界，有
$$
          I(\Omega_\epsilon)-I(\Omega)
              =2\epsilon\operatorname{Re}\langle G,A\Omega\rangle
                  +O\big(\epsilon^2[1+\log(K/|\epsilon|)]\big).
                                                                    \tag{5}
$$
任一份输出在新态下由原联合态的四倍支配，因为 $A$ 与两端对易。故[端点一阶律 (1)](first.md#一份共同纯化中的梯度)适用于 $V\Omega,V\Omega_\epsilon$，误差一致。对原先损失为 $\delta$ 的输出，减去右侧线性项后，可能的增加至多
$$
   -\delta+C|\epsilon|
       \big(\delta+\sqrt{\delta[1+\log K+\log_+(1/\delta)]}\big)
            +C\epsilon^2[1+\log(K/|\epsilon|)] .
$$
对充分小 $|\epsilon|$ 将 $C|\epsilon|\delta$ 吸收。其余项在 $\delta\ge\epsilon^2$ 时配方，在较小值时用 $\delta\log(1/\delta)$ 的小量上盖，得同样数量级。其余固定范围的 $|\epsilon|$ 可用统一常数。反向取 $\delta\to0$ 即可。故这里得到实际导数，而非仅在一组预选测量上的导数。

对同一个平移不变真空，将这份试验整体平移到 $x$，一阶向量就是 $U(0,x)G$。对任意给定向量 $\xi$，
$$
        \lim_{L\to\infty}\frac1{|Q_L|}
              \int_{Q_L}\operatorname{Re}
                     \langle U(0,x)G,\xi\rangle\,dx=0,               \tag{6}
$$
因[空间平移不变量仅有真空](../modular/reset.md#真空生成的部分)及 $G\perp\Omega$。这一消去也适用于固定有限组有号读数。它需要同一根扰动向量。把两份不同的共形不动磁场在各个平移试验上的变化表示成这样的共同向量，或取得允许向量范数随窗口增长的相对余项，是不同的问题。
