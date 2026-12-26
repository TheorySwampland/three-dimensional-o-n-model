# 远横窗能量的全部矩与图范数

**条件推导，待复核。** 在[条件动量](direction.md)的 W、H、单盒 (P)、磁四点共形及 $B_{\rm mag}=0$ 下，用
$$
    H=P_u,\qquad p=P_v,\qquad
      \xi(a)=e^{-aH-p}\phi(0)\Omega,\qquad a>0,
$$
沿用同一实磁分量。$\phi(0)\Omega$ 仅为真空分布，热因子使 $\xi(a)$ 为普通向量。取实非负非零 $h\in C_c^\infty((0,\infty))$，令
$$
         V_R(h)=R^2 P_{h(\cdot/R)},\quad Z=V_R(h),\quad
          \tau=\tau_*,\quad g=\Delta-\tau/2,\qquad
          |h'|^2\le K h .
$$
$K$ 可取 $2\|h''\|_\infty$。下文常数可依赖于 $h$。对整数 $n\ge1$ 写
$$
                      m_n(a)=\langle\xi(a),Z^n\xi(a)\rangle .
$$
则存在 $C>0$，对一切 $R,a>0$ 有
$$
 \boxed{\quad
      R^\tau m_n(a)
         \le C \left(\frac K8\right)^{n-1}
             \frac{(n!)^2\Gamma(2-g)}{\Gamma(n+1-g)}\ a^{n-g}.
       \quad}                                                       \tag{1}
$$
而 $R^\tau m_1(a)$ 趋于正常数乘 $a^{1-g}$。在 $Z^{1/2}\xi(a)$ 的归一态中，$Z$ 的谱律因而有一致指数矩，任取正指数小于 $8/(Ka)$，只须 $R$ 充分大。这里读的是远窗本身的能量乘 $R^2$，与[总光向动量的条件律](direction.md#条件动量)不同。

此外对每个 $a>0$，
$$
       R^\tau\int_0^a H[Z\xi(s)]\,ds \le C a^{2-g},
       \qquad
       R^\tau\|(e^{-itZ}-1)\xi(a)\|^2
                     \le C t^2 a^{2-g} .                            \tag{2}
$$
第一式给整段的能量形式上盖。第二式在任何给定 $t$ 有 $O(R^{-\tau})$ 的范数平方损失，线性项可用 (1) 取回。

## 能量切开

对 $n\ge2$，有
$$
      m_n'(a)+2H[Z^{n/2}\xi(a)]
          =\frac{n^2}{8}
                 \left\langle \xi(a),
                         Z^{n-2} V_R(|h'|^2)\xi(a)\right\rangle .
                                                                    \tag{3}
$$
先限在 $p$ 的有界谱段，此时 $Z$ 有界。[光面精确速度](../action/speed.md#结论)给出 $H[e^{-itZ}w]$ 的二次项为 $\langle w,V_R(|h'|^2)w\rangle/4$。因此在 $H$ 形式域，对 $Z$ 的任一实多项式 $P$，
$$
       H[P(Z)w]-\Re H(w,P(Z)^2w)
                     =\tfrac14
               \langle w,P'(Z)^2 V_R(|h'|^2)w\rangle .
$$
这里 $H(\cdot,\cdot)$ 为极化形式。可先由有界谱段上的 Fourier 积分知道 $Z$ 保持形式域，再对两槽相位展开。在 $P(Z)$ 的双交换子中，提出两份 $Z$ 的双交换子，两个除差因 $V_R(|h'|^2)$ 与 $Z$ 交换而变成同点导数，见[局部相位的除差](../modular/pencil.md#局部相位的精确系数)。对 $w\in\operatorname{Dom}H$，用 $P,P'$ 一致逼近任意实 $C^1$ 函数及其导数，对差的上述等式给形式图范数 Cauchy，故可取 $P(z)=z^{n/2}$，$z\ge0$。

取 $w=\xi(a)$ 的截断，$H\xi(a)=-\xi'(a)$，便有 (3)。由 $Z,V_R(|h'|^2)\lesssim_R p$，此式中右侧及两槽求导项去截断后绝对收敛。$p$ 约化 $H$ 的形式，故有界带上的正能量项取单调极限，给完整形式域结论。

## 初始端和递推

在 (3) 中所需的起始界为
$$
     R^\tau m_1(a)\le C a^{1-g},\qquad
     \lim_{a\downarrow0}m_n(a)=0\qquad(R\ \text{固定}).
$$
首式由[热磁剖面 (4)](profile.md#正剖面及恢复)及[远端上界](tail.md#横向光面密度在远端的扭率上盖)代入 $y=Rz$，$z$ 在 $h$ 的紧支撑。因为 $\rho_0$ 在零附近有界，可在整个正轴用 $C|y|^{-3-\tau}$ 作上盖。固定 $a$ 的非零首项由[远端正核 (1)](direction.md#远端的正核)给出。对于 $n>1$，用 $Z^n\le (R^2\|h\|_\infty p)^{n-1} Z$；吸收额外的 $p$ 权只须把 $\xi(a)$ 中的 $e^{-p}$ 换成 $e^{-p/2}$。同一首式在此固定参数下依旧成立，故初始值为零。

于是
$$
         m_n(a)\le\frac{K n^2}8\int_0^a m_{n-1}(s)\,ds .
$$
递推即 (1)。保留 $n=2$ 的能量项再积分得到 (2) 第一式。另用 $|e^{-itz}-1|\le |t|z$ 及 (1) 的二阶给第二式。指数矩只须对 $m_{n+1}$ 除以 $m_1$ 再按指数级数求和，因 $\Gamma(n+2-g)/\Gamma(n+2)$ 只损失固定幂。

由同一估计，$R^{\tau/2}Z\xi(a)$ 在原空间有界且弱趋于零。确实对任一 $w\in\operatorname{Dom}P_{y^2}^{1/2}$，
$$
     R^{\tau/2}|\langle w,Z\xi(a)\rangle|
                \le \|Z^{1/2}w\|\sqrt{R^\tau m_1(a)}
                           \longrightarrow0
$$
由 $R^2h(y/R)\lesssim y^2$ 支配。这还不能使该列的能量形式趋于零。
