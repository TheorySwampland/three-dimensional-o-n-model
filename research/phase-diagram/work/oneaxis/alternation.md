# 远距相关要求低谱交叉项反复换号

**研究推导，待复核。** 用[波方程](wave.md#向量场的波方程)同时消去多个低谱值。可以只消去两个测试的交叉谱质量变号处。这样得到的下界只数不同谱值，在一个重特征空间中先汇总有符号的交叉项。

## 有限图结论

沿用[端支撑波估计](wave.md)的标量算子 $P$、层距 $L$ 和混合律或任一单一真实图律。也允许把图按距指定集合的格点距离分层，只要求各层间的 Hessian 块仅连相邻层且范数一致有界。令光滑测试 $F,G$ 已减去各自均值，梯度只支撑在两端，记
$$
       k=(F,G)>0,\quad W=\|F\|\|G\|,\quad
       J=\|\nabla F\|_2\|\nabla G\|_2 .
$$
取 $0<d\le1$，$Ld\ge C_0$。在 $0<\lambda\le d^2$ 内按递增次序，列出所有
$$
      K_\lambda=(F,\mathbf1_{\{P=\lambda\}}G)\ne0
$$
的不同特征值 $\lambda_1,\ldots,\lambda_n$。本页的下标只对这份列表计数。令 $\sigma_i=\operatorname{sgn}K_{\lambda_i}$，在表前添 $\sigma_0=-1$。置
$$
   I_d=\{1\le i\le n:\sigma_i\ne\sigma_{i-1}\},\qquad
   B(d)=\sum_{i\in I_d}\log\frac{C d^2}{\lambda_i},\qquad
   W_d=\|\mathbf1_{\{P>d^2\}}F\|\,\|\mathbf1_{\{P>d^2\}}G\| .
$$
则有如下二选一，常数 $a,a_0>0$ 只依赖于最近邻块的范数上界，
$$
 \boxed{\qquad
        |I_d|\ge a Ld
       \quad\text{或}\quad
        k\le e^{B(d)}\big(C W_d e^{-a Ld}
                        +C L^2 J e^{-a_0 L}\big).
         \qquad}                                                    \tag{1}
$$
若某谱值有多重数，$K_\lambda$ 取该重空间的整个投影，不随本征基的选择改变。反射对称下若 $G$ 为 $F$ 的反射，$K_\lambda$ 是偶、奇两分量在该特征空间中投影模方之差。对同一谱值不会重复计算两种符号。

## 构造

由[波传播 (2)](wave.md#向量场的波方程)和两次积分，对 $|r|\le bL$ 有
$$
       |(F,\cos(r\sqrt P)G)-k|\le C L^2 J e^{-a_0 L}.
$$
对 $i\in I_d$ 置
$$
       R_i(z)=\frac{\cos(\sqrt z/d)-\cos(\sqrt{\lambda_i}/d)}
                          {1-\cos(\sqrt{\lambda_i}/d)} .
$$
它在 $z=0$ 为一，在 $[0,d^2]$ 内仅于 $\lambda_i$ 从正变负。作为 $\sqrt z$ 的函数，它是支撑于 $[-1/d,1/d]$ 的实偶符号测度的 Fourier 变换，测度总变差至多 $C d^2/\lambda_i$，由 $1-\cos u\ge c u^2$ 于 $0\le u\le1$ 即得。

设 $|I_d|\le b Ld/2$，否则已得第一分支。取 $m=\lfloor b Ld/16\rfloor$，$C_0$ 充分大，定义
$$
      \Psi(z)=
       \left(\frac{\sin(4\sqrt z/d)}{4\sqrt z/d}\right)^{2m}
                         \prod_{i\in I_d}R_i(z).
$$
正弦因子是 $2m$ 个支在 $[-4/d,4/d]$ 的均匀概率的卷积所给的变换。整个函数因此对应总质量为一、总变差至多 $e^{B(d)}$、支撑在 $[-bL,bL]$ 内的实偶符号测度。于是
$$
         |(F,\Psi(P)G)-k|\le C L^2 J e^{B(d)-a_0 L}.               \tag{2}
$$
在 $0<z\le d^2$，有 $\Psi(z)K_z\le0$。事实上在选作零点的位置恰好为零，其它非零质量对应位置的乘积符号始终与质量符号相反，正弦因子非负。在 $z>d^2$，有
$|\Psi(z)|\le4^{-2m} e^{B(d)}$。用这两条上界估计 (2) 中的内积，得到 (1)。

## 原立方体

在[固定中心异常的原立方体](cubewave.md)上，取该文 (2) 给出的两份测试并减去均值。把层距按固定比例换成半边长 $L$。因 $k\ge e^{-C_1\log^2 L}$，$W\le C$ 且 $J\le C L$，对所有
$C_2\log^2 L/L\le d\le1$ 有
$$
                \boxed{\quad B(d)\ge a' Ld .\quad}                  \tag{3}
$$
确实第一分支每次换号都贡献至少 $\log C$，第二分支取对数并增大 $C_2$ 即可。特别若这些有质量的谱值都至少为 $L^{-A}$，则在每个上述区间 $(0,d^2]$ 内都至少有 $c_A Ld/\log L$ 次换号，计入表前添的一次。否则 (3) 本身仍成立，极小的一个谱值可能贡献很大份额。

在[单一中间图](wave.md#同一张最近邻图上的两谱限制)中，使用该处的两个开关边测试，因 $k\ge q/2$ 且 $W/k\le C S/q$，在 $L\ge C\log(2S)$ 下，(3) 在 $d\ge C_2\log(2+S/q)/L$ 时也成立。同理，[逐点加满的诱导图](wave.md#全部保留边均为原强度)用 $M^2/q$ 代替 $S/q$ 即可。

## 混合律和第一份质量

在[端标签混合律](area.md#一个指定的混合律)上，$k=c=\tanh(q/4)$，$J\le CS\epsilon$，$\epsilon=e^{-q/2}$。由[正滤波 (4)](wave.md#正滤波与两段谱)取 $m=1$，若 $Ld\ge C_0$ 且 $L\ge C\log(2S)$，则
$$
    (F,\phi_1(P)F)\ge(c-\delta)^2,\qquad
    \sup_{z>d^2}\phi_1(z)\le1/2,\qquad \delta\le C\epsilon e^{-a_1 L}.
$$
故 $W_d\le C\epsilon$。于是 (1) 给出
$$
     |I_d|\ge a Ld
        \quad\text{或}\quad
           B(d)\ge q/2+a' Ld-C .
                                                                    \tag{4}
$$
第一分支本身没有 $q/2$ 增益。若只需 $B(d)\ge q/2-O(1)$，由同一个 $\phi_1$ 可见，首个有**正**质量的谱值 $\lambda_*$ 一定满足 $\lambda_*\le C\epsilon/L^2$。确实负质量只降低 $(F,\phi_1(P)G)$，全部正质量的和至多为一，故
$\sup_{z\ge\lambda_*}\phi_1(z)\ge c-\delta$，用[单谱论证](wave.md#正滤波与两段谱)即可。此首个正质量一定计入 $I_d$，故在第一分支中扣除它后再按每项至少 $\log C$ 计数，合并为
$$
          \boxed{\quad B(d)\ge q/2+a'' Ld-C'.\quad}                 \tag{5}
$$
(3) 和 (5) 约束不同律。后者不直接说明任何普通自由图的谱存在指数小的质量位置。
