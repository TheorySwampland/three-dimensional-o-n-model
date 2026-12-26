# 从四元改值到一次固定高斯平移的后验增量

**条件定理，研究推导待复核。** 取[同片磁读数](fiber.md)的三维自由 XY、$\beta_\chi$、W、H、单盒 (P)。固定 $\sigma,\epsilon>0,\rho\ge0$，$\sigma+\rho+\epsilon<\Delta/2$，使用
$$
       Y=aU+Z,\qquad M^{-\rho}\le a\le1,\quad
       \mu=\mathcal L(Y),\quad m(y)=E[aU\mid Y=y].
$$
$G$ 是标准高斯到 $\mu$ 的凸梯度，$W$ 为一份标准高斯。下文的改动在**高斯像**上是确定的平移。与[固定其余高斯像再改四个实际值](four.md)相比，不解随机的四元方程，也不用在一个已知例外集上先求逆再选方向。

## 一次固定平移

若磁场不共形，存在固定 $C,D_0,c>0$，使对每个固定 $D>D_0$ 和所有充分大的 $M$，以至少 $1-e^{-M}$ 的扩大表设计概率，对全部振幅及
$M^{-D}\le h\le M^{-D_0}$ 同时成立
$$
  \boxed{\qquad
      \sup_{\substack{|\delta|\le 2h\\|\operatorname{supp}\delta|\le4}}
      \Pr_W\left\{|m(G(W+\delta))-m(G(W))|
                                       \ge c M^\epsilon\right\}
                        \ge M^{-C}h^4 .
    \qquad}                                                        \tag{1}
$$
局部表的设计概率下界为 $M^{-109}$。$\delta$ 可看设计、振幅、$h$，不看高斯样本。原格上把 $U,G,m$ 都换成相应原格报告的版本时，在同样的设计上，对每张表先固定 $M$ 和振幅，再取足够细的格距，(1) 同样成立。

于是只要能在原格上给出某个 $p>4$ 的上界
$$
         E_W |m(G(W+\delta))-m(G(W))|^p
                                \le M^{B}|\delta|^p                \tag{2}
$$
且 $B$ 固定，沿一列 $M$ 在至少一种振幅及比 $e^{-M}$ 更大的扩大表设计概率上有效，即可得共形。每张表及振幅均可先固定，再用任意细格距。只需对某个充分大固定 $D$ 的全部四位以内平移 $|\delta|\le 2M^{-D}$ 有效，$D$ 取到 $D(p-4)>B+C$ 即可。所需的是同一份真实后验均值在两次读数上的差。尚未证明 (2)。

## 四维球里的概率

取[四维球平均](average.md)的记号，$\theta$ 在四维单位球中均匀，$I$ 在四元坐标集上均匀，均独立于 $W$。$J_h$ 用真实密度 $p_\mu$，下式中方差只对 $\theta$。置 $R=M^\epsilon$。对任意预定 $b>0$，非共形时还有
$$
  \boxed{\quad
     \Pr_{I,W}\left\{J_h(W)>b\log M,\quad
              \operatorname{Var}_\theta G(W+h\iota_I\theta)
                                              \ge R^2/8\right\}
                         \ge M^{-C_1} h^4 .
   \quad}                                                          \tag{3}
$$
其中 $C_1,D_0$ 与 $b,D$ 无关，$M$ 门槛可依赖二者。

确实按[四元改值 (2)](four.md#只挪四个实际坐标的凸输运检验)取开集 $E$，使
$$
    \Pr\{Y^\circ\in E\}\ge M^{-C_2},\qquad
         \mu(E_R)\le M^{-A},\qquad E_s=\{y:\operatorname{dist}(y,E)<s\}.
$$
这里 $C_2$ 固定，$A$ 最后选取。用[中心定位 (2)–(3)](average.md#先按实际值定位平均的中心)，取 $r=1/2$，$L$ 为 $\sqrt{\log M}$ 的充分大固定倍数，令 $D_0>\rho$ 足够大使两式例外项都低于 $M^{-C_2-2}$。再平均 $I$，得
$$
                   \Pr_{I,W}\{G_h(W)\in E_1\}
                              \ge M^{-C_3} h^4 .
$$
$C_3$ 固定。由[平均的密度 (4)](average.md#平均前后的密度)，其中 $J_h(W)\le b\log M$ 的部分至多 $C M^{b-A}$。此外
$$
           \Pr_{I,W,\theta}\{G(W+h\iota_I\theta)\in E_R\}
                                    \le C M^{-A/2} ,
$$
因为平移标准高斯的密度比有一致的二阶矩。在 $G_h(W)\in E_1$ 时，若至少一半的球平均读数不在 $E_R$ 内，则其方差至少 $(R-1)^2/2$。其余情形的概率由 Markov 不等式至多 $2C M^{-A/2}$。取 $A$ 使这两项相对 $M^{-C_3-4D}$ 都可忽略，即得 (3)。这是同一设计事件内对所有 $h$ 的概率下界，不要求某个 $W$ 同时实现全部增量。

## 取两份球内读数

在 (3) 的事件上，[后验均值式 (5)](average.md#真实后验均值的差)说明 $\operatorname{Var}_\theta m(G(W+h\iota_I\theta))>R^2/32$。再取独立同律 $\theta'$，两份后验均值之差的平方在 $\theta,\theta'$ 中平均大于 $R^2/16$，逐样本至多 $4a^2 n$。所以
$$
    \Pr_{I,W,\theta,\theta'}\left\{
      |m(G(W+h\iota_I\theta'))-m(G(W+h\iota_I\theta))|>R/8
                              \right\}\ge M^{-C_4} h^4 ,
$$
$C_4$ 仍与 $D$ 无关。先固定一份 $I,\theta,\theta'$ 达到此下界的一半，令 $\delta=h\iota_I(\theta'-\theta)$。在 $|W_I|_\infty\le M^{D_0/2}$ 上将 $W+h\iota_I\theta$ 换回标准高斯，密度比至多二。所弃高斯尾比任意固定幂小，故得到 (1)，不损失 $h$ 的幂次。

## 与一阶矩的差别

对任何上述有界信号的高斯混合，不需要磁场假设，已有
$$
       E_W|m(G(W+\delta))-m(G(W))|\le C n^2|\delta|
                                      \qquad (|\delta|\le1).        \tag{4}
$$
事实上 $Dm$ 是后验协方差，算子范数至多 $na^2$。$G$ 的逆为收缩凸梯度。对任意 $|v|\le1$，高斯分部积分给
$$
        E\operatorname{tr} DG(W+v)=E\langle W,G(W+v)\rangle\le C n ,
$$
由逐坐标位移和 $DG\succeq I$ 可先截断再取极限。沿线积分即得 (4)。该一阶界不足以和 (1) 比较。

更精确地，若对某个 $p>4$，
$$
       \int\|\operatorname{Cov}(aU\mid Y=G(z))\,DG(z)\|_{\rm op}^p
                                  \,d\gamma(z)\le M^B ,
$$
则先在 $4$ 与 $p$ 之间选指数，沿线积分，再用小平移密度比的固定阶矩，即得这个较低指数的 (2)。这一写法保留了协方差和逆微分的方向相乘。
