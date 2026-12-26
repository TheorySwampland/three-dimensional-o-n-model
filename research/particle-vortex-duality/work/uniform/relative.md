# 带荷实倾斜下按块长选择标量半径

**研究推导，待复核。** [未积角的整律估计](tilt.md)按块体积的平方根选择 $v$。这里先消去会在两份概率间抵消的小角涨落，得到只须超过块长的结果。允许每层 $R^{-2}\le M(c)\le C/R$，不要求固定的四次耦合，也不预设带荷指数矩有界。

## 结论

模型及归一按[实倾斜的定义](tilt.md#结论)，取
$$
   \begin{gathered}
       c\ge c_0>0,\quad R^{-2}\le M=M(c)\le C/R,\qquad
       \lambda v^2\ge L_0,\quad \|q\|_1\le C,\quad \|t\|^2\le C R ,\\
       p=\log(2+R)+\|t\|^2,\qquad
       L=\lceil A p/M\rceil,\qquad v/L\to\infty .
   \end{gathered}
$$
$E$ 端点和零和荷 $q$ 在 $Q_{CR}$，$t$ 支在 $E$。给定任一 $D>0$，$A$ 取足够大，每层先送体积至任一正方偶周期聚点。则
$$
 \boxed{\begin{aligned}
     &\left|\frac{G_v(q;t)}{G_c^{\rm V}(q;t)}-1\right|
       +\left\|\operatorname{Law}_{v,q,t}(\operatorname{round}X|_E)
               -\operatorname{Law}^{\rm V}_{c,q,t}(N|_E)\right\|_{\rm TV}\\
     &\hspace{55mm}\le C_D (L/v)^2+e^{-Dp}.
 \end{aligned}}                                                    \tag{1}
$$
第一项的 $G$ 均用各自无荷无源分母，第二项的两份概率以各自带荷倾斜总质量归一。原整数面 $n=*m$ 也能替代 $\operatorname{round}X$。第一项若只关心相对误差本身，追加的 $e^{-Dp}$ 可由[单表对数导数](logarithm.md)进一步讨论。对任意支在 $E$ 上的实表 $h$，两份概率下带因子 $e^{i(h,X)}$ 与 $e^{i(h,N)}$ 的复测度也有 (1) 的总变差界，只须右端再加
$$
    C_D\left( \|T^\mathsf T h\|/v+
                          \sqrt p\,\|T^\mathsf T h\|_1/v^2 \right).
                                                               \tag{2}
$$
所以 $M\asymp1/R$ 时，有实倾斜 $\|t\|^2=O(R)$ 可取 $v\gg R^2$，无倾斜或有界二范数倾斜可取 $v\gg R\log R$。这里允许任意指定的点荷，未对点位置作平滑。

## 密度比的中心化

关掉接触 $Q_L$ 的全部面周围的链 $J$，$Y=n+T'b/(2\pi)$。沿用[给定外荷的能量块](block.md)记号。给定 $r,n,b_{J^c}$，撇号下 $b_l,\ l\in J$ 独立，密度为 $d\mu_{\rho_l}\propto e^{\rho_l\cos b_l}db_l$，$\rho_l=r_ir_j$。在保留的变量上，原格相对撇号的未归一权比为
$$
    \mathcal R_t
     = E_{\mu}\exp\left(\sum_{l\in J}s_l b_l
                      -\frac{\|T_J b_J\|^2}{8\pi^2 c}\right),
        \qquad s_l=\frac{(T_l,t-Y/c)}{2\pi}.
                                                               \tag{3}
$$
取 $\Gamma$ 为[典型块 (6)](block.md#改动边窗时还能使用的尾界)的事件，$I,S$ 含所有接触 $J$ 的面与站。原格、撇号各自的 $q,t$ 概率下 $\Gamma^c$ 均至多 $e^{-D'p}$，$D'$ 可任取。此事件不读 $b_J$。在 $\Gamma$ 上，
$$
   \begin{gathered}
       \sum_{l\in J}(1+s_l^4)\le C_{D'} L^3,\qquad
       \max_{l\in J}|s_l|\le C_{D'}\sqrt p,\qquad
       \rho_l\asymp v^2,\\
       \sum_{l\in J}|\rho_l-v^2|^2
                 \le C_{D'} L^3/\lambda\le C_{D'} v^2 L^3 .
   \end{gathered}                                                   \tag{4}
$$
最后一式用 $\sqrt{s_i s_j}$ 介于两端 $s_i=r_i^2,s_j=r_j^2$ 之间。$s_i$ 在此一句指径向平方，下标为链的 $s_l$ 才是 (3) 的源系数。对 $t$ 项使用 $\sum_e |t_e|^4\le\|t\|^4\le p^2$。

设 $\gamma=(8\pi^2 c^2v^2)^{-1}$，$C_J=\operatorname{tr}(T_J^\mathsf T T_J)/(8\pi^2 c v^2)$。则
$$
      \log\mathcal R_t=-C_J+\gamma B(Y)
                         +O_{D'}(L^3/v^3+p/v^2) .                \tag{5}
$$
给出计算。依次以 $s_l$ 倾斜单链，再按不共链的面着色，沿[积角展开](projected.md#典型集上的对数权)的单链偶矩与 Hölder 证明，得
$$
  \log\mathcal R_t
     = \sum_{l\in J}\left(\frac{s_l^2}{2\rho_l}
                     -\frac{\|T_l\|^2}{8\pi^2 c\,\rho_l}\right)
               +O\left(\sum_{l\in J}(1+s_l^4)/v^4\right).
$$
该处单链估计只用 $\rho_l\asymp v^2$ 以及 $\max|s_l|/v\le1$，因为 $E_{\mu_\rho}(b^4 e^{|s b|})\le C/v^4$，故也可在 (4) 的范围使用。用 $1/v^2$ 替代各个 $1/\rho_l$，误差至多
$$
        C v^{-4}
        \left(\sum|\rho_l-v^2|^2\right)^{1/2}
        \left(\sum(1+s_l^2)^2\right)^{1/2}
                       \le C_{D'} L^3/v^3 .
$$
剩下的源项为 $\gamma\|T_J^\mathsf T(Y-ct)\|^2$，交叉项按 $\Gamma$ 上的最后一个条件支付 $O_{D'}(p/v^2)$，源平方也一样。由此得 (5)。

## 同一个真空常数

令 $m=E'_0 B(Y)$，$H=\exp(-C_J+\gamma m)$。这个 $H$ 与 $q,t$ 无关。由[带荷块指数矩 (2)](block.md#参数和结论)和 (5)，
$$
      E'_{q,t}\big(\mathbf1_\Gamma
                   |\mathcal R_t/H-1|^2\big)\le C_{D'}(L/v)^4 .
                                                               \tag{6}
$$
积分时先只保留 $\Gamma$，两份概率都用其自身的坏集估计，再恢复整个配分。具体地，未归一配分商 $Z_v(q;t)/Z'_v(q;t)$ 满足
$$
     \frac{Z_v(q;t)}{Z'_v(q;t)}P_{q,t}(\Gamma)
                             =E'_{q,t}(\mathbf1_\Gamma\mathcal R_t).
$$
即使 $H$ 本身很小或很大，仍得
$$
       Z_v(q;t)/Z'_v(q;t)=
              H\big(1+O_{D'}((L/v)^2+e^{-D'p})\big).
$$
对 $q=0,t=0$ 用同一 $J$ 和同一 $p$，证法不变，(1) 中归一配分比较时 $H$ 抵消。由 (6) 也给 $r,n,b_{J^c}$ 的带荷归一概率总变差至多 $C_{D'}((L/v)^2+e^{-D'p})$。没有要求两份全角联合概率接近。

## 恢复真流和冻结外部

在 $\Gamma$ 上按[逐色条件角估计 (7)](block.md#改动边窗时还能使用的尾界)，每条 $b_l$ 超过 $1/4$ 的条件概率至多 $Ce^{-a v^2}$。因此 $E$ 内 $n$ 与 $\operatorname{round}X$ 的分歧可吸收。又对 $a=T^\mathsf T h/(2\pi)$，所有非零分量都在 $J$。在条件指数矩中对正反号取值，得到
$$
     E(|(a,b_J)|\mid r,n,b_{J^c})
             \le C_{D'}\big(\|a\|/v+\sqrt p\,\|a\|_1/v^2\big).
$$
右侧第一项不用 $\sqrt p$，因为此处只需一阶矩。用 $|e^{ix}-1|\le|x|$ 即得 (2)。

撇号下 $Y|_E=n|_E$。未倾斜时用[正外权下的整数窗](threshold.md#正外权与完整整数窗)比较其带荷读数和全格冻结律，误差至多 $C R^3(1+L)^2e^{-ML/10}$。两边在 $2t$ 处有高斯上界，在 $t$ 处有[按 $p$ 支付的下界 (5)](block.md#从未归一的荷比恢复条件概率)。Cauchy–Schwarz 后的总变差与相对误差代价均至多 $e^{C p-ML/20}$，增大 $A,D'$ 即得 (1)。

## 误差尺度

与[直接比较未积角概率](tilt.md)相比，(1) 的改进来自相同的大真空常数 $H$ 以及旋度平方围绕其真空值的 $L^2$ 尺度，即块长的平方。这一步不能将 (1) 推广到全部 $b_J$ 的总变差。若只看归一磁窗及任意相位而不坚持给定一张孤立表的相对误差，则[真流相位夹逼](phase.md)在 $M\asymp 1/R$ 只要 $v/R\to\infty$。实母函数的单表比较另可用温度导数，省去整窗比较中的边界尾。
