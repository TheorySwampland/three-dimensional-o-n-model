# 低频转移与逐时刻的单位速度

**研究推导，待复核。** 三维最近邻各向同性 XY 在 $\beta_\chi$ 的真自由平面。使用[开口时间段的全纯延拓](../action/unit.md#有界宽的共同复时间)和[整层量子八点图](../modular/quantum.md)，将高斯的实时间平均换成固定宽低频转移，再换成逐时刻的平滑截止演化。这里只在最后一项改变高能谱。

## 频率窗

按原格单位取 $H=-\log A,\ P_\lambda=\mathbf1_{\{H\le\lambda\}}$。单射见[真实低能](radius.md#结论)。固定 $0<v<1$，取 $W$ 为支在 $Q_{\epsilon R}=[-\epsilon R,\epsilon R]^2$ 的任意量子收缩，$Y$ 为 $Q_R$ 的整个补因子和任意辅助空间上的联合收缩。对时间演化 $W(t)=e^{itH}W e^{-itH}$，取
$$
       f(\omega)=\int \check f(s)e^{is\omega}\,ds,\qquad
                       W_f(t)=\int \check f(s)W(t+s)\,ds .
$$
在能量 $a$ 到 $b$ 的矩阵元上乘子为 $f(b-a)$。存在 $\epsilon,\lambda,\sigma,c,C>0$，使对任意 $f\in C_c^\infty(-\sigma,\sigma)$ 都有
$$
 \boxed{\quad
    \sup_{|t|\le vR}\|P_\lambda [W_f(t),Y]P_\lambda\|
       \le C e^{-cR}(\|f\|_1+\|\check f\|_1)
                         +2\int_{|s|>cR}|\check f(s)|\,ds .
 \quad}                                                             \tag{1}
$$
特别是 $f$ 可以固定，也可以取 $f(\omega)=f_0(R^\theta\omega)$，$0<\theta<1$，$f_0$ 为任一固定紧支光滑函数。后者在充分大的 $R$ 时适用，误差小于 $R$ 的任意负幂。固定阶时间导数用 $(i\omega)^j f$ 代入即可。

**证明。** 先取 $v<v_1<1$。由[共同全纯图](../action/unit.md#有界宽的共同复时间)及[高斯围道中的调制](../modular/crossing.md#时间零值和频带)，取 $\epsilon,\lambda$ 充分小，有 $\sigma,\Gamma,c_1>0$ 满足
$$
   \left\|P_\lambda
    \left[\int g_R(s)e^{-i\omega s} W(u+s)\,ds,\ Y\right]
                                                    P_\lambda\right\|
           \le e^{-c_1 R},\qquad
    g_R(s)=\frac{e^{-s^2/(4\Gamma R)}}{\sqrt{4\pi\Gamma R}},           \tag{2}
$$
其中 $|u|\le v_1R,\ |\omega|\le\sigma$。调制频率在物理尺度上允许至 $\sigma R$。先在未撤去热隙的两侧读数中用围道，再让 $\lambda$ 所付的指数低于剩余指数。参数均可独立于外部支撑和辅助维数。

在 $W_f(t)$ 的积分中乘 $1=\int g_R(s-x)\,dx$。令 $D=v_1-v$。在 $|x|\le DR$，把 $\check f(s)$ 写回频率积分，置 $s=x+z$，则 (2) 适用，费用至多 $C R e^{-c_1R}\|f\|_1$。在 $|x|>DR$ 保留原 $\check f(s)$，若 $|s|\le DR/2$ 则高斯积分有指数尾，余下直接付 $\check f$ 在 $|s|>DR/2$ 的一阶范数乘二。缩小 $c$ 即得 (1)。该计算还给出后面要用的无中心移位版本
$$
 \|P_\lambda[W_f(0),Y]P_\lambda\|
      \le C e^{-c' R}(\|f\|_1+\|\check f\|_1)
                      +2\int_{|s|>v_2R}|\check f(s)|\,ds,             \tag{3}
$$
其中 $v<v_2<v_1$ 任取。这里在 $x$ 上先取 $|x|\le v_1R$，高斯尾留 $v_1-v_2$ 的余量。

## 改变高能谱

将 $\sigma$ 缩到小于一，固定 $0<w<\sigma/12$，令 $D$ 是实光滑函数，满足
$$
  D(a)=a\ (0\le a\le 4w),\quad
  D(a)=D_\infty\ (a\ge8w),\quad
                     0\le D'(a)\le1\ (a\ge0).
$$
可对 $D'$ 取从一到零的任意光滑单调过渡再积分。令 $W_D(t)=e^{itD(H)}W e^{-itD(H)}$。则缩小 $\epsilon,\lambda$ 后，对任意 $p>0$、任意固定非负整数 $j$ 有
$$
 \boxed{\quad
  \sup_{|t|\le vR}
     \|P_\lambda[\partial_t^j W_D(t),Y]P_\lambda\|
                     \le C_{p,j} R^{-p}.
 \quad}                                                             \tag{4}
$$
这里 $D$ 的低能段和 $\lambda$ 固定于格步单位，可随 $v$ 改变。若 $D$ 属于固定阶 $s_0>1$ 的 Gevrey 类，右侧可换为 $C_j\exp(-c_j R^{1/s_0})$。

### 高频的同层项

取 $0<\lambda<w/10$，$\chi$ 实偶，支在 $(-3w,3w)$，在 $[-2w,2w]$ 恒一。记 $P=P_\lambda,\ U=W-W_\chi(0)$。先有
$$
                  \|P Y U P\|+\|P U Y P\|\le C_p R^{-p}.             \tag{5}
$$
确实，取[较小时间区的整补因子交换](../action/defect.md#结论)所用的固定截止 $D_0$，它在 $[0,1]$ 为恒等，在更大能量不低于一且有界。把 $\epsilon,\lambda$ 再缩到该结论的范围。取紧支光滑 $f_+$，在 $\omega\le w$ 为零，在 $[w,\|D_0\|_\infty+1]$ 等于 $1-\chi(\omega)$。则
$$
      X=\int\check f_+(s) W_{D_0}(s)\,ds,\qquad
                       X P=U P,\qquad P X=0.
$$
逐带检验即可。低能输入时，输出能量至多一的部分正是 $\chi$ 的补，输出能量更高时两边乘子都为一。低能输出时，能量差至多 $\lambda$。故第一项是 $P[Y,X]P$，在 $|s|\le c_0 R$ 用所引交换，在更远处用 $\check f_+$ 的尾。第二项用伴随。对 Gevrey 版本，截止 $D_0$、$\chi,f_+$ 均取阶 $s_0$，用引文末节的[伸缩指数估计](../../ising-iii/band.md#任意严格小于一的伸缩指数)和 Fourier 尾。

### 过渡段的单向传播

以下考虑
$$
                    P Y e^{itD(H)} U e^{-itD(H)}P .
$$
把 $e^{itD(H)}$ 换成 $e^{itD_\infty}$ 的部分由 (5) 控制。其余取 $\eta$ 支在 $(w,9w)$ 并在 $[2w,8w]$ 恒一，令
$$
 g_t(b)=\eta(b)(e^{itD(b)}-e^{itD_\infty}),\qquad
              f_{t,a}(\omega)=g_t(a+\omega)(1-\chi(\omega)),
                             \qquad 0\le a\le\lambda .
$$
则所余正是 $P Y g_t(H) U e^{-itH}P$，因为 $UP$ 的输出能量大于 $2w$。$f_{t,a}$ 的支撑在 $(w,10w)$，对 $a$ 的一阶导数及固定阶 $t$ 导数亦然。因此 $P W_{f_{t,a}}(0)=0$。所有这些函数的一阶范数及 Fourier 一阶范数为至多 $C_j(1+R)^{C_j}$，只需对频率作至多两次微分。对 $|t|\le vR$ 有
$$
              \int_{|s|>v_2 R}
                   |\partial_a^i\partial_t^j\check f_{t,a}(s)|\,ds
                         \le C_{p,j}R^{-p},\quad i=0,1 .              \tag{6}
$$
这是非驻相分部积分。相位可取 $|s|$ 倍的
$(t/|s|)D(a+\omega)-\operatorname{sgn}(s)\omega$，也可将 $D$ 换成常数。括号中相位的导数绝对值至少 $1-v/v_2>0$，高阶导数一致有界。若取 Gevrey 截止，括号中的相位及已除以 $1+R$ 的振幅均有一致的 Gevrey 界。由前引[分部积分递推](../../ising-iii/band.md#任意严格小于一的伸缩指数)， $N$ 次分部积分的上界为
$C_j(1+R) C_j^N(N!)^{s_0}|s|^{-N}$。
取 $N$ 为 $|s|^{1/s_0}$ 的小固定倍数得到伸缩指数尾。

对 (3) 代入 $f_{t,a}$ 及其导数。因 $P W_{f_{t,a}}(0)=0$，遂得
$$
          \|P Y W_{\partial_a^i\partial_t^j f_{t,a}}(0)P\|
                        \le C_{p,j}R^{-p},\qquad i=0,1.
$$
不能把不同 $a$ 处的算子范数直接拼合成控制整个输入带的估计。由微积分基本定理，
$$
  g_t(H) U P =
      W_{f_{t,0}}(0)P+
        \int_0^\lambda W_{\partial_a f_{t,a}}(0)
                                 \mathbf1_{[a,\lambda]}(H)\,da .     \tag{7}
$$
确实输入能量为 $a'$、输出能量为 $b$ 时，右边恰在 $\omega=b-a'$ 处还原 $f_{t,a'}(\omega)$。可先在两端取有限谱分割，再以时间积分及谱投影的强收敛得到等式，固定 $R$ 时各 Fourier 核有一致可积包络。由此可在左边乘 $P Y$ 取得整个算子及其时间导数的任意幂界，也保留上述伸缩指数。右端再乘 $e^{-itH}P$，各阶导数只付固定常数。另一种次序对 $W^*,Y^*$ 取伴随即可。

最后，$W-U=W_\chi(0)$ 在输入或输出取 $P$ 时，其余能量不超过 $3w+\lambda<4w$。故该部分的真实演化和截止演化相同，在 (4) 的两种次序中都能用 (1)。各阶时间导数同理。这就证明了 (4)。

## 只限制输入

对任一 $0<\theta<1$，将[输入端强实现](../action/compact.md#先在全部原始低能输入上提升)的频率窗取作 $f_0(R^\theta\omega)$。其证明所需的整个补因子交换直接由 (1) 给出。因而在任一严格速度余量下，时间范围可取 $|t|\le vR$，只需让 $f_0$ 的 Fourier 一阶范数小于所需的范数上界。实际实现及伴随在某个固定原格能带的输入上有任意幂小的算子范数误差。这里不需要 $\theta>1/2$。

还有一项推论。令 $Z$ 是 $[W_D(t)]$ 在[正则空间](../action/regular.md#单次压缩)中的单次压缩。物理时间保持固定时，$D$ 在全部有限物理能量带上都等于未截断的物理能量所对应的原格函数。故 $Z$ 为正则空间的真实共轭演化。对任意全补因子上的联合收缩 $Y$，由 (4) 的各阶导数和[双侧频谱论证](../equality/probe.md#同层乘法也保留在压缩后)，它与 $Y$ 的两种次序均满足乘积压缩公式。低能中间态的识别对 $Y$ 只用其在正则空间上的压缩，参见[完整外侧的乘积](../action/compact.md#保留整个外因子及其乘积)。这项陈述限于 $W_D$ 或上面的能量转移滤波代表。
