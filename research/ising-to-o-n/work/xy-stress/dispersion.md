# 单位荷带的横向动量和实偏移

**研究推导，待复核。** 用[平直角的有限柱](holonomy.md)，取 W。以下在两种时间方向上同时给出单位荷首值到非零动量的隙。先用任一已校准的固定大模板，完全不需要半径一正号。证明把层角 Fourier 基中的**系数相位**取整数倍。它不改变向量的范数或总荷。

## 记号

$R$ 沿二幂，$\nu,w,d$ 见[整层公式](section.md)。横向周期为 $Rw,R e_3$，$P_\alpha$ 表实偏移 $\alpha w/(dR)$ 的整步转移，按无偏移首值归一，$P=P_0$。总荷取一。无偏移时该荷上的首值写作 $e^{-E_*}$，由[总荷一的首态](holonomy.md#平均错缝)有 $R E_*\le C$ 且其动量为零。给定 $P_\alpha$ 的单位共同本征态 $a$，能量为 $E_a$，$w$ 平移相位为 $p_a$，可同时对角化第三轴平移。定义
$$
        \xi_a=R\,[p_a-\alpha/R],\qquad
                   [u]\in(-\pi,\pi],\quad [u]=u\bmod 2\pi .
$$
这里的 $E_a$ 与 $a$ 都容许依赖 $\alpha$。正谱之外不需选基。

## 两侧估计

存在 $c_0>0$，且对任意 $\epsilon>0$ 存在 $C_\epsilon<\infty$，使所有充分大 $R$、所有实 $\alpha$ 及上述 $a$ 都有
$$
  \boxed{\qquad
     R(E_a-E_*)\ \ge\ c_0\min(\xi_a^2,1),\qquad
                   |\xi_a|\le C_\epsilon e^{\epsilon R E_a}.
          \qquad}                                                   \tag{1}
$$
特别在 $\alpha=0$，所有 $p_a\ne0$ 的能量比单位荷首能量至少高 $c_0/R$。没有用同荷零动量内的隙。对任一[整层公式](section.md#几何与结论)中的 $X$，
$$
   \left|R^3\langle\bar X^\alpha\rangle^\alpha_{aa}
                    + i L_X \xi_a\right|
                 \le C_\epsilon e^{-c_\epsilon(\log R)^\delta}
                                          e^{\epsilon R E_a}.       \tag{2}
$$
当 $L_X=0$，右边的首个指数因子可换成 $R^{-\eta}$。

### 协变动量

先写 $\alpha=\alpha_0+2\pi j$，$|\alpha_0|\le\pi$。取格点角
$\theta'_x=\theta_x-2\pi j\,w\cdot x/(dR)$ 即回到 $\alpha_0$。这个转角按横向周期单值，沿 $\nu$ 无变化。新表示中态函数为 $a(\theta'+2\pi j\,w\cdot x/(dR))$，故相位变成 $p_a-2\pi j/R$。两份局部平直读数精确对应，$\xi_a$ 不变。

因此只需在 $|\alpha|\le\pi$ 追踪[平移得分](holonomy.md#屏蔽及共同平移)。共同移动一格时的逆变换作用于任意单位荷的上端函数，给出 $e^{-i(p_a-\alpha/R)}$。在板上只取对角元，整步移位不改变矩阵元，两次过渡的组合仍只付系数 $1/2$。照[整层证明 (5)、(8)–(9)](section.md#读出应力)，对正基准 $U_\tau$ 有
$$
      R^3\langle\bar U_\tau^\alpha\rangle^\alpha_{aa}
             = l_\tau R\big(e^{-i\xi_a/R}-1\big)
                + O_\epsilon\big(e^{-c_\epsilon(\log R)^\delta}
                                              e^{\epsilon R E_a}\big).
$$
$l_\tau=L_{U_\tau}>0$。左边按局部预测至多为 $C_\epsilon e^{\epsilon R E_a}$。用 $|e^{iu}-1|\ge2|u|/\pi$ 于 $|u|\le\pi$，得 (1) 第二项。现在 Taylor 余项至多 $C\xi_a^2/R$，取 $\epsilon/2$ 的上盖即可消去。对 $X-(L_X/l_\tau)U_\tau$ 用与原来相同的[固定模板严格余幂](../xy-cft/stress/ratio.md)及平直角下的端态比较，得 (2)。

### Fourier 系数只改相位

在层角 Fourier 基写
$$
                  a(q)=r(q)e^{i\gamma(q)},\qquad r(q)\ge0 .
$$
$P_\alpha(q,q')$ 是和 $\sum_j c_j e^{i\alpha v_j}$，其中 $c_j\ge0$，在 $\alpha=0$ 时即为 $P(q,q')$。确实将整步内的每条键含两个半层因子作有向展开，保留满足两端给定 Fourier 指标和内层平衡的项。$v_j$ 是对应表的横向净位移除以 $dR$ 时与 $w$ 的点积。对 $a$ 求 Rayleigh 商后绝对收敛，因为绝对和是 $\langle r,P r\rangle\le e^{-E_*}$。

对正整数 $m$，取 $a_m(q)=r(q)e^{im\gamma(q)}$，零系数不变。它仍为单位荷一的单位向量，平移相位是 $m p_a\bmod 2\pi$，因为平移只置换 $q$。记 $\lambda_*=e^{-E_*}$，则
$$
 \begin{aligned}
   0\le\lambda_*-\langle a_m,P_{m\alpha} a_m\rangle
       &\le m^2(\lambda_*-e^{-E_a}).
 \end{aligned}                                                       \tag{3}
$$
下界由逐项取模。上界先留下 $\lambda_*-\langle r,P r\rangle\ge0$，其余各项将
$1-\cos(m\vartheta)$ 上界为 $m^2(1-\cos\vartheta)$，
$\vartheta=\gamma(q')-\gamma(q)+\alpha v_j$。

由 (1) 第二项已知，在一切偏移的 $E\le E_*+1/R$ 带内都有 $|\xi|\le B_0$，取 $B_0\ge1$。若 $|\xi_a|>B_0$，已得所需隙。若 $0<|\xi_a|\le B_0$，取
$$
                    m=\lfloor B_0/|\xi_a|\rfloor+1 .
$$
于是 $B_0<m|\xi_a|\le2B_0<\pi R$，在 $a_m$ 所在动量及偏移上没有上述能带的谱。把这一上界用于 (3)，得
$$
     1-e^{-1/R}\le m^2\big(1-e^{-(E_a-E_*)}\big).
$$
这就给出 (1) 第一项的二次下界。$\xi_a=0$ 时只用逐项取模。

## 零横向动量的热迹

令 $\Pi$ 投到总荷一且 $U=1$，第三轴动量任意。记
$$
              A_R(\alpha)=e^{R E_*}\Pi P_\alpha^R,\qquad
              T_{R,K}(\alpha)=\operatorname{Tr}A_R(\alpha)^K
                    \qquad(K=1,2,\ldots).
$$
对实 $\alpha$，$A_R(\alpha)$ 是正压缩。存在 $c>0$ 使
$$
 \boxed{\begin{aligned}
     1&\le T_{R,K}(0)\le C,\\
     0&\le T_{R,K}(\alpha)\le
          C_j (1+|\alpha|)^{-j}
              \exp[-c(K-1)\min(\alpha^2,1)]\qquad (|\alpha|\le\pi R)
 \end{aligned}}                                                      \tag{4}
$$
对每个固定 $j\ge0$ 成立。确实在此区间 $|\xi|=|\alpha|$。先用 (1) 第二项及[热迹界 (3)](holonomy.md#有偏移的板)控制 $T_{R,1}$ 的任意次带权和，再将其余 $K-1$ 份用 (1) 第一项。无偏移时 $A_R(0)$ 有首值一。

还需一份靠近零的下界。对每个 $\varepsilon>0$，有固定 $\rho>0$，对所有充分大的 $R$ 及全部 $K$，
$$
             T_{R,K}(\alpha)\ge e^{-K\varepsilon}
                                  \qquad(|\alpha|\le\rho).           \tag{5}
$$
事实上每个固定 $m$，$T_{R,m}(\alpha)/T_{R,m}(0)$ 是[平均错缝 (5)](holonomy.md#平均错缝)的特征函数，取 $n=m R$。由该文的指数矩，它在零点一致连续。故对 $m$ 固定充分大，取 $\rho$ 使 $T_{R,m}(\alpha)\ge1/2$，则
$$
           1/2\le \|A_R(\alpha)\|^{m-1}T_{R,1}(\alpha)
                              \le C\|A_R(\alpha)\|^{m-1}.
$$
在取 $\rho$ 前先使 $(2C)^{-1/(m-1)}\ge e^{-\varepsilon}$ 即可。这里各常数均不依赖待测的 $K$。
