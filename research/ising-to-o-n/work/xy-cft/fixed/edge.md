# 贴住标准楔的薄口只需一个有限的初值

**条件定理，研究推导待复核。** 对应[平面直边的薄口](../armmotion/window.md#薄口和局部费用)的定性极限。若使用的正是真磁标准楔，且只要求两份横向分离开口的条件信息消失，则只须在固定深度上取得有限性。以下不要求开口沿推进方向有定量连续性，也不用窄半面有时间片性质。尚未从真实 XY 原格推出该初值的有限性。

## 从一份近最优输出控制全部输出

在真空态上取 von Neumann 代数 $D\subset G_s\subset G_1$，$0<s\le1$，$G_s$ 随 $s$ 不减。令 $Y\subset G_1'$。假定
$$
                     \bigcap_{s>0}G_s=D .
$$
令 $\Phi:M_d\to Y$ 取任意有限维保幺完全正读数，记
$$
     c_s(\Phi)=I(\Phi:G_s)-I(\Phi:D),\qquad c_s=\sup_\Phi c_s(\Phi).
$$
要求 $D,G_s,Y$ 各自具有[紧内有限矩阵逼近](matrix.md#一次读数可以同时恢复任意有限份试验)，也可为有这种逼近的对易片之并。有界开集及全部有限并在[同列带权压强](../equality/phase.md)下可用。开集本身可以无界，只需每次在其有界紧内开集上做同一构造。则
$$
          \boxed{\qquad c_1<\infty\quad\Longrightarrow\quad
                    \lim_{s\downarrow0}c_s=0 .\qquad}                \tag{1}
$$

先固定 $\Phi$。对每个 $u>0$，在 $M_d(G_s)$ 上以[归一化迹参考](../modular/matrix.md#单个乘积参考)求 $Q_u$ 的上确界。测试可限范数 $d/(2\sqrt u)$。取 $s_n\downarrow0$，任一组近最优测试都有弱算子聚点，其每个块都在 $D$。线性项连续，带负号的两份二次项上半连续，因为对固定正规正泛函，$Z\mapsto\omega(Z^*Z)$ 在有界球上弱下半连续。故这些上确界趋于 $M_d(D)$ 上的上确界。两端积分用同一个 $d^2$ 倍支配，故 $c_s(\Phi)\downarrow0$。

再用读数的后处理单调性。对任意两层 $D\subset G$，差 $I(\Phi:G)-I(\Phi:D)$ 在 $\Phi$ 经过后处理后不增。为看出这一点，有限矩阵通道按 Schrödinger 方向作等距扩张，保留槽 $F$，丢弃槽 $R$。所减少的量恰是
$$
         I(R:F\otimes G)-I(R:F\otimes D)\ge0 .
$$
此式由有限输出互信息的链式公式和包含单调性得到，链式公式可先对固定代数作[有限逼近](matrix.md#一边读数的互信息)后取极限。它也适用于 $G_s\subset G_1$，不要求两者之差由对易片生成。

在 $Y$ 内取 $\Psi$ 使 $c_1(\Psi)\ge c_1-\epsilon$。给定任意 $\Phi$，在 $Y$ 上选同一张读数，通过各自后处理逼近 $\Phi,\Psi$。对这张读数，分别将 $D\subset G_s$、$G_s\subset G_1$ 的信息差以两种后处理从下界住，再由[逐项连续性](matrix.md#一边读数的互信息)取极限，得
$$
            c_1\ge c_s(\Phi)+c_1(\Psi)-c_s(\Psi).
$$
故 $c_s\le\epsilon+c_s(\Psi)$。先送 $s\downarrow0$ 再送 $\epsilon\downarrow0$，得到 (1)。若只知每个固定 $\Phi$ 的信息有限，没有这份共同近最优输出。

## 标准楔

取 $W=\{(t,x,z):z<-|t|\}$，$D=M(W)$。用两个横向有正距的有界开区间 $I,J$，设 $E_s,Y_s$ 为时间零矩形
$$
               I\times(0,s),\qquad J\times(0,s)
$$
的开因果发展中的磁代数。取 $G_s=D\vee E_s$，$Y=Y_1$。两臂的开因果发展两两类空，且都在反楔内。又有
$$
                 D\subset G_s\subset M(W+s e_z).
$$
最后的楔代数向下交为 $D$，因反楔从内部穷竭，真磁楔对偶由[标准楔的有序词](../action/pair.md#有序词的实闭包)及[整向量与有界磁代数](entire.md#闭场与原格代表)得到。于是
$$
          \delta_D(E_1:Y_1)<\infty
             \quad\Longrightarrow\quad
          \delta_D(E_s:Y_s)\longrightarrow0
                            \qquad(s\downarrow0).
$$
也可将深度一换成任意固定正数。由真空和 $D$ 在楔推进下的不变性，这个极限在对两臂施同一推进后不变，即使推进参数趋于无穷。若只比较这类片的子代数，按 (1) 的单调性同样成立。与[四模积分上界](matrix.md#四角的双图)合用时，仍须在极限几何上逐一验证四张图的识别。这里没有把推进后的开臂直接换成完整无缝的光向切口。

## 初值的一种双副本上盖

设 $E=E_1$、$Y=Y_1$ 表上节两个固定厚度的开口。写 $D^{(2)}=D\bar\otimes D$，真空向量 $\Omega_2=\Omega\otimes\Omega$，总能量 $H_2=H\otimes1+1\otimes H$。令
$$
            W_b=\{z<b-|t|\},\qquad V_{-b}=\{z>-b+|t|\}.
$$
给定常数 $a>1,L<\infty$。只要求对每对有限读数 $\Phi:M_k\to E,\ \Psi:M_l\to Y$ 有一枚双副本酉 $U$ 满足以下条件。

* $U\in M(W_a)^{\bar\otimes 2}\cap M(V_{-a})^{\bar\otimes 2}$，且 $\|H_2^{1/2} U\Omega_2\|^2\le L$。
* $U D^{(2)}U^*=D^{(2)}$。允许它在底片上作任意自同构，不要求逐点固定底片。
* 在两份读数的像上有
  $$
      U(\Phi(X)\otimes1)U^*=\Phi(X)\otimes1,\qquad
      U(\Psi(Y_0)\otimes1)U^*=1\otimes\Psi(Y_0).
  $$

则
$$
                     \delta_D(E:Y)\le 4\pi a L.                      \tag{6}
$$
这里没有假设第二片的整个代数能同时交换，也没有要求实现酉落在底片的对易子。这个条件仍强于只在相距正距的两侧作通常的独立副本等距扩张。

**交换后的参照态。** 在 $M(W_b)^{\bar\otimes 2}$ 上，$b>a$，取 $\omega$ 为双真空，$\eta=\omega\circ\operatorname{Ad} U$。给底片取两组对易代数
$$
        D_1=U^*(D\otimes1)U,\qquad D_2=U^*(1\otimes D)U .
$$
其并仍为整个 $D^{(2)}$。在 $\eta$ 上，$\Phi$ 的第一副本及 $D_1$ 与 $\Psi$ 的第一副本及 $D_2$ 互相独立。对 $D_1,D_2$ 各作有限矩阵逼近，输出记为 $B_1,B_2$，另两份有限输出记为 $P,Q$。四者的乘积是允许的数据处理，因为各组的像两两对易。由相对熵数据处理、参照态的乘积性及两次链式公式，
$$
      D(\omega\Vert\eta)\ge I_\omega(PB_1:QB_2)
                                 \ge I_\omega(P:Q\mid B_1B_2).
$$
精化 $B_1,B_2$，按[一边读数的互信息](matrix.md#一边读数的互信息)对 $P,Q,PQ$ 分别取极限。最后得到 $I_\omega(P:Q\mid D^{(2)})$，因第二副本在原始双真空上独立，正是 $I(\Phi:\Psi\mid D)$。取两份读数的上确界得 (6) 左侧的上盖。

**两条相反楔。** 设 $K_-,K_+$ 分别为两张双副本楔 $W_b,V_{-b}$ 的 $-\log\Delta/(2\pi)$。按 $\operatorname{Ad} U(X)=UXU^*$，$\eta$ 的向量为 $U^*\Omega_2$，故
$$
 D(\omega\Vert\eta)
    =D(\omega\circ\operatorname{Ad} U^*\Vert\omega)
    =2\pi\,K_-[U\Omega_2] .
$$
最后的式子按谱型理解，可为正无穷。确实 $U$ 在该楔代数内，相对 Tomita 图在以 $U\Omega_2$ 为第一态时，将 $XU\Omega_2$ 送至 $X^*\Omega_2$，这与普通 Tomita 作用相差左乘酉 $U$，模平方不变。

为避免给酉另外假设推进导数，取 $v=U\Omega_2$，在单位元附近用光滑非负归一化 Poincaré 核平均得 $v_\epsilon=X_\epsilon\Omega_2$。此处只用纵向推进和时空平移，不作横向转动。$\epsilon$ 足够小时两张稍扩楔仍包含每个变换后的支撑，$X_\epsilon$ 在两张楔代数中且范数至多一。由能谱锥，小推进对能量型范数局部一致有界，在该型范数下强连续，故 $v_\epsilon\to v$ 于能量型范数。由[楔形推进](../action/pair.md#有序词的实闭包)的几何作用，在这些光滑向量上有
$$
       K_-[v_\epsilon]+K_+[v_\epsilon]
                         =2b\|H_2^{1/2}v_\epsilon\|^2 .
$$
两侧均有 $\|e^{-\pi K_\pm} v_\epsilon\|\le1$，因而负谱一阶矩的尾一致趋零，且 $K_+[v_\epsilon]\ge (\|v_\epsilon\|^2-1)/(2\pi)$。对 $K_-$ 的正谱一阶矩用下半连续性，即得 $K_-[v]\le2bL$。送 $b\downarrow a$ 得 (6)。

这一充分条件的难点是底片自同构同局部交换的相容性，以及在沿着楔边加密读数时保持能量有界。正距分离的两片有独立副本表示本身未给这两项。
