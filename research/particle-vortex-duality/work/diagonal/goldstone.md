# 正时间谱与零横动量留数的交换条件

**研究推导，待复核。** 沿[分离二点的收敛子列](lock.md#物理尺度的锁定)。[固定空间点的时间谱](plate.md#零能原子)已知平台质量在去格距时保持。以下只看删去平台后的量，并在横向作空间积分。该读数可能看到 Goldstone 留数，即使前一个正能量谱在零能没有质量。

## 一维正谱

取任一固定实线性组合 $F_\epsilon$，标号可来自[重标的纵横向](lock.md#从分离值控制更远处)。记 $C_\epsilon(n,y)=E F_\epsilon(0)F_\epsilon(n,y)$，$y\in\mathbb Z^2$。此处 $C_\epsilon$ 表所选标号的二点。也可将同一荷的纵横两式相加，以便读总连通二点。定义
$$
 D_\epsilon(n)
    =2\epsilon\sum_{y\in\mathbb Z^2}
                       [C_\epsilon(n,y)-C_\epsilon(n+1,y)] .
                                                                    \tag{1}
$$
在固定格距上，对每个 $n\ge0$ 该和绝对收敛，且
$$
         D_\epsilon(n)=\int e^{-\epsilon n u}
                                      \,d\mu_\epsilon(u),\qquad
           \mu_\epsilon\ge0 .                                      \tag{2}
$$
可在 $\infty$ 有只影响 $n=0$ 的质量。确实，$C_\epsilon$ 关于时间偶对称，故对 $|y|\ge C(n+1)$，由[二阶差分界](decay.md#反射核的远距导数)，一阶时间差分至多 $C_\epsilon'(n+1)(1+|y|)^{-3}$。在 $\epsilon |y|\ge1$ 时可取 $C_\epsilon'=C/\epsilon$，见[分离微分 (4)](lock.md#从分离值控制更远处)。先把 (1) 换成 $|Q|^{-1/2}$ 乘横向有限盒内一层标号之和的相邻时间配对差。它是真实非负转移 $\lambda$ 的矩，带非负权 $2\epsilon(1-\lambda)$。送盒边长趋无穷，横向的三角权趋一，绝对可和性给极限，$n=0$ 控制总质量，令 $\lambda=e^{-\epsilon u}$ 即得 (2)。

每层的零原子等于[轴向 Fourier 留数](decay.md#识别标量留数)乘 $\epsilon$。这里轴向留数用已经乘过 $\sqrt{A_\epsilon}$ 的 $F_\epsilon$ 计算。可由下节固定 $\epsilon$ 送 $n$ 得到，亦可直接将投影到横动量零的 $(1-\lambda)d\sigma$ 读成 $4\sin^2(t/2)F(t,0)$ 在 $t\to0$ 的极限，前因子正是二。

对任意 $s>0$，令 $C(t,y)$ 为物理坐标的分离极限。则
$$
 \begin{aligned}
        D(s)&=-2\int_{\mathbb R^2} \partial_t C(s,y)\,dy
                     =\int_{[0,\infty)}e^{-s u}d\mu(u),\\
        D_\epsilon(\lfloor s/\epsilon\rfloor)&\longrightarrow D(s).
 \end{aligned}                                                       \tag{3}
$$
因为 $\epsilon n\to s>0$，在横向无穷处可用上述二阶差分给出可积支配，在有限横向盒内由分离极限的导数收敛得到。对正时间加指数权后，$\mu_\epsilon$ 在 $[0,\infty)$ 弱收敛到相应的 $\mu$，理由同[时间谱的紧性](plate.md#零能原子)。$D(s)$ 非负不增，$\lim_{s\to\infty}D(s)=\mu(\{0\})$。这一步没有假定正物理间隔的极限已知全旋转。

## 共同远距极限

对任意 $R=\epsilon|x|\to\infty$，有不依赖格距与方向的一致式
$$
  \boxed{\qquad
          4\pi R\, C_\epsilon(x)
                        -D_\epsilon(\lfloor |x|\rfloor)\to0 .
    \qquad}                                                         \tag{4}
$$
证明取任意违反列，按[共同长波](horizon.md#分离点的共同缩放)取 $L=R$，格步尺度为 $r=|x|$，再抽到方向和所有分离核收敛。记极限径向核为 $B_F$。则对每个 $s>0$，
$$
 \begin{aligned}
 \lim D_\epsilon(\lfloor sr\rfloor)
    &=-2\int_{\mathbb R^2} \partial_t B_F(s,y)\,dy\\
    &=4\pi s B_F(se_1)
      =\int e^{-s u}\,d\rho_F(u) .
 \end{aligned}                                                       \tag{5}
$$
第一行中格步求和归一正确，因为 $L=\epsilon r$。离零紧区的重标差分收敛可直接使用，远端按 (1) 后的二阶差分作统一的 $C_s|y|^{-3}$ 可积支配。第二行用[径向核的积分](horizon.md#谱测度)。取 $s=1$ 与左项的极限相同，矛盾。这证明 (4)。固定 $\epsilon$ 时再用[全方向的格点留数 (1)](decay.md#结论)就得到 (2) 的原子识别。

送 $\epsilon\to0$ 再令 $R\to\infty$，得到
$$
            \lim_{|u|\to\infty}4\pi |u|\,C(u)=\mu(\{0\}).            \tag{6}
$$
这里可按任意违例的 $u_j$，每次先把格距取到使当前分离二点及 (3) 误差足够小。因而即使正物理尺度的完整旋转尚未建立，连续极限的首个远距系数也已存在且与方向无关。在先送格距再送长度的次序中，(5) 的 Laplace 变换恒为 $\mu(\{0\})$，对应的 $\rho_F$ 全部在零点。

## 磁通的系数与两个时间谱

若同一子列上 $M_{\epsilon,b}\to M_b^*$，以 $\mu_T$ 表各 $\mathcal T_{\epsilon,b}$ 的矩阵版本。再取同列连续真磁通的谱，记其除以 $c_e^2$ 后的 Maxwell 留数为 $w$，见[磁通谱](../gauge/spectrum.md#两个随质量单调的量)。则
$$
       w\,\mu_T(\{0\})\succeq
       c_e^{-2}(b\sqrt{M_b^*})_b (b'\sqrt{M_{b'}^*})_{b'}^{\mathsf T}.
                                                                    \tag{7}
$$
确实在先送格距再送物理长度的次序下，磁通谱乘子趋于 $w\Pi_T$，由有界乘子和逐频极限可在 Schwartz 测试上传递。依次在可数稠密的窗和分离标号上作对角选取，得到一条[共同长波序列](horizon.md#共同零质量部分)，其中 $\rho_X=w\delta_0$，而上节已定 $\rho_F=\mu(\{0\})\delta_0$。用该处 (5) 即证 (7)。故这里横向实标号和总连通二点均有严格正的首项。

令 $\nu$ 为同一标号的[固定空间点正能谱](plate.md#零能原子)。则
$$
          \lim_{\eta\downarrow0}\frac{\nu((0,\eta])}{\eta}
                               =\frac{\mu(\{0\})}{4\pi}.           \tag{8}
$$
确实对伸缩测度 $L\nu(d(u/L))$，其正时间 $s$ 的 Laplace 变换为 $L C(Ls e_1)$，由 (6) 趋于 $\mu(\{0\})/(4\pi s)$。仍以较小正时间控制尾，得到该伸缩测度在每个有限区间趋于常数密度。取区间 $[0,1]$ 即得。这里 $\nu$ 在零点无质量，$\mu$ 的零原子控制的是它的**累积分布右导数**。

在去格距前，还有下面的统一式，$\eta\downarrow0$ 时无需对格距另加速率要求，
$$
      \frac{\nu_\epsilon((0,\eta])}{\eta}
         =\frac{1}{4\pi}\int_{[0,\eta]}
                          (1-u/\eta)\,d\mu_\epsilon(u)+o(1).        \tag{9}
$$
确实取 $L=1/\eta$，在任意共同变化列上抽取 (5) 的极限。$\mu_\epsilon$ 按 $u\mapsto Lu$ 推前后，由 (5) 在紧支连续测试上收敛到 $\rho_F$。$\nu_\epsilon$ 也按此推前再乘 $L$，其 Laplace 变换由相邻时间格的单调夹逼趋于
$$
             B_F(se_1)=\frac1{4\pi s}\int e^{-s u}\,d\rho_F(u).
$$
所以后一极限的密度是 $\rho_F([0,v])/(4\pi)$，对 $v$ 积分到一即得 (9)。抽出的子列不影响两边差为零的结论。

## 何时可交换留数

(2)–(3) 直接给
$$
              \limsup_{\epsilon\to0}\mu_\epsilon(\{0\})
                         \le\mu(\{0\}).
$$
沿所选子列，以下四件事等价。

1. $\mu_\epsilon(\{0\})\to\mu(\{0\})$。
2. $\displaystyle\lim_{\eta\downarrow0}\limsup_{\epsilon\to0}
                                \mu_\epsilon((0,\eta])=0$。
3. 对所有同时满足 $\epsilon\to0$、$R=\epsilon|x|\to\infty$ 的序列，$4\pi R C_\epsilon(x)\to\mu(\{0\})$。
4. 对所有 $\eta\downarrow0,\ \epsilon\to0$ 的共同序列，$\nu_\epsilon((0,\eta])/\eta\to\mu(\{0\})/(4\pi)$。

前两条由加正时间权后的弱收敛和零点附近的连续截断得到。若第一条成立，用 (2) 把 $D_\epsilon(\lfloor |x|\rfloor)$ 夹在该层零原子与任意固定正物理时间的 (3) 之间，再送此时间趋无穷并用 (4)，得第三条。反向只需每层取轴距足够大，使 (2) 的读数在该层原子任意小误差内，再用 (4)。

由 (9) 第一、二条给第四条。反向在每个固定层令 $\eta$ 足够小，使三角权积分距该层零原子任意近，故第四条给第一条。

因此固定空间点时间谱的零原子已有[无条件的交换](plate.md#零能原子)。此处取横动量零的留数有 (6)–(9) 和以上等价判据，尚未排除 $\mu_\epsilon$ 在趋零的正能段有额外质量。单靠两边同为距离倒数级的界不足以排除它。
