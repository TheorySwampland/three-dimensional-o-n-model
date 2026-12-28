# 长宽比可随横宽任意增长

**研究推导，待复核。** 用[直周期的两份绕数](straight.md)的两张图，取 W。仍令 $R$ 沿二幂。这里把条件均值公式扩大到任意大的 $K$，包括先在固定 $R$ 送 $K\to\infty$。另有[一张无限时间平稳链](drift.md)，只需其一步表和一个线性方程。

## 一致的局部读数

记 $f,g$ 为[绕数的格点密度 (3)](straight.md#全部横向净位移的格点密度)，$b$ 为给定的 $B$ 值，$T_{R,K}$ 取[零动量热迹](dispersion.md#零横向动量的热迹)。存在与 $R,K$ 无关的 $K_0,c_1>0$，使所有充分大的 $R$、全部整数 $K\ge K_0$ 和 $0<b\le c_1\sqrt K$ 有
$$
 \begin{aligned}
       f(b)&\asymp K^{-1/2},&
             -f'(b)&\asymp b K^{-3/2},\\
       |g(b)+L_X f'(b)|&\le C\epsilon_R\, b K^{-3/2},&
       \epsilon_R&=\exp(-c(\log R)^\delta).
 \end{aligned}                                                       \tag{1}
$$
零投影时可用 $\epsilon_R=R^{-\eta}$。在 $b\in R^{-1}\mathbb Z$ 上，
$$
 \boxed{\quad
        \frac{E[Y_\tau\mid B=b]}b=
                  2t^{l_\tau}d\,\frac{-K f'(b)}{b f(b)}
                                L_X+ O(\epsilon_R).
       \quad}                                                       \tag{2}
$$
系数中除 $L_X$ 外的因子上下界均为正常数。特别 $b=1$ 对应 $k=0$，可先把 $K_0$ 增大到 $c_1\sqrt{K_0}\ge1$。

### 主项

[左右平滑接入](branch.md#首能量的曲率)还给出
$$
               \|A_R(\alpha)\|\ge 1-C\alpha^2
$$
对所有充分小的实 $\alpha$ 一致成立。确实对该段证明中的中板直接用其范数，不需简单本征值的邻域。故在 $|\alpha|\le c/\sqrt K$ 上，$T_{R,K}(\alpha)$ 有共同正下界。另一方面[全频上界 (4)](dispersion.md#零横向动量的热迹)给
$$
    \int_{-\pi R}^{\pi R}|\alpha|^j T_{R,K}(\alpha)\,d\alpha
                         \le C_j K^{-(j+1)/2},\qquad j\ge0.
$$
所以 $f(0)\asymp K^{-1/2}$，$-f''(0)\asymp K^{-3/2}$，四阶导数至多 $C K^{-5/2}$。由偶性和 Taylor 即得 (1) 首行。

### 保留误差的一次零点

用[有偏移的板 (4)](branch.md#平直偏移的解析估计)的 $A=A_R(\alpha),D=D_R(\alpha)$，令 $A_0=A_R(0)$。写 $\Pi_\pm$ 为 $\Pi$ 中的 $w$ 反射偶奇投影。对 $|\alpha|\le1$，
$$
    \|A-A_0\|\le C|\alpha|(1+\log R)^C,\qquad
    \|D-D_R(0)\|\le C|\alpha|\epsilon_R .
$$
可以减小 $\epsilon_R$ 指数中的常数吸收对数。$D_R(0)$ 只在两奇偶部分之间有矩阵元。确实切向反射交换两条弦，$D$ 型半层的额外平移被整层和消去。对 $m\ge2$，有
$$
      \|\Pi_- A^m\Pi_+\|_1
            \le C |\alpha|(1+\log R)^C e^{-c m\alpha^2}             \tag{3}
$$
其中下标一表迹范数。用
$$
       \Pi_- A^m\Pi_+
             =\sum_{j=0}^{m-1}
                      \Pi_- A_0^j (A-A_0) A^{m-j-1}\Pi_+ .
$$
对 $j\ge1$，左因子迹范数由[镜奇隙 (2)](branch.md#时间转移的镜奇部分)及热迹界至多 $C e^{-c j}$。右因子有 $e^{-c'(m-j-1)\alpha^2}$ 的算子范数上盖。$j=0$ 时把右因子改用迹范数。取较小的指数常数即可求和，另一个方向取伴随。

[两份逆变换 (3)](straight.md#全部横向净位移的格点密度)的误差乘子恰为
$$
          J_{R,K}(\alpha)-i\alpha L_X H_{R,K}(\alpha)
             =\frac{\operatorname{Tr}(D A^{K-1})}{T_{R,K}(0)} .
$$
对 $|\alpha|\le1$，用 (3) 处理 $D_R(0)$，余项直接用 $A^{K-1}$ 的迹范数，得
$C|\alpha|\epsilon_R e^{-c K\alpha^2}$。在 $1\le|\alpha|\le\pi R$，用[带权插入 (2)](dispersion.md#两侧估计)及任意次的频率上盖，在每个共同本征态上留出一份 $A$ 的热量，剩下的 $K-1$ 份有 $e^{-c(K-1)}$ 界。故该段总上盖为 $C(1+|\alpha|)^{-4}\epsilon_R e^{-c K}$。逆变换使用奇性及 $|\sin(b\alpha)|\le b|\alpha|$，得 (1) 第二行。这一项保留 $|\alpha|$ 才允许 $K$ 无上限。

## 先送时间长度

取固定的充分大 $R$ 和 $b=1$，令
$$
             D_R^*=R E''(0),\qquad
             L_R^*=\frac{R^3}{i} X'_0
$$
来自[单位荷首态 (1)](branch.md#结论)。有
$$
      \boxed{\qquad
              \lim_{K\to\infty} E^\circ Y_\tau
                            = 2t^{l_\tau}d\,L_R^*/D_R^* .
              \qquad}                                               \tag{4}
$$
确实固定 $R$ 后，在零点小邻域内 $A_R$ 的首值单重，和其余谱有正隙。$T_{R,K}$ 的首项为
$\exp[-KR(E(\alpha)-E_*)]$，其余项有固定的指数上盖。$T_{R,K}(0)\to1$。$J_{R,K}$ 对应的首项只多乘 $R^3 X_\alpha$，其余项也有同样的指数尾，由有界板及一份热迹即可。离开邻域按色散界也有指数尾。由
$$
       R(E(\alpha)-E_*)=D_R^*\alpha^2/2+O_R(\alpha^4),\qquad
       R^3 X_\alpha=i L_R^*\alpha+O_R(\alpha^3),
$$
在逆变换中取 $\alpha=u/\sqrt K$，用正二次下盖作控制，得
$\sqrt K f(1)\to(2\pi D_R^*)^{-1/2}$，
$K g(1)/f(1)\to L_R^*/D_R^*$。第一项积分用余弦，第二项用正弦的一次项。代入条件均值即为 (4)。没有断言固定 $R$ 的同荷全谱隙可随 $R$ 一致使用。
