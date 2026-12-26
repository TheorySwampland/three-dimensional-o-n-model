# 两条重配开迹不可能按相反次序访问同两个位置

**研究推导，待复核。** 在三维最近邻自由 XY 的 $\beta_\chi$ 上，取[无接触的四点 Wick 子列](../separated/stability.md#三维无接触的-wick-子列)。则[两条重配开迹的带时标结论 (1)](opentime.md)成立。这里只读一个固定盒内的时间。**不需要任何普通历史幂，不需要局部平方可积性和小胞列。** 因而在没有原格高矩时也得到完整时标匹配。

关键是给两层取相反次序后，反转两段所得的正上界中有一大块来自第一层的标记都在闭圈上。保留这块并先删掉原有开迹，它在两对标记各自接近时占尽首项。这样只从正事件一侧传极限。

## 有限图上扣掉未穿过标记的开迹

使用[开迹四标式](openword.md)的有限图记号。取互异 $a,b,i,j,k,l$，令
$$
       I_\ell(i,j)=\iint_{s<t}\mathbf1_{\{Y_s^\ell=i,\ Y_t^\ell=j\}}
                                  \,ds\,dt,\qquad
       B=j-i,\quad A=k-l,\quad P=A+B,\quad Q=A-B .
$$
在第一层只删掉原来的 $a\to b$ 开迹，保留其配对时间和每步上的第二层方向。以 $p',P'$ 记[删后半径及背景](../separated/terminal.md)。令
$$
       C'(H)=
         \left(\prod_{z} (p'_z)^{|H_z|}\right)
             \frac{Z_{p'}(P'+H)}{Z_{p'}(P')}.
$$
以下只用 $H=P,Q$，均在四个标记处各有一枚单位荷。则
$$
  \boxed{\quad
   16 E_{ab}[I_1(i,j) I_2(l,k)]
          \le C(a-b+P) C(Q)-E_{ab}[C'(P)C'(Q)] .
       \quad}                                                       \tag{1}
$$
并有
$$
       E_{ab}[C'(H)^2]\le C(a-b+H) C(H).                            \tag{2}
$$

确实对给定无向重数 $m$，简写 $n=N_{a-b}(m)$。按[中段反向](../separated/chronology.md#两个次序的差)，
$$
             N_{a-b+2B}(m)=4n\,E[I_1(i,j)\mid m]+V_B(m).
$$
这里 $V_B$ 是在新定向配对中 $a$ 的端头接 $b$、另有两条 $j\to i$ 的质量，使用原配对阶乘分母规则并对两枚同号标签编号。第二层以 $A$ 代 $B$ 同理。相乘，保留两个实际中段的乘积和整个 $V_B N_{a-b+2A}$。左边按重数求和给物理荷矩 $C(a-b+P)C(Q)$。

在 $V_B N_{a-b+2A}$ 项先取出 $a\to b$ 开迹，边上另一层的方向照旧保留。原来第二层的散度额外加了 $2A$，第一层余下 $2B$。故删掉这条路以后，两份物理荷是 $P'+A+B,-P'-A+B$。与没有这四枚标记的删路读数相比，该项恰等于
$$
     E_{ab}\left[
       (p'_i p'_j)^2
       \frac{Z_{p'}(P'+P) Z_{p'}(P'+Q)}{Z_{p'}(P')^2}
             \right].
$$
在第二个配分中已把荷整体反号。此等式用[绝对时间的逐点积分](../separated/erasure.md#删圈与改变初始荷)，余图第一层在 $i,j$ 各有两枚外腿，故各乘两份末图振幅。第二层只改变方向约束，不在 $k,l$ 配对外腿。再乘 $(p'_k p'_l)^2\le1$ 即下界为 (1) 中扣除的量。同样只把第二层散度多加 $2H$，第一层仍只有原两端，删路后两个配分均为 $Z_{p'}(P'+H)$。乘上各处末图振幅的平方即得 (2)。

另有一阶公式。$E_{ab} C'(H)$ 正是物理荷 $a-b+H,0$ 的图里要求第一层 $a$ 接 $b$ 的质量。其余四个端头按异号任意配对，无进一步限制。仍只需先删这一条连接。

## 六个分离位置上的二阶误差

定标 $a_R=X_R/R^3$，磁二点极限核为 $c$。用同样字母 $a,b,x,y,u,v$ 表原来的 $a,b,i,j,k,l$ 所对应的连续坐标，以下
$$
        P=u-x+y-v,\qquad Q=u+x-y-v .
$$
写 $\mathcal W$ 为 $c$ 的复 Wick 矩，令
$$
       F=\mathcal W(P)=c_{ux}c_{yv}+c_{uv}c_{yx},\qquad
       J=\mathcal W(Q)=c_{uy}c_{xv}+c_{uv}c_{xy}.
$$
在任一六位置互离的紧集，归一 $E^*_{ab}=a_R^{-1}E_{ab}$，
$F'=a_R^{-2}C'(P),\ J'=a_R^{-2}C'(Q)$。则在六个位置用格胞体积作积分时，
$$
 \begin{aligned}
       E^*_{ab} F'&\longrightarrow c_{ab}F,&
       E^*_{ab} J'&\longrightarrow c_{ab}J,\\
 \limsup E^*_{ab}(F'-F)^2
        &\le F[\mathcal W(a-b+P)-c_{ab}F],&
 \limsup E^*_{ab} (J')^2
        &\le J\mathcal W(a-b+Q).                                   \tag{3}
 \end{aligned}
$$
这里收敛和不等式对非负连续窗积分而言。第一行由一阶公式和[三条指定连接](../separated/independent.md#一条新路)在零势时的极限，保持 $a\to b$，另两条加总两个排列。也可直接用[指定两组连接](../separated/multi.md#结论)。各位置独立的连续测试已够，再由正性逼近联合测试。第二行由 (2) 和第一行展开，未删图分离点的高阶 Wick 收敛由[分离解析图](../../ward/flux/chart.md)给出。所有格点式先在充分大有限自由盒使用。

取 $\mu_R,\mu,L,\eta_1,\eta_2$ 如[带端点开迹](openword.md#时间高矩)。这里只用 $\mu_R$ 的紧性和两个 $L$ 相同，由[一访及二访](../separated/chronology.md#有序两标的极限)、[给定重数的占据](../recurrent/shared.md#每张表一次误差)已得。$L$ 无原子及时间下尾见[开链预解式](opentime.md#任意胞宽的占据下尾)。定义
$$
             I_\ell(dx\,dy)=\int_{s<t}\eta_\ell(dx\,ds)\eta_\ell(dy\,dt).
$$
与先前一样，端点窗为 $f,g$，在固定盒内非负有界连续。取六位置非负有界连续读数 $\psi$，支在互离紧集，记
$$
      \int_\psi h=\int f(a)g(b)\psi(a,b,x,y,u,v)\,h\,da\,db\,dx\,dy\,du\,dv,
      \qquad D=\mathcal W(a-b+P)-c_{ab}F .
$$
由 (1)、(3) 得
$$
 \begin{aligned}
  16\int \psi\,I_1(dx\,dy)I_2(dv\,du)\,d\mu
    \ \le\ \int_\psi JD+
       \left(\int_\psi D\right)^{1/2}
       \left(\int_\psi FJ\mathcal W(a-b+Q)\right)^{1/2}.
                                                               \tag{4}
 \end{aligned}
$$
确实在 (1) 将被减项写成 $F E^*_{ab}J'+E^*_{ab}[(F'-F)J']$。第一项与原上界之差的积分趋于 $\int_\psi JD$。第二项用权 $1/F,F$ 作 Cauchy，再用 (3)。若 $F$ 有零点，可先用 $1/(F+\delta),F+\delta$，第一因子平方仍至多 $\int_\psi D$，再送 $\delta\downarrow0$。左侧时间次序在任一聚点几乎处处连续，非负性允许截断后单调放开。这里的尺度因子恰相消，因为 $R^{18}a_R^5=R^3 X_R^5$。

## 任意宽度的同胞取样

让 $x,u$ 落在同一宽 $r$ 胞，$y,v$ 在另一同宽胞，前者在固定盒 $B_1$，后者在与之有正间隔的固定盒 $B_2$。盒都取二进。可用这一事件作 (4) 中的 $\psi$，不再要求其余位置互离。确实先取胞内部并避开碰撞，再单调放开。左侧无碰撞质量，由 $L$ 无原子和两端无对角质量即得。胞界由一次占据均值处理。

$J$ 一致有界。先对两端积分，$\mathcal W(a-b+Q)$ 的均值一致有界，因 $Q$ 的全部可能配对都跨两只盒。$D$ 的每一项中两端必须各自接入 $P$，故只剩一对内部配对。其均值至多 $C(1+c_{xu}+c_{yv})$。因此用[胞均值](opentime.md#任意胞宽的占据下尾) $M_r\gtrsim r^2$，有
$$
      \int_\psi D+\int_\psi JD=O(r^3 M_r),\qquad
      \int_\psi FJ\mathcal W(a-b+Q)=O(M_r^2).
$$
这里在单对同胞上积分 $c$ 的费用是 $O(M_r)$，只积体积的费用是 $O(r^3)$。从 (4) 得
$$
  \boxed{\quad
   \frac1{M_r^2}\sum_{\substack{U\subset B_1,\ W\subset B_2\\
                                  \text{宽度 }r}}
     \int I_1(U,W) I_2(W,U)\,d\mu
              \lesssim (r^3/M_r)^{1/2}\longrightarrow0 .
        \quad}                                                      \tag{5}
$$
交换两层再用一次。对任意两胞
$$
 L(U)^2 L(W)^2-D_1(U,W)D_2(U,W)
       =2 I_1(U,W) I_2(W,U)+2 I_2(U,W) I_1(W,U).
$$
故 (5) 直接给[两个次序符号的平方 (4)](opentime.md#两个次序符号的平方)。该式之后只用 (3) 的胞时间下尾、非负交替标记上界及二进收敛，均无需普通历史。于是得到带时标结论。
