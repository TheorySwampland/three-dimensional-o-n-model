# 任一远端的普通桥触及近端旁的小盒

**研究推导，待复核。** 在三维最近邻、零场 $\beta_\chi$ 自由 XY 取普通桥 $\mu_{up}$，其总质量为 $G(u-p)=\langle z_u\bar z_p\rangle$。用最大范数，$X_r=\sum_{Q_r}G,\ a_r=X_r/r^3$。设 $1\le h<r\le R/8,\ |u|=r,\ |p|=R$，并有某些固定 $\alpha,c>0$ 使
$$
      G(p)\ge c a_R,\qquad
      X_l/X_r\ge c(l/r)^{1+\alpha}\quad(r\le l\le R).              \tag{1}
$$
则
$$
       \boxed{\quad
           \mu_{up}\{\gamma\cap Q_h\ne\varnothing\}
                        \le \frac{C}{1+\log(r/h)}\,G(u-p).
            \quad}                                                   \tag{2}
$$
$C$ 只依赖固定常数和模型。这里 $R/r$ 可以任意大，不需二荷增长条件。特别，任意处于 $Q_h$ 内的点及其邻边同时削弱或删去，改图二点相对原值的损失仍至多为 (2) 的比例。事实上在原路避开 $Q_h$ 时，步列权中的真空比只会增大，见[保留步列](image.md#不损失的方向)。

## 不同距离两端的乘积

记 $M(v,w)$ 为普通桥避开 $Q_h$ 的质量。对 $|v|=l, |w|\asymp s,\ s\ge l\ge 32(h+1)$，取 $|w|\ge s$。由[小盒命中](../../non-gaussianity/transport/box.md)的同号预测和中垂面论证，两个端点分别用自己到盒心的距离，
$$
   0\le G(v-w)-M(v,w)
       \lesssim h\sqrt{\frac{a_l a_s}{l s}}
       = a_s\,\frac hl\,\frac sl\sqrt{\frac{X_l}{X_s}} .            \tag{3}
$$
具体而言，单个自旋分量在盒自旋上的条件均值的二范数，距盒心 $l$ 时至多 $C\sqrt{h g(\lfloor l/2\rfloor)/l}$，其中 $g(j)=G(je_1)$。两个反射面可分别选，最后只取两范数的乘积。用位置单调性 $g(\lfloor l/2\rfloor)\lesssim a_l$ 即可。

取 $0<\eta<\beta<\beta'<1$，使
$$
                  (1+\alpha)\beta>1-\alpha+2\eta .
$$
以下 $r/h$ 可假定充分大。考察任意一点 $v$，$r\le l=|v|\le R/8$，令 $D=\log(l/h)$。若 $R\le l\exp(\beta' D)$，则由 (3)
$$
             G(v-p)-M(v,p)\lesssim a_R e^{-(1-\beta')D}.           \tag{4}
$$
若 $R>l\exp(\beta'D)$，取中间二进壳
$$
     S_i=Q_{2s_i}\setminus Q_{s_i},\qquad
      l e^{\eta D}\le s_i,\qquad 2s_i\le l e^{\beta D},
$$
$s_i$ 为该范围内按增序的全部二幂。记
$$
       d_i=\frac{X_{2s_i}-X_{s_i}}{X_{s_i}},\qquad
          m=\sum_i d_i .
$$
则 $m\asymp D$。确实，$d_i\lesssim1$，故 $m$ 可比于最大壳外半径至最小壳内半径的 $X$ 比的对数。最大半径用 (1)，最小半径用[滑动红外](../../infrared/scale.md)的 $X_a/X_r\le C(a/r)^2$，得
$$
     \log(X_{\rm max}/X_{\rm min})
          \ \ge\ (1+\alpha)(\log(l/r)+\beta D)
                      -2(\log(l/r)+\eta D)-C\ \gtrsim D
$$
对充分大 $D$ 成立。用到 $\log(l/r)\le D$；可先把 $\alpha$ 减到至多一。

## 实际避开上的双副本开迹

令 $g=G(p)$。将证明
$$
       \frac{M(v,p)}g
           \ \ge\ \inf_{w\in\bigcup_i S_i}\frac{M(w,p)}g-\frac C D .
                                                                    \tag{5}
$$
这一步须保留主项系数一。中间各壳无需分别有正比例的质量。

先在有限自由盒计算。由[实际避开的删圈表示](../winding/hard.md)，存在一张随机的剩余平方半径表 $q$ 使
$$
      M(z,w)=\mathbb E\sqrt{q_z q_w}\,B(z,w),\qquad
      B(z,w)=\langle z_z\bar z_w\rangle_{J_{ab}\sqrt{q_a q_b}},
$$
其中 $B$ 用单位外腿。这里有限盒的 $M$ 亦按实际避开定义。对给定的 $q$，在这张图另作[两副本开迹](../axis/prefix.md#在已改图上另作双副本开迹)，从 $v$ 至 $p$ 用访问指示 $I_w$。按 $B(v,p)$ 作总质量，单访积分为 $B(v,w)B(w,p)$，双访 $w,z$ 的上界为
$$
    \left(\sqrt{B(v,w)B(w,z)B(z,p)}
          +\sqrt{B(v,z)B(z,w)B(w,p)}\right)^2 .
$$
乘 $\sqrt{q_v q_p}/g$ 后再对 $q$ 取平均，整体积分记为 $\mathscr I$，故 $\mathscr I(1)=M(v,p)/g$。令
$$
       F(w)=\mathbb E[\sqrt{q_p}\,B(w,p)]/g ,
                \qquad M(w,p)/g\le F(w)\le G(w-p)/g\lesssim1 .
$$
未带 $q_w$ 的根号。有限盒与全格上界并用时 $G$ 始终可取全格。固定全部尺度后可取子列使有限个 $F(w)$、相应一二阶积分均收敛，$M$ 的极限由[普通桥紧性](image.md#不损失的方向)确定。以下在这样取限后书写。

设 $N_i=X_{s_i}^{-1}\sum_{w\in S_i} I_w,\ N=\sum_i N_i$，
$$
           A_i=X_{s_i}^{-1}\sum_{w\in S_i}G(v-w)F(w).
$$
利用 $\sqrt{q_p}\,B(w,p)\le G(w-p)\lesssim g$ 和 $\sqrt{q_v}\,B(v,w)\le G(v-w)$，有
$$
 \mathscr I(I_w)\ \ge\ G(v-w) F(w)-C[G(v-w)-M(v,w)] .
$$
因为 $\mathbb E\sqrt{q_v}B(v,w)\ge M(v,w)$。故由 (3) 和 $s_i/l\le e^{\beta D}$，
$$
     \mathscr I(N)\ge\sum_i A_i-O(1),\qquad
     A_i\ge d_i \inf_{w\in\cup S_j}M(w,p)/g-C l/s_i .               \tag{6}
$$
后一式将壳平移 $v$，边缘差集有 $O(l s_i^2)$ 个点，每点二点至多 $C a_{s_i}$。

对 $i<j$，在较小壳 $w\in S_i$ 先于较大壳 $z\in S_j$ 的双访上界一项中，放大前两根二点，所得至多
$$
     \frac{\sum_{w\in S_i,z\in S_j} G(v-w)G(w-z)F(z)}
                    {X_{s_i} X_{s_j}}
          \le d_i A_j+C(l/s_i+s_i/s_j).
$$
若 $j-i\ge 3$，用[分离点的一阶差分](../../ward/flux/chart.md#结论)将 $G(w-z)$ 换成 $G(v-z)$，每项误差至多 $C(s_i/s_j)a_{s_j}$，再平移小壳。相邻几壳直接用二点行和。反向项至多 $C s_i/s_j$，用 $a_{s_j}/a_{s_i}\lesssim s_i/s_j$ 以及相邻壳的行和。混合项由 Cauchy 至多 $C\sqrt{s_i/s_j}$。同壳亦只须行和。因此
$$
             \mathscr I(N^2)\le 2\sum_{i<j}d_i A_j+C m.
$$
由 $\mathscr I((1-N/m)^2)\ge0$ 及 (6)，
$$
        \frac{M(v,p)}g\ge
         \sum_j\frac{d_j+2\sum_{i>j}d_i}{m^2} A_j-O(m^{-1}).
$$
系数乘 $d_j$ 后求和恰为一，代入 (6) 得 (5)。

## 切换半径

从 $v=u$ 开始。在 (5) 中取一个达到下确界的 $w$ 继续，记更新后的半径与对数为 $l',D'$。有
$$
        D'\ge(1+\eta)D,\qquad
                  l'/R\le e^{-(\beta'-\beta)D}.
$$
故所有步骤都适用上述论证，直至达到 (4)。全程 $\sum 1/D\lesssim1/\log(r/h)$。若至少进行一次更新，末步与初始点到 $p$ 的二点都等于 $g$ 加上 $O(g e^{-(\beta'-\beta)\log(r/h)})$，仍用分离差分。若无需更新则用 (4) 及 $G(u-p)\gtrsim g$。
固定倍率的下界由 $g\gtrsim a_R$、位置单调性和轴向对数凸性给出。合并即证 (2)。

## 前向尺度的选择

取[正下密度的普通纪录](../virial/record.md)及某个固定 $0<\alpha_0<1$，使在纪录 $n$ 上 $X_{2^j}/X_{2^n}\le C 2^{-(1+\alpha_0)(n-j)}$ 对全部 $j\le n$ 成立。在每个这样的 $n$ 之前有正比例的 $j$ 满足
$$
          X_{2^k}/X_{2^j}\gtrsim 2^{(1+\alpha_0/2)(k-j)}
                                      \quad (j\le k\le n).
$$
事实上对 $x_j=\log_2 X_{2^j}-(1+\alpha_0/2)j$，从右向左取后缀最小值。$x_n-x_0\gtrsim n$，每回刷新最小值的降幅有界，故有结论。对这些 $r=2^j$ 及 $R=2^n$ 可用 (1)，固定倍率的取整由倍增吸收。这里没有要求这些 $j$ 同时属于原来的纪录集。
