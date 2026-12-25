# 用旋转和凸筛选估计确定剂量后的交叠

**研究推导，待复核。** 对[确定剂量](leaner.md#以粗格中心的位移划段)所需的[粗格筛选输入 (2)](../positive/prune.md#一段内的结论)，这里把条件改成原图上两项角响应的大小。没有给定噪声报告的条件，也不要求任意倾斜下的格条件。**尚未取得两项角响应的所需上界。** 要点是筛选与交叠同时作变分。沿观察增大，目标值的漂移控制筛选本身的变化。允许的删量也跟随一份坏核的条件均值变化，不需坏核的旋转导数。

## 条件和结论

设 $\mu$ 为有限张单位球面自旋的联合律，对每个整体转动不变，可为全格态的有限维边缘。固定非平凡的坐标分块 $A,B$，总分量数为 $N$。记
$$
                   q_i=|s_i^A|^2-\dim(A)/N .
$$
取 $q$ 的两份确定实线性像 $U,X$，值域为有限维欧氏空间。$U$ 用作目标，$X$ 用作报告信号。对一根在 $A$ 一根在 $B$ 的每一对轴 $\gamma$，记 $D_\gamma$ 为在该平面作共同转动的导数，置
$$
   V_\gamma=D_\gamma U,\qquad Z_\gamma=D_\gamma X,\qquad
   K_\gamma=\mathbb E_\mu[V_\gamma V_\gamma^{\mathsf T}\mid U,X],
   \qquad
   C_\gamma=\mathbb E_\mu[V_\gamma Z_\gamma^{\mathsf T}\mid U,X].
$$
也可用包含 $U,X$ 的任一原图资料来作两个条件期望。给定严格正的尺度表 $(\sigma_i)$，与 $U$ 同指标，记
$$
 \begin{aligned}
      a&=\max_i |U_i|/\sigma_i,&
      K&=\sum_\gamma \sigma^{\mathsf T}|K_\gamma|\sigma,\\
      D&=\sum_\gamma\|C_\gamma\|_{\rm HS}^2,&
      E&=\sum_\gamma\big\||C_\gamma|^{\mathsf T}\sigma\big\|^2 .
 \end{aligned}
$$
矩阵的绝对值逐项取，$E$ 为非负随机变量，期望始终记成 $\mathbb E$。

取充分大整数 $j$。设 $p=8j$，$\||U|\|_{2p,\mu}\le j^{C_0}$，$C_0$ 固定。用 $\mathcal B$ 表下列上界中至少一条失败的事件，
$$
         a^2,\ K,\ E\ \le j^{0.002},\qquad D\le j^{0.503}.
                                                                    \tag{1}
$$
假定有某个固定 $\omega>0$ 使
$$
       \mathbb E_\mu\big[(1+a^4+K^2+D+E^2)\mathbf1_{\mathcal B}\big]
                                 \le e^{-j^\omega}.                 \tag{2}
$$
取任意确定 $0<\tau\le1$，观察 $\sqrt\tau X+G$，$G$ 为独立标准高斯向量。设 $\mathcal Y$ 为该报告及独立噪声提供的资料，$\mathcal Y_s\subseteq\mathcal Y$ 是逐步取得的资料，取通常滤过。允许给出各点的整条等剂量布朗报告路径，因为给定末值后桥独立。写 $u_s=\mathbb E[U\mid\mathcal Y_s]$。

存在一份用原图、$\mathcal Y$ 及额外独立种子的事件 $\mathcal G$，失效率至多 $e^{-j^{\omega'}}$，$\omega'>0$ 固定，使除去至多 $e^{-j^{\omega'}}$ 的观察历史后，对**全部**时刻 $s$ 和 $1\le r\le4j$ 有
$$
  \boxed{\qquad
    \left(\mathbb E_{\mathcal Y_s}^{\otimes2}
           \mathbf1_{\mathcal G}\mathbf1_{\mathcal G'}
              |(U-u_s)\cdot(U'-u_s)|^{2r}\right)^{1/(2r)}
                            \le j^{0.515}.
       \qquad}                                                       \tag{3}
$$
撇号表示给定相同资料后的独立样本。若只需在给定的停时 $s$ 使用 (3)，可将事件再限制于该时刻估计合格的实际历史上。这样合格条件在每份历史上成立，失效率只多一倍。事件可依赖该时刻以后的资料，正如[末端事件的用法](../positive/prune.md#先选一个末端事件)。

## 在后验内作变分

将同一实验写为
$$
        dY_t=X\,dt+dB_t,\qquad 0\le t\le2\tau ,
$$
先研究末值 $Y_\tau$。$\pi=\pi_{t,y}$ 表给定 $Y_t=y$ 的后验，对原图的密度正比于 $\exp(y\cdot X-t|X|^2/2)$。对 $\tau\le t\le2\tau$ 置
$$
 \begin{gathered}
    b=e^{-j^\omega}+(1+a^4+K^2+D+E^2)\mathbf1_{\mathcal B},
        \qquad \alpha(t)=j(3-t/\tau),\qquad \epsilon=\alpha(t)\pi b,\\
    W=U^{\otimes p},\qquad
    F(t,y)=
       \min_{0\le h\le1,\ \pi(1-\sqrt h)^2\le\epsilon}
                          \tfrac12\|\pi(h W)\|_{\rm HS}^2 .
 \end{gathered}                                                       \tag{4}
$$

最小值在 $L^2(\pi)$ 中由弱紧性取得。因 $p$ 偶，任意两份 $W$ 的内积均非负。故 $F=0$ 当且仅当 $\epsilon\ge\pi(U\ne0)$，此时取 $h=\mathbf1_{\{U=0\}}$。这里可用 $W$ 与恒等二阶张量的 $p/2$ 次幂的内积为 $|U|^p$ 判断零值。

在 $F>0$ 时记 $M=\pi(hW)$，$P=\langle W,M\rangle\ge0$。有 $L>0$ 使
$$
    h=(1+P/L)^{-2},\qquad \pi(1-\sqrt h)^2=\epsilon,\qquad
    d=\frac{2}{L}(1+P/L)^{-3},\qquad dP\le 2h,\quad hP\le L/4 .     \tag{5}
$$
这里 $dP$ 是两个标量的乘积。确实在 (4) 把允许的 $\epsilon$ 当作变量，最小值为凸非增函数，在 $\pi(U\ne0)$ 处达到零。当前点 $\epsilon>0$ 且值严格正，故有严格负的支撑斜率 $-L$。最优 $h$ 于是使加上 $L(\pi(1-\sqrt h)^2-\epsilon)$ 后的函数取最小。对第一项取支撑平面 $M$，其余保留凸函数。最小点仍不变，否则向一个使线性化目标严格减小的点走一小步，在原目标上只多二次误差。故逐点最小化 $hP+L(1-\sqrt h)^2$ 即得 (5)。

在此处有局部光滑的极大表示
$$
 F(t,y)=\max_{M,L}
     \left\{\pi\frac{L P}{L+P}-L\epsilon-\tfrac12\|M\|^2\right\},
               \qquad P=\langle W,M\rangle .                        \tag{6}
$$
为精确起见，可在全域的目标中用 $\Phi(L,P)=\min_{0\le h\le1}(hP+L(1-\sqrt h)^2)$ 代替分式，取 $L\ge0$。任一固定 $(M,L)$ 都给 (4) 的下界，由上述解取等。在 $F>0$ 处还可用分式光滑延伸到最优点的一个邻域，即使延伸时允许 $P$ 略负。分式的驻点满足 $M=\pi(hW)$ 及 (5) 的限制等式，因而自动有 $P\ge0$ 且给原最优解。

事实上目标在 $(M,L)$ 上的负 Hessian 作用于 $(H,l)$ 的二次型为
$$
                 \|H\|^2+\pi d\big(\langle H,W\rangle-P l/L\big)^2 .
$$
由于 $\pi P>0$，它严格正定，故由隐函数定理有上述局部光滑性。$M$ 由严格凸性唯一，$L$ 由 (5) 唯一。$F$ 在整个区域连续，因为全域极大式中 $M$ 有界，$\epsilon$ 在固定问题上有正下界，所以最优 $L$ 也可限在一个紧区间上。$M$ 在 $F=0$ 处连续延拓为零。以下在 $F=0$ 时还置 $L=d=0$。

## 变分值在观察中的漂移

在 $F>0$ 处写
$$
        J=\nabla_y M,\qquad k=\nabla_y\log L,\qquad
        \mathcal T=\|J\|_{\rm HS}^2+
                       \pi d\big\|J^{\mathsf T}W-P k\big\|^2 ;
$$
$J$ 的列为各方向导数，零值处三者均置零。记
$$
          \mathscr F(t)=\mathbb E F(t,Y_t),\qquad
          f(t)=\mathbb E\|M\|^2=2\mathscr F(t).
$$
则有测度意义的下界
$$
       d\mathscr F(t)\ \ge\
               \left[\frac j\tau\,\mathbb E(L\pi b)
                               +\tfrac12\mathbb E\mathcal T\right]dt .
                                                                   \tag{7}
$$

确实 $Y_t-\int_0^t\pi_{s,Y_s}X\,ds$ 是观察创新布朗运动，其鞅性由条件期望及增量给出。冻结 $(M,L)$ 在 (6) 的全域表示中，除了确定的 $\alpha$ 以外每项都是观察鞅，唯一漂移为 $(j/\tau)L\pi b$。在 $F>0$ 处取极值，一阶导数只对显式变量求，二阶导数还增加负 Hessian 作用于最优参数导数的二次型。具体对某个 $y_i$，由驻点等式求导，显式 $y_i$ 与参数的交叉项两份恰好抵销一份参数 Hessian 后留下其相反数。因此额外漂移正是 $\mathcal T/2$。

在零值附近可用光滑凸递增函数复合 $F$，该函数在 $[0,\delta]$ 为零，在 $[2\delta,\infty)$ 导数为一。二次变差项非负，先在有界观察区域内停止，再放开并令 $\delta\downarrow0$。固定问题中 $F$ 有界，对漂移用 Fatou 即得任两时刻之间的 (7)。

## 整体转动

在给定 $(t,y)$ 后，另取一份独立后验，用撇号记，置 $R=U\cdot U'$。本节 $R$ 只表示交叠。以下 $\mathbb E$ 在后验积分外表示对 $Y_t$ 的期望。由 (4) 和 (5) 得
$$
       P=\pi' h' R^p,\qquad
                 \mathbb E\pi(hP)=\mathbb E\pi\pi' hh' R^p=f(t).
                                                                    \tag{8}
$$
对每个 $\gamma$，写
$$
        W_\gamma=\operatorname{Sym}(U^{\otimes(p-1)}\otimes V_\gamma),
                    \qquad T_\gamma=\langle M,W_\gamma\rangle .
$$
对几乎所有 $t$，在联合律下有
$$
 \begin{aligned}
     2N f(t)\le{}&(p-1)\sum_\gamma
         \mathbb E\pi\pi' hh' R^{p-2}\,{U'}^{\mathsf T}K_\gamma U'\\
         &+t\sum_\gamma\mathbb E\pi\left[
               h\langle W_\gamma,J Z_\gamma\rangle
              -dT_\gamma\big\langle J^{\mathsf T}W-Pk,Z_\gamma\big\rangle
                                    \right].
 \end{aligned}                                                        \tag{9}
$$
右侧括号中的 $dT_\gamma$ 是标量乘积。

推导时在联合积分中写 $y=tX+\sqrt t\,G$，固定独立噪声 $G$，用 $D_\gamma$ 对 $hT_\gamma$ 作整体转动。保持 $y$ 不变的那部分导数中，
$$
       \sum_\gamma D_\gamma^2 U=-2N U,\qquad
       D_\gamma P=pT_\gamma,\qquad
       D_\gamma h=-p d T_\gamma .
$$
首式直接对 $q_i$ 求两次导数后求和。最后一式的贡献 $-p d T_\gamma^2$ 非正，其余给 (9) 左边及第一行。由 $D_\gamma y=tZ_\gamma$ 引出的部分是第二行。

说明零值处和分部的合法性。固定问题中自旋和各线性像有界。由 (8) 及 Cauchy，
$$
          d T_\gamma^2\le dP\, \pi' h' R^{p-2}(U'\cdot V_\gamma)^2
                     \le2h\,\pi' h' R^{p-2}(U'\cdot V_\gamma)^2 .
$$
故此量有界。由 (7)，对几乎所有 $t$，(9) 各导数均可积，含 $J,k$ 的项用一次 Cauchy 即可。沿转动圆周，$hT_\gamma$ 连续，在 $F=0$ 的闭集上为零，在补集内光滑。由联合律下的可积性及旋转不变性，几乎每个圆周上的导数绝对值可积。逐个开区间积分，端点为零，故其总积分为零。闭集上定义导数值为零即可得到 (9)，不需对 $b$ 求导。

## 两种交叉项

令 $\Delta=j^{0.512}$，$T=\mathbb E\mathcal T$，$B_*=\mathbb E(L\pi b)$。对 $l=1,2$ 有
$$
  \begin{aligned}
   \mathbb E\pi\pi' hh' |R|^{p-l}
       &\le \Delta^{-l}(f+\Delta^p),\\
   \mathbb E\pi\pi' hh' |R|^{p-l}(b+b')
       &\le \Delta^{-l}\big[B_*/2+2\Delta^p\mathbb E_\mu b\big].
  \end{aligned}                                                       \tag{10}
$$
确实 $|R|^{p-l}\le\Delta^{-l}(|R|^p+\Delta^p)$，第二行的 $p$ 次幂项按 (8) 和 $hP\le L/4$ 即得。于是 (9) 第一行至多为
$$
           C p\Delta^{-2}
                [j^{0.004}(f+\Delta^p)+B_*] .                      \tag{11}
$$
因为 $\sum_\gamma {U'}^{\mathsf T}K_\gamma U'\le K(a')^2
\le C(j^{0.004}+b+b')$，后一式按是否超过各自的门槛分开，再用平方和即可。

在 (9) 第二行中，先给出 $U,X$ 再用 $C_\gamma$。由 Cauchy，绝对值至多为
$$
             C_N t \sqrt{T(I_1+I_2)}
$$
其中
$$
 \begin{aligned}
 I_1&=\sum_\gamma\mathbb E\left\|
        \pi h\,\operatorname{Sym}\big(U^{\otimes(p-1)}
                                      \otimes C_\gamma\big)\right\|^2_{\rm HS},\\
 I_2&=\sum_\gamma\mathbb E\pi d
          \left\|\pi' h' R^{p-1} C_\gamma^{\mathsf T} U'\right\|^2 .
 \end{aligned}
$$
第一行仅对 $U$ 的 $p$ 个位置对称化。平方展开，两份 $C$ 放在同一位置的比例为 $1/p$。直接收缩并取绝对值得
$$
 \begin{aligned}
   I_1&\le\mathbb E\pi\pi' hh'\left[
            \frac{|R|^{p-1}}p\sqrt{D D'}
                  + |R|^{p-2} a a' \sqrt{E E'}\right],\\
   I_2&\le 2\mathbb E\pi\pi' hh' |R|^{p-2}(a')^2 E .
 \end{aligned}
$$
第二行在 $\pi'$ 上用 Cauchy 分出 $P=\pi'h'R^p$，再用 $dP\le2h$。由 (10) 两项之和至多为
$$
     C\left\{
        \frac{j^{0.503}(f+\Delta^p)+B_*}{p\Delta}
          +\frac{j^{0.004}(f+\Delta^p)+B_*}{\Delta^2}
       \right\}
             \le C j^{-1.009}(f+\Delta^p+B_*).                    \tag{12}
$$
这里保留同一位置的比例，因而 (1) 中 $D$ 的门槛比 $E$ 的宽得多。

## 让剂量再增加一倍

将 (11) 和 (12) 代入 (9)。由 $p\Delta^{-2}j^{0.004}=8 j^{-0.020}$，用 Young 分开平方根并吸收 $f$ 项得
$$
       f\le C\Delta^p+C j^{-0.003}B_*
                                +C t^2 j^{-1.003}T .                \tag{13}
$$
例如对 (12) 的平方根项用 $C j^{-0.003}(f+\Delta^p+B_*)+C t^2 j^{-1.006} T$。令 $s=t/\tau-1$，$\mathcal A(s)=\mathscr F(\tau(1+s))$。因为 $t^2\le4\tau$，(7) 和 (13) 给出
$$
           (\mathcal A-C\Delta^p)\,ds
                              \le C j^{-1.003}d\mathcal A .
$$
乘积分因子，得
$$
       \mathscr F(\tau)\le C\Delta^p+
                e^{-c j^{1.003}}\mathscr F(2\tau)\le C'\Delta^p.
$$
末步取 $h=1$ 用原图 $2p$ 阶长度矩，$\mathscr F(2\tau)\le j^{2C_0 p}$。在小剂量处增加一倍只用来估算导数。以下的保留事件不读取超出 $\tau$ 的噪声。

## 回到各个观察时刻

令 $\mathcal G$ 是在 $(\tau,Y_\tau)$ 使用最优 $h$ 的独立均匀种子抽样事件。由 (4) 和 (2)，
$$
     \Pr(\mathcal G^c)\le
       2\sqrt{2j\,\mathbb E_\mu b}\le e^{-j^{\omega_1}},
               \qquad
     \mathbb E\|\mathbb E[\mathbf1_{\mathcal G} W\mid\mathcal Y]\|^2
                        \le C\Delta^p,
$$
其中可取 $0<\omega_1<\omega$。对第二项的条件向量鞅用 Doob，再对
$\mathbb E[\mathbf1_{\mathcal G^c}|U|\mid\mathcal Y_s]$ 用非负鞅极大不等式，初值用 Cauchy。除去至多 $e^{-j^{\omega'}}$ 的概率后，同时有
$$
    \|\mathbb E[\mathbf1_{\mathcal G}W\mid\mathcal Y_s]\|^2
                     \le j^{0.513p},\qquad
      \mathbb E[\mathbf1_{\mathcal G^c}|U|\mid\mathcal Y_s]\le1 .
$$
这里 $\omega'$ 可取为任意充分小的固定正数。第一项是未中心化交叠的 $p$ 次矩。对低阶用 Hölder，得对 $0\le k\le p$，
$$
      \|\mathbb E[\mathbf1_{\mathcal G}U^{\otimes k}
                           \mid\mathcal Y_s]\|\le j^{0.513 k/2} .
$$
因此 $|u_s|\le1+j^{0.513/2}$。把 $U$ 换为 $U-u_s$，按二项式至多把右边的底数从 $j^{0.513/2}$ 改为 $1+2j^{0.513/2}$，取 $k=2r$ 就得到 (3)。

## 真格点上还缺什么

取[可用的粗格](../positive/prune.md#适用的粗格)，这里只用零场 $\mu$。写 $Y_R=R^3b_R^2$，$X$ 为所有已经选作报告的位置上 $q/\sqrt{Y_R}$，不作空间平滑。$U$ 为若干层内的粗格方向在 $q/\sqrt{Y_R}$ 上的读数。各层有厚度 $w$，写 $n_w=R/w\le j^{A_0}$，每层的方向数至多 $C n_w^{2+3\epsilon_0}$，层数 $O_{A_0}(\log(2j))$，每格胞的方向数有固定上界。可包括单面 $w=1$。方向为正交单位向量，允许有号和格胞的部分支撑。按所在层取
$$
             \sigma_i=n_w^{-e/2},\qquad e=3-2\rho,\quad
              \rho=1+\eta,\qquad
                 \epsilon_0,\eta\le 10^{-5}/(1+A_0).
$$

由[任意轴的线性矩 (1)](axisbound.md#结论)，有
$\|U_i\|_k\le C k^C\sigma_i$。特别 $2p$ 阶长度矩有 $j$ 的固定幂上界。写 $U_i=\sum_x c_{ix}q_x/\sqrt{Y_R}$。对于 $D_\gamma q$，给出全部实坐标的绝对值时，任意两点的乘积均值非负，这是两色独立铁磁条件符号的结论。故对 (1) 所用的 $K$，取给定 $U,X$ 的版本时，有
$$
       K\le\sum_\gamma
          \mathbb E_\mu\left[
           \left(\sum_{i,x}\sigma_i |c_{ix}|
                   D_\gamma q_x/\sqrt{Y_R}\right)^2
                            \ \middle|\ U,X\right] .
$$
逐层用同一线性矩及条件 Jensen，得
$$
           \|K\|_k^{1/2}\le C k^C
                       \sum_w n_w^{1+1.5\epsilon_0-e}
                                  \le C k^C j^{0.0001}.
$$
这里每层的加权绝对系数二阶范数至多 $C n_w^{1+1.5\epsilon_0-e/2}$，而薄层核行和再给 $n_w^{-e/2}$。因此 (2) 中只计 $a,K$ 的部分均已足够。严格地说，余下只需对
$$
         b_1=(1+D+E^2)\mathbf1_{\{D>j^{0.503}\ \text{或}\ E>j^{0.002}\}}
$$
证明 $\mathbb E_\mu b_1\le\exp(-j^{\omega_0})$，某个 $\omega_0>0$ 即可。其余尾项取足够小的固定正幂 $k$ 用 Markov 和 Cauchy，再以更小的 $\omega$ 合并。

这两项都只含**一枚**过去的角导数标签和**一枚**未来的角导数标签，仍然是原图给定信号的核。具体地，对 $u\in A,v\in B$，矩阵元为
$$
      (C_{uv})_{ix}=\frac4{Y_R}\sum_y c_{iy}
              \mathbb E_\mu[s_y^u s_y^v s_x^u s_x^v\mid U,X] .
$$
可以把里面的核换成给定更细的振幅资料后的版本来尝试取上界，代价是提高条件矩。不能直接换成去掉条件后的二荷核。也不要求给出任意单点外场以后的磁协方差符号。
