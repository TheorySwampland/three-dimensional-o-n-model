# 单点高斯空间上的抛物线漂移极限

**研究推导，待复核。** 三维自由 XY 在 $\beta_\chi$，取 [W](../normalization.md)，使用[倒置振子](../modular/oscillator.md)、[抛物线漂移](../modular/drift.md)及[单点能量空间的高斯场](../modular/weyl.md)。不用压强条件。以下不要求正半径的算子笔强交换，也不预设其一次项能定义为自伴算子。

## 结论

写 $\mathcal M=M(W)$ 为磁楔代数，$p=P_v,\ H=P_u$。在 $p>0$ 上用[外楔交半径](../atlas/causal.md#三种半径) $R=\widehat R$，其余记号为
$$
        H=\frac{-\partial_Y^2+\mathsf M^2}{4p},\qquad
        Q=p(Y^2+R^2),\qquad
        \mathcal K_0=\ker R,\qquad
        \mathcal L=L^2(dp/p\,dY)\otimes\mathcal K_0 .
$$
这里 $\mathsf M$ 为物理质量，未要求它约化 $\mathcal K_0$。对 $s>0$ 置
$$
       V_s(t)=\exp(it H_s/s),\qquad
       H_s=e^{isQ}\overline{(H-s^2Q)}e^{-isQ},\qquad
       D_t g(p,Y)=e^{-t/2}g(p,e^{-t}Y).
$$
[区域包含 (1)](../modular/drift.md#抛物线的精确速度)给 $V_s(t)\mathcal M V_s(-t)\subset\mathcal M$ 当 $t\ge0$，并且 $V_s(t)$ 保持真空。

在磁空间中有自然嵌入的对称 Fock 空间 $\mathcal F=\bigoplus_{n\ge0}\mathcal F_n$，其单粒子空间 $\mathcal F_1=\mathcal L$，由上述高斯场在真空中生成。用 $\Gamma$ 表对每个粒子同时作用的二次量子化。则
$$
 \boxed{\qquad
        \lim_{s\to\infty}V_s(t)\xi
            =\Gamma(D_t\otimes1)\xi\qquad(\xi\in\mathcal F,\ t\in\mathbb R).
            \qquad}                                                \tag{1}
$$
另设 $G_t$ 是将 $(u,v,y)$ 送到 $(e^{2t}u,v,e^t y)$ 的物理酉。其在重数空间 $\mathcal K$ 上留下[伸缩群](../atlas/causal.md#三种半径) $S_t$，记 $S_t^0=S_t|_{\mathcal K_0}$。那么
$$
      G_t|_{\mathcal F}=\Gamma(D_t\otimes S_t^0),\qquad
      G_{-t}V_s(t)\xi\longrightarrow
                    \Gamma(1\otimes S_{-t}^0)\xi\quad(\xi\in\mathcal F).
                                                                    \tag{2}
$$
特别重要的是从两粒子起，$\mathcal F_n$ 已完全位于正半径。这会把单点标签的伸缩接到[正半径的一次项](sum.md)。

## 零半径的短热时间

对 $w\in\mathcal K_0$，有
$$
      \tau^{-1}\|R^2 e^{-\tau\mathsf M^2}w\|
                      \longrightarrow0\qquad(\tau\downarrow0).       \tag{3}
$$
确实由[外楔交的质量传播](../modular/pencil.md#局部相位的精确系数)，当 $|a|<r$ 时 $\mathbf1_{[r,\infty)}(R)\cos(a\mathsf M)w=0$。故对余弦作高斯积分，
$$
       \|\mathbf1_{[r,\infty)}(R)e^{-\tau\mathsf M^2}w\|
            \le \|w\|\frac1{\sqrt{4\pi\tau}}
                  \int_{|a|\ge r}e^{-a^2/(4\tau)}\,da.
$$
在 $r=\sqrt\tau z,\ z>0$ 固定时，左边还至多是 $\|(e^{-\tau\mathsf M^2}-1)w\|$，故趋零。取平方，乘 $4z^3$ 后积分，由支配收敛得到 (3)。此估计允许单点标签根本不在质量的形式域中。

## 在单粒子上作强极限

先取 $g\in C_c^\infty((0,\infty)\times\mathbb R)$ 及 $w\in\mathcal K_0$。令 $g_t=D_tg,\ \tau=1/(4ps)$，用下列真向量作有向时间比较，
$$
        \zeta_s(t)=g_t(p,Y)e^{ispR^2} e^{-\tau\mathsf M^2}w.
$$
它在 $s\to\infty$ 时按范数趋于 $g_t w$，因为 $e^{ispR^2}w=w$。乘 $e^{-isQ}$ 后为 $e^{-ispY^2}g_t e^{-\tau\mathsf M^2}w$，由紧支撑、热平滑与 (3) 属于 $\operatorname{Dom}H\cap\operatorname{Dom}Q$。因此 $H_s/s$ 对 $\zeta_s$ 的作用可在[已证核心](../modular/oscillator.md#算子域)上计算。设 $L_Y=i(Y\partial_Y+1/2)$，有 $\partial_tg_t=iL_Y g_t$，并且
$$
 \begin{aligned}
  (H_s/s+i\partial_t)\zeta_s(t)
    &= e^{ispR^2}\Big[
         -\frac{\partial_Y^2g_t}{4ps}e^{-\tau\mathsf M^2}w
       +g_t\big(\tau\mathsf M^2-spR^2\big)e^{-\tau\mathsf M^2}w
                                  \Big].
 \end{aligned}                                                      \tag{4}
$$
这是先展开 $-\partial_Y^2$ 对相位的作用。平方项与 $-spY^2$ 抵消，一次项 $L_Y$ 与时间导数抵消。右侧按范数趋零，在紧时间段内一致，因为 $sp=1/(4\tau)$，用 (3) 和 $\tau\mathsf M^2e^{-\tau\mathsf M^2}w\to0$ 即可。对 $V_s(t-r)\zeta_s(r)$ 沿 $r$ 积分 (4)，再撤去热因子，证明 (1) 在 $\mathcal L$ 上成立。一般单粒子由酉性和稠密性得到。

## 从真空作用到整个高斯空间

令 $E_*$ 是[单点标准实空间](../modular/weyl.md#结论)。$D_t\otimes1$ 保持它，因为楔模群只伸缩 $p$，模共轭在 $p,Y$ 上逐点作固定共轭。对 $h\in E_*$ 写 $W(h)=\exp(i\Phi(h))$。固定 $t\ge0$，则 $V_s(t)\Phi(h)V_s(-t)$ 隶属于 $\mathcal M$。在 $Z'\Omega,\ Z'\in\mathcal M'$ 上，它的作用是
$$
             Z' V_s(t)h\longrightarrow Z'(D_t\otimes1)h
                         =\Phi((D_t\otimes1)h)Z'\Omega .
$$
这些向量是右端生成元的核心，由[高斯解析向量](../modular/weyl.md#生成元与协变)即得。因此生成元按强预解式收敛，酉群强收敛。明确地，先在核心上比较施以生成元加 $i$ 后的向量，使用预解式范数至多一，再用核心像稠密。换成减 $i$ 同样成立，继而由自伴算子的连续函数演算即可。于是
$$
            V_s(t)W(h)\Omega\longrightarrow W((D_t\otimes1)h)\Omega .
$$

由 Weyl 关系与真空高斯律，$W(h)\Omega$ 的 Gram 正是对称 Fock 空间中
$$
        e^{-\|h\|^2/2}\bigoplus_{n=0}^\infty
                         \frac{(ih)^{\otimes n}}{\sqrt{n!}}
$$
的 Gram。这些向量已全备，因为对 $h$ 乘实参数后可逐阶求导，再实极化，而 $E_*+iE_*$ 在 $\mathcal L$ 中稠密。由此定义 $\mathcal F$ 及各阶的等距嵌入，得到正时间的 (1)。极限在 $\mathcal F$ 上是满酉，故取逆得到负时间的 (1)，不需将负时间也认作楔内移。$G_t$ 保持真空、楔和 $\mathcal L$，单粒子作用从[伸缩坐标](../coboundary/fiber.md#三个平移参数)读出为 $D_t\otimes S_t^0$，由[高斯场协变性 (2)](../modular/weyl.md#结论)即得 (2)。

最后，对有界非负连续的剖面 $f$，$e^{-iP_f}$ 是楔内移，单粒子作用为 $e^{-ip f(Y)}$。同一协变性证明它在 $\mathcal F$ 的作用是 $\Gamma(e^{-ipf(Y)})$。取任意正倍数再取逆，得 $\mathcal F_n$ 上的光面测度就是
$$
                    \mu=\sum_{j=1}^n p_j\delta_{Y_j}.
$$
在 $dp_j/p_j\,dY_j$ 的乘积测度下，$p_j>0$ 且 $Y_j$ 彼此不同几乎处处，故 $n\ge2$ 时方差严格正。这里没有断言固定原子个数的全部谱空间都由这些高斯粒子生成。
