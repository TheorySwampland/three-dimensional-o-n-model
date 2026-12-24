# 局部小磁块和两色交点的幂次下尾

**研究推导，待复核。** 取[局部开边](../reconnect/local.md)及[两色真交点](../reconnect/joint.md)的三维最近邻零场球面，固定有限整数 $N\ge3$，周期磁化率端点 $\beta_*$、所有磁极限满足 Wick 分解的反设 W，以及可积二荷牛顿纪录。先送热力学极限。下文只对格距极限后的读数给幂次，不要求关于格点尺度的趋近速度。

## 局部小块的质量

在原尺度 $r$ 有一枚固定光滑非负紧支磁窗 $h$。给定 $X=\sqrt2 s^1$ 的绝对值及全图符号开边。记 $C$ 为全图开块，$D$ 为只用一座有界开盒内部开边的开块，该盒包含 $\operatorname{supp}h$ 的固定正邻域。对点集 $A$ 用
$$
     u_A(dx)=\frac1{r^3\sqrt{g_r}}\sum_{i\in A}|X_i|\delta_{i/r}(dx),
           \qquad
     \nu_C=\sum_{D\subset C:\ u_D(h)\le\delta} h\,u_D .
$$
若开盒扩大，按原来的小盒估计即可。存在 $\kappa>0$ 使
$$
     \boxed{\qquad
        \limsup_r\mathbb E\sum_C\nu_C(\mathbf1)^2
                                   \lesssim \delta^\kappa ,
               \qquad 0<\delta<1/2 .
            \qquad}                                                \tag{1}
$$
尤其阈值用的磁窗和求和用的磁窗可以相同。常数允许依赖固定内距和母窗。下述证明也适用于将 $r$ 换为任一固定正比例的内尺度以后先送格距，再缩小该比例的情形，见[变换尺度](../reconnect/mass.md#在小盒内使用一枚远端)。

先设 $\eta_l$ 为固定非负对称光滑紧支近似单位，$0<l<1$，$\chi$ 为光滑紧支非负窗，在 $h$ 的支撑的固定大邻域上不小于一。记
$$
       J_{CC'}=\int\chi(x)(\eta_l*u_C)(x)(\eta_l*u_{C'})(x)\,dx .
$$
[两块符号平方](../reconnect/sign.md#两轴的独立符号)有如下定量形式
$$
       \limsup_r\mathbb E\sum_{C\ne C'} J_{CC'}^2\lesssim l .       \tag{2}
$$
确实给所有绝对值及开边后取符号方差。以平滑 $X^2$ 减另一色的平滑平方，未平滑的无迹格点张量已经给定。由[零余核](../plateau/selector.md)及固定平滑度的联合矩收敛，所留误差上界是连续高斯场的平滑平方与 Wick 平方之差的二阶矩。它为 $O(l)$。两中心距离不超过 $C l$ 时用 $|x|^{-2}$ 局部可积及缩放。更远处对两份核作 Taylor 展开，一阶因对称性消去，余项至多 $C l^2|x|^{-4}$，积分仍是 $O(l)$。

于是对 $0<b<1$ 有
$$
   \limsup_r \mathbb E\sum_{u_C(h)\le b} u_C(h)^2
                       \lesssim (l+l^{-6}b^2)^{1/2}\lesssim b^{1/8},
                \qquad l=b^{1/4}.
$$
为证，将 $hu_C$ 卷积后在固定大盒上积分，质量仍为 $u_C(h)$。将左侧的和平方，同[小块的平方和](../reconnect/sign.md#任意小团簇的总贡献)在两枚中心上用 Cauchy，至多是这些卷积之间的内积平方和乘常数。异块用 (2)，同块的卷积内积至多 $C l^{-3}u_C(h)^2$，且 $\mathbb E\sum_Cu_C(h)^2$ 一致有界。

对小局部块的同块项也有
$$
       \limsup_r\mathbb E\sum_{D:\ u_D(h)\le\delta}u_D(h)^2
                                      \lesssim\delta^{1/16}.
$$
在 $u_C(h)\le\sqrt\delta$ 的全块内，所有局部块的平方和不超过全块平方。其余每个全块内，小局部块的平方和至多 $\sqrt\delta\,u_C(h)^2$。因此利用[不同局部块的绕行 (5)](../reconnect/local.md#两个不同局部块通过盒外连通)，对任意固定 $l$ 有
$$
      \limsup_r\mathbb E\sum_C\int|\eta_l*\nu_C|^2
                                  \lesssim 1+l^{-3}\delta^{1/16}.    \tag{3}
$$
不同局部块项的 $g_r$ 正好由两份磁单位消去，每个平移中心的核质量有常数上界。

## 在全图块取点以后看一个平方

可对每个固定 $\delta$ 保留 $u_C,\nu_C$ 的任意共同极限，按一枚光滑包络全块质量排序，包络在所用区域内严格正。上述全块小尾及磁高矩可去掉大编号，尤其 (1) 的总和可先留有限编号再放开。下文仍用同一记号。$\nu_C\le h u_C$，(3) 在极限中成立。

让 $\Phi$ 为该轴的连续牛顿磁高斯，$P=\tfrac12{:}\Phi^2{:}$。以非负光滑径向 $\psi$ 支在 $1<|x|<2$，满足 $\int G\psi=1$。置
$$
     \omega_{n,x}(y)=\sum_{j=1}^n 2^{2j}\psi(2^j(y-x)),
                         \qquad A_n(x)=P(\omega_{n,x}).
$$
存在 $b_0,c_0>0$，对每个固定紧区 $K$ 有
$$
 \begin{aligned}
     &\mathbb E\sum_C u_C(h)\int
              \mathbf1_{\{A_n(x)\le b_0 n\}} h(x)u_C(dx)
                                           \lesssim e^{-c_0 n},\\
     &\mathbb E\big|\{x\in K:A_n(x)>b_0 n\}^{+2^{-2n}}\big|
                                           \lesssim_K e^{-c_0 n}.
 \end{aligned}                                                      \tag{4}
$$
上标 $+l$ 表加厚距离 $l$，允许改成固定倍数 $l$。

第一项中的取点律在 $(x,P)$ 上为
$$
        h(x)\,p_h(x)\,dx\ \operatorname{Law}
                 (P_0+\alpha^{-1}L_{xh}),\qquad p_h=G*h .
$$
这里 $P_0$ 与 $P$ 同律，独立的 $L_{xh}$ 是[端点平移](../thickness/shift.md#两种正测度)中的归一布朗桥占用，势核 $\alpha G$。事实上按[单轴平方的恢复](../thickness/square.md#总平方半径为一时)，$P$ 是全块符号以外的资料可测的，可用中心化平滑平方给定绝对值后的均值逼近。在格点上先用这份逼近，条件平均 $X(h)X(h')$ 正是 $\sum_C u_C(h)u_C(h')$。格距后撤去平滑，即可用连续高斯的两根磁腿计算取点律。对任意非负光滑紧支 $v$，小实数 $z$ 给
$$
       \mathbb E[\Phi(h')\Phi(h)e^{zP(v)}]
           =\mathbb E e^{zP(v)}\,\langle h',(I-zGv)^{-1}G h\rangle .
$$
右侧展开就是上述占用平移的各阶矩，多窗同理。初始的平方恢复也可直接用 (2) 的符号方差。所有测试先取有限个，固定平滑度时用磁高矩给一致可积性。

对小实数 $z$，$\mathbb E e^{z A_n(x)}\le e^{C z^2 n}$，由[多壳的 Hardy 界 (3)](../thickness/point.md#振幅场在对数多个尺度上的指数界)对 Wick 平方的行列式使用。另一方面，对 $0<z<z_0$，
$$
       p_h(x)\,\mathbb E e^{-z L_{xh}(\omega_{n,x})/\alpha}
                                                \lesssim e^{-c z n}
                    \quad(x\in\operatorname{supp}h).
$$
确实从 $x$ 出发，在首次到半径 $2^{-\lfloor n/2\rfloor}$ 前终止的质量至多 $C2^{-n}$，由 $h$ 有界和布朗出球的时间均值。未终止者从最小壳开始到该半径以前完整通过至少 $n/2-2$ 枚壳。逐枚只计从首次到内球面至首次到外球面的时间。在每枚上，按布朗缩放和径向性，保留率至多 $1-cz$，因为穿过 $\psi>0$ 的开环带有严格正时间。用强 Markov 性，最后的终端势至多 $\|p_h\|_\infty$。先选小 $z$ 再取小 $b_0$，即得 (4) 首项。体积一侧直接用原场的正向指数界。为允许加厚，在稍大紧区有 $\mathbb E\|\nabla A_n\|_\infty^p\lesssim_p 2^{(p+3)n}$，见[中心网格](../thickness/point.md#空间覆盖)。取 $p>3$，用 Markov 除去加厚后变化量超过 $b_0 n/2$ 的情形即可。

现在取 $l=2^{-2n}$，$n=\lfloor \log_2(1/\delta)/200\rfloor$，只需 $\delta$ 充分小。在 (1) 左侧用 $u_C(h)\nu_C(\mathbf1)$ 作上界，在 $A_n\le b_0 n$ 上直接用 (4) 首项。在剩余集合 $E$ 上，
$$
  \sum_C u_C(h)\nu_C(E)
     \le \Big(\sum_C u_C(h)^2\Big)^{1/2}
             |E^{+C l}|^{1/2}
          \Big(\sum_C\int|\eta_l*\nu_C|^2\Big)^{1/2}.
$$
取期望，用指数 $4,4,2$ 的 Hölder，(3) 右侧有界，(4) 后项给幂次增益，证明 (1)。

## 交点处的两色质量

在[两枚外磁窗选交点](../reconnect/joint.md#在一小盒内选交点)的记号下，小盒半径为 $s=lR$，中心在与两枚外磁窗有固定正距的紧区。存在 $\zeta>0$，使所有充分小的 $l$ 及 $0<\delta<1/2$ 满足
$$
       \boxed{\quad
       \limsup_R\mathcal P\{u_{C_i}([h_0]_s)
                       \wedge v_{D_i}([h_0]_s)\le\delta\}
                                            \lesssim(\delta+l)^\zeta .
                  \quad}                                            \tag{5}
$$

具体地，原页 (2) 右侧的第一项可取 $C K^2\epsilon$。因为[内盒预测 (2)](../reconnect/box.md#双线性预测)对 $Q_K$ 用两枚外窗只收 $C K$，高斯平方的均方误差为 $O(\epsilon)$，用高斯二次式的固定阶矩比较即可。这里只需 $K$ 不小于固定门槛，取较宽松的 $K^2$。删局部块的偶数项的代价仍至多 $C K^2\epsilon^{-C}\delta^2$。奇数项中原页所用的 $F_\delta$ 按 (1) 有 $\|F_\delta\|_2\lesssim\delta^{\kappa/2}$，其所有固定高矩由包络磁窗控制。故相同的 Hölder 及插值给总误差
$$
               C K^2(\epsilon+\epsilon^{-C_1}\delta^{c_1})
$$
对某个固定 $C_1<\infty,\ c_1>0$。这里每个 $C_\epsilon$ 来自平滑端的高度 $O(\epsilon^{-3})$ 和固定次幂，积分范围固定。开盒扩大不增加 (1) 的右侧。

原页 (7) 的出盒项是 $C K^{-1/2}$，与 $\epsilon$ 无关，只须 $K l$ 充分小，保证两个远窗仍在盒外。该上界在固定的 $l,K,\epsilon$ 取格距极限后直接在布朗桥上使用，终端势在全空间有共同上界。其它误差为 $C\epsilon^{-C_2}\delta$，只用了平滑母窗的高度及磁窗二阶矩。因而在 (8) 的连通事件上有
$$
    \limsup_R\mathcal P\big[
       \mathbf1_{\{u_{C_i}([h_0]_s)\le\delta\}} L_-(v)\big]
          \lesssim K\big(\sqrt\epsilon+\epsilon^{-C_3}\delta^{c_2}\big)
                                     +K^{-1/4}.
$$
这里无需近对误差率，所有桥、端窗及势都先固定再取格距极限。为从时间权回到原测度，用布朗桥在 $v=1$ 的内盒中从 $Q_1$ 走出 $Q_2$，在时间 $a$ 内走出的质量至多 $C\exp(-c/a)$，由高斯最大值界及同一终端势上界。这也在每个固定 $l$ 的格距极限中成立。

取 $b=\max(l,\delta)$，依次用 $\epsilon=b^{d_1}$、$K=b^{-d_2}$，正数 $d_1$ 充分小，再取 $0<d_2<d_1/4$。最后取 $a=b^{d_3}$，$d_3>0$ 再缩小。两轴分别应用即得 (5)。特别可令 $\delta=l^\gamma$，其中 $0<\gamma<1$ 任取固定数。

## 在交点处分开两个端点

仍在 $s=lR$ 的小盒内，$F,G'$ 保持上节两枚外窗，$H_{a}=[\eta_{\epsilon,a}]_s$ 用于平方逼近。另取光滑非负近似单位
$$
             E_z=[\eta_{\xi,z}]_s,\qquad 0<\xi\le1/8 ,
$$
母窗支在单位盒。令
$$
   \mathcal P_\xi(\Psi)=\int h(z)\,
       \mathbb E\sum_{i,j} (E_z)_i(E_z)_j x_i y_j
                    u_{C_i}(F)v_{D_j}(G')\,\Psi_{i,j}\,dz ,
$$
其中 $x_i=|X_i|,\ y_j=|Y_j|$，沿用上引两色的开块记号。则
$$
     \boxed{\quad
       \limsup_R \mathcal P_\xi\{
             u_{C_i}([h_0]_s)\wedge v_{D_j}([h_0]_s)\le\delta\}
                            \lesssim(\delta+l)^\zeta .\quad}        \tag{6}
$$
允许缩小 $\zeta>0$，常数与 $\xi$ 无关。这里先固定所有连续尺度才送格距，允许两端取固定非负母窗的不同平滑。$h_0$ 在包含这两端支撑的固定较大盒上有正底即可，可在 (5) 的证明中适当扩大 $v=1$ 的区域。

逐处说明[交点证明](../reconnect/joint.md#一份局部误差平方)的变化。只证第一轴。把原来带号的局部和换成
$$
       \int h(z)\sum_{i,j}(E_z)_i(E_z)_j X_iY_j
                                           \mathbf1_{\{u_{B_i}([h_0]_s)\le\delta\}}\,dz ,
$$
$B_i$ 仍是只用 $Q_K$ 内开边的第一轴小块。按符号展开舍去指示以后，每个偶次矩只需估计 $\int h X(E_z)Y(E_z)\,dz$。固定 $\xi$ 送格距后，这是高斯二次式，二阶矩对 $\xi$ 一致有界，因为牛顿核局部平方可积。原来的奇数次删块误差仍用 $F_\delta$，只需把该文条件 Jensen 中的带号和一起换成这份平滑积。于是 (2) 的上界仍可取 $C K^2(\epsilon+\epsilon^{-C_1}\delta^{c_1})$。平方中的符号展开不变，只将 $v_{D_i}(G')$ 换成 $v_{D_j}(G')$ 并按两枚 $E_z$ 求和。

在[断开项](../reconnect/joint.md#断开项逼出一次迂回)中，$X$ 的两份指定桥为 $H_a\to E_z$ 和 $H_a\to F$，$Y$ 为 $E_z\to G'$。第一份必须先出 $Q_K$。余图重插时 $D$ 增加的量仍至多为两份 $X$ 桥的 $v$ 时间，删去局部块所损失的平滑平方估计仍是 $O(\epsilon^{-C_2}\delta)$ 乘余图上的普通磁量。用[余图平方误差](../reconnect/spare.md)与[普通桥完整路径](../saturation/zero.md#牛顿平台)后，先只核对不带 $\delta$ 的项。三份参考桥相互独立。后两份的质量及任一固定次紧支时间矩一致有界。第一份出盒的质量至多 $C/K$，因为首次出盒后 $E_z$ 的牛顿势至多 $C/K$。第一份的二阶 $v$ 时间矩有共同上界，即使两端趋于同点。确实
$$
          \sup_{x,y}\int_{\operatorname{supp}v}
                          G(x-p)G(p-y)\,dp<\infty
$$
由 Cauchy，再用一次行和可估计两个有序时间。故出盒项仍为 $O(K^{-1/2})$。其它乘 $\delta$ 的项允许先固定 $\epsilon$，因为 $H_a$ 与任何概率窗的二点至多 $C/\epsilon$，所以只需加大 $\epsilon$ 的固定负幂，不损失 $\xi$。所有上述换限只须对每个固定 $\xi,\epsilon,l,K$ 使用，固定参数时用较大光滑窗支配平移和端点，再读 $z,a$ 积分。

在[连通项](../reconnect/joint.md#连通项的原末图比较)中只留 $F\to E_z$ 的 $X$ 桥及 $G'\to E_z$ 的 $Y$ 桥。原页 (8) 中的 $L_-(v)$ 换为 $X$ 桥在 $v$ 的全程时间，理由相同。其从 $E_z$ 反读的首出短时间上界仍是 $C\exp(-c/a)$，两份桥的总质量有共同常数上界。由上节的参数选择得 (6)。
