# 单个联合投影的能量导数

**研究推导，待复核。** 沿用[矩形内外的 Toeplitz 收缩](toeplitz.md)的 $G,P,F_Z,B_Z,\chi,\gamma,\lambda,M,\mu,\nu,\delta$，允许任意外辅助空间。内、外两因子的真实算子记为 $X,Y$。对联合因子上的自伴收缩 $Z$ 写
$$
       D_Z=-i F_Z'(0),\qquad D_{X\otimes Y}=P Y G X P .
$$
第二个等式按线性延拓理解。以下全部时间积分只取一圈 $[-\pi,\pi]$，测度为 $dt/(2\pi)$，以 $U(t)=e^{itG}$ 记时间位移。

## 断言

有 $\kappa>0$，写 $b_R=R^{1-\kappa}$、$W_R=G+b_R$。给定任意联合正交投影 $\Pi$ 和 $P$ 内向量 $\Psi,\Theta$，则
$$
 \boxed{\quad
    |\langle\Theta,D_\Pi\Psi\rangle|
       \le C(\|W_R^{1/2}\Psi\|+\sqrt R\|(1-\Pi)\Psi\|)
             (\|W_R^{1/2}\Theta\|+\sqrt R\|\Pi\Theta\|)
        + C R\big(\|\Theta\|\|(1-\Pi)\Psi\|
                         +\|\Psi\|\|\Pi\Theta\|\big) .
 \quad}                                                             \tag{1}
$$
特别当 $\Pi\Psi=\Psi,\ \Pi\Theta=0$ 时，费用只用两份一阶能量形式加 $o(R)$。所有常数与标号维数无关。证明在 Fourier 变量用一侧正能性及同一份 Fejér 核，不求 $\Pi$ 在时间位移下的算子范数导数。

## 圆周读数

取
$$
          J_M(t)=\left|\sum_{j=0}^{M-1}e^{ijt}\right|^2.
$$
对任一联合自伴收缩 $Z$ 有
$$
 \begin{split}
    \int J_M\chi^2\,\|F_Z(t)\xi\|^2
                           &\le M(1+O(R^{-\delta}))\|\xi\|^2,       \tag{2}\\
    \int J_M\chi^2 F_Z(t)&=M P Z P-D_Z+O(R^{1-\kappa}).             \tag{3}
 \end{split}
$$
这里和下文取 $\kappa>0$ 足够小。给出频尾细节以区分低频格宽和真实谱的连续取值。对任意固定实 Gevrey 阶 $1/\nu$ 窗 $g$ 支在 $(-\pi,\pi)$ 内，按 $e^{int}$ 展开 $g F_Z$。因 $G\ge0$，负频率 $n<0$ 的系数范数至多
$$
                          C e^{C R^\mu-c|n|^\nu}.                    \tag{4}
$$
事实上积分把中间的 $e^{itG}$ 换成 $\widehat g(n-G)$。在 $P_{h_1}$ 外该函数为标量，留下的有界项两端在 $P_{h_1}$ 内。按[两种核展开 (3)](toeplitz.md#次指数的幂次)逐项估计即可。

对 $n>M/2$，用[反次序 (4)](toeplitz.md#次指数的幂次)
$$
           F_Z(t)=U(t)F_Z(t)^* U(t)+O(e^{-cR^\nu}).
$$
在右边 $F_Z(t)^*$ 上先乘一份在 $g$ 支撑上为一的同阶稍宽窗，其正频尾由 (4) 控制。另一个乘子是
$g(t)\, U(t)(\,\cdot\,) U(t)$，只作用于 $P$ 内的矩阵。因 $2\|G P\|\le M/50+O(1)$，此乘子在 $|k|>M/8$ 的 Fourier 系数为 $O(e^{-c|k|^\nu})$。可对
$T\mapsto kT-GPT-TPG$
用 Neumann 级数逆，分部 $j$ 次得到 $C^{j+1}(j!)^{1/\nu}|k|^{-j}$。由卷积可知 $n>M/2$ 时 $g F_Z$ 的系数至多 $C e^{-c' R^\nu}$。对 $g B_Z$ 同理，因 $B_Z=U(-t)F_Z$，只多一个谱宽至多 $M/100+O(1)$ 的端点乘子，阈值可在上述推导中稍作调整。对 $|n|>C_0 R$，$C_0$ 足够大时，不用反次序，直接按原 (1) 的谱乘子及分部估计，得到 $Ce^{C R^\mu-c|n|^\nu}$。故上述阈值以外的各尾加任意固定次幂仍可求和。

在[Toeplitz 估计 (2)](toeplitz.md#结论)中使用对应 $\chi B_Z$ 的 Fourier 压缩。取输入为 $\xi\sum_{j=0}^{M-1}e^{ijt}$，舍掉的输出频率须用到 $|n|>M/2$ 的系数，故以指数精度可略。由 Parseval 和 $\|B_Z(t)\xi\|=\|F_Z(t)\xi\|$ 得 (2)。还可取输入为 $-2M$ 至 $2M$ 的整段同一个向量乘上线性相位。在 $-M$ 至 $M$ 的每个输出坐标，求和后除去该线性相位，都是同一指定时刻的 $\chi B_Z$ 作用于此向量，只有指数小尾。比较输入输出范数即得
$$
                        \sup_t\|\chi(t)F_Z(t)\|\le C.               \tag{5}
$$

$J_M$ 的第 $n$ 个系数为 $(M-|n|)_+$。对 $\chi^2F_Z$ 的 Fourier 级数，把此权换成 $M-n$，即得 (3) 中前两项。高频尾由上面的估计忽略。对于负频，选 $\mu/\nu<\tau<1$，$n<-R^\tau$ 的尾由 (4) 忽略。其余负频多出的 $2|n|$ 项用 (5) 及
$\|\sum_{j=1}^k j e^{ijt}\|_{L^1}\le C k\log(2+k)$
给 $O(R^\tau\log R)$，后一个初等界由 Dirichlet 核分部求和即可。取 $0<\kappa<\min(1-\tau,\delta)$，得 (3)。同理对没有中间插入的 $U(t)P=F_I(t)$ 适用。另有 $\int J_M\chi^2=M+O(1)$，因为窗在零附近为一。

## 两侧能量的几何平均

令 $F=F_\Pi,\ D=D_\Pi$。在零点对反次序式求导有
$$
                D+D^*=GP\Pi P+P\Pi P G+O(e^{-c R^\nu}).             \tag{6}
$$
由 (2)、(3)、(6)，
$$
 \begin{split}
  \int J_M\chi^2\|F(t)\Psi-\Psi\|^2
      &\le C\big(\|W_R^{1/2}\Psi\|^2+R\|(1-\Pi)\Psi\|^2\big),\\
  \int J_M\chi^2\|F(t)\Theta\|^2
      &\le C\big(\|W_R^{1/2}\Theta\|^2+R\|\Pi\Theta\|^2\big).         \tag{7}
 \end{split}
$$
确实首式的常数项与主交叉项只剩 $2M\|(1-\Pi)\Psi\|^2$，导数的实部由 (6) 给出，其误差项
$|\langle G\Psi,(1-\Pi)\Psi\rangle|$
至多 $C\sqrt R\|G^{1/2}\Psi\|\|(1-\Pi)\Psi\|$。对 $1-\Pi$ 使用首式，注意
$F_{1-\Pi}=U P-F$，以及
$$
              \int J_M\chi^2\|(U(t)-1)\xi\|^2
                            \le C\|W_R^{1/2}\xi\|^2,                \tag{8}
$$
即得次式。(8) 亦可用 $\min(2,|t|E)$ 逐谱直接积分。

为控制导数的反自伴部分，写
$$
          a(t)=\langle\Theta,F(t)\Psi\rangle,\qquad
          c(t)=\langle F(t)\Theta,\Psi\rangle .
$$
按反次序比较，省略 $O(e^{-cR^\nu})\|\Theta\|\|\Psi\|$ 后有
$$
 \begin{aligned}
       a(t)-c(t)
       &=\langle F(t)(U(t)^*-1)\Theta,U(t)\Psi\rangle
            +\langle F(t)\Theta,(U(t)-1)\Psi\rangle\\
       &=\langle(1-U(t))\Theta,F(t)\Psi-\Psi\rangle
            +\langle F(t)\Theta,(U(t)-1)\Psi\rangle
            +\langle(1-U(t))\Theta,\Psi\rangle .
 \end{aligned}                                                       \tag{9}
$$
第二行用了 $F(t)^*U(t)=U(t)^*F(t)$ 到同一精度。以 $J_M\chi^2$ 积分，前两项按 (7)、(8) 和 Cauchy 不等式估计。最后一项由 (3) 用于 $F_I$ 给出 $\langle G\Theta,\Psi\rangle$ 加 $O(b_R)\|\Theta\|\|\Psi\|$，也受相同几何平均控制。左边由 (3) 恰为
$-\langle\Theta,(D-D^*)\Psi\rangle$
加 $O(b_R)\|\Theta\|\|\Psi\|$。合并 (6) 即得 (1)。这里用到了两个方向的平方差，若只分别对时间导数取算子范数，通常只得到两端较高的一份能量。
