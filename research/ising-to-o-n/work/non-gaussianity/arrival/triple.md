# 一个局部双根和一枚 Laplace 反端的反射平方可和

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge2$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态。沿用[两枚 Laplace 窗](side.md)的 $R=2^j,\ L=-\Delta_{\rm lat},\ V,z,e_R,d_R$ 和 $\eta_R^2=e_R^2+d_R$。可按固定的几何常数放宽盒、高度和间隙。无需 W、磁振幅下界或二荷纪录。

## 结论

取任意支在 $|x|\le R/50$ 的格点概率 $p$，令 $\phi$ 为支在 $1\le |x|\le C$ 的实光滑函数，置
$$
               \delta=L[\phi(\cdot/R)],\qquad
                  H=z_p^2\bar z_\delta .
$$
关于六个方向距原点 $r\ge C_1 R$ 的坐标整面，记反射含复共轭为 $\Theta$，$C_1$ 仅需依赖 $C$ 充分大。则
$$
           \boxed{\qquad
                r\,\langle H\,\Theta H\rangle
                                      \ \le\ C_2\,\eta_R^2 .
                  \qquad}                                          \tag{1}
$$
特别可取[通量比较](../reconnect/flux.md)的 $\delta=w_{2R}-w_R$，不需要避开三根腿中的任何实际接合。与[三腿远反射 (1)](../reconnect/remote.md#结论)相比，在单层增量上去掉了半径比的加性项。常数在有共同光滑界的母窗族中一致。可把两个 $p$ 分别换为支撑相同范围的有号窗，各自总变差至多一，只须最后极化。

先说明极限次序。固定 $R$ 后，所需反射范数都可先在全格态讨论。使用带割缝的计算时，在有限偶周期图作有限项恒等式和不等式，然后送盒长到无穷；固定 $R$ 时有限位置表及其平移可同时逼近。不要求无穷格上另有一份实现所有割缝的条件概率。

## 净一荷记录的有限图不等式

任取[实横场割缝](../plateau/seamfield.md#平面副本与实高斯变量)的净一荷记录 $\lambda$，暂只看左侧。写 $A(P_1,\ldots,P_k;D_1,\ldots,D_{k-1})$ 为加上正端 $z_{P_i}$、反端 $\bar z_{D_j}$ 后的单侧积分，仍含原有的平面标签、实横场和半负横向二次作用。置 $m(P)=A(P)$。取两枚非零非负窗 $P,q$，$D$ 为任意实窗。内部正边连通，故 $m(P),m(q)>0$。定义
$$
 \begin{aligned}
       T&=A(P,q;D),\qquad B=A(P,P;D),\qquad
                    C_*=A(P,P,q;D,D),\\
       Q&=\frac{T^2}{m(q)^2}-\frac{C_*}{2m(q)}.
 \end{aligned}
$$
则有
$$
         \boxed{\qquad
        \left(\frac B{2m(P)}-\frac T{m(q)}\right)^2\le Q .
               \qquad}                                             \tag{2}
$$

为证，在同一份带标签的左侧积分上记增加指数 $e^{z_a+\bar z_b}$ 后的积分为 $Z(a,b)$。置
$$
      G(t)=Z(P,tD),\qquad F(t)=\partial_{a_q}Z(P,tD).
$$
按平面荷平衡，
$$
         G(0)=m(P),\qquad G'(0)=B/2,\qquad
         F(0)=m(q),\qquad F'(0)=T,\qquad F''(0)=C_*/2 .
$$
在 $t=0$ 有
$$
           (\log G)''\le0,\qquad
                   (F/G)''=\partial_{a_q}\partial_{b_D}^2
                                       \log Z(P,0)\le0 .             \tag{3}
$$
核对[同号与反号的三阶符号 (2)](../traceaxis/pole.md#一个带任意纵向背景的三阶符号)。固定缝时把全部平面标签作源微分再置零，保留稳定逼近及两类总次数之差固定，见[逐缝的三阶符号](../plateau/seamfield.md#任意两枚指定负副本)。在此把正源换成倒数，乘足够的幂，仍为齐次稳定多项式。负源的方向 $D$ 可为任意实方向，对正源 $q$ 的导数变成倒数变量的非正方向导数，所乘幂不影响两次负源微分。故在严格正背景上有 (3)，再从正背景逼近 $(P,0)$，因 $Z(P,0)>0$ 可取限。此处净荷为一，未要求 $Z(0,0)>0$。由
$$
       (\log F)''=(\log G)''+\frac{(F/G)''}{F/G}
                         -\big(\partial_t\log(F/G)\big)^2
$$
即得 (2)。

## 在反射以前平均整个读数

现在用原点附近的半整面反射，面距取为足够大的固定倍数 $R$，方向任定。置
$$
      P=\sqrt R\,p,\qquad D=\delta/\sqrt R,\qquad
                        z_P^2\bar z_D=\sqrt R\,H .
$$
按[整体平移 (2)](../plateau/spread.md#整体平移)，可取概率 $\mu(x)\le C R^{-3}$，支在 $|x|\le c_0R$，使
$$
       \|z_P^2\bar z_D\|_\Theta^2
            \lesssim\left\|\sum_x\mu(x) z_{P_x}^2\bar z_{D_x}
                                                    \right\|_\Theta^2,\qquad
                  P_x=\tau_xP,\quad D_x=\tau_xD .                   \tag{4}
$$
$c_0$ 可取任意充分小的固定数，使用所引证明中更小的 $m$ 即可。取 $c_0<1/50$，选一枚非负固定光滑母窗的体积窗 $q$，高 $O(R^{-5/2})$，支在 $|y|\le R/10$，满足
$$
                             \sum_x\mu(x)P_x\le q .
$$
这由 $p$ 总质量一及 $\mu$ 的高度界可得。对每份净一荷记录使用 (2)，记 $m_x=m(P_x)$，$T_x,B_x,C_x,Q_x$ 为相应的 $T,B,C_*,Q$。特别有 $\sum_x\mu(x)m_x\le m(q)$。

逐缝用加权 Cauchy，不在小的 $m(q)$ 处作逆矩估计，
$$
 \begin{aligned}
  \left|\sum_x\mu(x) B_x\right|^2
      &\le 8 m(q)\sum_x\mu(x)m_x
                    \left(\frac{T_x^2}{m(q)^2}+Q_x\right)\\
      &\le 16\max_{x\in\operatorname{supp}\mu}|T_x|^2
                                   -4\sum_x\mu(x)m_x C_x .          \tag{5}
 \end{aligned}
$$
最后一项保留了原有符号。这是把真点与体积窗的权比消掉的关键。右侧第一项的缝积分由[单点三腿的最大值界](../plateau/maximum.md)至多为 $C\eta_R^2$。使用该界时 $q$ 和 $P_x$ 的支撑均与 $D_x$ 有正比例间隙，不要求 $q$ 与 $P_x$ 分开。对一般 $p$ 可先按起点 $i$ 展开，$P_x$ 的单项是 $\sqrt R\,\delta_{x+i}$，相应的 $D_x$ 是以 $x+i$ 为中心的平移母窗，其参数 $i/R$ 保持在固定小盒。对最大值及二阶范数用三角不等式即可。

## 剩下的六腿恰有两枚同号差窗

由两侧粘合，(5) 中 $m_x C_x$ 的缝积分恰为
$$
        \left\langle z_{P_x}^2 z_q\,
                     \bar z_{D_x}^{\,2}\bar z_{\theta P_x}\right\rangle ,
                                                                    \tag{6}
$$
$\theta$ 仅作空间镜射。对 $a=P_x+tq$，$t=0,1,2,3$，置
$$
       q_a(v)^2=2V(a,v)^2-\tfrac12\langle z_a^2\bar z_v^2\rangle .
$$
由[整个环带 (5)](side.md#覆盖整个环带)，有 $q_a(D_x)^2\lesssim\eta_R^2$。确实 $a/\sqrt R$ 是有界质量的非负窗，平移回 $x$ 后支在半径小于 $R/4$ 的盒内，$D_x$ 回到原 Laplace 环带。又 $q_a(\theta P_x)\lesssim1$，由非负性可只付 $V(a,\theta P_x)$，所有相应二点跨越固定比例的间隙。于是[固定正源的极化界 (2)](../reconnect/trace.md#只用非负的固定正荷源)给
$$
       \left|\langle z_a^3\bar z_{D_x}^2
                                 \bar z_{\theta P_x}\rangle\right|
                    \lesssim q_a(D_x)^2 q_a(\theta P_x)
                    \lesssim\eta_R^2 .
$$
插值取 $t$ 一次项，得 (6) 同一上界。这个估计在全格极限及全部 $x$ 上一致，故 (5) 积分后连同 (4) 给出近面上的 $R\|H\|_\Theta^2\lesssim\eta_R^2$。

用转移正性可将半整面换为略远的整面。对六个方向分别得到相同的近面界。由于 $H$ 的荷为一，均值为零，按[近反射到远反射 (1)](../../continuity/prediction.md#结论)对实部和虚部分别传播，得到 (1)。

## 风险项中的普通二点可以先扣掉

给出便于处理不同尺度的有限图形式。仍在同一张净一荷缝上，$v,u$ 是任意两个实数，置
$$
 \begin{aligned}
   B^\circ&= B-2v m(P),\\
   T^\circ&=T-vm(q)-u m(P),\\
   C^\circ&=C_*-4vT+2v^2m(q)-2uB+4vu m(P).
 \end{aligned}
$$
则 (2) 将 $B,T,C_*$ 换成这三个量后仍成立。事实上将 $G$ 换成 $e^{-vt}G$，$F$ 换成 $e^{-vt}(F-utG)$。这样 $(\log G)''$ 不变，$(F/G)''$ 也不变，零处的分母都不变。取导正给所写三式。因此 (5) 也可逐 $x$ 作这种变换，$u,v$ 可以随 $x$ 改变。

若取 $v=V(P,D),u=V(q,D)$，并令 $P'=\theta P$，就有
$$
     \int m(P)C^\circ
        =4[s t^2 h]\,
            e^{-tV(P+s q,D)}
              \left\langle e^{z_{P+s q}+t\bar z_D+h\bar z_{P'}}\right\rangle .
                                                                    \tag{7}
$$
右侧 $s$ 导数在指数及确定因子上分别产生 $F$ 和 $-utG$。取 $t^2$ 时有 $1/2$ 及 $C_*/2$ 两个因子，故系数乘四。$h$ 一次即镜侧补平的一枚端点。此处只减去两种与 $D$ 的二点，没有减掉 $P'$ 的配对。

具体地，写
$$
       K_a(D,D)=V(a,D)^2-\tfrac12\langle z_a^2\bar z_D^2\rangle .
$$
若 $a=P+s q$，$s=0,1,2,3$，则
$$
        \left|\int m(P)C^\circ\right|
             \lesssim \max_s K_a(D,D)\,V(a,P') .                   \tag{8}
$$
右端表示在四个 $s$ 的乘积中取最大值。为证，固定非负 $a$，令 $J(b)=\log\langle e^{z_a+\bar z_b}\rangle$，在 $b=0$ 取导。$-\partial_D^2J=K_a(D,D)$，$\partial_{P'}J=V(a,P')$。按[固定正源界的实根证明](../reconnect/trace.md#只用非负的固定正荷源)，三阶导数在同一实方向 $d$ 的模至多 $2 K_a(d,d)^{3/2}$。对方向先规范再极化，得
$$
             |\partial_D^2\partial_{P'}J|
                 \lesssim K_a(D,D)\sqrt{K_a(P',P')}
                 \le K_a(D,D)\,O(V(a,P')) .
$$
取去掉 $t$ 一次项的指数后，$t^2h$ 项只有此三阶项及二阶与一次的乘积。因总荷平衡，该系数是 $s$ 的至多三次多项式，插值即得 (8)。这个变式本身只用固定非负窗 $P,q$，未假定它们与 $D$ 有空间间隙。
