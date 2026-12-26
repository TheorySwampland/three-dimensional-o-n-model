# 同一开迹上的时间与交点量给出的横向响应余量

**原格研究推导，待复核。** 取[交替访问](alternate.md)的三维临界自由 XY、非零磁场全格距极限和齐次场列。特别 $m=M(h)\asymp a_s$、$m\le\epsilon_0 a_s$、$U=\langle\cos2\theta_0\rangle_h\asymp b_s$、$q=hms^3\to0$。仍先取大环面极限再取场列。这里用[交点四分支时间下尾](../antibubble/tail.md)，故已可使用[同终点量的消失 (1)](alternate.md#要用的下尾与结论)。

## 每条迹的两个单位

沿用[同终点](contact.md)的双份图，配对在差方向。体积 $V$，场端间开迹集为 $\mathscr P$，$N=|\mathscr P|$。按所有开迹各一次定义
$$
         \mathbb E_* F=\frac{E\sum_{\gamma\in\mathscr P} F(\gamma)}{EN},
                \qquad EN=Vh m_V,
$$
下标 $V$ 表示有限图磁矩。取
$$
 \begin{aligned}
    R_{\gamma,i}&=\text{开迹 }\gamma\text{ 在 }i\text{ 的份额},&
    J_{\gamma,i}&=R_{\gamma,i}\sum_{\xi\ne\gamma}R_{\xi,i},\\
    D_\gamma&=\frac h{m_V}\sum_i R_{\gamma,i},&
    F_\gamma&=\frac{hm_V}{U_V^2}\sum_i J_{\gamma,i}.
 \end{aligned}
$$
$p_\gamma$ 是同一对场边标号在另一份独立配对中仍然相连的条件概率。写 $a_V=h\partial_h\log m_V$，$\chi=m/h$。物理单份自旋上记
$$
   S_i=\sin2\theta_i,\qquad Y_i=\sin\theta_i,\qquad
   \Theta_h=\frac{hm}{U^2}\sum_i\langle S_0 S_i\rangle_h .
$$
一阶 Ward 公式和 Cauchy 给 $\Theta_h\ge4$。更精确地，
$$
       \Theta_h-4=\frac{hm}{U^2}\sum_i
        \big\langle [S_0-(2U/m)Y_0][S_i-(2U/m)Y_i]\big\rangle_h .
                                                                    \tag{1}
$$
和式在正场下可由[远端上界](../antibubble/remote.md#两个远端)中的普通横向核控制。

在上述极限中有
$$
 \boxed{\begin{aligned}
     \mathbb E_* D_\gamma=\mathbb E_* F_\gamma&=1,
       &\mathbb E_* p_\gamma&=a_V,\qquad
         \mathbb E_* p_\gamma F_\gamma=o(1),\\
     \mathbb E_* D_\gamma^2&=2+o(1),
       &\mathbb E_* F_\gamma D_\gamma&=2+o(1),\\
     \mathbb E_* F_\gamma^2&\le (1+o(1))\Theta_h/2+o(1).
 \end{aligned}}                                                      \tag{2}
$$
最后一行按先取体积上极限理解。特别，任取一列使 $a_V\to a$，$\mathbb E_* p_\gamma D_\gamma\to I$，则
$$
 \boxed{\qquad
        \liminf \,(\Theta_h-4)\,\big[a(1-a)-(I-a)^2\big]
                              \ \ge\ 2 I^2
       \qquad}                                                      \tag{3}
$$
在左边的方括号为零、$I>0$ 时理解为 $\Theta_h\to\infty$。有限体积可沿足够大的对角列选取。这是从同终点量反推必要的**独立横向响应**，没有先假设四阶磁核有共形性。

## 混合矩

第一行由[单纯形份额](../amplitude/share.md)、[点标记](contact.md#二次谐波的场强导数)、[终点概率](../../lee/partner.md#两次独立配对)及同终点量消失得到。普通时间二阶矩由单纯形份额的 (2) 取常数窗，平方误差按[同盒积 (3)](block.md#齐次场)趋零。

记 $P_{ij}=\langle S_iY_j\rangle_h$，$V_{ij}=\langle z_i^2z_j\rangle_h$，$W_{ij}=\langle z_i^2\bar z_j\rangle_h$。对 $i\ne j$ 有
$$
          V_{ij}P_{ij}\le
             E\sum_\gamma J_{\gamma,i}R_{\gamma,j}
                         \le (V_{ij}+P_{ij})P_{ij}.                \tag{4}
$$
下界将[场端往返 (2)](return.md#结论)用于 $k=2$。按真实交点选中的两条迹在 $j$ 的总份额，乘回标记总质量后正是中间项的两倍，且 $W-V=2P$。

上界在差角 $\delta$ 上读 $\sin4\delta_i\sin2\delta_j$。物理两份的均值为 $(W_{ij}^2-V_{ij}^2)/2$。如[四腿收缩](square.md#有限图)，在每点给所有标腿同一个正负号。两枚正弦合计多一个因子，即两处符号之积的相反数。没有任何标腿互连时符号平均为零，一旦有两处之间的连接，两个符号必相反，因子为一；同处自连则为零。因此各项非负。只留下在 $i$ 标了两条不同开迹、$j$ 在其中一条上的情形。标记间恰有一条连接，收缩系数为一。对 $i$ 的两种次序合计至少为中间项的两倍，即得上界。

同汇点次乘及 Ginibre 给 $Um-P_{ij}\le V_{ij}\le Um$。又
$$
               h\sum_j P_{ij}=2U,\qquad
               \sum_j P_{ij}^2=o(U^2\chi).
$$
第一式是整体旋转 Ward。第二式在距离至多 $s$ 时用[近腿](../antibubble/split.md#结论)的 $P_{ij}\le C m b_r$，$r=1\vee |i-j|_\infty$，故付 $C m^2 s^3 b_s^2$，相除得 $O(q)$。在 $s$ 至 $Ls$ 仍付 $O_L(q)$，之外用[远端估计](../antibubble/remote.md#两个远端)的 $P_{ij}\le C L^{-1/2}b_s m$ 乘总和，最后送 $L\to\infty$。在 (4) 未涉及的同点，原读数至多 $E\sum_\gamma J_{\gamma,i}=U_V^2$，可直接丢入误差。对固定 $h$ 在环面上用相同估计过极限时，$P_{ij}$ 有普通横向核给出的一致指数尾。因而 (4) 求和、除回单位给出 (2) 的混合矩。等价地，按真实交点取样的四分支总时间均值是 $(4+o(1))\chi$，仍然只取首次到场端之前的部分，同点的省略只差有界量。

## 交点量的二阶矩

令 $L_{ij}=\langle S_i S_j\rangle_h$、$C_{ij}^{(2)}=\langle\cos2\theta_i\cos2\theta_j\rangle_h$。对于 $i\ne j$，有
$$
       4 E\sum_\gamma J_{\gamma,i}J_{\gamma,j}
                    \le\langle\sin4\delta_i\sin4\delta_j\rangle
                    =2L_{ij} C_{ij}^{(2)} .                      \tag{5}
$$
正性同 (4)。只留两处都标不同开迹且有公共开迹的项。固定两处各自的无序对，若恰有一条公共开迹，四种次序各给一；若两对相同，四种次序各给二，左边恰好也对两条公共开迹分别计数。

距离在 $Ls$ 以内的和（含同点）固定第一点后至多 $C_L s^3 b_s^4$，用平移平均和[真实交点的局部矩](square.md#小盒内的相遇质量)。相对 $U^4/(hm)$ 付 $O_L(q)$。更远时
$$
       C_{ij}^{(2)}=\langle z_i^2 z_j^2\rangle_h+L_{ij}
                    \le U^2+L_{ij}\le (1+C/L)U^2
$$
由同汇点次乘及远端估计。用 (5) 再送 $L\to\infty$，得到 (2) 末行。

## 投影与指数时间律

只须考虑 $\Theta_h$ 有界的子列。在 (2) 中 $F_\gamma-D_\gamma$ 与 $1,D_\gamma$ 渐近正交，平方范数至多 $\Theta_h/2-2+o(1)$。以它和
$$
        p_\gamma-a-(I-a)(D_\gamma-1)
$$
作 Cauchy，后者的平方范数至多 $a(1-a)-(I-a)^2+o(1)$，内积趋于 $-I$。这证明 (3)。例如在[开迹条数投影 (4)](variance.md#一阶读数留下的正项)的场强斜率条件下，$I$ 有严格正下界。

若另已知 $D_\gamma$ 在 $\mathbb P_*$ 下弱收敛到均值一的指数分布，则不需上述场强斜率条件。取 $d=-\log(1-a)$，有
$$
  \boxed{\qquad
     \liminf \Theta_h\ge
        \frac{2}{1-a}\left[1+(1-d)_+^2\right] .
        \qquad}                                                    \tag{6}
$$
$a=1$ 时读作正无穷。右端在 $a>0$ 时严格超过四。

事实上由 $\mathbb E_*D_\gamma^2\to2$ 得到 $D_\gamma^2$ 一致可积。截断 $D_\gamma$ 后用 $\mathbb E_*p_\gamma F_\gamma=o(1)$，尾部用 Cauchy，得 $\mathbb E_*p_\gamma F_\gamma D_\gamma=o(1)$。对任意 $u,v\ge0$，用 $0\le p_\gamma\le1$，
$$
    (u+2v+o(1))^2\le \mathbb E_*F_\gamma^2
          \cdot\mathbb E_* (1-p_\gamma)(u+vD_\gamma)^2.
$$
第二因子的上极限至多 $\int_d^\infty (u+vt)^2 e^{-t}dt$，因为在总质量 $1-a$ 下，保留最大的 $D_\gamma$ 最有利。这也可先减去常数 $(u+vd)^2$，只留差的正部再取极限。若 $d<1$，取 $u=d^2,v=1-d$；否则取 $u=1,v=0$。代回即得 (6)。严格性在 $0<d<1$ 用 $e^d(1+(1-d)^2)$ 的导数 $e^d d^2>0$。

因此，若有指数时间律且沿所取场列 $a$ 有正下界，只需把 (1) 中的正交分量控制到 (6) 所给余量以下即可排除 $q\to0$。本页没有假定这项上界成立。

在本页 $q\to0$ 的假设下，[开迹指数律 (2)](../antibubble/exponential.md#开迹律)已经给出所需的 $D_\gamma$ 收敛，因而 (6) 不再需要附加输入。
