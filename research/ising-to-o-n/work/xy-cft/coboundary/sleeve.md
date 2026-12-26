# 撤去两端热因子后直到格距宽度的时间解析图

**研究推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$ 的真平面。下文取**原格步**为单位，$H$ 为一步正转移的负对数，$\alpha_t(W)=e^{itH}W e^{-itH}$，$P_\lambda=\mathbf1_{\{H\le\lambda\}}$。以下给两个应用。

* 任意两枚互离的有界同层自旋乘子，直接从[面对角重复板](across.md)出发，得固定正比例的实时间段。
* 取[单位速度的整片外部估计](../action/unit.md)所用的几何。固定 $0<\nu<1$，$W$ 为 $Q_{\epsilon R}$ 内的收缩，$Y$ 为 $Q_R$ 整个补因子及任意辅助空间上的收缩。按该文，内侧可取自旋乘子，用[量子八点图](../modular/quantum.md)还可取一般量子收缩。以下时间段可取 $|t|\le(1-\nu)R$。

在第二种应用中，有 $\epsilon,\lambda,b,c>0$ 使下式成立。对 $0<\eta\le b$，$R\eta\ge1$，令 $\chi$ 为紧支在 $[-1,1]$ 的 $\sigma>1$ 阶 Gevrey 函数，定义
$$
   k(z)=\frac1{2\pi}\int \chi(p)e^{-\mathrm i pz}\,dp,\qquad
   W_\eta(t)=\int_{\mathbb R}\eta k(\eta s)\,\alpha_{t+s}(W)\,ds .
$$
则
$$
     \boxed{\quad
       \sup_{|t|\le(1-\nu)R}
        \big\|P_\lambda[\partial_t^j W_\eta(t),Y]P_\lambda\big\|
                    \le C_j\eta^j e^{-c(R\eta)^{1/\sigma}}
                    \qquad(j=0,1,\ldots).
          \quad}                                                     \tag{1}
$$
第一种应用取 $R$ 为中心横距，只需将 $1-\nu$ 换成小的绝对常数，$\epsilon$ 取 $1/100$。光滑紧支 $\chi$ 可将指数换成 $(1+R\eta)^{-N}$，常数依赖 $N$。尤其允许 $\eta$ 是固定小的原格能量差。对照[从高斯反卷积](../intersect/local.md#从高斯滤波恢复短时间试验)，这里无需把转移频带限制到 $o(R^{-1/2})$。投影仅在交换子的两端，中间没有动能量谱。

## 一个共同的解析图

先用空间距离 $R$ 所对应的时间单位，令 $z=x+\mathrm i y$。初始数据同[指数精度的欧氏延拓](../modular/crossing.md#一次高斯平均)。在矩形 $|x|<r, |y|<h$ 内有全纯 $F$，两半矩形有 $S_\pm$，在各自半部内全纯，允许在公共轴上只按矩阵元连续。三者在紧内区有 $e^{o(R)}$ 范数上界。在正、负实轴各一固定区间上，
$$
          \|F(z)-S_\pm(z)\|\le e^{-c_0 R}
$$
于全部格点，格距与 $1/R$ 同阶。这里的 $S_\pm$ 是保留两端热传播的两份时间次序，均为
$e^{-D H}\widetilde S_\pm(z)e^{-D H}$
的形式，$D\le C R$。记
$$
       F_\lambda(z)=P_\lambda e^{D H} F(z)e^{D H} P_\lambda,\qquad
       S_{\pm,\lambda}(z)=P_\lambda\widetilde S_\pm(z)P_\lambda .
$$
中间 $\widetilde S_\pm$ 可以仅在两端投影后定义。所需附加信息恰为
$$
                    \|S_{\pm,\lambda}(z)\|\le e^{\lambda R|x|} .      \tag{2}
$$
这是两种时间次序直接按正谱算出的界。以[整面解析板](across.md#同层附近的板)的次序为例，取 $A=Y,B=W$，正半部记为
$P_\lambda Y e^{-RzH} W e^{RzH}P_\lambda$，负半部为
$P_\lambda e^{-RzH}W e^{RzH}Y P_\lambda$。在轴上差恰是投影后的交换子，至多差符号。

第一种应用取 $D\asymp R$，用[跨层多项式 (1)](across.md#同层附近的板)在小矩形上满足上述格点要求。第二种应用直接用[有界宽的共同复时间 (2)–(3)](../action/unit.md#有界宽的共同复时间)，取该文速度余量略小于指定的 $\nu$，并把 $z$ 按 $R$ 作固定倍率的单位变换。因而 $h$ 严格大于 $1-\nu$，且 $D/R$ 有统一上界。该文的插值节点段在原点两边各含一固定区间内的所有格点。两种情形都只需矩阵元的全纯计算，估计与向量无关。

对任意 $h_0<h$，可取充分小的固定 $\lambda>0$ 和 $\delta,c_1>0$，使
$$
 \boxed{\qquad
       \|F_\lambda(z)-S_{\pm,\lambda}(z)\|
                    \le C e^{-c_1 R |x|}
           \quad(0<\pm x\le\delta,\ |y|\le h_0).
             \qquad}                                                \tag{3}
$$
尤其，在 $|x|\le 1/R,\ |y|\le h_0$ 内，撤去热因子的 $F_\lambda$ 仍有常数上界。

## 两次最大值原理

取 $h_0<h_1<h$，$0<d< (h_1-h_0)/2$，并固定 $0<\delta<\min(r/2,d/2)$。由[格点插值及交域传递](../modular/tilt.md#交域估计)，未撤热因子时在 $x=\pm\delta,\ |y|\le h_1$ 对应两半仍有 $e^{-c_2 R}$ 的误差。该结论也可先用一段实格上的指数插值取小复圆，再用有限次三圆传到竖线。全程只用固定次正幂，$e^{o(R)}$ 的上界不影响指数。撤去热因子时损失至多 $e^{2D\lambda}$，可选 $\lambda$ 充分小。

固定 $|y_0|\le h_0$，置
$$
        V(z)=e^{\kappa R(z-\mathrm i y_0)^2}F_\lambda(z),\qquad
        U_\pm(z)=e^{\kappa R(z-\mathrm i y_0)^2}S_{\pm,\lambda}(z) .
$$
先取小 $\kappa>0$ 使 $\kappa\delta^2<c_2/4$，再取小 $\lambda>0$ 使 $2D\lambda/R$ 小于 $c_2/4$ 及 $\kappa(d^2-\delta^2)/4$。在矩形
$|x|\le\delta,\ |y-y_0|\le d$
的两条水平边上，$\|V\|$ 与相应 $\|U_\pm\|$ 都指数小。在竖直外边上 $\|V-U_\pm\|$ 指数小。令
$$
                 M=\sup_{|y-y_0|\le d}\|V(\mathrm i y)\| .
$$
对两个半矩形分别以最大值原理估计
$e^{\pm c_3 R z}(V-U_\pm)$，取 $c_3>0$ 充分小。在公共轴上由 (2) 只有 $1+M$，其它三边均有常数界。故
$$
                  \|V-U_\pm\|\le (1+M)e^{-c_3 R|x|} .               \tag{4}
$$
第二次只看 $|x|\le K/R$ 的窄矩形，取固定 $K$ 使 $e^{-c_3 K}\le1/4$。窄矩形的两条竖边上由 (2)、(4) 得
$$
                  \|V\|\le e^{\lambda K+\kappa K^2/R}+(1+M)/4 .
$$
水平边已指数小。最大值原理给 $M\le C$，常数不依赖于 $y_0$。将 (4) 用在 $y=y_0$，移去模至少一的高斯因子即得 (3)。两次最大值原理均可对任一单位矩阵元使用，最后取上确界。由此没有留下 $e^{C D\lambda}$ 乘在靠近公共轴的误差上。

## 时间滤波

任取 $1-\nu<h_2<h_0$，第一种应用用相应缩短的时间比例。用 (3) 把 $s/R$ 的积分限制在 $|t+s|\le h_2 R$，余下只用实轴界和核尾。对固定 $j$，
$$
             |k^{(j)}(z)|
                 \le C_j e^{|\operatorname{Im}z|-c|z|^{1/\sigma}} .   \tag{5}
$$
对 $\chi(p)p^j$ 分部积分 $m$ 次得 $C_j^{m+1}(m!)^\sigma |z|^{-m} e^{|\operatorname{Im}z|}$，取最优整数即可。交换子的两种次序分别减去同一个 $F_\lambda$，共同轴积分里这一项消去。将两项分别推到 $x=\pm\delta$。在 $z=x+\mathrm i y$ 处，核的自变量是 $\eta(\mathrm iRz-t)$，模的增长因子至多 $e^{\eta R |x|}$，取 $b<c_1/2$，于是竖直外边由 (3) 给指数误差。在水平连接边 $y=\pm h_2$，核自变量模至少 $c\eta R$，由 (3)、(5) 仍有伸缩指数的小量。积分的 $R\eta$ 因子可被吸收。时间导数直接放到核上，每阶多一项 $\eta$。无穷实轴尾同样由 (5) 控制。这样得 (1)。对普通光滑窗在 (5) 中用任意固定次分部积分即可。

本页只断言局部乘子在固定小原格能量差**滤波后**的近交换，未处理任意大中间能量的未滤波实时间交换子。
