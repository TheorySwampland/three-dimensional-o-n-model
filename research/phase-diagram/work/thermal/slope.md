# 有序分支上的刚度温度导数

三维最近邻单位球面铁磁，$N\ge2$，$\beta$ 在有序集内任意紧区间 $J$，齐次场 $h e$，沿用[角流正交余项](residual.md)的记号。令 $R=h^{-1/2}$，$M=M(\beta,h)$，$m=m_*(\beta)$，以 $Y$ 表示任一横轴，记
$$
      Q_h(k)=\sum_x e^{\mathrm i k\cdot x}\mu_h(Y_0Y_x),\qquad
      \rho(h)=\tfrac12 h^2\sum_x x_1^2\mu_h(Y_0Y_x),\qquad
      \rho=\lim_{h\downarrow0}\rho(h).
$$
本页用[变场累积量](velocity.md)在有序区内证明 $\rho$ 的实际温度可微性。以下为研究推导，待复核。

## 结论

任取 $\epsilon>0$ 和 $0<\gamma<2/3$，在 $J$ 上一致有
$$
 \boxed{\begin{aligned}
   m,\ \rho,\ A=m^2/\rho&\in C^{1,\gamma}(J),\\
   |\partial_\beta \rho(h)-\rho'|+|h\partial_h\partial_\beta\rho(h)|
                 +|\partial_\beta M-m'|+|h\partial_h\partial_\beta M|
                       &\le C_\epsilon R^{-1+\epsilon}.
 \end{aligned}}                                                     \tag{1}
$$
特别地，刚度的温度导数可以在同一场上通过混合三点求极限，
$$
        \rho'=\lim_{h\downarrow0}\frac{h^2}2
             \sum_x x_1^2\sum_{\{u,v\}\text{ 近邻}}
                    \operatorname{Cov}_h(Y_0Y_x,s_u\cdot s_v).
$$
小场二阶矩的导数也有与原横向谱相同的主项精度。写 $s(k)^2=4\sum_\alpha\sin^2(k_\alpha/2)$，
$$
    B_h(k)=\frac{M^2/Q_h(k)-hM}{s(k)^2},\qquad B_h(0)=\rho(h).
$$
有 $\delta=\delta(\epsilon)>0$，在 $R|k|\le R^\delta$ 上，
$$
  \boxed{\begin{aligned}
    |\partial_\beta B_h(k)-\rho'|&\le C_\epsilon R^{-1+\epsilon},\\
    \left|\partial_\beta Q_h(k)-
               \partial_\beta \frac{m^2}{hm+\rho |k|^2}\right|
                         &\le C_\epsilon R^{1+\epsilon}.
  \end{aligned}}                                                    \tag{2}
$$
所有温度导数都保持 $h,k$ 固定。这里没有给出刚度温度导数的符号，也没有对 $m\to0$ 时的常数作统一控制。

## 一对场波作用在均值平方上

仍用[变场的约定](motion.md#单位长度给出的微分)，在有限盒记
$$
            B(H)=\frac1{2V}\sum_x |a_x(H)|^2,\qquad
                G(H)=\partial_\beta B(H)
                     =h^{-1}\mathcal V\left(\mu_H U/V\right).
$$
与谱量 $B_h(k)$ 区分。$G(H)$ 的等式只用实际场一阶导数与温度微分交换，$U$ 为全部近邻点积和。对任意固定 $j\ge1$ 及允许的低频率场波，取体量后有
$$
        |B_j|+|G_j|\le C_\epsilon R^{-1+\epsilon}.                  \tag{3}
$$
$B_j$ 已由[频带的第一轮场微分](packet.md#第一轮场微分)给出。$G_j$ 使用[单能量版本](velocity.md#磁化的温度导数)，此刻保留实际场变化的各个方向。具体取 $l$ 为不超过 $R^{1-\delta}$ 的最大二次幂，则
$$
 |G_j|\le C_\epsilon R^{2+\epsilon}l^{-3}
       +\sum_{n<l}\sqrt n\, |(F_{U,X_n})_j| .
$$
这是先在[变场累积量 (6)](velocity.md#场微分与下一阶)只留一枚 $U$，除以 $h\sqrt V$，再用该文第二轮 (4) 控制首项。用该文 (1) 的 $b<3/2$ 充分近 $3/2$，$\delta$ 足够小，即得 (3)。$G_0=M\partial_\beta M=O(1)$ 不属此界。取一枚纵向常场导数，得 $|h\partial_h(M\partial_\beta M)|\le C_\epsilon R^{-1+\epsilon}$。结合 $h\partial_h M=O(R^{-1})$ 及[磁化温度导数 (8)](velocity.md#磁化的温度导数)，已得 (1) 第二行的磁化部分。

令 $Q=Q_h(k)$，在 (3) 用两枚互反频率的 $Y$ 场。直接微分得到
$$
         B_2=h^2(Q^2+M\partial_h Q)=:E(k),\qquad
                              G_2=\partial_\beta E(k).
$$
分两次打在一阶均值上给 $Q^2$，两次都打在同一均值上时与纵向均值收缩，给 $M\partial_h Q$。故
$$
        |E(k)|+|\partial_\beta E(k)|\le C_\epsilon R^{-1+\epsilon}
                                 \qquad(R|k|\le R^\delta).          \tag{4}
$$
固定实正场下，格频率和温度的导数传至体量见[体量规则](motion.md#体量与插值规则)。关于 $Rk$ 的任意固定阶导数在 $R|k|\le 2$ 仍满足 (4)，只需缩小初始损失。

## 提取刚度

在正场保持 $h$ 固定，沿第一格轴，
$$
        Q_h(k)=M/h-\rho(h) k_1^2/h^2+O_h(k_1^4).
$$
直接代入 $E$ 得
$$
       E(k)=h M\partial_h M-M(\partial_h\rho(h)) k_1^2+O_h(k_1^4).
$$
$Q^2$ 与 $M\partial_h Q$ 中不含场导数的两份刚度项恰抵消。由 (4) 的二阶频率导数界，
$$
      |hM\partial_h\rho(h)|
           +|h\partial_\beta(M\partial_h\rho(h))|
                         \le C_\epsilon R^{-1+\epsilon}.
$$
故 $|h\partial_h\partial_\beta\rho(h)|$ 有同一上界。对 $\log h$ 积分到负无穷一致可积，$\partial_\beta\rho(h)$ 有一致连续极限。用刚度本身收敛，按温差积分可知该极限是 $\rho'$，且误差如 (1)。

说明 Hölder 指数。$f=\rho$ 或 $m$，$f_R$ 表示对应的小场函数。对任意固定正整数 $q$ 有
$$
       |\partial_\beta^q f_R|\le C_{q,\epsilon} R^{1+3q/2+\epsilon}.
$$
事实上取边长 $L\asymp R^{1+\eta}$ 的周期图，每个横向二点插入 $q$ 枚能量和，按[能量矩 (1)](heat.md)估到 $C_q V^{q/2}$，距离平方求和连同 $h^2$ 再乘 $C h^2 L^5$。常场均值更直接。传到体量的任意高精度误差由同一[体量规则](motion.md#体量与插值规则)处理，距离权只多固定幂。对 $f'_{2R}-f'_R$ 用已证 $O_\epsilon(R^{-1+\epsilon})$ 和上述高阶界，在略大的有序紧区间上一维高阶插值。任取 $\epsilon>0$，先取 $q$ 充分大，得
$$
       |f''_{2R}-f''_R|\le C_\epsilon R^{1/2+\epsilon}.
$$
对温差 $u$，逐二次幂对两种上界取小，在 $R\asymp |u|^{-2/3}$ 分开求和，得到 (1) 第一行。$A$ 用 $m,\rho$ 一致离零即得。

## 留下非零格频率

$R|k|\le R^\delta$ 时，由[能量的两枚场微分 (2)](velocity.md#结论)，
$$
     h^2|\partial_\beta Q_h(k)|\le C_\epsilon R^{-2+\epsilon}.
$$
另一方面[角流公式 (3)](residual.md#两个-ward-恒等式)给
$$
       c (h+s(k)^2)^{-1}\le Q_h(k)\le C(h+s(k)^2)^{-1}.
$$
于是 $|\partial_\beta Q_h(k)/Q_h(k)|\le C_\epsilon R^\epsilon$。这里及下文任何固定次 $R^\delta$ 损失先将 $\delta$ 取得充分小。所有在 $R|k|\le2$ 的这些界都可作关于 $Rk$ 的固定阶微分，用频率插值及分母下界即可。

置 $D_h(k)=B_h(k)/M^2$。在 $k\ne0$，
$$
      h\partial_h D_h(k)=\frac h{s(k)^2}
        \left(\frac{h\partial_h M}{M^2}-
                 \frac{E(k)}{M h^2 Q_h(k)^2}\right).
$$
这是对 $1/Q_h(k)=h/M+s(k)^2 D_h(k)$ 微分得到的。括号及其温度导数由 (4) 和磁化界至多为 $C_\epsilon R^{-1+\epsilon}$，$R|k|\le2$ 时还有 $(R|k|)^2$，因为在原点消失、关于频率为偶且有二阶导数界。因此
$$
       |h\partial_h\partial_\beta D_h(k)|
                    \le C_\epsilon R^{-1+\epsilon}
                             \qquad(R|k|\le R^\delta).               \tag{5}
$$
在 $R|k|\le1$ 时沿穿过 $k$ 的直线，与零频值的差至多为 $C_\epsilon R^{-1+\epsilon}(R|k|)^2$。确实在这根直线上除以 $s(k)^2/h$ 时可用二阶 Taylor 积分保留任何所需固定阶导数。将差从固定正场积分到 $h$，起点差为 $O(|k|^2)$，得到
$$
       |\partial_\beta(D_h(k)-D_h(0))|
                            \le C_\epsilon R^{-1+\epsilon}(R|k|)^2 .
$$
$1<R|k|\le R^\delta$ 时，先用 $h'=|k|^2$ 的结果，再积 (5)。额外花费至多 $C_\epsilon |k|^{1-\epsilon}$。因此用 (1) 及 $M-m=O(R^{-1})$，并用[刚度与横向谱 (2)](residual.md#结论)的未求导界，即得 (2) 第一式。将这些估计代入 $Q_h=M^2/(hM+s(k)^2B_h(k))$ 的温度导数，用 $s(k)^2=|k|^2+O(|k|^4)$ 就是第二式。
