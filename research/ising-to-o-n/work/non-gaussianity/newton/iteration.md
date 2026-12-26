# 单层线性预测的误差控制全区间磁幂

**研究推导，待复核。** 用[镜像磁窗](../onset/gap.md#结论)的三维最近邻零场单位球面、固定有限 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md)及该温度的周期极限。$g_R,b_R,X_R,q_R,x,p$ 用[跨距估计](relay.md)的记号。假设 W，即按自身方差定标的各子列极限都有磁四点 Wick 分解。

## 定量结论

固定非负光滑切向窗 $c$，支于 $(-1/16,1/16)^2$ 且积分为一。取二进 $R\ge4$，以切向权 $c(y/R)$ 在格点层 $-R/4$ 归一成概率窗 $f_R$，$\theta$ 反射零层。沿用[一对镜像磁窗](../onset/gap.md)的 $B_R,L_R,H_R$。即 $B_R$ 为 $f_R,\theta f_R$ 的二点，$L_R$ 为起窗在零层的最优有号线性预测方差，$H_R$ 为 $f_R\to f_R$ 的硬触面质量。记
$$
       e=\limsup_R\frac{H_R+B_R-2L_R}{B_R}.
$$
则存在只依赖模型和固定窗的 $C$ 使
$$
 \boxed{\begin{aligned}
     e\le1/2\quad\Longrightarrow\quad &
       e\ge0,\qquad
       \liminf_R 2g_{2R}/g_R\ge1-C e ,\\
     &X_l/X_R\lesssim_\epsilon(l/R)^{2-C e-\epsilon},\\
     &b_l/b_R\lesssim_\epsilon(R/l)^{1+C e+\epsilon}
          \qquad(1\le l\le R,\ \epsilon>0).
 \end{aligned}}                                                     \tag{1}
$$
后两行也可取全部整数尺度。特别 $e$ 充分小时给全尺度可积二荷纪录和 $p=x\ge2-Ce$。因此若 W 下 $x$ 不超过某个指定的 $x_0<2$，则必须有 $e\gtrsim 2-x_0$。该结论比只排除 $e\le0$ 多允许一个正误差，仍未证明格点上此误差确实小。

## 全部切线都有一致的比较

因 $H_R\ge0$，由 $e\le1/2$ 可使充分大的 $R$ 均有 $L_R/B_R\ge1/5$。按[相对增长判据 (1)](../continuation/ising/growth.md#只检验向右取近下确界的半径)有
$$
       X_l/X_R\lesssim(l/R)^{1+\sigma}\qquad (1\le l\le R)
                                                                    \tag{2}
$$
对某个固定 $\sigma>0$ 成立，可减小到 $\sigma<1$。由[普通磁纪录的转换](magnetic.md)可在所有充分大的二进半径取宽二荷纪录。由 (2) 舍去小固定倍内盒，再用轴值对数凸性，得 $X_R\asymp R^3g_R$，故 $g_{2R}/g_R$ 有固定正下界。以下各常数只需 (2) 的固定参数以及固定窗。

沿任一二进列抽[磁链](../tensor/apply.md)共同极限，得
$$
       G(t)=t^{-1}D(t),\qquad D(t)=\int e^{-tm}\mu(dm),\qquad
                               G(1)=1
$$
及各固定二进位移的相应核。置
$$
      d\pi_t(m)=e^{-tm}\mu(dm)/D(t),\qquad
      U=e^{-tm},\quad h_t=\mathbb E_{\pi_t} U=D(2t)/D(t),\quad
                       z_t=1-h_t .
$$
任意固定二进 $t>0$ 都有 $h_t\ge h_*>0$，常数与 $t$ 无关。这是上面格点轴值下界在 $tR$ 上的极限。对 $2tR$ 的定标核用[对侧预测 (1)](plane.md#范围与结论)和同页的单层投影极限，得
$$
             0\le (\mathcal B-\mathcal L)/\mathcal B\le e .
                                                                    \tag{3}
$$
特别 $e\ge0$。$\mathcal B,\mathcal L$ 在此均用 $G(2t\,\cdot)/G(2t)$。

## 横频小圆盘上的方差

证明对任意 $0<\eta<1$ 有
$$
       \boxed{\quad
           \operatorname{Var}_{\pi_t} U\le\eta z_t+C\eta^{-2} e .
          \quad}                                                    \tag{4}
$$
在 (3) 用[逐横频投影 (4)](../onset/gap.md#硬命中至少收回线性预测)。写 $k\in\mathbb R^2,\ s=\sqrt{|k|^2+4t^2m^2}$。按 $G$ 中单质量的单位，差为
$$
 \mathcal B-\mathcal L
     =\int_{\mathbb R^2}|\widehat c(k)|^2
         \inf_{a\in\mathbb R}\int
             |e^{-s/4}-a|^2\frac{2\pi\,d\mu(m)}{s D(2t)}
                                \frac{dk}{(2\pi)^2}.
$$
这里横向 Fourier 指数取 $e^{-\mathrm i k\cdot y}$，$2\pi/s$ 是 $e^{-m|x|}/|x|$ 在间距零的切向 Fourier 因子。另由径向下降和窗的归一化，有 $\mathcal B\le 2D(t)/D(2t)$。在 $|k|\le c_0\eta$ 取充分小的固定 $c_0>0$。则 $|\widehat c(k)|\ge1/2$，且 $e^{tm}/s$ 有绝对正下界。因此
$$
   \frac{\mathcal B-\mathcal L}{\mathcal B}
      \gtrsim\int_{|k|\le c_0\eta}
                    \operatorname{Var}_{\pi_t}(e^{-s/4})\,dk .
$$
取两枚独立的 $\pi_t$ 样本，用撇号表示第二份。因为 $|e^{-s/4}-\sqrt U|\le |k|/4$，在 $|U-U'|\ge\eta$ 时
$$
                |e^{-s/4}-e^{-s'/4}|
                         \ge |U-U'|/4 .
$$
由圆盘面积和 (3)，这一部分的差平方期望至多 $C\eta^{-2}e$。余下部分用
$\tfrac12\mathbb E|U-U'|^2\mathbf1_{\{|U-U'|<\eta\}}
\le \tfrac12\eta\mathbb E|U-U'|\le\eta z_t$，即得 (4)。

## 逐倍扩大

因 $0\le U\le1$，对 $u^3$ 在均值处作二阶上界得
$\mathbb E_{\pi_t} U^3\le h_t^3+3\operatorname{Var}_{\pi_t}U$。于是
$$
 \begin{aligned}
     z_{2t}
       &=1-\mathbb E_{\pi_t}U^3/h_t\\
       &\ge (1+h_*)z_t-3\operatorname{Var}_{\pi_t} U/h_*
        \ \ge\ (1+h_*/2)z_t-C'e ,
 \end{aligned}
$$
最后取 $\eta=h_*^2/6$。迭代并用 $z_{2^jt}\le1$ 得 $z_t\le 2C'e/h_*$。在 $t=1$ 用此式，每条初始子列都可取到这样的切线，故得 (1) 首行。

$e$ 充分小时，$\log_2(1-Ce)\ge-C'e$。沿二进尺度相乘并用 $X_R\asymp R^3g_R$ 即得 (1) 第二行。用[区间荷比 (2)](../continuation/scales/interval.md#全部半径上的二荷比较)，其唯一增长假设由 (2) 保证，故 $q_l/q_R\lesssim_\epsilon (R/l)^\epsilon$，同时 $p=x$。代入 $b=qg$ 并缩小各处的 $\epsilon$ 得末行。对其余 $e\le1/2$ 增大共同常数 $C$，直接用 (2) 及相同荷比即可。
