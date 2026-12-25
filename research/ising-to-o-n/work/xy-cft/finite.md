# 不加原点自旋，有限个零点确定磁场

**研究推导，待复核。** 在[两荷源函数](source.md)中只读最大的有限个参数 $\lambda_j$，即最靠近零的若干负实根的负倒数，按重数计，不够时补零。随磁场弱极限，每个固定 $\lambda_j$ 连续，由紧一致解析收敛和局部零点计数即知。以下将[一个原始自旋](root.md)替换成**同一磁场的一枚缩窗**。代价是现阶段允许读有限多个根。区别在于缩窗要先作格距极限，再在同一连续场内缩小。

记 $H_\mu(w;f,g)=\mathbb E_\mu e^{t(Z(f)+\bar Z(g))}$，$t^2=w$，窗为非负光滑紧支。固定高斯探针方差单位如[热核探针](source.md#唯一性不必测二点)。固定一个非负光滑概率窗 $h$。对同一个 $\beta_\chi$ 自由态有下列两个结论。

1. 存在一个**有限** $m$，只需对所有 $f,g$ 有 $\lambda_{a,1},\ldots,\lambda_{a,m}$ 各自收敛，就有[全格距唯一性](normalization.md)。$m$ 可以由一条已知非高斯子列在 $h$ 上的首个参数正下界及下文 (5) 的常数选择，和待比较的 $f,g$ 无关。反向对每个 $m$ 成立。
2. 在一份非高斯、尺度协变、无接触的磁场极限上，$0<\Delta<1$，只需比较同样**有限**个参数在一个原点固定的特殊共形变换 $F$ 前后的值，就可取得全场共形性。变换和两窗权见[首根 (2)](root.md)。这里的 $m$ 也只依赖内窗和场，不依赖宏观窗。一个更弱的误差条件见 (8)。

没有证明上述有限组格点量已经收敛或满足所需的变换律。

## 由首个参数取得二点

先作结论 1。只用 $\lambda_{a,1}(f,g)$ 的全列收敛。已证[非高斯子列](../non-gaussianity/README.md#当前结论)给 $\lambda_{1}(h,h)>0$，因为 $Z(h)+\bar Z(h)$ 的四阶累积量严格负。故所有聚点的这一共同参数都是正数。更换格距的正因子满足
$$
 c_\mu(r)^2=\frac{\lambda_{\mu,1}(B_r h,B_r h)}{\lambda_{\mu^r,1}(h,h)},
 \qquad
 c_\mu(r)=\|\Phi^1(B_r p)\|_{L^2(\mu)},\quad
 \mu^r=\operatorname{Law}_\mu(\Phi(B_r\,\cdot)/c_\mu(r)).
$$
因为 $\mu^r$ 也是聚点，这与 $\mu$ 无关。由[热核探针 (5)](source.md)的论证和[指数界](normalization.md#标度和指数)，所有聚点有相同的无接触幂律二点且 $1/2<\Delta\le3/4$。这一步没有说其余磁阶已伸缩协变。从此将全体场乘同一常数使
$$
                 \mathbb E Z(x)\bar Z(y)=|x-y|^{-2\Delta}.
$$
对结论 2 也作此约定。

## 一枚缩窗与外部的首项

置 $h_r(x)=r^{\Delta-3}h(x/r)$，记 $\sigma_r$ 为 $r^\Delta Z(r\,\cdot)$ 的律。对每个具有上述纯幂协方差的聚点 $\sigma$，定义
$$
 \Gamma_\sigma(A)=\lim_{|y|\to\infty}|y|^{2\Delta}
                            \mathbb E_\sigma[A\bar Z(y)] .
$$
$A$ 是固定紧支磁窗词。这个极限存在，且若 $A$ 作用在缩小场上，$B$ 是支在远离零点的一个固定紧集内的磁词，则
$$
 \begin{split}
 \mathbb E_\mu[A(r^\Delta Z(r\,\cdot)) B]-\mathbb E_{\sigma_r} A\ \mathbb E_\mu B
   = r^\Delta \big(&\Gamma_{\sigma_r}(A)\mathbb E_\mu[Z(0)B]\\
       &+\widetilde\Gamma_{\sigma_r}(A)\mathbb E_\mu[\bar Z(0)B]\big)+o(r^\Delta),
 \end{split}                                                         \tag{1}
$$
其中 $\widetilde\Gamma$ 将定义中的 $\bar Z(y)$ 换成 $Z(y)$。

具体说明极限次序。先按[两个可动尺度的奇词](stress/odd.md#结论)及[按盒和计数 (1) 和 (8)](stress/mass.md)取固定实半径比，沿同一磁场逼近列送格距到零。由纯幂二点，格点内外盒和之比趋于 $r^{3-2\Delta}$，单分量均方根 $a_s$ 的比值趋于 $r^{-\Delta}$。格点端系数在实分量单位下有界。先用同一个内端、两枚不同的单外点来比较远腿比，远点距内团半径的倍数分别为 $L,L'$。因纯幂二点，[二点相对平移中的 $D_y$](stress/mass.md) 在格距极限后有统一界，故两个比值之差为 $O((1+\log\min(L,L'))^{-c})$。这就给出 $\Gamma$，也识别了实际格点内端系数的极限。将内端取在 $r$，外端取在一，格点投影误差除以 $r^\Delta$ 后至多 $C(1+|\log r|)^{-c}$。系数按 $\mathbb E Z(x)\bar Z(y)=|x-y|^{-2\Delta}$ 换元，也可用 $A=Z(h)$ 核定，此时 $\Gamma_\sigma(A)=1$。偶偶的协方差由[两条跨边](../os/cluster.md)为 $O(r^{2\Delta})$。异奇偶两端自动为零。

固定 $u>0$，令
$$
 A_t=\exp\{t(Z(h)+\bar Z(h))\},\quad
 B_t=\exp\{t(Z(f)+\bar Z(g))\},\quad
 T_\sigma(w)=\frac{\Gamma_\sigma(A_t)}{t H_\sigma(w;h,h)},\quad
 Q_\mu^+(w)=\frac{\mathbb E_\mu[Z(0)B_t]}{t H_\mu(w;f,g)} .
$$
$Q_\mu^-$ 用 $\bar Z(0)$。$A_t$ 中正负窗系数改为 $u,u^{-1}$ 时，$\Gamma,\widetilde\Gamma$ 分别乘 $u,u^{-1}$，不变项仍为 $H_\sigma$。在分母一致离零的固定轮廓上，(1) 给
$$
 \frac{H_\mu(w;f+u h_r,g+u^{-1}h_r)}
 {H_{\sigma_r}(w;h,h)H_\mu(w;f,g)}
 =1+r^\Delta w T_{\sigma_r}(w)
             \big(uQ_\mu^+(w)+u^{-1}Q_\mu^-(w)\big)+o(r^\Delta).       \tag{2}
$$
这一步可在任意固定复紧集上先对分子作展开。按[跨组配对](../os/cluster.md)除以 $r^\Delta$ 后至少一根跨腿的费用仍有界，内团和外团的同侧配对费用也都有界。总次数 $2k$ 的上界为 $C^{2k}(2k-1)!!$，与指数展开的 $(2k)!$ 相消，尾项一致趋零。远腿和固定点读数同理。此处 $\sigma_r$ 可以随 $r$ 变化。

## 非零留数落在有限段

[两荷源方向公式 (8)](source.md)给
$$
       T_\sigma(w)=\int\frac{d\tau_\sigma(\lambda)}{1+w\lambda},
       \qquad \tau_\sigma\ge0,\quad \int d\tau_\sigma=1 .               \tag{3}
$$
取负荷方向的远窗，质量一，乘以距离的 $2\Delta$ 次方，再送远即可。测度支撑在 $H_\sigma(w;h,h)$ 对应的参数及零上，远窗平滑化不影响极限。记 $X=\Re Z$。由内部旋转及关于第一轴的反射，在 $w=0$ 展开有
$$
 \int \lambda\,d\tau_\sigma(\lambda)
     =-\frac43\lim_{|y|\to\infty}|y|^{2\Delta}
                        \operatorname{cum}_\sigma(X(h),X(h),X(h),X(y)).
                                                                         \tag{4}
$$
这是 $e^{2tX(h)}$ 在一枚远实腿上的三次系数。由[远腿四阶亏损](pole/deficit.md)，只要 $\lambda_{\sigma,1}(h,h)\ge l>0$，就有
$$
        \int \lambda\,d\tau_\sigma(\lambda)\ge d>0.                    \tag{5}
$$
这里 $d$ 对同一幂律协方差和 $l$ 一致。确实 $-\kappa_4(X(h))=\tfrac34\sum_j\lambda_j^2\ge3l^2/4$，$h$ 上的磁势 $\sup_x\mathbb E X(x)X(h)$ 有统一上界，远窗二点在整个内窗上除以 $|y|^{-2\Delta}$ 一致趋于 $1/2$。取格距极限后再送远，正是 (5)。

所以在 $\lambda\ge d/2$ 有正的总质量。令 $V=\mathbb E|Z(h)|^2$，取
$$
                     m>4V/d+1 .                                     \tag{6}
$$
由 $\sum_j\lambda_j\le V$，这段内所有重根都在前 $m$ 枚内，且再向下留有余量。结论 1 可先固定非高斯参考聚点；在首参数全列收敛的前提下 $l$ 和 $V$ 直接由该聚点定出。若首参数本身已经不收敛，所需蕴涵对任意 $m$ 都成立。结论 2 中 $\sigma_r=\mu$。

## 零点和的移动

先作结论 1。$H_{\sigma_r}(w;h,h)$ 的前 $m$ 个参数与 $r$ 及聚点都无关。对其中每个**不同的** $\lambda\ge d/2$ 画一个小圆 $C_\lambda$，中心为 $w_\lambda=-1/\lambda$，使各盘不交，且只含这一组重根。由 (6)，可以使各盘上的根始终在前 $m$ 个中。其余参数的乘积在圆周上一致离零，因它们与盘有统一间隔且一次和有界。取外窗 $f,g$ 在一片小开球中，远离原点，振幅足够小，使 $H_\mu(w;f,g)$ 在包住诸盘的整个大盘上和一相差至多 $1/2$。对 $u=1,2$，记 $S_\mu(r,\lambda;f,g,u)$ 为 (2) 分子在 $C_\lambda$ 内的**根的和**，按重数计，$n_\lambda$ 为内窗原有的重数。由 (2) 及辐角原理，
$$
 \boxed{\quad
 r^{-\Delta}(S_\mu-n_\lambda w_\lambda)
  =\frac{\tau_{\sigma_r}(\{\lambda\})}{\lambda^2}
       \big(u Q_\mu^+(w_\lambda)+u^{-1}Q_\mu^-(w_\lambda)\big)+o(1).
 \quad}                                                              \tag{7}
$$
具体是沿圆周对 (2) 的近一比值取对数，根和差是其对数积分乘 $-1/(2\pi\mathrm i)$，由分部积分得到。$w T_{\sigma_r}$ 在 $w_\lambda$ 的留数为 $-\tau_{\sigma_r}(\{\lambda\})/\lambda^2$。同样在阈值 $\lambda>d/4$ 内选一个避开参数的外圆，根计数保证所用根和由前 $m$ 个参数完全确定。无需逐个标记分裂后的根。

任取两个聚点 $\mu,\nu$。上式左边对它们相同。取一列 $r\downarrow0$，使两份有限多个原子质量各自收敛。由 (5)，至少一个 $\lambda$ 对 $\mu$ 的极限质量严格正。取 $f=0$、$g$ 为小正窗。此时 $Q^-=0$，$Q^+(w)=\int g(y)|y|^{-2\Delta}dy>0$，两场相同。故 $\nu$ 在同一参数上的极限质量相同。现在取任意小窗及两种 $u$，可知 $Q_\mu^\pm(w_\lambda)=Q_\nu^\pm(w_\lambda)$。由[固定一腿的 Taylor 系数 (6)](root.md)及解析延拓得 $\mu=\nu$。这一恢复不需要内窗在两份场中有相同的高阶分布。

## 一个共形变换

在结论 2 的前提下，取任一 $\tau_\mu(\{\lambda\})>0$ 且 $\lambda\ge d/2$ 的参数。只需对小外窗及 $u=1,2$ 有
$$
 S_\mu(r,\lambda;f^F,g^F,u)-S_\mu(r,\lambda;f,g,u)=o(r^\Delta).       \tag{8}
$$
由 (7) 得该参数上的两个 $Q^\pm$ 满足 (2) 所需的变换关系，按[单外腿变换的证明](root.md#只用一片与一次变换)得共形。若假设前 $m$ 个参数在 $F$ 下均不变，则内窗也会随之变动。但 $F(0)=0,DF(0)=1$，还原到内尺度的 $h_r^F$ 与 $h$ 只差 $O(r)$ 的光滑窗。由次高斯矩界，(2) 的分子在诸轮廓上只差 $O(r)$，故根和也只差 $O(r)$。因 $\Delta<1$，这就给出 (8)。反向由共形变换律同样得到 (8)。
