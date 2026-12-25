# 条件二点核的光滑乘法和任意阶导数

**研究推导，待复核。** 沿用[变轴恢复](vision.md)的三维最近邻、偶周期磁化率端点、W 和纯牛顿平台的可积纪录。固定有限整数 $N\ge3$。以下把[一次导数的恢复](../arrival/torque.md)用于任意多次平滑乘法。给定横色平方表后的条件二点核，在任何固定有内部的盒中都必须对光滑乘法极不稳定。最后给出只需要看条件二点逆矩阵在一枚确定光滑窗上能量的检验。

## 条件核与系数

用两根正交的固定实轴 $X,Z$，取有界开盒 $O$，$X_R(h)$ 为
$$
            X_R(h)=\frac{\sqrt{2}}{R^3\sqrt{g_R}}
                         \sum_{i/R\in O} h(i/R)s_i^X .
$$
给定全图的 $(s_i^Z)^2$，或给定全图各轴的绝对值。也可给定这两份信息之间的任意资料 $\mathcal A$。在 $O_R=\{i:i/R\in O\}$ 上记
$$
       u^\top K v=\mathbb E[X_R(u)X_R(v)\mid\mathcal A] .
$$
这是有限图上的正定矩阵。确实给定全部绝对值后，第一轴条件符号的铁磁 Ising 律有满支撑，且各位置振幅几乎处处为正。对 $K$ 逐项也有非负性。下文格点计算均先在充分大的偶周期图中进行，格距上极限包含在先的热力学上极限。

照[一次导数](../arrival/torque.md)取光滑紧支非负径向近似单位 $\eta$，置
$$
 \begin{aligned}
         D_R&=\frac1{\alpha m_R}
                     \sum_i \big((s_i^Z)^2-1/N\big)\delta_{i/R},
               &c&=\frac2{3N}\int\frac{\eta(x)}{|x|}\,dx ,\\
         W_{R,n}&=\frac1{cn}\sum_{k=1}^n
                 2^{-k}\partial_j(\eta_{2^{-k}}*D_R),
               &T_{R,n}v&=vW_{R,n}-\partial_j v .
 \end{aligned}
$$
系数是连续空间中的光滑函数，施行全部微分以后才在格点上取值。$T$ 不扩大输入 $v$ 的支撑。$j$ 是任意固定坐标方向。给定 $q\ge1$ 和正整数 $n_1,\ldots,n_q$，令
$$
             w=T_{R,n_q}\cdots T_{R,n_1}v ,
                   \qquad v\in C_c^\infty(O) .
$$
每个系数只用横色平方，而且是这份表上次数不超过 $q$ 的多项式。

对任意在 $O$ 上光滑的实函数 $a$，有
$$
 \boxed{\qquad
    \limsup_{n_1\to\infty}\cdots\limsup_{n_q\to\infty}
          \limsup_R\mathbb E
                  \|aw-v\partial_j^q a\|_K^2=0 .
       \qquad}                                                       \tag{1}
$$
同一系数可同时用于所有与 $Z$ 正交的轴。也可换成混合偏导，在每次作用 $T$ 时选所需方向。

## 随机测试的迭代

先固定全部 $n_k$。任意所需的有限次平均都可以用连续高斯律计算极限，其中 $X_R$ 换成 $\Phi_X$，$D_R$ 换成
$$
              D=\frac12\left({:\Phi_Z^2:}
                                -\frac1N\sum_b{:\Phi_b^2:}\right).
$$
这里各轴独立，核为 $1/|u-u'|$。对 $X_R(aw)$ 等量这句话指磁场和各个 $D_R$ 的乘积作用在一个固定光滑紧支的联合测试上。展开 $T$ 即见这一点，所有平滑宽度此时都固定。给联合测试在稍大盒中作 Fourier 展开并乘各槽紧支截断，系数绝对可和。对每槽的 Fourier 函数乘截断有与频率无关的固定阶矩界，磁腿用实色正配对，无迹张量用[光滑窗的乘积界](../polar/moment.md#极限的乘积)或[张量高矩](../../large-charge/tensorhardy.md#结论)。必要时先对每个固定 $R$ 在有限格点上送体积极限，统一上界只需用于全格矩。Hölder 允许去掉 Fourier 尾部。因此[原磁场和张量的联合律](../frequency/residual.md#等式)适用。

下文在此连续律中省略 $R$。已知对每个确定的光滑紧支 $b$，
$$
        \mathcal E_n(b)=\Phi_X(bW_n-\partial_j b)
                            \longrightarrow0\quad\text{于二阶均方} .
                                                                    \tag{2}
$$
这是一次导数公式。左侧只含一次和三次高斯 Wick 项，故四阶范数也趋零，可直接用高斯固定阶矩比较。

对支撑限于 $O$ 内某个固定紧集的测试，$b\mapsto\mathcal E_n(b)$ 是连续线性映射到四阶空间。因 (2) 逐点有界，一致有界原理给出某个有限 $d$ 及 $C$，使
$$
                  \sup_n\|\mathcal E_n(b)\|_4\le C\|b\|_{C^d}.
$$
所以 (2) 也适用于 $b$ 是以前固定的各次迭代所生成的随机光滑函数再乘固定光滑测试的情形。确实，在稍大盒中将 $b$ 作 Fourier 展开，再对各项乘同一紧支截断。其随机系数的四阶范数快于任意幂衰减，因为 $b$ 的各阶导数在固定紧集上逐点的四阶范数一致有界。由 Cauchy 即可按二阶均方去尾，每个有限项则用 (2)。这里没有对不同平滑尺度作独立假设。

取 $v_*=T_{n_{q-1}}\cdots T_{n_1}v$，恒有
$$
               \Phi_X(a T_{n_q}v_*)-\Phi_X(v_*\partial_j a)
                      =\mathcal E_{n_q}(a v_*) .
$$
右边以上述次序先送 $n_q$，再对第二项重复。由于 (1) 内的 $w$ 对 $\mathcal A$ 可测，格点二次型的期望即磁误差二阶矩。这就得到 (1)。

## 任意有限维的投影

特别取 $a(x)=x_j$。给定任意 $r\ge1$ 以及 $f_0,\ldots,f_r\in C_c^\infty(O)$，可取同一份随机系数 $u$，使

$$
                 \sum_{k=0}^r\mathbb E\|a^k u-f_k\|_K^2\to0 .         \tag{3}
$$
收敛用 (1) 的同一组逐次极限。把 $u$ 取为 $q=0,\ldots,r$ 的 $w$ 之和，零次项为 $v_0$。方程
$\sum_{q=0}^k v_q\partial_j^q a^k=f_k$ 为下三角，主对角为 $k!$，逐个解出各个紧支 $v_q$ 即可。这一估计并不限制 $u$ 的普通欧氏大小。

给定[真实的各色开边](../reconnect/sign.md#两轴的独立符号)，用 $u_c$ 表 $X$ 色磁团簇测度。(1) 也给出
$$
        \mathbb E\sum_c
          \big|u_c(aw)-u_c(v\partial_j^q a)\big|^2\to0 ,              \tag{4}
$$
(3) 同样。事实上给定所有绝对值和开边后，按各块独立等概符号积分，得到的平方和就是原磁误差的二阶矩。也可在任一联合极限中先固定 $n_1,\ldots,n_q$ 读 $D$ 及磁块，再送这些参数。对固定紧区的前若干个块先用弱收敛和非负性，随后放开编号即可。特别在一次式中，作为共同的光滑乘子，$W_n$ 乘每个磁块测度在测试意义下都趋向该测度的负偏导。

## 逆矩阵能量

固定在 $\bar O$ 邻域光滑的 $a$ 和非负非零紧支实光滑 $f$，设 $\partial_j a$ 在 $f$ 支撑上处处非零。写 $A=\operatorname{diag}(a(i/R))$，
$$

         h=Kf,\qquad L=K^{-1},\qquad
              B=(A h)^\top L(A h).
$$
对任意固定 $0<\delta<M<\infty$，
$$
 \boxed{\quad
             \Pr\{f^\top K f\ge\delta,\ B\le M\}\longrightarrow0 .
       \quad}                                                       \tag{5}
$$
事实上以 $q=1,\ v=f/\partial_j a$ 代入 (1)，$a$ 分别用给定函数和常数一。矩阵 Cauchy 给
$$
      f^\top K f\le\|f\|_K\|f-aw\|_K+\sqrt B\,\|w\|_K.
$$
在 $B\le M$ 上取期望，右侧在所给次序下趋零，因 $\mathbb E\|f\|_K^2$ 有界。左边及所用事件都不依赖 $n_1$，即得 (5)。

还有精确式
$$
    B=\sum_i a_i^2 f_i h_i
          -\frac12\sum_{i,j} L_{ij}(a_i-a_j)^2 h_i h_j .            \tag{6}
$$
这里 $Lh=f$。第一项是紧的非负量，而 $\mathbb E f^\top K f$ 有正下界，二阶矩由磁四阶矩控制。故存在固定 $\delta,c_*>0$，任意固定 $M$ 有
$$
      \liminf_R\Pr\left\{f^\top K f\ge\delta,\
         -\sum_{i,j} L_{ij}(a_i-a_j)^2 h_i h_j>M\right\}\ge c_* .
                                                                    \tag{7}
$$

(7) 中的下极限也先取偶周期热力学下极限。因而只需在一份这样的条件核上使 (6) 第二项的上尾紧，即可排除这一分支。这里未证逆矩阵有任何符号，也未从原图红外界推出该上尾条件。
