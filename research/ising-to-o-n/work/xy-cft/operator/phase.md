# 两个方孔的相位与两层正转移

**研究推导，待复核。** 三维临界自由 XY，沿任一归一磁聚点及格距超滤。用[全局对角群](../comparison/symmetry.md#从有限表取出酉)、[局部相位](../screening/local.md#取掉远框外的相位)和[两孔条件乘积坐标](../armmotion/product.md)。给出排除群的充分条件及所需的短时费用下界。关键在于同一次检验要容许**两孔同时改变**。单孔重抽的磁压缩与该相位自动交换。

## 非平凡作用必给一枚严格正的相位差

设全局群成员 $U$ 在物理空间 $\mathcal K$ 里非平凡。它固定真空 $\Omega$，在磁子空间 $p\mathcal K$ 恒等。可找一只有界开方片 $X$ 使它在 $\mathcal R(X)$ 的作用非平凡，否则由局域读数的真空循环性即有 $U=1$。给任意固定 $\eta>0$，取局部实现
$$
       v\in\mathcal D(X^\eta),\qquad
          U A U^*=v A v^*\quad(A\in\mathcal R(X)).
$$
$v$ 是模一乘子。取紧含在 $X$ 内的一片上作用已非平凡。用[任意小片生成](../cofinal/generate.md#任一方片的全部量子压缩由任意小片生成)，在仍与 $X$ 边缘有固定正距的地方，可选**任意小**的正则方孔 $D$ 使 $v$ 不与 $\mathcal R(D)$ 对易。再在 $X^\eta$ 的远外部选一只正则小方孔 $E$。这里的正则选择及量子生成按[任意聚点输入](../cofinal/open.md#逐聚点适用的输入)使用。令 $T_D,T_E$ 为[只按各自小圈重抽的秩一投影](../armmotion/product.md#两次局部重抽给出严格正的测试)，小圈也取在相应正距内。

有
$$
 \boxed{\quad
     \mathcal J=\langle\Omega,T_D T_E\Omega\rangle
                     -\langle v\Omega,T_D T_E v\Omega\rangle>0 .
 \quad}                                                            \tag{1}
$$
确实在两孔坐标 $q(dc\,da\,db)=p(dc)\,\mu_c(da)\nu_c(db)$ 中，$\Omega=\sqrt k$，$v=v(a,c)$，因其物理支撑与 $E$ 正离，见[两侧的磁代表](../armmotion/product.md#两侧的磁代表)。投影乘积在每份 $c$ 上投到严格正的 $r_D(a,c)r_E(b,c)$。所以 $\mathcal J$ 是
$$
   \frac12\int |v(a,c)-v(a',c)|^2
           \,d\gamma_c(a,b)\,d\gamma_c(a',b')\,dp(c),
       \qquad d\gamma_c=\sqrt k\,r_D r_E\,d\mu_c\,d\nu_c .
$$
若为零，则 $v$ 在每份 $\gamma_c$ 上几乎处处为常数。由 $k$ 的两侧边缘归一和 $r_D r_E>0$，这使 $v$ 在 $\mu_c$ 上也为常数。此时它与[孔内全部物理作用 (4)](../armmotion/product.md#两侧算子的作用)交换，矛盾。若只取 $T_D$，因为 $U\Omega=\Omega$ 且它在包含控制圈的区域由 $v$ 实现，同样形式的差反而恒为零。

## 两层倾斜

令 $B$ 为 $D,E$ 各自的略扩大方片之并。下文不许改成连通外框内的全部读数。选固定 $a>0$，使在**磁空间**上
$$
       [v_x,F]=0,\qquad
          v_x=e^{-ixH}v e^{ixH},\quad |x|\le a,                     \tag{2}
$$
对 $B$ 中任意有界局部磁角乘子 $F$ 成立。这里 $H$ 为时间生成元。确实内侧的短实时间像仍在 $\mathcal R(X)$，又是磁网的提升，故 $U$ 与之对易。后一点可在一张共同半面内按真空及[漏片分离](../cofinal/open.md#一个共同的小开盒)确认，或用[局部芽乘子](../comparison/germ.md#等时线性窗与板的读法)及局域磁酉的提升。外侧只需时空局域性。用[物理网的水平投影](../armmotion/boost.md#水平投影与物理网)或严格正距的小实时间对易选择 $a$。可先固定两处的支撑余量再缩小两孔，因而 $a$ 不须随小孔边长趋零。

在真空欧氏过程的时刻 $-s,s$ 各取 $B$ 中的有界磁角记录，令 $W_s\ge0$ 为这两层记录的任意函数。以 $\mathcal G_u$ 记 $u$ 时刻的整面磁芽。设
$$
  \sup_s\max_{\pm}\|E[W_s\mid\mathcal G_{\pm2s}]\|_2<\infty,\qquad
  \limsup_{s\downarrow0}s\log\!\left(2+E[W_s\log^+W_s]\right)
                                                     <\pi a/8 .    \tag{3}
$$
则
$$
 \boxed{\qquad
      E\left[W_s\,|v(-2s)-v(2s)|^2\right]\longrightarrow0 .
 \qquad}                                                           \tag{4}
$$
这里 $v(u)$ 表同一角乘子在欧氏层 $u$ 的值。允许只沿一列 $s\downarrow0$。若已知 $\sup W_s\le \exp(\exp(b/s))$，$b<\pi a/8$，则在首项成立时第二项自动成立。证明对分割数、秩及角读数的单点频率均无另加限制。

## 真层的有限分割与热算子

先取 $W_s$ 为两层同一份有限可测分割 $(A_i)$ 的表 $(w_{ij})$，分割只读 $B$。对于每个 $s$，有一份概率向量 $\mu$，使
$$
        \Pr\{A_i(-s),A_j(s)\}\le e^{C_B/s^2}\mu_i\mu_j.             \tag{5}
$$
确实各事件按有界方片的磁角代表在原格同一区域的略扩大读取，可在固定 $s$ 时留小于 $s/8$ 的位置余量。取整到真实层，按[整面芽及真角](../fixed/sheet.md#整面与局部记录)或原格转移得两层联合律。有限分割可将实近似取最近的分割顶点，故在原格也是真分割。把每一层的已读处放入一只上下余量至少 $s/4$ 的长方盒，两盒不交，同一自由参考图可按平移选择。用[全对齐扭转上界 (1)](../../ising-ii/annulus/twist.md#有限图定理)，把两层联合律逐点上盖到两份自由盒边缘积。每层按边长 $c s$ 分为 $O_B(s^{-2})$ 片，按[曲率分片](../../lee/spectrum.md#较短柱体与纪录半径)及[全尺度柱曲率](../cofinal/bound.md#从命中纪录到相邻的全部半径)，对外壁的扭转每片只付常数。沿超滤取参考概率极限得 (5)。这里仅在费用上盖时可用大外框。

以 $\ell^2(\mu)$ 为源空间，写 $\Theta_u f=e^{-uH}\sum_i f_i\mathbf1_{A_i}\Omega$。删除 $\mu_i=0$ 的项。则
$$
       \|\Theta_0\|^2\le e^{C_B/s^2},\qquad
       \|\Theta_s\|_{\rm HS}^2
          =\sum_i\frac{\Pr\{A_i(-s),A_i(s)\}}{\mu_i}
              \le e^{C_B/s^2}.                                     \tag{6}
$$
首式只需 (5) 的边缘。第二式是[自由端热回返](return.md#相同时间的逐点界)中同一反射平方的局部版本，保留了自由参考。尤其不把真实分割原子的概率放到分母。

## 用短矩形交换相位

记
$$
       L_s=\sum_{i,j}w_{ij}\,e^{-sH}\mathbf1_{A_i}
                         e^{-2sH}\mathbf1_{A_j}e^{-sH}.
$$
它保持非负性，不要求自伴。$L_s\Omega,L_s^*\Omega$ 是 (3) 中的两份条件均值移回原点。取 $M_s=\max(1,\|L_s\Omega\|,\|L_s^*\Omega\|)$。在 $\langle\Omega,L_s v\Omega\rangle$ 的各项中，将 $v^*$ 插在复时刻 $z$，即在相邻两时刻 $t_1,t_2$ 间以
$$
                e^{-(z-t_1)H}v^* e^{-(t_2-z)H}
$$
代替原热步。这里端点也算时刻，两端为 $\pm2s$。在 $|\Re z|\le2s,\ |\Im z|\le a$ 上，由 (2) 在共同边上拼成全纯函数 $G_s(z)$，如[磁芽的短矩形](../comparison/germ.md#在相邻时刻穿过对易代数的一枚算子)。左右边上分别有
$$
 \begin{aligned}
       G_s(-2s+ix)&=\langle\Omega,v_x^* L_s v\Omega\rangle,\\
       G_s(2s+ix)&=\langle\Omega,L_s v_x^* v\Omega\rangle .
 \end{aligned}
$$
两者模都至多 $M_s$，因为 $|L_s v\Omega|\le L_s\Omega$。不需要 $L_s$ 整体算子范数有统一界。

在整个矩形内，
$$
                    |G_s(z)|\le e^{C_B/s^2}\max_{i,j}|w_{ij}| .     \tag{7}
$$
若插在两层外，正核给
$\|\sum w_{ij}\mathbf1_{A_i}e^{-2sH}\mathbf1_{A_j} e^{-sH}v\Omega\|_2
 \le\max|w_{ij}|$，另一侧同样。若在两层之间，将离插入较远的一侧至少 $s$ 的真实热时保留。由 (6)，该侧的算子是 Hilbert–Schmidt 的。所用的输入基向量为 $\mathbf1_{A_i}/\sqrt{\mu_i}$，另一侧至多是算子范数界。若右侧内端多乘 $e^{-sH}v\Omega$，它的模至多一，故零时刻的算子上界不变，带热步时的逐列二范数也只减小。复时间的酉部分可放在最后。由此在两份标准正交基上的矩阵元阵列的 Hilbert–Schmidt 范数至多 $e^{C_B/s^2}$。与 $(\sqrt{\mu_i\mu_j}\,w_{ij})$ 作 Cauchy 即得 (7)。

先按 $W_s\le\exp(\exp(b/s))$ 处理。矩形短边的调和测度之和至多
$$
    \frac{\sqrt2\cos(\pi\Re z/(8s))\cosh(\pi\Im z/(8s))}
                     {\cosh(\pi a/(8s))}.
$$
在 $|\Im z|\le\sqrt s$ 上对 $\log|G_s|$ 应用 (7) 和长边上界，得 $|G_s(z)|\le M_s(1+o(1))$，因为 $b<\pi a/8$。沿宽 $4s$、高 $2\sqrt s$ 的小矩形积分，长边配对差的平均为 $O(M_s\sqrt s)$。两边分别可将 $v_x$ 换回 $v$，误差由强连续性及 $M_s=O(1)$ 趋零。于是
$$
                \langle\Omega,L_s\Omega\rangle
                   -\operatorname{Re}\langle v\Omega,L_s v\Omega\rangle
                             =o(1),
$$
恰是 (4) 左侧的一半。

一般有界 $W_s$ 可按有限分割条件均值逼近，在固定 $s$ 按二范数收敛，长边所需的两份行和亦然。最后按 (3) 在两增长率之间选 $b$，把 $W_s$ 在 $\exp(\exp(b/s))$ 处截断。行和不增，因相位差至多二，所失积分至多 $4e^{-b/s}E[W_s\log^+W_s]\to0$。完成 (4)。

## 任意对易算子与无额外热隙的版本

令 $V$ 是任意有界算子，在 (2) 中用 $V$ 代替 $v$ 仍成立。例如取 $V\in M(O)'$，只要 $B$ 及所需的实时间平移都留在 $O$ 内。对任意两枚固定的有界整面磁函数 $\xi,\zeta$，若 $W_s$ 有界且满足 (3)，则
$$
                 \langle \xi,[V,L_s]\zeta\rangle\longrightarrow0 .
$$
确实在前式的矩形中插 $V$，两端取 $\xi,\zeta$。左、右长边分别由
$\|\xi\|_2\|V\|\|\zeta\|_\infty\|L_s\Omega\|_2$、
$\|\zeta\|_2\|V\|\|\xi\|_\infty\|L_s^*\Omega\|_2$ 上盖。中间的两侧基向量分别多乘一枚由热步保持上界的函数，故 (7) 只多付两上确界及 $\|V\|$。若须用熵截断，则截去部分的行和二范数有界，一阶趋零，故行和对任一固定二范数函数弱趋零，足以在 $V^*\xi,V\zeta$ 两个固定测试上撤去截断。这证明所称双线性式。若另有 $\sup_s\|L_s\|<\infty$，则可放宽到任意固定二阶向量。

也可把两侧最外的热步都取零，即直接在 $\pm s$ 测试。此时 (3) 的行和改在完整的 $\mathcal G_{\pm s}$ 计算，(4) 的相位也取在 $\pm s$。矩形缩成 $|\Re z|\le s$，阈值从 $\pi a/8$ 提高到 $\pi a/4$。短边的估计仍然使用总长 $2s$ 的两层间热步，其中一侧至少长 $s$。长边插在最外乘子的左侧或右侧，由 (2) 两种读法在边上相同。

## 所需的经典下盖

若对上述相位及两孔能找到满足 (3) 的局部双层倾斜，使
$$
         \limsup_{s\downarrow0}
             E[W_s|v(-2s)-v(2s)|^2]\ge c\,\mathcal J
                           \qquad(c>0),                             \tag{8}
$$
则该非平凡群成员不能存在。若所有非平凡成员均被排除，[群的共同不动空间](../comparison/symmetry.md#从有限表取出酉)就是整个物理空间，故[条件乘积支撑](../armmotion/product.md#坐标)为满测度。

一种足够的 (8) 是使 $L_s$ 的真空矩阵元和 $v\Omega$ 矩阵元分别趋于 $T_D T_E$ 在这两枚向量上的值。也可直接在有界外框内给定两孔外角后将两孔重抽，只需在相位差的正质量部分有下盖。当前尚未得到这种局部化。若在两层之间读出整个连通外框，尤其接近 $X$ 的边沿，(2) 可以失效。若直接插入一次 $T_D$，(1) 的目标量恰为零。
