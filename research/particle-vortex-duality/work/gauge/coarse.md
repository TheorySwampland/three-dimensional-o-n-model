# 末层粗面与高斯二次型的比较

**研究推导，待复核。** 使用 Goldstein–Guevara 深 Higgs 窗口中[选择共同反项](family.md)时用到的同一组重整化群估计。本页推导平移平均的任意固定粗面测试的比较，给出[线性流非退化的定量后果](axis.md)。不需假定粗化后的有符号展开给出正概率混合。

## 陈述

固定 $\kappa>0$ 和充分小的 $d=\delta_0>0$，令 $\ell$ 充分大，$E_0=\exp(-\ell)$、$e=E_0/\sqrt d$。在细环面边长 $M5^N$ 上作 $N$ 次[面平均](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNTs.lean#L117-L123)，到边长 $M$ 的末层。对每个有向粗面 $p$ 取

$$
X_p=5^{-N/2}(\mathcal Q_N\mathfrak f)_p ,
$$

其中 $\mathcal Q_N$ 是源码的 `qavN`。以 $D$ 表示粗格从键到面的无格距因子的外差分，$D^*$ 为计数内积下的伴随。粗格实变量 $x$ 每站有一个模长变量和三个键变量，$Dx$ 只读键。

令 $H$ 为下文[末层中的 Hessian](#末层的输入)，$G\sim\mathcal N(0,H^{-1})$。取任意固定、有限支撑、实粗面系数 $v$，$v_z$ 为它的平移。对任意固定有界 Lipschitz 函数 $f:\mathbb R\to\mathbb R$，

$$
\boxed{\;
\left|\mathbb E_{\rm fine} f\big(\langle v,X\rangle\big)
-\frac1{M^3}\sum_z\mathbb E_G f\big(\langle v_z,DG\rangle\big)\right|
\le C_{v,f}e^{-c\ell}.
\;} \tag{1}
$$

常数 $c>0$ 允许依赖 $\kappa,d$。选反项时可以增大 $\ell$ 的门槛。对每个 $\ell$ 和 $N\ge1$，(1) 适用于全部充分大的可容许环面，门槛可依赖这两个参数。右侧误差常数独立于 $M,N$。这里只在固定 $\kappa,d$ 下对 $\ell$ 有一致性。

## 末层的输入

以下列出所用版本、量词和界。为避免混淆，$\mathcal V=M^3$ 为粗格体积，$\gamma$ 表示源码的 $\kappa_0$，$\alpha$ 表示源码的 $\kappa'$，均为固定正数。记 $P=\ell^4$。在 [`uniformNGv_of`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGv.lean#L192-L304) 后半段，两标记观测均取常数一，环面规模与反项和[共同量词](family.md#选择一次反项)相同。保留如下中间对象。

* [`IntUAt`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtG.lean#L27-L37) 允许任意有界可测的规范不变粗键函数 $U$。真实未归一积分等于 $\sum_\sigma\int U(u_\sigma)\,w_\sigma$。这里 $\sigma$ 为[无标记的分离分量族](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L26-L76)，$u_\sigma$ 为其粗键角变量。每个分量 $c$ 有粗站集 $W_c\subset S_c$，各 $W_c$ 不交。写 $W=\bigcup W_c$、$I=\operatorname{lab}(W)$，故 $|I|=4|W|$。在 $W$ 外，[粗键变量](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtF.lean#L193-L221)为 $\exp(iE_0 x_b)$。$H=E.\mathrm{Hs}=P_{\rm data}.\mathrm{HsF}$ 是[主项的实 Hessian](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L107-L118)，不含 $U$。
* [每族的密度](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L86-L134)为
  $$
  w_\sigma=e^{-q_0-x^\mathsf THx/2}
  \prod_{c\in\sigma}\big(\Phi_c(x,w_c)e^{-g_c(x,w_c)}\big)
  \prod_{u\notin I}\mathbf1_{|x_u|\le P}\ e^{-\mathcal R_\sigma(x,w)} .
  $$
  其中去掉的标签 $I_0\subset I$ 固定为零，对其它实标签作 Lebesgue 积分，对 $w_c$ 用相应分量测度。$\mathcal R_\sigma$ 为源码 `gR` 与 `gT` 两个和。每个 $\Phi_c,g_c$ 只读 $W_c$ 内未去掉的标签及 $w_c$。写 $F_c(x)=\int |\Phi_c(x,w_c)|e^{-g_c(x,w_c)}\,dw_c$。
* [`Expo.Bounds`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L211-L241) 给定 $0<a\le\Lambda<\infty$、$\eta>0$、$\gamma>0$ 等常数，
  $$
  a I_{\rm mat}\le H\le\Lambda I_{\rm mat},\qquad
  |(H^{-1})_{uv}|\le C\exp[-c\,\operatorname{dist}(u,v)] .
  $$
  记 $C_H=H^{-1}$，$C_I=(C_H)_{I,I}$，$p_C$ 为协方差 $C$ 的归一中心高斯密度。对 $1\le L\le 1+2\eta$，
  $$
  \int_{y_{I_0}=0}p_{L C_I}(y)\prod_{c\in\sigma}F_c(y)\,dy_{I\setminus I_0}
  \le \prod_{c\in\sigma}p_c,\qquad
  \sum_{c:z\in S_c}p_c(1+2\eta)^{2|W_c|}e^{\gamma |S_c|}\le C .
  \tag{2}
  $$
  第一式是 [`pinMass`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/ShipMain.lean#L748-L753) 及[钉零密度](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/PJ323E/R1_PJ301_v2.lean#L68-L79)。它保留钉零处的密度因子。无标记时各项的标记乘积均为一。第二式丢掉了额外的正长度权。
* [末层尺度](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAsm.lean#L247-L260)给 $r\ge\ell$，不同 $W_c$ 之距大于 $r$。由[支持下界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGCmp.lean#L342-L346)，$|S_c|\ge (r+1)^3$，此处 $M>r$。由 [`bounds_of` 中的实际小参数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAsm.lean#L192-L215)，可在 `Expo.Bounds.small` 中取 $\theta=C_q C_t^2\ell^4 e^{-\ell/3}$。在 $w_\sigma$ 的非零处有
  $$
  |\mathcal R_\sigma|\le C e^{-c\ell}\mathcal V . \tag{3}
  $$
  具体地，`gR` 的绝对值逐项至多 $\theta^{|A|}e^{-\alpha L(A)}$，$A$ 非空，$L$ 为连接树长。`gT` 至多 $C_q^{|q|}\theta^{|A|}e^{-\alpha L(q\cup A)}$，$q$ 非空，$|q|+|A|\ge2$，$q$ 中各点来自不同的 $W_c$。若 $|q|\ge2$，有 $4L(q\cup A)\ge |q| r$。取小的 $\epsilon_\ell=C'e^{-c'\ell}$，使 $\theta e^\gamma\le \epsilon_\ell^2/(C_q e^\gamma)$ 且 $C_qe^\gamma e^{-\alpha r/16}\le\epsilon_\ell$。由[逐立方体求和](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGoodOfBounds.lean#L532-L553)，两个总和每立方体至多 $4\epsilon_\ell$ 与 $8\epsilon_\ell$。这里使用的是实际距离 $r$，仅用较弱的固定分离下界不足以得到 (3)。

**参数的相容性。** [`TPre`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L122-L132) 的次序允许先定 $d$，再定 $C_t$ 和充分小的固定 $\tau$，最后增大 $\ell$。在 [`uniformNGv_of` 的选数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGv.lean#L68-L113)中，把最终 $\tau$ 再与下文 `BulkW` 的正门槛取最小值，按同一 [`bounds_of`](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAsm.lean#L160-L185) 和 `BoundsMono` 取界即可。$a=\min(1,8\kappa)d^2/150$、$\Lambda=C_t$、$\eta=1/C_t$、$\gamma=\alpha/16$ 在这之前已固定。取 $M\ge e^\ell$ 且满足原门槛。上述选择保留共同反项的三项有限格估计。以下只对这样选出的反项主张 (1)。

## 分母

设 $Z$ 为 `IntUAt` 在 $U=1$ 时的正总质量，$Z_0=e^{-q_0}\int e^{-x^\mathsf THx/2}\,dx$ 为未截尾的高斯积分。则

$$
Z\ge Z_0 \exp[-C e^{-c\ell}\mathcal V]. \tag{4}
$$

先由 [`BulkW` 的陈述](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGlow.lean#L41-L51)及[证明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGBulk.lean#L314-L323)，$\log Z$ 与空族积分的对数相差至多 $C\mathcal V e^{-\ell^2}$。这里取该引理中的 $s_0=(r+1)^3$，$W_{\rm par}=e^{\ell^2}\le e^{\gamma s_0/4}$。可对照[同一取值](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGCmp.lean#L603-L636)。空族只剩高斯项、窗口和 (3) 中的 `gR`。故还需下界 $\mathbb P(\|G\|_\infty\le P)$。

为给出与体积无关的常数，写 $G=C_H^{1/2}Z'$，$Z'$ 为独立标准正态。矩阵 $C_H^{1/2}$ 各行绝对和一致有界。事实上 $B=I_{\rm mat}-aC_H$ 满足 $\|B\|\le1-a/\Lambda<1$，且对某个 $s>0$，指数加权行和 $\sup_u\sum_v |B_{uv}|e^{s\operatorname{dist}(u,v)}\le K$ 一致成立。用 $(I_{\rm mat}-B)^{1/2}$ 的二项级数，$B^l$ 的单项界为 $\min(\|B\|^l,K^l e^{-s\operatorname{dist}(u,v)})$。在一个充分小的正比例距离处分割 $l$，得平方根的指数衰减，再求行和。故只要求每个 $Z'_u$ 绝对值小于 $P/C'$，概率至少为 $(1-2e^{-cP^2})^{4\mathcal V}$。与 (3) 合并得 (4)。

## 加入任意固定的局部测试

取 $B_f=\sup|f|$。粗键 $u$ 的主值曲率记 $\widehat F_p(u)=E_0^{-1}\operatorname{Arg}U_p(u)$，$U_p$ 是面相位。置

$$
S_{\rm obs}(u)=\sum_z f(\langle v_z,\widehat F(u)\rangle),\qquad
S(x)=\sum_z f(\langle v_z,Dx\rangle).
$$

则 $U=\exp(t S_{\rm obs})$ 有界、可测且规范不变，适用 `IntUAt`。若测试所读每条粗键的起点均在 $W$ 外，因 $4E_0 P<\pi$，该项在 $w_\sigma$ 的非零处恰为对应的 $S(x)$ 项。其余受影响的平移总数至多 $C_v|W|$，故

$$
|S_{\rm obs}(u_\sigma)-S(x)|\le 2 B_f C_v |W| . \tag{5}
$$

$S$ 的欧氏 Lipschitz 常数至多 $D_v\sqrt{\mathcal V}$，可取 $D_v=\operatorname{Lip}(f)\|D^*v\|_1$，对每个平移的差作绝对值求和即可。

在高斯测度下给定 $G_I=y$，条件分布等于 $G'+A y$，其中 $A=(C_H)_{\cdot,I}C_I^{-1}$、$G'$ 为中心高斯且协方差至多 $C_H$。有 $\|A\|\le\Lambda/a$。将 $G_I$ 独立地重新抽取可耦合回无条件的 $G$，故

$$
|\mathbb E[S(G)\mid G_I=y]-\mathbb E S(G)|
\le C D_v\sqrt{\mathcal V}\big(\|y\|+\sqrt{|W|}\big).
$$

条件高斯上的中心化指数矩至多 $\exp(CD_v^2t^2\mathcal V)$。为见此，对任意协方差至多 $a^{-1}I_{\rm mat}$ 的中心高斯 $g$ 和独立副本 $g'$，将 $S(g)-\mathbb E S(g)$ 的指数矩以 Jensen 控制为差 $S(g)-S(g')$ 的指数矩。沿 $g\cos\theta+g'\sin\theta$、$0\le\theta\le\pi/2$ 积分并再用 Jensen，位置与速度独立，方向导数的条件高斯方差至多 $D_v^2\mathcal V/a$。固定平移不影响估计，Lipschitz 函数可用光滑逼近。

取 $L=1+2\eta$。令 $A_t=t\mathbb E S(G)+C_{v,f}t^2\mathcal V$，常数足够大。由 Young 不等式，在线性项中分别留下 $\frac12(1-L^{-1})a\|y\|^2$ 和 $\frac14\gamma |W|$ 的代价，并将 (5) 的代价在 $|t|\le t_0(v,f)$ 时控制为 $\frac14\gamma |W|$。由 $C_I^{-1}\ge aI_{\rm mat}$ 得

$$
e^{2|t|B_f C_v|W|}p_{C_I}(y)\,
\mathbb E[e^{t S(G)}\mid G_I=y]
\le e^{A_t+\gamma |W|/2} L^{2|W|}p_{L C_I}(y). \tag{6}
$$

这里 $L^{2|W|}$ 恰为扩大协方差的行列式因子。对 $I_0$ 上钉零的 $y$ 仍然成立，用高斯回归的显式条件密度即可。

## 逐族取绝对值和求和

在分子先对每族密度取绝对值，使用 (3)、(5)，再去掉 $I$ 外的窗口，保持 $I_0$ 上钉零。给定 $I$ 的变量，所有 $\Phi_c e^{-g_c}$ 都只读 $y,w_c$，绝对值积分为 $\prod_c F_c(y)$。其余标签按高斯条件密度积分，乘 (6)。用 (2)，每族的上界为

$$
Z_0\,e^{C e^{-c\ell}\mathcal V+A_t}
\prod_{c\in\sigma} p_c L^{2|W_c|}e^{\gamma |W_c|/2}.
$$

因为 $|S_c|\ge(r+1)^3$、$W_c\subset S_c$，(2) 使上式乘积中各分量权重之和至多 $C\mathcal V e^{-\gamma (r+1)^3/2}$。放宽到所有子集，乘积之和至多为该数的指数。除以 (4)，得真实模型中的

$$
\log\mathbb E_{\rm fine}\exp(t S_{\rm obs})
\le t\mathbb E S(G)+C_{v,f}(t^2+e^{-c\ell})\mathcal V .
$$

真实模型为正测度，故可在这一侧用 Jensen。取 $t=\pm e^{-c\ell/2}$，两侧期望差除以体积为 $O_{v,f}(e^{-c\ell/2})$。

## 回到真曲率

每个粗面上，$\widehat F_p$ 与 $X_p$ 不相等的概率至多 $C e^{-8\ell}$。具体地，令 $S$ 为该面四个角，由[小角逐步恒等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtAvg.lean#L25-L68)，`Sm` 成立时面相位主值角为 $e_f(\mathcal Q_N\mathfrak f)_p$。除以 $E_0$ 即得 $X_p$。[逐层并集界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtAvg.lean#L239-L247)取初始恒等映射及四点集 $S$，代价至多 $15\cdot100^8 K_8 e_f^8 625^N=15\cdot100^8 K_8 e^{-8\ell}$。这两个中间式对三个方向的面都适用。曲率律从环面到粗键积分的换算见 [`mdlMean` 的接口](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNTs.lean#L138-L143)及[同一并集界的使用](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGCpl.lean#L114-L145)。

因此每个平移测试的期望误差至多 $2B_f|\operatorname{supp} v|C e^{-8\ell}$。细格真曲率在粗格平移下平稳，故所有 $X$ 测试的期望相同。这证明 (1)，重命名了指数常数。比较在有限环面完成，不交换热力学极限、连续极限与弱耦合极限。
