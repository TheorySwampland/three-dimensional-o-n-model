# 无算子核心时漂移的弱平均保持全部形状

**研究推导，待复核。** 取三维自由 XY 在 $\beta_\chi$ 的 [W](../normalization.md)。沿用[单点漂移](dilation.md)，本页允许 $B$ 只为形式。记
$$
          Z_s(t)=G_{-t}V_s(t),\qquad
          D_L(t)=\frac1L\int_0^L Z_{e^r}(t)\,dr .
$$
积分是强向量积分。$s>0$ 处的强连续性也可直接由[沿 $x$ 推进的变换律](../modular/drift.md#抛物线的精确速度)得到。取 $L\to\infty$ 的任意一张共同弱算子聚点表 $D(t)$，全部实 $t$ 可用弱算子闭单位球的直积紧性同时选取。没有假定所选聚点仍对 $t$ 连续。

## 结论

* $D(0)=1$，$D(-t)=D(t)^*$，核 $D(t_j-t_i)$ 半正定。每个 $D(t)$ 为收缩，保持真空，并与楔模共轭、推进、$G_a$ 和横向平移强交换。
* $D(t)$ 与所有 $P_f$ 的谱投影交换。在 $p,R>0$ 的表示中，$D(t)$ 只是[形状重数空间](../modular/shape.md#结论) $\mathcal V$ 上的收缩，与全部形状乘子交换。特别在实谱重数一的形状部分上，$D(t)$ 是实值乘子。
* 在单点高斯空间上有 $D(t)=\Gamma(1\otimes S_{-t}^0)$，故在该子空间上已是酉群。

结论没有把整体的 $D(t)$ 认作酉群，亦没有把其导数认作形式 $-i B/2$。

## 两种伸缩

记楔模群为 $W_a=\Delta_W^{-ia/(2\pi)}$。由 $W_a H W_{-a}=e^a H,\ W_a Q W_{-a}=e^{-a}Q$ 及 $G_a H G_{-a}=e^{2a}H,\ G_a QG_{-a}=e^{-2a}Q$，有
$$
      W_a V_s(t)W_{-a}=V_{s e^{-a}}(t),\qquad
      G_a V_s(t)G_{-a}=V_{s e^{-2a}}(t).
$$
这些等式保持[倒置振子的算子核心](../modular/oscillator.md#算子域)。对数平均把参数的常数位移化为范数 $O_a(1/L)$ 的误差。因此 $D(t)$ 与两群都交换。各酉与 $p$ 强交换，极限同样。又 $F(t)=G_t D(t)$ 是 $V_s(t)$ 的弱平均极限，故 $F(t_j-t_i)$ 半正定。将各槽乘以 $G_{-t_i}$，利用相互的交换，得 $D$ 的半正定和伴随恒等式。最后一条结论直接用[已经得到的强极限 (2)](dilation.md#结论)。

## 全部剖面实空间

对每个有界实 Lipschitz 函数 $g$ 令 $U_g=e^{-iP_g}$，$E_g=U_g E_0$ 为 $\mathcal A_g=U_g\mathcal M U_g^*$ 在真空中的标准实空间。固定 $t\ge0$。按[漂移的区域包含 (1)](../modular/drift.md#抛物线的精确速度)，
$$
 Z_s(t)\mathcal A_g Z_s(t)^*\subset\mathcal A_{g_s},\qquad
 g_s(y)=\inf_x\left\{g(x)+
              \frac{(y-x)^2}{\epsilon_s}\right\},
 \qquad \epsilon_s=\frac{1-e^{-2t}}{2s}.
$$
在 $t=0$ 时按 $g_s=g$ 理解。这里施加 $G_{-t}$ 把 $e^t$ 倍的横向放大撤去，剖面的高度不变。因 $0\le g-g_s\le\epsilon_s\operatorname{Lip}(g)^2/4$，两份酉 $U_{g_s}$ 和伴随在 $s\to\infty$ 时强趋于 $U_g$ 及其伴随。于是
$$
                       D(t)E_g\subset E_g .                         \tag{1}
$$
具体地，$U_{g_s}^* Z_s(t)U_g$ 保持 $E_0$，平均后仍然如此。用 $U_g^*$ 替换左端因子，在每个固定弱算子测试上误差趋零，实闭空间弱闭即得。取 $g=0$，由于 $D(t)$ 还与 $W_a$ 交换，(1) 给 $D(t)$ 与模共轭交换。确实在 $E_0+iE_0$ 上它与 Tomita 算子交换，再消去值域稠密的 $\Delta_W^{1/2}$。

## 取带中点强迫谱交换

固定 $t\ge0$，记 $T=D(t)$。对任意实 $r$，由 (1) 取 $rg$ 得
$$
                  T_r=e^{irP_g}T e^{-irP_g},\qquad T_r E_0\subset E_0 .
$$
因此 $\|T_r\|\le1$ 且 $\|\Delta_W^{1/2}T_r\psi\|\le\|\Delta_W^{1/2}\psi\|$，后式由 Tomita 算子在 $E_0+iE_0$ 上的交换。按[楔带中点](../action/radial.md#楔带中点)的同一三线计算，$W_zT_rW_{-z}$ 在 $0\le\Im z\le\pi$ 具有范数至多一的弱全纯延拓。可以先对左右两端的有界模谱测试用三线，再由稠密性。另一方面，限制在 $p\le K$ 后，
$$
                  e^{ir e^{-z}P_g} T e^{-ir e^{-z}P_g}
$$
是有界闭带上的全纯延拓，因为 $|P_g|\le\|g\|_\infty K$，并且在实轴上由推进协变及 $[W_a,T]=0$ 与前式相同。实边唯一性给两份相等。取 $z=i\pi/2$ 即得
$$
                    \|e^{rP_g}T e^{-rP_g}\|\le1
                                \quad(p\le K,\ r\in\mathbb R).
$$
把 $r$ 取成复数，其虚部只作酉共轭。故该整算子函数为常数，$T$ 与 $P_g$ 强交换。放开 $K$ 并取足以生成光面测度的可数测试，$T$ 就与所有剖面谱交换，包括 $Y,R$。负时间由伴随得到。

## 横向平移

还需从 $Y$ 的乘子回到重数空间。分离
$$
       H=H_Y+H_R,\quad Q=Q_Y+Q_R,\quad
       H_Y=-\partial_Y^2/(4p),\quad Q_Y=pY^2,\quad
       H_R=\mathsf M^2/(4p),\quad Q_R=pR^2 .
$$
在 $p>0$ 的直积分中，$H_s/s$ 的横向作用是
$$
                        H_Y/s+L_Y,\qquad L_Y=i(Y\partial_Y+1/2).
$$
为避免假定径向差算子的自伴域，可先用[倒置振子乘积 (4)](../modular/oscillator.md#差算子的交换子界)。每份有限乘积连同外侧 $e^{\pm isQ}$ 能准确分成 $Y$ 算子和与任意横向平移都交换的余项。$Y$ 因子的强极限为
$$
        e^{it(H_Y/s+L_Y)}
                   =D_t^Y e^{i\epsilon_s H_Y},
              \qquad D_t^Y g(Y)=e^{-t/2}g(e^{-t}Y).
$$
这里用上节的 $\epsilon_s$，对负 $t$ 照式取负值。核对时 $D_{-t}^Y H_Y D_t^Y=e^{-2t}H_Y$，故右边微分给所写生成元。在每个 $p$ 纤维的 Schwartz 空间上，倒置振子的乘积一步 Taylor 误差为 $O_{s,p,t}(n^{-2})$，因为相位、自由传播及上式的紧时间轨道都保持 Schwartz 空间且半范数一致有界；逐步相减再由酉性得到该极限。对 $p$ 积分用支配收敛。故在 $G_{-t}V_s(t)$ 中，横向伸缩准确抵消，剩余横向因子是与平移交换的 $e^{i\epsilon_s H_Y}$。于是 $D(t)$ 与物理横向平移交换。

现在 $D(t)$ 与 $p,Y,R$ 的乘子及相应的三份伸缩或平移群都交换，在 $p,R>0$ 的[三份共同坐标](../atlas/causal.md#有方向的嵌入)中只作用于 $\mathcal V$。因它也保持模共轭，在形状谱重数一处的分解为实乘子。这一步在 Hilbert 空间中成立，未把形状的重数一提升为 $B$ 的形式图核心。
