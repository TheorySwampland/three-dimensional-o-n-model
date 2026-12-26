# 截锥的高质量频率读出整锥角差

**研究推导，待复核。** 取[抛物线截锥](parabola.md)及[过去锥质量乘子](multiplier.md)的三维 XY 磁场极限。要求全磁场精确尺度律，$1/2<\Delta<1$。这里的高频专指质量对数的 Fourier 变量，在固定物理动量窗内也可测。设 $b(\tau)$ 是[截锥式 (2)](parabola.md#结论)中质量导数的乘子，$0\le b\le1$。

## 结论

整过去锥的图正差 $J^-(\xi)$ 在一次空间上为常数 $\gamma\in[0,\infty]$ 乘 $\|\xi\|^2$。由[整锥式 (1)](multiplier.md#结论)，乘子在全部伸缩下不变即得。若 $\gamma<\infty$，则对任意 $0<c<C<\infty$，
$$
              \lim_{d\to\infty}\int_{cd}^{Cd} b(\tau)\,d\tau
                      =\frac{\gamma}{\pi}\log(C/c).                   \tag{1}
$$
若 $\gamma=\infty$，每个这样的积分都趋于无穷。因而只要某一个固定倍频段的积分下极限为零，磁场就共形。特别地，只需 $\int_1^\infty b(\tau)\,d\tau<\infty$，即在有界质量对数区间上压缩后的正频部分有有限迹。此处没有证明该迹上界。

## 将截面向过去送

仍用 $u,v,y$，$p,k,m$ 和 $\alpha=2\Delta-1$。用 $T_u(-d)$ 将 $F_d$ 的锥尖平移至零，所得开区 $G_d$ 递增到整个过去锥。任取 $\xi$ 在 $p>0,m>0$ 内光滑紧支。由[差的质量导数表示](parabola.md#结论)，$J_d$ 表示 $G_d$ 的全词与一次的图差积分时，有
$$
 \frac{J_d(\xi)}{2\pi}=\frac1d
      \int dp\,dk\,d\tau\ b(\tau)
       \left|\mathcal M_m\partial_m\big(e^{id(m^2+k^2)/(4p)}
                                            \xi(p,k,m)\big)(\tau)\right|^2 .
                                                                         \tag{2}
$$
而且
$$
                           J_d(\xi)\longrightarrow J^-(\xi).           \tag{3}
$$
确实，各图投影分别强收敛。将全词投影平方与一次投影平方各自减去 $G_{d_0}$ 的一次投影平方，$d\ge d_0>0$，所得两项均非负递增。第二项积分极限有限，因为 $\xi$ 对一次过去锥及初始一次截锥的模生成元都有有限绝对一阶矩，前者为[一次伸缩](../modular/cone.md#未来锥的一次空间)，后者用[一次微分 (3)](parabola.md#一次生成元)和平移。故两次单调收敛后可相减。这个论证不要求整个过去锥标准。

## 只剩一个驻点

以 $r=\log m,\ s=\tau/d$ 记 (2) 中的变换为 $Z_d(p,k,s)$。去掉与 $r$ 无关的相位后，
$$
 Z_d=\frac1{\sqrt{2\pi}}\int_{\mathbb R}
 e^{id(e^{2r}/(4p)-sr)}e^{\alpha r/2}
 \left[\partial_m\xi(p,k,e^r)+\frac{id e^r}{2p}\xi(p,k,e^r)\right]dr .
$$
在 $s$ 的任一正紧区间，令 $m_s=\sqrt{2ps}$，则
$$
              \frac1d|Z_d|^2
             =\frac{m_s^\alpha}{4p}|\xi(p,k,m_s)|^2+O_\xi(d^{-1}) .   \tag{4}
$$
相位一阶导数为 $e^{2r}/(2p)-s$，驻点 $\log m_s$ 上二阶导数为 $m_s^2/p$。局部作带符号平方根换元使相位为常数加 $w^2/2$，Jacobian 在零点为 $\sqrt p/m_s$。对光滑振幅 $g$，二次相位积分除以 $\sqrt{2\pi}$ 后为 $e^{i\pi/4}d^{-1/2}(g(0)+O_g(d^{-1}))$，由 Fourier 反演后用 $|e^{-i\lambda^2/(2d)}-1|\le\lambda^2/(2d)$ 即得。对两个振幅分别应用，余处反复分部积分，给出 (4)，误差在投影支撑上统一。

若 $[c,C]$ 的内部包含 $\xi$ 支撑上的全部 $m^2/(2p)$，则在此区间外 $|Z_d|\le C_{\xi,n}d^{1-n}(1+|s|)^{-n}$，任意固定 $n$ 均可，故其对 (2) 的贡献趋零。令
$$
      d\nu_d(s)=d\,b(d\cdot s)\,ds,\qquad
      A_\xi(s)=\int dp\,dk\,\frac{m_s^\alpha}{4p}|\xi(p,k,m_s)|^2 .
$$
由 (2)–(4) 得
$$
         \frac{J_d(\xi)}{2\pi}
             =\int_c^C \big(A_\xi(s)+O_\xi(d^{-1})\big)d\nu_d(s)+o(1),
     \qquad
            \|\xi\|^2=2\int_0^\infty A_\xi(s)\,\frac{ds}s .            \tag{5}
$$

## 读出任意倍频段

任意光滑紧支于正半轴的 $\psi$ 都可让 $A_\xi=|\psi|^2$。取
$$
  \xi(p,k,m)=2\sqrt p\,m^{-\alpha/2}
                      \chi(p,k)\psi(m^2/(2p)),\qquad \int|\chi|^2dp\,dk=1,
$$
$\chi$ 光滑紧支于 $p>0$。若 $\gamma=\infty$，取 $\psi\ne0$ 严格支在 $(c,C)$ 内，则 (5) 左边趋无穷，故 $\nu_d([c,C])\to\infty$。

若 $\gamma<\infty$，先取 $\psi$ 在指定紧区间上等于一，(2) 被积量非负，(4) 在该区间的 $p,k$ 积分至少为 $1/2$，所以 $\nu_d$ 的质量局部一致有界。于是 (5) 中的误差趋零，得到
$$
             \int |\psi(s)|^2\,d\nu_d(s)
                        \longrightarrow \frac{\gamma}{\pi}
                              \int |\psi(s)|^2\,\frac{ds}s .
$$
光滑内外逼近区间即得 (1)。由[全质量正下界](multiplier.md#从一段模时间传到全部质量)，若整磁场非共形则 $\gamma>0$。

最后，将 $h$ 换为对数坐标中的 $e^{\alpha r/2}h(e^r)$。在任意正长度有界区间 $I$ 压缩 $B$ 的 $1\le\tau\le T$ 部分，迹恰为 $|I|(2\pi)^{-1}\int_1^T b(\tau)d\tau$，将正算子写成带权 Fourier 变换的平方即可。取 (1) 的二进区间求和，非共形时该迹至少按 $\log T$ 增长。这里是一份质量导数的压缩算子，未将其迹认作格点的热迹或熵。
