# 角流估计传回磁化温度导数

三维最近邻单位球面，任意固定整数 $N\ge2$，$J$ 为有序集内任一紧区间。沿用[有序区磁化导数](derivative.md)。以下为研究推导，待复核。

在 $h=R^{-2}$ 趋零时，由[同频角流的热响应](residual.md)可将先前的 $1/3$ 次撤场速度提高到 $1/2$ 次。具体地，
$$
  \boxed{\begin{aligned}
       |\partial_\beta M(\beta,h)-m'(\beta)|
                                     &\le C_\epsilon R^{-1/2+\epsilon},\\
       m&\in C^{1,\gamma}(J)\qquad(0<\gamma<1/3).
  \end{aligned}}                                                     \tag{1}
$$
此外 $A=m^2/\rho$ 和 $d=(N-1)(m/\rho)^{3/2}/(16\pi)$ 均在 $C^\eta(J)$ 中，$0<\eta<2/3$。这些结论仍只在有序集内部使用。

## 一份能量的起点

对任意纵横分量的中心化谱，$p=R|k|$、$w=1+p$，有
$$
      |\partial_\beta Q_Z(k)|\le C_\epsilon R^\epsilon
           \min\big(R^{5/2} w^{3/2},\ R^{8/3}w^{-1/3}\big).
                                                                  \tag{2}
$$
第二项由[原导数 (7)](cascade.md#一份能量的起始值)。当 $p\le R^{1/8}$ 时，横向第一项由[角流余项 (2)](residual.md#结论)得到，纵向仍用值界 $C L$ 和二阶导数界 $C_\epsilon R^{4+\epsilon}$。其它频率上直接用第二项，因为 $w\ge R^{1/11}$ 即有 $R^{8/3}w^{-1/3}\le R^{5/2}w^{3/2}$。按[累积量的有限周期比较](cascade.md#体量与有限图)，在相应周期图的全部格频率也成立。

再用[扣除均值后的递推 (9)](cascade.md#在真实倾斜中始终扣除均值)，由 (2) 对其中的一份能量起点有
$$
       B(U)\le C_\epsilon R^\epsilon
                    \frac{R^{5/2}w^{3/2}}{\sqrt V P(k)},\qquad
       z_n B(U)\le C_\epsilon R^\epsilon\frac R{P(k)} ,
$$
因为 $z_n\le Cw^{-3/2}$。一旦原表至少有两项，递推到只余 $U$ 时必已有一个这样的 $z_n$。因此该文 (6) 在只有一份能量时也只需第一项。由此 (10)、(11)、(13) 中均可删去 $\iota$ 项。取 $a$ 充分靠近一，原文的逐阶估计给出 (2)、(3) 对**任意至少含一份能量**的表都可取 $b<1$。

还要改进该文 (12) 的起始值。$R=n$ 时需要 $|K_h(U,X_n)|\le C_\epsilon n^{-1+\epsilon}$。直接用 (2) 第一项会要求对 $W_n$ 的 $3/2$ 次频率矩估计。为保留原方块窗口，先在 $p\le R^{1/8}$ 用[角流余项](residual.md#结论)的 $C_\epsilon R^{5/2+\epsilon}$，在 $p> R^{1/8}$ 用 (2) 第二项。后者至多 $C_\epsilon R^{5/2+1/8+\epsilon}$，且
$$
               \int_{R|k|>R^{1/8}}W_n(k)\,d\lambda(k)
                                       \le C n^{-3} R^{-1/8}.
$$
确实至少有一根坐标超过该阈值的常数倍，对该坐标用 $C\min(1,(n|k_i|)^{-2})$ 的一维界，其余直接积分。于是
$$
              n^{-1/2}\int W_n(k)|\partial_\beta Q_Z(k)|\,d\lambda(k)
                                       \le C_\epsilon n^{-1+\epsilon}.
$$
$R\asymp n$ 时也一样。由 $w_n\le W_n$，对 $F_h(n)$ 和 $F_h^+(n)$ 都可使用。

## 对温度和场求和

现在[逐档相加](derivative.md#由频带相加)中所有的 $b$ 都可取到严格小于一，末级也可取 $C_\epsilon R^{-1/2+\epsilon}$。因此得 (1) 首行。二阶导数仍由[比热的场微分](derivative.md#比热和导数连续模)给出 $C_\epsilon R^{1+\epsilon}$。对温差 $u>0$ 取 $R=u^{-2/3}$ 即得 (1) 次行。沿场积分还给出
$$
         p_\beta(\beta,h)=p_\beta(\beta,0)
                    +h m'(\beta)+O_\epsilon(h^{5/4-\epsilon}) .
$$
刚度的温度连续模已由[角流余项 (2)](residual.md#结论)得到，故 $A,d$ 也有同一连续模。这里的收敛速度不能决定 $m'$ 的符号。
