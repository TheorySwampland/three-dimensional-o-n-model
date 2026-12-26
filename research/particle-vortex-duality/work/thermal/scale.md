# 全格距热律的压强放缩与临界二次项

**条件推导，待复核。** 本页另假设[热信号](signal.md)存在，且临界分离热二点 $K(x)$、升温归一压强 $P(t)$ 沿**全部整数格距分母**收敛。$K$ 先按任意单一键方向取 $p_R^{-2}$，三个方向的极限相同。压强用[单胞减除](bulk.md#结论和减除)，每向剂量 $t$。格距全列收敛并未从临界柱界推出。下文不需共形、磁场或某一剂量有质量隙。

## 热指数

存在 $1<d<2$，$y=3-d$，使
$$
      \frac{p_{\lfloor aR\rfloor}}{p_R}\to a^{-d},\qquad
      \frac{T_{\lfloor aR\rfloor}}{T_R}\to a^y,\qquad
              K(ax)=a^{-2d}K(x)
                       \quad(a>0,\ x\ne0).                         \tag{1}
$$
事实上把同一份轴向键对协方差分别按 $R$ 和 $\lfloor aR\rfloor$ 定标，$K(e_2)>0$ 由[单标与平行轴](signal.md#同一实际温度的互推)。故比值极限是 $\sqrt{K(ae_2)/K(e_2)}$。允许 $a_R\to a$，于是该连续正函数乘性，给出幂律。取所有 $a\ge1$，由[单标向外幂](length.md#自由外壁和接线外壁)及 $h_{\beta_\chi}(R)\asymp p_R$，有 $d\ge2\gamma>1$；原尺度的上指数给 $d\le d_0<2$。同样比较任意 $x$ 得最后一式。

## 更换单胞面积与二次项

置 $\eta(x)=\prod_{i=1}^3(1-|x_i|)_+$，这是单位立方体与其平移的交体积。任取 $a>0$，
$$
 \boxed{\quad
       P(a^y t)=a^3 P(t)
           -\frac92 a^3 t^2\int_{\mathbb R^3}
                         K(x)[\eta(x/a)-\eta(x)]\,d^3x .
        \quad}                                                      \tag{2}
$$
给定 $R$，令 $S=\lfloor aR\rfloor$，$a_R=S/R,\ c_R=T_S/T_R$，本页 $c_R$ 只作热单位之比。格点上直接有
$$
    P_S(c_R t)=a_R^3 P_R(t)
                     -\tfrac12 t^2[c_R^2 q_S-a_R^3 q_R].
$$
两份压强的真实温度相同，体压强与线性项精确消去。对于起点在同一半开胞中的两条键，按起点差 $v$ 计数得
$$
       c_R^2 q_S-a_R^3 q_R
            =\frac{a_R^3}{R^3p_R^2}
              \sum_{v\in\mathbb Z^3}\sum_{i,j=1}^3
                C_c((0,e_i),(v,v+e_j))
                               [\eta(v/S)-\eta(v/R)] .
$$
这里 $C_c$ 为临界全格协方差。近零的括号为 $O_a(|v|/R)$，故 $\|v\|_\infty\le \delta R$ 的总费用至多 $C_a\delta^{4-2d_0}$，由[跨面计数](pressure.md#全格下界与跨面差)或二进求和。其余按分离核收敛，两个方向各给三项，得到 (2)。直接把各自未作差的方差送极限在 $2d\ge3$ 不可行。

## 三种可能的压强

以下 $A_*,B_*$ 是实常数。给定原真空减除，所有二次项均已确定。

* 若 $1<d<3/2$，则
  $$
          P(t)=-A_* t^2+B_*t^{3/y},\qquad
          A_*=\tfrac92\int K(x)\eta(x)\,d^3x>0,\qquad B_*>0 .
  $$
  此时 (2) 的交体积差积分为 $(a^{3-2d}-1)\int K\eta$。把 $A_*t^2$ 加回去，剩下的函数正好为三次体积放缩，故为 $B_*t^{3/y}$。$B_*>0$ 由[零点右侧的压强下界](signal.md#压强和其它读数)。
* 若 $d=3/2$，则
  $$
          P(t)=A_*t^2-B_*t^2\log t,\qquad
          A_*=P(1),\qquad
          B_*=\frac9{2y}\int_{\mathbb S^2}K(\omega)\,d\omega>0 .
  $$
  对固定方向以欧氏半径积分，$\int_0^\infty[\eta(r\omega/a)-\eta(r\omega)]\,dr/r=\log a$，只须先从正半径积分再送下限至零。在 (2) 取起始剂量一，得所写公式。
* 若 $3/2<d<2$，则
  $$
          P(t)=A_*t^2+B_*t^{3/y},\qquad
          A_*=\tfrac92\int K(x)[1-\eta(x)]\,d^3x>0 .
  $$
  差积分为 $(1-a^{3-2d})\int K(1-\eta)$，在零点用 $1-\eta=O(|x|)$，无穷远用 $2d>3$。在该情形下尚未确定 $B_*$ 的符号或非零性。单有 $P''(0)>0$ 已可由二次项给出。

三式在零取连续延拓。它们也表明 $P''(0)$ 有限当且仅当 $d>3/2$，与[比热分解](capacity.md)相容。$P''$ 在正剂量直接为所写函数的普通二阶导数，无须先假定该处有正质量。

## 用常规体压强表述

当 $d<3/2$ 时 $q_R\to2A_*$，可在未作差的胞配对上求和。为说明原先 $d_0$ 可能较大的情形，由 (1) 在二倍尺度的收敛，固定小 $\epsilon>0$，取充分大的起始半径后按二进迭代给
$$
        p_s/p_R\le C_\epsilon(R/s)^{d+\epsilon}
                                                   \quad(s\le R).
$$
固定倍率及更小半径用原尺度界兜底。取 $d+\epsilon<3/2$ 即有可积支配。因此
$$
    R^3\!\left[P_\infty(b_R(t),0)-P_\infty(\beta_\chi,0)
                                   +3t\bar E/T_R\right]
                             \longrightarrow B_*t^{3/y}.
$$

当 $d>3/2$ 时不在全体积上截去同一胞。由 (1) 的相反迭代有 $p_s/p_R\le C_\epsilon(R/s)^{d-\epsilon}$ 于 $s\ge R$，故临界比热和 $c_\infty=\sum_f C_c(e,f)<\infty$。同样估计给
$$
            \frac{3c_\infty}{R^3p_R^2}-q_R
                                    \longrightarrow 2A_* .
$$
完整和减去单胞后恰有权 $1-\eta$，近零仍用原上指数，远处取 $d-\epsilon>3/2$。所以
$$
   R^3\!\left[P_\infty(b_R(t),0)-P_\infty(\beta_\chi,0)
                      +3t\bar E/T_R-\frac{3t^2 c_\infty}{2 T_R^2}\right]
                            \longrightarrow B_*t^{3/y}.
$$
前两类体压强的收敛亦可按[强二阶收敛](reverse.md)传递一、二阶导数。确切地，只要求 $K,P$ 有全列极限时，可以在任意子列再取共同的局部热核列用该结论，因压力函数及其弱导数唯一，故全列 $W^{2,p}$ 收敛对某个 $p>1$ 成立。临界 $d=3/2$ 的单胞减除不能由 (1) 直接改为固定常数或单纯的原格 $\log R$，还须控制缓变因子。
