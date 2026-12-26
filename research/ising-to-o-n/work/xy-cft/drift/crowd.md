# 用局部恢复将三段圈归约到完整内盒的相对一访

**研究推导，待复核。** 用[三段圈的另一处切口](../arm/crowd.md)的 $x,y,z$, $r=|x-y|_\infty\le R,\ 2r<t=|x-z|_\infty\le R^M$，$M\ge2$ 固定。三维最近邻临界自由 XY，$Y_R=R^{o(1)}$。平方半径 $q\in[0,1]$，写 $F^q_{yz}=\langle z_y\bar z_z\rangle_q,\ H^q_{yz}(v)=\langle z_v^2\bar z_y\bar z_z\rangle_q$，边及外腿都乘对应半径 $\sqrt{q_i}$。

本页给出[逐点二访判据 (6)](triangle.md#足以控制任意两个交点间步数的一项)的一个充分条件。它只需考虑一张在近端盒内**完全未动**的图，而且允许绝对幂小的误差。对每个 $\eta>0$ 假定
$$
 \boxed{\quad
      H^q_{yz}(v)\le C_{\eta,M} R^\eta h^{-3/2}
                     (F^q_{yz}+R^{-5M})
 \quad}                                                          \tag{1}
$$
当 $1\le h\le R,\ |y-v|,|z-v|>2h$ 且 $q$ 在 $v+Q_h$ 恒一时成立。只须用在全格上除有限个位置外 $q_i=1$ 的图中，亦可只对由一条 $y\to z$ 普通桥在较大盒外留下的削弱表使用。若原估计要求 $v+Q_{C h}$ 恒一，只须先缩小 $h$ 一个固定倍数。

则有
$$
      U_{xyz}\le R^{o(1)}t^{-3}r^{-3/2} ,
                                                                   \tag{2}
$$
其中 $U$ 是[三段同图权](triangle.md)。按 $t$ 分壳求和即得该文所需判据。

## 只恢复一座小盒

仍以 $A,B$ 表示同图双桥 $Q_{yz}$ 的两条指定路径。令 $q=1-T(B)$。由[分组删路](../axis/pack.md#依次断开指定步列)和[单点时间切口](../../non-gaussianity/interior/damping.md#二点和一访)，
$$
      \int F^q_{yz}\,d\mu_{yz}(B)=K(y-z)/2,\qquad
      U_{xyz}=\int T_x(A)\,dQ_{yz}
               =\tfrac12\int H^q_{yz}(x)\,d\mu_{yz}(B).
$$
后式允许任意只读 $B$ 的非负筛选。

取 $\delta>0$，由[第二桥的占据 (1)](../arm/crowd.md)，在 $T_x(A)$ 的积分中，违反下式的部分至多付 $R^{\delta+o(1)} t^{-3} r^{-3/2}$，
$$
            \sum_{v\in x+Q_s} T_v(B)\le R^{-\delta}s^{3/2}
                                 \qquad(1\le s\le c_0 r).
$$
给定一条满足上式的 $B$，令 $q[s]$ 把 $x+Q_s$ 全部恢复，别处仍用 $q$。写 $F_s=F^{q[s]}_{yz}$，$F=F^q_{yz}$。若 $2s\le c_0r$ 且 $c_0$ 充分小，则
$$
          0\le F_s-F
           \lesssim\sum_{v\in x+Q_s} T_v(B)\,H^{q[2s]}_{yz}(v)
           \lesssim_{\delta,M} R^{-\delta/2}\big(F_{2s}+R^{-5M}\big).
                                                                    \tag{3}
$$
末步用 (1) 取 $\eta=\delta/2$，因为对每个 $v$，$v+Q_s$ 在已恢复的大盒之内。

第一步可对单个点 $v$ 的平方半径积分，再依次恢复。按[单点导数 (2)](weight.md#一处实际平方半径的导数)的证明，导数上界中的 $H$ 只需把 $v$ 及其余正在恢复的点还原；其它半径仍可原样保留。具体地，当目前 $q_v>0$ 且 $v$ 异于两端，导数至多是当前 $H_{yz}(v)$ 的常数倍除以 $q_v^2$。在其未归一正展开中，两枚外腿及至少两个内部半边供给 $q_v^2$。去掉这个因子，把 $q_v$ 恢复到一，真空配分比损失至多 $e^{6\beta_\chi}$。再用 Ginibre 只增加半径到 $q[2s]$，得到 (3) 首步。可在有限盒先证恢复差的积分不等式再取极限。零半径由连续性。

取 $m$ 为大于 $20M/\delta$ 的固定整数。选 $s=\lfloor 2^{-m}c_0r\rfloor$，若为零，则 $r$ 有界，直接用 $T_x(A)\le1$ 及 $Q_{yz}$ 总质量即可。否则由 (3) 在 $s,2s,\ldots,2^{m-1}s$ 上迭代，最后用 $F_{2^ms}\le1$，有
$$
              F_s\le 2F+2R^{-5M}
$$
于充分大的 $R$。因此
$$
         H^q_{yz}(x)
           \le H^{q[s]}_{yz}(x)
           \lesssim_{\delta,M} R^{\delta/2} r^{-3/2}
                                      (F+R^{-5M}).
$$
按 $B$ 积分得 (2)，因为 $\mu_{yz}$ 总质量至多一，$\int Fd\mu_{yz}\le R^{o(1)}t^{-3}$，且 $\delta$ 可任意小。此处只完成从 (1) 到 (2) 的归约，未给出完整内盒的一般点态上界。
