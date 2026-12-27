# 零场热响应可只看一处垂直钉扎后的活动四点

研究推导，待复核。三维最近邻 $N=3,4$，各向同性零场偶周期。令 $S=\sum s_x$，$\chi=E|S|^2/V$ 是**点积**磁化率。固定根 $i$，$\delta_i$ 表把六条入射键同时乘 $e^s$ 后在零处导数，记
$$
        H=E\frac{N(s_i\cdot S)^2-|S|^2}{N-1} .
$$
$\delta_i H$ 保持根及外端不动。给定 $s_i=e_Z$，在原图剩余格点上记条件期望 $E^\circ$，即删去根后在其六邻点各加实场 $\beta Z$。令 $P=(X,Y)$ 垂直于 $Z$，$W=\sum_{x\ne i}P_x,\ U=\sum_{j\sim i}P_j$，定义
$$
                    C= \operatorname{Cov}^\circ(|W|^2,|U|^2).
$$

## 有限周期公式

有 $C\ge0$，且
$$
 \boxed{\qquad
      \beta\partial_\beta\chi
        =N\chi-\tfrac N2+\tfrac12\delta_i H
                         +\tfrac{N\beta^2}{8} C-\tfrac N2 H .
       \qquad}                                                     \tag{1}
$$
两张窗重叠，$W$ 包括全部 $U$ 的位置。用 $z_W=W_X+\mathrm i W_Y$，$z_U$ 同样，另有
$$
            H=2\chi-1+\tfrac{\beta^2}{8}
                                    E^\circ[z_W^2\bar z_U^2] .      \tag{2}
$$
因此余项只有两个活动四点之差。它们在同一张有局部实场的图上。

## 根的方向与长度

将根长度改为 $\sqrt\lambda$，其它点长度一，指数、$S$ 都使用实际长度。在根方向为 $n$ 时，由旋转对称，
$$
       E_\lambda |P_\Sigma|^2=\frac2N G(\lambda)
                     +H(\lambda)(|n_P|^2-2/N),
$$
其中 $G(\lambda)=E_\lambda |S|^2$ 是未固定方向的期望，$H(\lambda)$ 是按原定义把 $s_i$ 仅在 $s_i\cdot S$ 中换成单位方向所得值。于是
$$
       G'(1)=\chi+\beta\partial_\beta\chi,\qquad
       H'(1)=\chi+\tfrac12\delta_i H .
$$
第一式用每条边在所有根的和中计两次，显式根变化读取 $E(s_i\cdot S)=\chi$。第二式的显式根变化同样为 $\chi$。

取实际根为 $e_Z+\sqrt t\,e_X$，故 $\lambda=1+t,\ |n_P|^2=t/(1+t)$。上式对 $t$ 在零的导数为 $2G'(1)/N-2H'(1)/N+H$。另一方面，直接读出
$$
    \frac{E^\circ e^{\sqrt t\,\beta U_X}|W+\sqrt t\,e_X|^2}
         {E^\circ e^{\sqrt t\,\beta U_X}} .
$$
其导数为
$$
           1+2\beta E^\circ W_X U_X+\tfrac{\beta^2}4 C
                           =2\chi-1+\tfrac{\beta^2}4 C .
$$
末步是横向 Ward 式 $\beta E^\circ W_X U_X=E^\circ\sum_{x\ne i}Z_x=\chi-1$，这两个等号均保留了六个邻点。对照导数得 (1)。另将被读量换成 $(W_X+\sqrt t)^2-W_Y^2$，其期望为 $H(\lambda)t/(1+t)$。角平均给 $E^\circ[(W_X^2-W_Y^2)U_X^2]=E^\circ[z_W^2\bar z_U^2]/4$，再次比较导数得 (2)。这两式也用于任意 $N\ge3$。$C$ 非负在 $N=3,4$ 直接用活动、被动两块的条件角正关联与半径表 FKG，同[活动圆周公式](gain.md#只有一个根的角响应)。

## 两个尺度的检验

由 (1)–(2)，
$$
      \beta\partial_\beta\chi
          =\tfrac12 \delta_i H+
                 \tfrac{N\beta^2}{8}
                  \left(C-\tfrac12 E^\circ[z_W^2\bar z_U^2]\right).
                                                                    \tag{3}
$$
具体地，括号等于 $4\operatorname{Cov}^\circ(W_X^2,U_Y^2)$，用平面旋转的四阶缩并即可。这一部分与[两枚端点的过点权](../doubling/pair.md)中已经能定号的同根响应有所区别。

沿 $\beta$ 在任意固定正紧段 $J$ 上，若存在非负可积 $w$ 或一列统一 $L^1$ 有界的 $w_L$，满足
$$
       C\ge \tfrac12 E^\circ[z_W^2\bar z_U^2]
                    -\frac4{N\beta^2}\delta_i H-w_L(\beta)\chi ,
                                                                    \tag{4}
$$
则 $J$ 内沿这些周期发散的点右侧也沿相同周期发散，且任何有序点右侧仍有序。确实 (3) 给 $\partial_\beta\log\chi\ge-C_J w_L$，前者直接积分，后者用 $\chi/V\to m_*^2$，见[整盒磁化式](../../../ising-to-o-n/work/phase-diagram/loop.md)。如须从一份固定周期子列读整个 $\mathcal D_N$，可用[周期磁化率判据](../../../ising-to-o-n/work/phase-diagram/susceptibility.md)保证任一发散点全列趋于无穷。

若另在 $\chi$ 超过固定常数、$\chi/V$ 低于固定正数时，能将 (4) 右端增加 $c\chi^{1+\eta}$，$\eta>0$，则实际磁化率任一发散点右方都有序。由积分因子，给定左端 $\chi\to\infty$ 后，向右必须在趋零的距离内越过 $\chi/V$ 的固定水平，按原 (4) 保持正底即可。这个附加条件仍然会作用于有序分支上磁化很小的内点，因而可改用**随周期变化的中间尺度**：取任意 $\epsilon_L\downarrow0$，只在 $\chi/V\le\epsilon_L$ 且 $\chi$ 充分大时加强。选 $\epsilon_L$ 下降充分慢，使在所考察的 $J$ 上各个 $m_*=0$ 的点都有 $\chi/V=o(\epsilon_L)$。可如此选，因为若 $\beta_L\to\beta$ 且 $m_*(\beta)=0$，由压强割线或固定块平均上界得 $\chi_L/V\to0$，零磁化集合闭且 $J$ 紧。这样仍可在原 (4) 下向右传递 $\epsilon_L$ 的固定比例，足以矛盾。

上述是充分条件。没有证明 (4)，也没有把固定两端的过点估计直接用于随周期全图移动的端点。将根表面保留实场 $h>0$ 时另可用[一根活动角的实场检验](gain.md#温度检验)避免选择中间尺度。
