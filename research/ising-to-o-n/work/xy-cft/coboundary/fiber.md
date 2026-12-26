# 正半径两点形状上的磁场读数

**研究推导，待复核。** 取三维自由 XY 的 $\beta_\chi$ 及[非零全格距极限 W](../normalization.md)。使用[两枚磁腿的横向能量谱](atom.md)、[正半径上的闭形式](../modular/pencil.md)和[标准化形状](../modular/shape.md)。全篇使用外楔交半径 $R=\widehat R$。以下的迹指在形状上的限制读数。

## 结论

沿用两枚指定的磁分量和 $Z[f]$，在
$$
       \mathcal O=\{p_1,p_2>0,\ y_1<y_2\}
$$
上取 $f\in C_c^\infty(\mathcal O)$。令 $p=p_1+p_2$，$\lambda=p_1/p$，以 $Y$ 表两点 $y_1,y_2$ 按权 $\lambda,1-\lambda$ 的均值，$e^x$ 表标准差。写成坐标函数
$$
 \begin{split}
       z_1(\lambda)&=-\sqrt{(1-\lambda)/\lambda},\qquad
              z_2(\lambda)=\sqrt{\lambda/(1-\lambda)},\\
       f^\natural(p,Y,x,\lambda)
           &=f\big(p\lambda,p(1-\lambda),
                     Y+e^x z_1(\lambda),Y+e^x z_2(\lambda)\big).
 \end{split}
$$
记[共同谱坐标](../modular/shape.md#结论)中的正半径部分为
$$
      L^2\big((0,\infty)\times\mathbb R^2,\ dp/p\,dY\,dx;\mathcal V\big),
                \qquad x=\log R ,
$$
此处 $p,Y$ 为真实光面能量测度 $\mu$ 的总质量、均值，$R$ 为标准差。$\mathcal D\subset\mathcal V$ 是[二次算子笔 (1)](../modular/pencil.md#结论)的共同形式域。

存在取值于 $\mathcal D$ 反对偶的分布 $T$，支撑为整个 $(0,1)$，对任意 $a\in\mathcal D$ 和 $\eta\in C_c^\infty((0,\infty)\times\mathbb R^2)$ 有
$$
  \boxed{\quad
   \langle \eta a,Z[f]\rangle=
      \int \overline{\eta(p,Y,x)}\,e^{(3/2-2\Delta)x}\,
               T_a[f^\natural(p,Y,x,\cdot)]\,\frac{dp}p\,dY\,dx .
      \quad}                                                        \tag{1}
$$
左边将 $\eta a$ 在其余谱区延为零。$T_a$ 还满足两点形状的乘法公式。若 $g$ 实光滑紧支，记
$$
 \Phi_g=\frac1p\int g((y-Y)/R)\,d\mu(y),\qquad
 g_*(\lambda)=\lambda g(z_1(\lambda))+(1-\lambda)g(z_2(\lambda)).
$$
那么对任意 $\psi\in C_c^\infty(0,1)$，
$$
                   T_{\Phi_g a}[\psi]=T_a[g_*\psi].                   \tag{2}
$$
$T_a$ 不要求是测度。特别没有从读数非零推出两点形状在 Hilbert 空间的联合谱中带正权。

## 读数限制在正半径上

对于任意 $\theta\in C_c^\infty((0,\infty)\times\mathbb R^2)$，有
$$
       \theta(p,Y,x)Z[f]=Z[(\theta\circ\pi) f],\qquad
          \pi(p_1,p_2,y_1,y_2)=(p,Y,x).                             \tag{3}
$$
左侧的乘子在正半径区外取零。它保持[两枚磁腿](atom.md#结论)所用的 $\mathcal H_b$。事实上在 $p$ 的正紧段内，$\mathcal H_{1/2}$ 图范数与 $L^2$ 范数、$\partial_Y$ 范数、$\mathsf M$ 范数之和等价，因为
$$
                   4p P_u=-\partial_Y^2+\mathsf M^2.
$$
把 $\theta$ 视作 $p,Y,R$ 的光滑紧支函数，对这三根变量作 Fourier 积分。$Y$ 相位用直接微分，$R$ 相位用[质量的有限传播](../modular/pencil.md#局部相位的精确系数)及其能量界。可先对 $R$ 的截断施用该界，再由下半连续性放开。故乘子保持 $\mathcal H_{1/2}$，插值亦保持 $\mathcal H_b$。

另将 $\theta$ 写成 $p,P_y^{\rm cut},P_{y^2}$ 的光滑紧支函数，其中 $P_y^{\rm cut}=\int y\,d\mu$。确实 $Y=P_y^{\rm cut}/p$，$R^2=P_{y^2}/p-Y^2$，支撑远离 $p=0$ 和 $R=0$。把两个无界剖面分别乘上在 $[-n,n]$ 恒为一、在 $[-2n,2n]$ 外为零的光滑截断。对截断后的乘子使用[横向谱公式 (2)](atom.md#结论)，右侧对充分大 $n$ 已是 (3) 的右侧。左侧取极限时先对
$$
          \mathcal H_{1/2}\cap\operatorname{Dom}P_{y^2}^{1/2}
$$
中的向量测试。相应指数相位在这些向量上按原范数强收敛，且 $\mathcal H_{1/2}$ 范数有共同的至多线性 Fourier 参数上界。后者由[能量上界 (3)](../action/speed.md#延至连续折线)及截断后导数的共同一次增长上盖得到。因此在 $\mathcal H_b$ 中强收敛，可在 Fourier 积分下取极限。测试域在 $\mathcal H_b$ 中稠密，事实上有限 $p$ 带上可以用[根号相位截断](../modular/oscillator.md#根号的有限传播)逼近，或直接用[曲线的共同域](../action/curve.md#一阶-lipschitz-界足够)的稠密性。结合第一种表示的有界性，即得 (3)。

在 $\pi(\operatorname{supp} f)$ 的邻域取 $\theta=1$，可知 $Z[f]$ 可由支在正半径紧段的测试完全读出。这里用到 $\lambda$ 远离 $0,1$ 及两枚横坐标互离。

要点是 (1) 中的乘积测试足以作这一局部化。先用 $\theta$ 截断，因它在 $\mathcal H_b$ 有界，只须逼近 $\theta\mathcal H_{1/2}$。将这样的向量除以 $e^x$，由[闭形式 (1)](../modular/pencil.md#结论)，其余要逼近的范数为原范数、$Y$ 导数范数和 $\mathfrak a^{1/2}$ 的和。对 $x$ 和 $Y$ 作 Fourier 变换，先将两个频率都截到紧段。在这些段上形式纤维范数与 $\mathcal D$ 的范数一致等价，所以可用有限个光滑紧支标量函数乘 $a\in\mathcal D$ 逼近。逆变换后乘稍大的紧支截断，仍有图收敛。对 $x$ 截断用[紧支撑的闭形式性质](../modular/pencil.md#闭包和紧支撑)，$Y$ 截断用普通乘积求导。最后乘回 $e^x$，即得到上述乘积测试的逼近。该证明同时给出 $\|\eta a\|_{\mathcal H_{1/2}}\le C_\eta\|a\|_{\mathcal D}$。

## 三个平移参数

给定 $a$，对 $\widetilde f=f^\natural$ 定义标量分布
$$
                  S_a[\widetilde f]=\langle\eta a,Z[f]\rangle,
$$
其中 $\eta$ 在 $\pi(\operatorname{supp}f)$ 邻域恒为一。由 (3) 与光滑局部化，定义与选择无关，对一般 $\eta$ 的左槽按 $\overline\eta\,\widetilde f$ 读取。$\mathcal O$ 与 $(0,\infty)\times\mathbb R^2\times(0,1)$ 间是光滑双射，固定紧支上的分布半范数至多为常数乘 $\|a\|_\mathcal D$，由[两窗估计 (3)](atom.md#取两条直线)得到。

横向平移使 $S_a$ 在 $Y$ 上平移不变。把 $v$ 乘 $d>0$ 而 $u$ 除以 $d$ 的推进，在向量坐标中作用为 $\eta(p,Y,x)\mapsto\eta(dp,Y,x)$。在 (1) 的输入中也只把两个 $p_i$ 乘 $d$，这是[原 Fourier 约定](atom.md#结论)的直接换元。故 $S_a$ 对 $\log p$ 的平移也不变。

将 $u,y$ 分别乘 $r^2,r$，保持 $v$ 不变，记相应酉为 $G_r$。由[伸缩坐标](../atlas/causal.md#有方向的嵌入)及 $Y$ 方向的归一化，
$$
       G_r(\eta a)(p,Y,x)
                     =r^{-1/2}\eta(p,Y/r,x-\log r)\,a .
$$
另一方面，两份磁点各得 $r^\Delta$，两次横向积分各得 $r^{-1}$。因此
$$
       G_r Z[f]=r^{2\Delta-2} Z[f_r],\qquad
       f_r^\natural(p,Y,x,\lambda)
                    =f^\natural(p,Y/r,x-\log r,\lambda).
$$
这些作用先在真正时空涂抹上成立，随后用[曲线逼近](curve.md#双曲线的形式极限)及 (3) 所据的真空带界送到光面。对 $\eta$ 在所需紧集上恒为一的测试，得到
$$
                S_a[f_r^\natural]=r^{5/2-2\Delta} S_a[f^\natural].
$$
由于 $dY$ 已贡献一次幂，剩余 $x$ 变量的密度恰为 $e^{(3/2-2\Delta)x}$ 乘平移不变分布。具体可依次去掉 $\log p,Y$ 上的常数分布，再乘 $e^{-(3/2-2\Delta)x}$ 去掉 $x$ 的平移权。每步中平移不变性使该变量的分布导数为零，故消去该变量上积分为零的测试，只保留 Lebesgue 积分。这样得到 (1)。取一份固定的非零积分截断就给 $T_a$ 对 $\|a\|_{\mathcal D}$ 的连续性。若 $T$ 在某一非空开段为零，前节稠密性使 $Z$ 在该段的整个原像为零，违反[正频支撑](atom.md#让两窗远离)。所以支撑是全区间。

## 读取形状

对实光滑紧支函数 $g$，取 $g(s)=\int e^{its}\widetilde g(t)\,dt$。在上述 $\theta$ 的支撑内有
$$
  \theta(p,Y,x)\Phi_g
       =\int
          \frac{\theta(p,Y,x)}p R\,\widetilde g(tR)e^{-itY}
                          P_{\exp(it\,\cdot)}\,dt .                  \tag{4}
$$
这是将 $g$ 的 Fourier 表示在每个谱点作一次换元。右边在 $\mathcal H_b$ 图域有界。前一标量乘子的各阶导数对 $t$ 迅速下降，用 (3) 的第一种表示。后一乘子 $P_{\exp(it\,\cdot)}$ 在 $p$ 的紧段上用实部、虚部分开，范数在图域至多按 $1+|t|$ 增长。确实两份剖面绝对值至多一，生成元在该带有界，给恒等函数乘一枚足够大的光滑紧支截断，作 Fourier 积分后用[曲线能量界](../action/curve.md#一阶-lipschitz-界足够)即可。于是在测试和其反对偶上都可用 (4)。

将 (3) 和[剖面谱乘子](atom.md#剖面谱乘子)用于 (4)。读到的 $P_{\exp(it\,\cdot)}$ 是
$$
                      p_1 e^{it y_1}+p_2 e^{it y_2}.
$$
因此右侧积分在输入 $f^\natural$ 上正好乘以 $\theta\,g_*(\lambda)$。这一步在分布测试拓扑也可换序，因 $p,Y,x,\lambda$ 支在紧集，乘子的各阶导数均有可和上界。由[形状的域保持](../modular/shape.md#结论)，$\Phi_g a$ 仍在 $\mathcal D$，故用 (1) 两次，先把 $\theta$ 取成在所需支撑上恒一，即得 (2)。

这份读数来自两个真实磁插入，未要求整个磁空间在形状上单重。算子笔的一次项与这些形状乘子在形式意义下对易，仍未证明该项在 $T$ 上有定义。
