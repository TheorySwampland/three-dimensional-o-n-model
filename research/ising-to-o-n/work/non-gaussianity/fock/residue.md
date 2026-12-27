# 反号腿的直接接合与二荷的一次项

**研究推导，待复核。** 有限零场铁磁球面图列，固定整数 $N\ge2$，各点可有确定的正半径。用两根实轴 $X,Y$，含实际半径及共同磁单位，$z=(X+\mathrm iY)/\sqrt2$，$\langle z_u\bar z_v\rangle=V(u,v)$。取非负磁窗 $h,b$，$V(b,h)=1$。在给定的图序列上只要求
$$
 \begin{aligned}
        P_0(t)=\langle e^{t z_h+\bar z_h}\rangle
                            &\longrightarrow e^t(1+At),\\
        D_0^+(t)=\langle z_b e^{t z_h+\bar z_h}\rangle
                            &\longrightarrow e^t,\qquad A>0 .
 \end{aligned}                                                       \tag{1}
$$
在复紧集上一致。这正是[活动端和整桥后的两份配分](../overlap/vanish.md#一组候选图)的非零倍率部分。以下判断适用于任意一枚真点 $x$，不预设 $V(x,h)$、$V(x,b)$ 的控制。

## 结论

取任意正数 $d$，记 $H_1=z_x,\ H_2=z_x^2/d$。对 $j=1,2$ 写
$$
 \begin{aligned}
     P_j(t)&=\langle H_j e^{t z_h+\bar z_h}\rangle,\qquad
     D_j^\pm(t)=\langle H_j z_b^\pm e^{t z_h+\bar z_h}\rangle,\\
     M_j&=\sum_{F=P_j,D_j^+,D_j^-}\big(F(0)+F'(0)\big),
                  \qquad z_b^+=z_b,\quad z_b^-=\bar z_b .
 \end{aligned}
$$
令
$$
     U=P_2(0),\qquad Q=D_2^+(0),\qquad R=D_2^-(0),\qquad
          E=(D_2^-)'(0)-Q-R .
$$
则
$$
 \boxed{\qquad
           E_-=o(M_2),\qquad
         |E|=o(M_2)\ \Longrightarrow\ (U-Q-A R)_+=o(M_2).
      \qquad}                                                        \tag{2}
$$
尺度 $M_j$ 可趋零或无穷。$M_2=0$ 时诸式平凡。$M_1=0$ 也必有 $M_2=0$，可先在每张图以连通正参数逼近。

## 三张表的交错

分开除以各自的 $M_j$。沿任意子列可进一步取复紧集极限，把每行共同的 $e^t$ 去掉以后，有非负系数
$$
 \begin{array}{c|ccc}
       &P_j&D_j^+&D_j^-\\ \hline
    0  &1+At&1&t\\
    1  &v+w t&p&c+Tt\\
    2  &u+v_2 t&q&r+S t .
 \end{array}                                                        \tag{3}
$$
特别 $u,q,r$ 依次是 $U,Q,R$ 除以 $M_2$ 后的极限。为证，用[一边沿正荷源交错 (3)](../overlap/interlace.md#一边沿正荷源交错)，将非负根参数降序排列。$P_0$ 仅有一枚根参数趋向 $A$，其余最大值趋零，尾参数和连同指数参数趋一。$D_0^+$ 的全部根参数都趋零。可直接由 (1) 的整函数及前两阶导数判读。向任一表继续加 $z_x$，在当前变量 $t$ 去掉原点幂后，新根逐项夹在两枚相邻旧根之间，只要原点阶没有下降。因此 $P_1,P_2$ 至多保留一枚根，$D_1^+,D_2^+$ 不保留。

另一方面 $D_0^-=t D_0^+$ 由配对得。在这份表上先加 $z_x$ 时恰允许原点阶降一，故只有首根能越过旧表的上界，见[反号交错](../overlap/label.md#给换接表的末图留一枚反号荷)。再加 $z_x$ 时不再降低。无论哪一组，越过首个位置的尾根之和与原来相差至多固定数目的最大尾根，指数参数不变。于是相应的尾乘积归一后都趋于 $e^t$。首根参数可以发散，但乘以常数项后的值由一次项控制，故除以 $M_j$ 后有 (3)。常数项及一次项的归一还要求每行的六个数不会同时为零。

对 $j=1,2$ 都有
$$
                 D_j^-(t)-tD_j^+(t)
                       \quad\text{逐系数非负}.
$$
确实从 $\bar z_b$ 出发，若接一枚 $t z_h$，须把一枚 $z_b$ 改接 $\bar z_h$ 才能在 $D_j^+$ 中对应。给定其它腿的接法，所选的 $z_h$ 或 $\bar z_h$ 的选择数分别消去相应阶乘，故这部分正好是 $tD_j^+$。余下项是 $\bar z_b$ 直接接某枚 $z_x$。对每个 $t>0$ 取限后再令 $t\to\infty$，得到
$$
                          T\ge p,\qquad S\ge q.                      \tag{4}
$$
因而 $E/M_2\to S-q\ge0$，即 (2) 的第一项。

## 最后一次插入的两个方向

令 $H_0=1$。对 $j=1,2$，在固定 $j-1$ 枚 $z_x$ 的表上把最后一枚 $z_x$ 分别与 $z_b,\bar z_b$ 作[正反两种实稳定比较](../blocktilt/derivative.md#增加一枚负腿)。对任意实 $t$，
$$
               D_{j-1}^+ P_j\ge P_{j-1}D_j^+,\qquad
               P_{j-1}D_j^-\ge D_{j-1}^- P_j .                    \tag{5}
$$
确实正源和负源取相反半平面，把全部源作共同的反向转角，再用两枚附加腿的 Rayleigh 式即可。线性标签为实负系数时也在实特化的允许范围，比较无需除以可能为零的表。两边的 $M_{j-1}M_j$ 和 $e^{2t}$ 同时消去。

以下设 $S=q$。第一行的同号式给 $w=Ap$ 及 $v\ge p$。其反号式给
$$
              (1+At)(c+Tt)-t(v+Apt)\ge0 .
$$
故 $T=p$ 时必有 $v=p+Ac$。第二行的两式为
$$
 \begin{aligned}
           p(u+v_2t)&\ge (v+Apt)q,\\
       (v+Apt)(r+qt)&\ge(c+Tt)(u+v_2t).
 \end{aligned}                                                       \tag{6}
$$

* 若 $p>0$，第一式给 $v_2=Aq$。第二式左减右的二次系数 $Aq(p-T)$ 非正，故为零，一次系数也为零。$q>0$ 时 $T=p$，代入 $v=p+Ac$ 得 $u=q+Ar$。$q=0$ 时 $Tu=Apr$，仍有 $u\le Ar$。
* 若 $p=0$ 而 $v>0$，则 $q=0$。在第二式取任意大的正 $t$，若 $T>0$ 则 $u=0$。若 $T=0$ 则 $v=Ac$，在 $t=0$ 得 $u\le Ar$。
* 若 $p=v=0$，由非同时为零及第一行的反号式，$c+Tt$ 在 $t>0$ 严格为正。故 $u=0$。

这就证明 (2)。关键是 $E$ 只须在与 $M_2$ 相同的单位下单独控制。没有用另一尺度 $M_1$ 去除它。
