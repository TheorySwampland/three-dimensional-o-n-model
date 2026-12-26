# 有限个低模给定后，余张量的对数次截断

**研究推导，待复核。** 取[逐次磁矩](degree.md)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W 以及可积二荷纪录。$M$ 是方差单位的主磁读数，$X=P Y,\ P=I-vv^{\mathsf T}$，$K$ 是单色零场协方差，$K v=v$。本页为[任意固定精度的后验](precision.md)作准备。需要保留主模 Hermite 矩的 $\eta^k$ 尺度，普通的总变差比较还不够。

## 切分和结论

对确定的胞相对边长 $\delta>0$，取[逐胞投影](cell.md#低空间模式与一层内部的符号簇) $F$，再置 $F_0=FP,\ D=I-F$。各色同样操作。写
$$
        A=F_0Y,\quad U=DY,\qquad C=\mathbb E A A^{\mathsf T}.
$$
$A$ 的坐标取在 $F_0$ 的像内，维数 $n\lesssim\delta^{-3}$，$\|C\|\le1$。设 $T>0$ 固定，以 $x\in\mathbb R^n$ 表在这一部分按精度 $T$ 报告的值。取 $\Sigma=I+T C$，记 $\varphi_Q$ 为协方差 $Q$ 的中心高斯密度。相对于匹配高斯，低模报告的权为
$$
      g_x(Y)=\frac{\varphi_I(x-\sqrt T A)}{\varphi_\Sigma(x)} .
$$
取固定 $k\ge1$，令 $\mathcal H$ 是标准 $N$ 维 Hermite 张量 $\mathcal H_k$ 的任一项，
$$
       \rho=\eta^{-k}\big(\mathcal H(M)-\mathbb E\mathcal H(M)\big),
                     \qquad b_\eta=\log(1/\eta).
$$
用 $\omega=1,\rho$ 两种单层权，记
$$
         J_{j,x}^\omega=
             \frac1{\sqrt{j!}}\mathbb E\big[\omega\,g_x(Y) U^{\otimes j}\big].
$$

对任意给定 $B,L<\infty$ 和 $\epsilon>0$，先取 $\delta$ 充分小。存在 $a,\alpha>0$ 使对任意固定 $J_*<\infty$，在 $|x|\le B\sqrt{b_\eta},\ 0\le j\le J_* b_\eta$ 上一致有
$$
 \boxed{\begin{aligned}
     J_{0,x}^1 &\ge c>0,\qquad
             \|J_{j,x}^1\|_{\rm F}\le C e^{\epsilon |x|^2-Lj},\\
           \|J_{j,x}^\rho\|_{\rm F}
              &\le C e^{\epsilon |x|^2-Lj}
                \begin{cases}
                    \eta^a,& |x|\le\alpha\sqrt{b_\eta},\\
                    b_\eta^{C},&\text{其余 }x.
                \end{cases}
 \end{aligned}}                                                     \tag{1}
$$
各常数可依赖固定的 $\delta,J_*$，$\delta$ 的选择不依赖 $J_*$。这一步不需要对任意大次数给 $e^{-L j}$，即使 $L$ 取得很大。

## 任意指定的高模矩系数

给 $Y$ 加实场 $h\cdot M$，$|u|=|\eta h|\le1$，以 $\mu_h$ 表归一律。对任意 $\epsilon_0>0$ 及固定 $C_0<\infty$，先取 $\delta$ 充分小，再取 $p_0$ 足够大，有
$$
      \|\langle U,U'\rangle\|_{L^p(\mu_h^{\otimes2})}
              \le\epsilon_0 p\qquad
          (p_0\le p\le C_0 b_\eta) .                              \tag{2}
$$
对较小阶总有 $C p$ 界，由[全部余模式的阶矩 (1)](longitudinal.md#结论)。$\delta$ 的选择不必随 $C_0$ 改变，格距门槛可依赖 $C_0$。

取 $p$ 偶数，余者向上取整。改用相对边长 $p^{-\theta}$ 的胞投影 $F_p$，其中 $\theta>0$ 如[纵轴高模](longitudinal.md#结论)。记 $D_p=I-F_p$。展开
$\langle DY,DY'\rangle$ 时，只要其中一端先取 $D_p$，就可按该页 (2) 将其 $p$ 阶范数上控为 $C p^{1-c}$。另一端保留 $P$ 即可，也可先在余空间取 $F_p$。

余项只须估计 $\|D F_pY\|$。其空间维数为 $O(p^{3\theta})$。对任一实单位方向 $w$，作用在 $Y$ 上的列为 $z=F_p D w$，逐点模至多 $C p^{3\theta/2} v_i$，且 $Pz=z$。由[核的两次差分](cell.md#在核的两个变量上同时取差分)平方求和，得某个 $b>0$ 使
$$
          K[z]\le 2\|D K D\|+2\|D_p K D_p\|
                               \lesssim\delta^b+p^{-b\theta}.
$$
各色合计时按 $\|w\|=1$ 使用。对 $t=A_0\sqrt p$，$A_0$ 任意固定，由[实场的各阶累积量 (1)](../continuation/response/ising.md#单层与实场)有
$$
       \log\mathbb E_{\mu_h} e^{\pm t\langle z,Y\rangle}
                          \le t^2 K[z]/2+o(1).
$$
确实相对主模的线性项为零，均值、协方差、三阶及以上的误差分别由 $C\eta t p^{3\theta/2}$ 及其二、三和更高次幂控制。$p\le C_0 b_\eta$ 恰使这些量趋零。

先选 $A_0$ 充分大，再选 $\delta$ 小、$p_0$ 大，使上式至多 $p$。逐个读出 $\cosh$ 的 $2p$ 次项，得到 $\|\langle z,Y\rangle\|_{2p}\lesssim\sqrt p/A_0$。固定精度的球面网基数至多 $e^{C p^{3\theta}}$，开 $2p$ 次根以后一致有界。故 $\|\|D F_p Y\|\|_{2p}\lesssim \sqrt p/A_0$，用 Cauchy 完成 (2)。

## 低模的高斯换元

令 $t=\sqrt T\Sigma^{-1}x$，$a=Ct$。有恒等式
$$
    g_x=\det(\Sigma)^{1/2}
           \exp\{t\cdot A-t^{\mathsf T}Ct/2-T|A-a|^2/2\}.
$$
对 $|s|\lesssim\sqrt{b_\eta}$，在 $|u|\le1$ 的实场下
$$
      \log\mathbb E_{\mu_h} e^{s\cdot A}=s^{\mathsf T}Cs/2+o(1).
$$
仍由上面的实场累积量证明，因 $\delta$ 固定。此式也可用于 $s=t\pm e_i$，故在改按 $e^{t\cdot A}$ 加权归一后 $A-a$ 的二阶矩有界。用 Jensen 得 $J_{0,x}^1\ge c$。并且对 $0<q-1<1$，
$$
              \|g_x\|_{L^q(\mu_h)}\le C e^{(q-1)|x|^2/2},
                                                                    \tag{3}
$$
因为 $t^{\mathsf T}Ct\le |x|^2$。放入另一层独立复制，有
$$
   T_j(u,x)=\frac1{\sqrt{j!}}\int g_x U^{\otimes j}\,d\nu_h,\qquad
       \|T_j(u,x)\|_{\rm F}^2
          \le \|g_x\|_{L^q(\mu_h)}^2
              \frac{\|\langle U,U'\rangle\|_{j q/(q-1)}^{j}}{j!}.
$$
先取 $q-1$ 足够小，再用 (2) 取 $\epsilon_0$ 足够小，得到
$$
           \|T_j(u,x)\|_{\rm F}
                        \le C e^{\epsilon |x|^2-2L j}
                      \qquad (|u|\le1,\ u\text{ 实}).               \tag{4}
$$
这里及以下可取 $L\ge1$，$j=0$ 用 (3)。这已给 (1) 第一行。

## 保留低模报告后的极点微分

由定义有
$$
     J_{j,x}^\rho
        =\partial_u^k T_j(0,x)-(\partial_u^k l_R)(0)\,T_j(0,x) ,
                                                                    \tag{5}
$$
其中 $\partial_u^k$ 取与 $\mathcal H$ 相同的指标。要在 (4) 上只付对数损失，先把 $g_x$ 作多项式逼近。以 $\gamma_n$ 为标准实高斯，
$$
      g_x=\det(\Sigma)^{1/2}e^{x^{\mathsf T}\Sigma^{-1}x/2}
            \int e^{\mathrm i \xi\cdot x}
                  e^{-\mathrm i\sqrt T\xi\cdot A}\,d\gamma_n(\xi).
                                                                    \tag{6}
$$
对任意固定大的 $D_*>0$，可以先截到 $|\xi|\le C_1\sqrt{b_\eta}$，再把末项指数截至 $m=\lceil C_2 b_\eta\rceil$ 次 Taylor 多项式，使所得 $g_x^{(m)}$ 满足
$$
       \sup_{|u|\le1}\|g_x-g_x^{(m)}\|_{L^4(\mu_h)}
                       \le \eta^{D_*} \qquad(u\text{ 实}) .
$$
确实前因子至多 $C\eta^{-B^2/2}$，第一段用高斯尾选 $C_1$。实相位的指数余项由下一次幂除以阶乘控制，沿单位列 $b$ 有
$\|b\cdot A\|_{4(m+1)}\lesssim\sqrt{m+1}$，见[实场的未耦合矩 (4)](tilt.md#有限个观测量与低空间模式)。故第二段的误差至多
$C\eta^{-B^2/2}(C_T C_1\sqrt{b_\eta/(m+1)})^{m+1}$，可选 $C_2$。

在 $T_j$ 内改用 $g_x^{(m)}$ 得 $T_j^{(m)}$。对实 $|u|\le1$ 的范数误差至多 $C^{j+1}\eta^{D_*}$，对原点的 $k$ 阶导数至多 $C_k^{j+1}\eta^{D_*-k}$，由两层 Cauchy、$\|\langle U,U'\rangle\|_{2j}\lesssim j$ 及主窗固定高矩即得。故可以把误差取为 $\eta^D$，$D$ 可在知道 $J_*,k,L$ 后任意固定。

对 $\|u\|\le2$ 的复向量，有
$$
         \|T_j^{(m)}(u,x)\|_{\rm F}\le e^{C b_\eta^2}.
$$
因为每项由不超过 $j+m$ 次的 $X$ 张量收缩而来。对[复球上的次数界 (3)](degree.md#次数不超过对数常数倍时的复大圆)取上限 $(J_*+C_2+1)b_\eta$，还原阶乘、乘上 $\sqrt T|\xi|$ 的幂及 (6) 的前因子，仍有上述形式的上界。

沿实单位方向取一元变量，作 $C' b_\eta^2$ 次 Taylor 截断。因在半径二内有上述界，实区间 $[-1,1]$ 的误差可取 $\eta^D$。截断保持原点的固定阶导数。由 Markov 多项式不等式和实极化，(4) 只需多付 $C b_\eta^{4k}$ 即可用于原点的 $k$ 阶导数，另加任意小的 $\eta$ 幂次误差，取 $D>2L J_*+2$ 即可吸收。$\partial_u^k l_R(0)$ 一致有界。因此 (5) 给
$$
             \|J_{j,x}^\rho\|_{\rm F}
                         \lesssim b_\eta^{4k} e^{\epsilon |x|^2-2L j}.
                                                                    \tag{7}
$$

## 小报告上的幂次改进

对 $\xi\in\mathbb R^n$ 记
$$
       V_j(\xi)=\frac1{\sqrt{j!}}
             \mathbb E\big[\rho\,e^{-\mathrm i\sqrt T\xi\cdot A}
                                                       U^{\otimes j}\big].
$$
先注意 $V_j$ 的全空间上界可以取对数幂。对 $|\xi|\le C_1\sqrt{b_\eta}$，在上一节改用 $e^{-\mathrm i\sqrt T\xi\cdot A}$ 代替 $g_x$，(3) 的范数取一，逼近只须 Taylor 截断。其余同样，得
$$
             \|V_j(\xi)\|_{\rm F}\lesssim b_\eta^{4k} e^{-2Lj}.
$$
在 $|\xi|>C_1\sqrt{b_\eta}$ 用 $\eta^{-k}C_k^{j+1}$ 即可，因 $C_1$ 可按需要任意固定增大。

另有所有 $\xi$ 上的估计
$$
              \|V_j(\xi)\|_{\rm F}
                           \le C\eta^{a_1}2^{j/2} e^{C_T|\xi|^2},
                                                                    \tag{8}
$$
其中 $a_1>0$。
事实上，[实参数微分的阶乘平方和 (2)](degree.md#极点参数的小复邻域)在 $u=0$ 给出
$$
             \|\mathbb E\rho X^{\otimes l}\|_{\rm F}
                                 \le C\eta^{a_1}\sqrt{l!}
                        \qquad(l\ge0).
$$
这是对误差 $A_l-l_R A_l^*$ 使用与 (5) 相同的线性组合。把 $A,U$ 看成 $X$ 的投影，展开相位后，在除去 $C\eta^{a_1}$ 的上界中只须支付
$$
     \sum_{m\ge0}\frac{\sqrt{(j+m)!}}{\sqrt{j!}m!}
           (\sqrt T|\xi|)^m
       \le 2^{j/2}\sum_{m\ge0}\frac{(\sqrt{2T}|\xi|)^m}{\sqrt{m!}}
       \lesssim 2^{j/2}e^{C_T|\xi|^2}.
$$
故有 (8)。

最后取 $j\le c_2 b_\eta$ 且 $|\xi|\le c_3\sqrt{b_\eta}$，其中 $c_2,c_3>0$ 取足够小，使 (8) 至多为 $C\eta^{a_1/2}e^{-Lj}$。在 (6) 中积分，$c_3\sqrt{b_\eta}$ 到 $C_1\sqrt{b_\eta}$ 的部分用对数幂界与高斯尾，更远处用粗界并增大 $C_1$。所得在 (6) 的前因子之外至多 $C\eta^{a_2}e^{-Lj}$，$a_2>0$。取 $\alpha$ 小到 $\alpha^2<a_2$，即可在 $|x|\le\alpha\sqrt{b_\eta}$ 支付前因子。对 $j>c_2 b_\eta$，(7) 中多留的一份 $e^{-Lj}$ 已足以支付对数并保留固定正幂。至此得 (1)。
