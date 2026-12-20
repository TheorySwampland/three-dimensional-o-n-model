# 有限普通桥迫使二荷三点在每个合格壳上不消失

取三维零场最近邻铁磁 XY 的自由极限，固定 $\beta_\chi\le\beta\le\beta_m$。用 $c(P)$ 表示整数荷表的矩，$G(x-y)=c(x-y)$，$K(x-y)=c(2x-2y)$，$H_{ab}(x)=c(2x-a-b)$，$g(r),k(r)$ 为 $G,K$ 的轴向值。距离为最大范数。固定 $0<\lambda<3/2$，以 $r_i=2^i$ 记
$$
      M_j=\max_{0\le i\le j}
           2^{-\lambda(j-i)}r_i^{3/2}\sqrt{k(r_i)}.
$$
取固定 $D\ge1$，称 $R=r_j$ 合格若 $M_j\le D R^{3/2}\sqrt{k(R)}$。以下论证待复核。

## 结论

任给固定 $0<c<C<\infty$，所有合格的 $R$ 上都有
$$
  \boxed{\qquad
           H_{ab}(x)\asymp \sqrt{k(R)}\,g(R)
         \qquad(cR\le |a-b|,|a-x|,|b-x|\le CR).
  \qquad}                                                           \tag{1}
$$
常数可依赖温度、$D,\lambda,c,C$。这排除了[另一条一荷通道](harmonic-hidden.md#结论)及[辅助乘积场](harmonic-product.md#结论)中的三点消失分支。没有假设磁场高斯。证明用的是两端都在当前尺度的桥，故不用交换第三端送无穷与格距趋零的次序。

下文用 $g_R=g(R),k_R=k(R)$。由[多标记的合格壳比较 (3)](residence-power.md#结论)，任意固定倍数上 $G\asymp g_R$，$K\asymp k_R$，$X_R\asymp R^3g_R$。由[任意多荷的分离上界 (5)](harmonic-array.md#任意分离构形)，(1) 的上界成立。这里和下文引用该分离上界及[普通端移动](harmonic-move.md#结论)时，只需上述固定倍率比较与磁化率比较，故允许 $\lambda$ 达到 $3/2$ 以下。

## 保留两根普通腿

先在有限自由图中取相异的两端 $a,b$。记 $X_x=\cos\theta_x$，$U_x=\cos(2\theta_x)$，在单轴振幅上取概率
$$
                   \eta_{ab}(f)=
                      \frac{2\langle X_aX_b f\rangle}{G(a-b)} .
$$
在第一色实配对展开中，读完这条桥及终点的最后一份时间。令 $T_x\in[0,1]$ 为桥在 $x$ 上的总时间。用[驻留恒等式 (4) 的有限端证明](../../xy-threshold/dormant/residence.md#从完整单臂留下的真空读取奇矩)，给定桥的剩余真空具有耦合 $\beta p_x p_y$，$p_x=\sqrt{1-T_x}$，并有
$$
                  (U_x)_x\ \stackrel{\rm law}=
                          (T_x+p_x^2 U'_x)_x .
$$
剩余真空中的任意个 $U'$ 的乘积均值非负，奇数个时为零，二点在 $[0,K(x-y)/2]$ 内。因而对任意奇数 $m\ge3$，
$$
 \begin{aligned}
   \mathbb E T_x
      &=\frac{H_{ab}(x)}{2G(a-b)},\\
   \mathbb E T_x T_y
      &\ge
       \frac{c(a-b+2x-2y)+c(a-b-2x+2y)}{4G(a-b)}
                                      -\frac{K(x-y)}{2},\\
   \mathbb E\prod_{\ell=1}^m T_{x_\ell}
      &\le \frac1{2^m G(a-b)}
               \sum_{\substack{\sigma_\ell=\pm1\\\sum\sigma_\ell=1}}
                    c\left(\sum_\ell 2\sigma_\ell x_\ell-a-b\right).
 \end{aligned}                                                       \tag{2}
$$
只用余弦展开及总荷筛选即可核对系数。对每个固定 $R,a,b$ 先送体积无穷，可在 $[0,1]^{\mathbb Z^3}$ 上取任一桥时间的弱极限，(2) 仍成立，右侧现在是自由态的矩。以下不需桥时间极限的唯一性。

## 多枚二荷的有限端费用

设 $|a-b|\asymp R$，一个小窗 $E$ 离 $a,b$ 都在固定倍 $R$，窗直径不超过 $R$ 及这两个距离各自的十分之一。对 $x_1,\ldots,x_m\in E$ 两两相距至少 $d$，$1\le d\le R$，设
$$
     \rho=3/2+\lambda,\qquad
     B_d=\sqrt{k_R}(R/d)^\rho .
$$
证明
$$
          c\left(\sum_\ell 2\sigma_\ell x_\ell-a-b\right)
                     \lesssim_m B_d^m g_R .                         \tag{3}
$$
以下在[奇数个标记的交换](residence-power.md#奇数个标记)中保留两根有限外腿的费用。

取偶数 $h\asymp d$ 且 $2\le h\le d/16$，有界小 $d$ 放在最后。记 $U=g(h)$。单个局部普通端给权 $\sqrt U$，外端 $a,b$ 各给权 $\sqrt{g_R}$，二荷给权 $B_d$。局部普通端包括后面添的横向辅助端。以下用这些事实。

1. 需要配对的局部普通异号端间距至少 $h$，故二点至多 $U$。含一根外腿的普通二点至多 $C g_R\le C\sqrt{U g_R}$，含两根的至多 $C g_R$。
2. 一枚二荷和两根普通反号端，普通端到二荷都至少 $h$。两根都局部时，用[异根三角 (3)](three-shell.md#不同根的一次损失)的上界
   $$
     H_{uv}(x)\le G(x-u)A(x-v)+G(x-v)A(x-u)
                          \lesssim U B_d ,
   $$
   因为[近腿估计 (1)](residence-power.md#结论)给 $A(w)\lesssim B_d$ 对所有 $|w|\ge h$ 成立。含至少一根外腿时，同一近腿估计给 $H_{uv}(x)\lesssim (X_R/R^3)B_d\lesssim g_R B_d$。确实若最近腿尺度为 $r_i\le R$，则 $r_i^{-3/2}M_i\le C B_d$，因 $M_i\le(R/r_i)^\lambda M_j$。大于 $R$ 的固定倍数亦由单调性得同一上界。于是每种情况都至多是三份权之积的常数倍。
3. 仅有一枚二荷及任意固定数目的普通端时，取第二份表为真空，从与二荷同号的一个普通端向某反号普通端反向开迹，见[背景配对](harmonic-chart.md#背景下的配对)。逐个去掉这些普通对，就只剩上一步的三点。因此这一类表也由全部权之积控制。没有二荷时同样成立。

还需要一个带两枚二荷的特定读数。对相距至少 $d$ 的 $x,z$，取这两点相差最大的坐标作法向，并取一个垂直于该方向的坐标单位向量 $e$。置 $u=x+he,\ v=z+he$。则
$$
                      c(2x-2z-u+v)\lesssim B_d^2 U .                \tag{4}
$$
在 $x,z$ 之间按所选法向取整面反射。两个侧词分别为 $2x-u,2z-v$ 或其共轭。由法向平移收缩，分别把两侧词移到离面 $h/2$，不改变各自内部位移。用 $\theta$ 表示此时的反射，$N(P)=c(P-\theta P)$。背景为 $x-\theta x$，给它添 $x-\theta x,\theta u-u$，由[带背景的两对比较 (4)](harmonic-chart.md#背景下的配对)有
$$
       N(2x-u) U
          \le k(h)N(x-u)+ c(2x-u-\theta x)^2
          \lesssim B_d^2 U^2 .
$$
这里 $N(x-u)\le 2U^2$，$k(h)\lesssim B_d^2$，末项用上面的第 2 步。横向选择使三点的两根腿恰都长 $h$。对另一侧作同样估计，再用反射 Cauchy–Schwarz 得 (4)。

以下对表 $P$ 中二荷的数目归纳。把各 $x_\ell$ 称为中心，中心上允许原符号的二荷、一枚原符号的普通端或空白。在距某中心一个带号坐标位移 $he$ 的辅助点上只放与该中心原符号相反的普通端，允许同号重数。另可带外端 $a,b$ 中的任意子集。每一步只估计中性表。此类表的不同局部位置相距至少 $h$，前面三步给出至多一枚二荷的归纳起点。常数可依赖全体端数，归纳中端数的增加只依赖初始表。

若还有至少两枚二荷，同时换号后选一枚正二荷 $2x$，把所有负二荷的中心记作 $z_i$。取
$$
           Q=x-u+\sum_i(v_i-z_i),\qquad
                    u=x+he,\quad v_i=z_i+he .
$$
若恰有一正一负两枚二荷，$e$ 依 (4) 选取。设 $Q$ 有 $l$ 个偶极，则
$$
                              c(Q)\gtrsim_l U^l .
$$
事实上每个单偶极为 $U$，归纳时将一偶极与余组用[双副本乘积下界](../../infrared/charged.md#证明)合并。反号相加一份由普通配对上界至多 $l!\,U^l$，因为不同偶极使用不同中心。

从两表之差的 $x$ 反向一条开迹得
$$
        c(P)c(Q)\le\sum_t c(P-x+t)c(Q+x-t),                         \tag{5}
$$
$t$ 取差方向的负端，保留重数。可在差表中消去同址相反标号后配对。每个负端来自某个 $z_i$、某个 $v_i$ 或 $P$ 的一枚普通负端。若到 $z_i$，第一份中 $x,z_i$ 各变为一枚普通端，第二份有 $2x,-2z_i$ 两枚二荷。若到普通负端或 $v_i$，第一份中 $x$ 变为一枚普通端，第二份只含 $2x$ 一枚二荷。各份仍属上述类型，所有新增辅助端与中心原符号相反。若一个 $v_i$ 在 $P$ 中已出现，该处在 $P$ 中只带正号。若 $P$ 的一个负端与 $u$ 重合，在 $Q$ 中也只带负号。因而不会因定位在同一辅助点而误用短距离估计。

除非原表恰有一正一负两枚二荷且到负二荷中心，否则所得两表的二荷数都严格减少。例外时第二份正是 (4)，第一份只有普通端。每一步右侧两份的总权等于原表的权乘 $U^l$。确实二荷总数不变，外端只可能从第一份移到第二份，其余普通端总共多了 $2l$ 枚。于是除以 $c(Q)$ 消去所有新增费用。这就完成归纳并证明 (3)。有界小 $d$ 满足 $B_d\gtrsim1$，因为 $M_j\ge R^{-\lambda}\sqrt{k(1)}$ 且 $R$ 合格。把所有二荷拆成普通端，用普通 Wick 上界即可，每根外腿都与一个远点配对，费用已足够。

## 有限桥的高阶驻留

对任意固定 $p\ge1$，上述小窗满足
$$
              \left\|\sum_{x\in E}T_x\right\|_p
                               \le C_p R^3 \sqrt{k_R}.               \tag{6}
$$
选不小于 $p$ 的奇数 $m\ge3$ 使 $\gamma=m(3-\rho)-3>0$。由 (2)、(3)，$m$ 点互距至少 $d$ 时 $\mathbb E\prod T_{x_\ell}\lesssim_m B_d^m$。取边长 $q=L^l$ 的嵌套半开立方分格，$L$ 取充分大的二次幂。记 $F(q)$ 为各格与 $E$ 交集内总时间 $m$ 次矩之和。由 $0\le T_x\le1$ 有 $F(1)\le C R^3$。在每个有正时间的格中按时间归一独立抽 $m$ 点。若有点对相距小于 $q/L$ 的概率至少一半，则有一个直接子格的质量至少为全格的 $1/(54m^2)$，因为固定一个点的邻域只碰到至多 $27$ 个子格。否则互距至少 $q/L$ 的各组贡献至少一半。故
$$
         F(q)\le (54m^2)^m F(q/L)
                   +C_{m,L} R^3 q^{3m-3}\, k_R^{m/2}(R/q)^{m\rho}
                         \qquad (L\le q\le R).
$$
取 $(54m^2)^m<L^\gamma$，几何求和到最大的 $q\le R$，得 (6)，底层项用 $\sqrt{k_R}\gtrsim R^{-\rho}$。最上层只有固定个格。对任意固定个这样的窗的并，(6) 仍由三角不等式成立。

## 排除消失

若 (1) 下界不成立，取反例子列。有限个有界半径上由严格正性没有问题。由[分离解析图](harmonic-array.md#解析图)和紧性，再取子列使所有固定阶的普通端与二荷端的分离读数局部一致收敛，并使反例位置平移归一后收敛为互异三点。于是有一组三点的归一化极限为零。由[二荷三点的消失分支 (1)](harmonic-hidden.md#结论)，全部这样的三点极限为零，且
$$
  c(a-b+2y-2x)
    =\frac{K(x-y)}{G(x-y)}\,c(a-b+y-x)+o(k_R g_R)                   \tag{7}
$$
在每个固定的分离紧集上一致成立。这里回到了未归一的格点记号。该消失分支的证明只用普通端移动和分离上界，所以适用于本文的 $\lambda$。

取 $a=0,b=Re_1$，让 $x$ 在离 $a$ 约 $\epsilon R$ 的一小窗 $E$，$y$ 在离 $b$ 约 $\epsilon R$ 的一小窗 $F$。例如两窗分别以 $a+\epsilon R e_2,b+\epsilon R e_2$ 为心，半径 $\epsilon R/100$。由[轴向尺度下降](../../continuity/prediction.md#逐点的尺度比较)及[一范数位置下界](harmonic-array.md#全部谐波的同侧比较)，$G(a-x),G(b-y)\gtrsim g_R/\epsilon$，而两个窗间以及每个窗与对面端的二点均至多 $C g_R$，这里常数对 $0<\epsilon<1/10$ 一致。由双副本乘积下界与普通四点上界，以 $A=a-x,\ B=y-b$ 书写即
$$
       c(A+B)\ge \frac{G(a-x)^2G(b-y)^2}{c(A-B)},\qquad
       c(A-B)\le G(a-x)G(b-y)+G(a-y)G(b-x).
$$
从而固定充分小的 $\epsilon$ 就有 $c(a-b+y-x)\ge 4G(a-b)G(x-y)$。代入 (7) 与 (2) 的第二行，舍掉另一个非负项，得 $\mathbb E T_xT_y\gtrsim k_R$。

令 $S=\sum_{E\cup F}T_x$。两窗各有至少 $c_\epsilon R^3$ 点，故
$$
    \mathbb E S^2\gtrsim R^6 k_R,\qquad
    \mathbb E S^3\lesssim R^9 k_R^{3/2},\qquad
    \mathbb E S=o(R^3\sqrt{k_R}).
$$
中间式用 (6)，末式用 (2) 第一行和全部分离三点的归一化消失。这与 $(\mathbb E S^2)^2\le\mathbb E S\,\mathbb E S^3$ 矛盾，证明 (1)。
