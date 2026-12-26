# 在双臂末图上恢复一枚圈和一条普通内桥的二访

**研究推导，待复核。** 采用[稀疏直接桥的末图一访](passive.md#结论)的全部假设。三维零场最近邻球面、固定有限 $N\ge3$，先取偶周期磁化率端点该温度的周期热力学极限。假设 W，取[双弱端放大](../frame/zoom.md#结论)的共同子列，$3/2<\rho<2$。另设直接桥在每个固定内盒的二次定标占时除以两臂质量单位后趋零。这里用第二枚二荷的角度及第三色实场，把两种终窗参数分开。

## 结论

沿用 $b=b_r,\ g=g_r,\ y_i=(i-o)/r$。$i,j$ 属于两座定标紧盒，互有正距。$f$ 是与两盒都有正距的非负光滑内磁窗，连续积分为一。写
$$
 \begin{gathered}
       p_i=V(i,f)/\sqrt g,\qquad
       c=G(y_i-y_j),\qquad K_*=K(y_i-y_j),\\
       \lambda=V(w,f),\qquad
       m=\langle z_w z_{w'}\bar z_f^2\rangle/2,\qquad
       \Pi=\Pi_{(w,f),(w',f)},\qquad
       \Pi'=\Pi_{(w,f),(w',f),(f,f)} .
 \end{gathered}
$$
$G,K,\alpha$ 是[宽纪录磁链](../tensor/apply.md#结论)的极限核与一次时间系数，$p_i$ 与 $(G*f)(y_i)$ 的差一致趋零。$\Pi$ 的末图记作 $q$。$T^k_{i\to j}$ 表在第 $k$ 条桥上依次标记 $i,j$ 的真实时间乘积，按原顺序积分。写 $\simeq$ 表固定系数的绝对误差乘 $r^{-6}$ 后对两点求和趋零。则
$$
  \boxed{\begin{aligned}
       J_{ij}
       &:=\frac1{mb^2}\int \langle\bar z_i^2 z_j^2\rangle_q\,d\Pi
                                           \simeq K_* ,\\
       H_{ij}
       &:=\frac{4}{mb^2}\int T^3_{i\to j}\,d\Pi'
                                 \simeq 4\alpha^2 c\,p_i p_j .
  \end{aligned}}                                                     \tag{1}
$$
末图每根腿带真实半径。第二行已经固定第三条桥的一个次序，两端同为 $f$。目前未将 (1) 的绝对值放在对双臂取平均以前。

定义尚需确定的同臂顺序
$$
       W_{ij}(f)=\frac4{mb^2}
           \int(T^1_{i\to j}+T^2_{i\to j})\,d\Pi .
$$
用 $A_i,C_i$ 表[单臂调零](../frame/zero.md#单臂与双臂)的系数，$C_i$ 已除以 $p_i$。在 $E=\exp\{u z_f+v\bar z_f-uvV(f,f)\}$ 中有
$$
 \boxed{\begin{aligned}
   \frac{\langle z_w z_{w'}\bar z_i^2 z_j^2 E\rangle}{m b^2}
       &\simeq v^2\left[K_*+4\alpha^2 c x+\alpha^2x^2
                 +W_{ij}(f)+\alpha p_j^2(A_i+C_i p_i uv)\right],\\
       x&=p_i p_j uv .
 \end{aligned}}                                                     \tag{2}
$$
$x$ 一项和末项同时贡献 $uv^3$。证明先把前一项与 $W_{ij}(f)$ 隔开，下一步才会识别 $W_{ij}(f)$。

## 旋转第二枚二荷

取第三实色 $Z$，同第一、二色都乘 $\sqrt2$，$z=(X+\mathrm iY)/\sqrt2$。令
$$
 \begin{aligned}
     n&=z+\theta^2\bar z+\mathrm i\sqrt2\,\theta Z,\qquad
          R=v+\theta^2 u+\mathrm i\sqrt2\,\theta y,\\
     s&=uv+y^2/2,\qquad
     E_y=\exp\{u z_f+v\bar z_f+y Z_f-sV(f,f)\},\\
     P_k&=\frac{\langle L_k\bar z_i^2 n_j^2 E_y\rangle}{b^2},
           \qquad
     (L_0,L_1,L_2)=(1,z_w/\lambda,z_w z_{w'}/m).
 \end{aligned}
$$
$n$ 是实锥内的零方向。它与 $\bar z$ 内积一，与 $z$ 内积 $\theta^2$，与源方向内积 $R$。固定实 $\theta$，$\Re u,\Re v\ge0$，允许 $y$ 为任意实数。按[球面实锥](../../continuity/cone-source.md#实铁磁图)先微分标记和第一枚外腿，再对第二枚外腿读对数导数，
$$
                      \Re(P_2\overline{P_1})\ge0 .                 \tag{3}
$$

先沿格点对列取全部需要的聚点，使所用一次均值误差逐项趋零。以下等式写在极限里。点对的固定磁系数上界和整函数局部一致性，在双弱端用[逐点次数](azimuth.md#逐点次数与符号)，同一证明适用于固定 $\theta$。一枚弱端见[格点与两处标记](../frame/filter.md#正常化与两枚固定二荷)的上界及次数证明。改成 $n_j$ 时仍可用同一上界。具体看固定接法，两标记在开路上时可沿行进方向交替重染正负二荷，保持外腿为正，源端另取相应符号。两处互接成圈时直接染相反号。单弱端情形没有两枚外腿直接接合的例外。无弱端同理。共同大窗正实场上的有限次系数上界即可控制紧集。因 $n$ 关于 $\theta$ 是二次式，只须在固定有限个角上作插值。下文先取格距极限，再调角度与实场。

## 一枚弱端的不同配法

置
$$
          x=p_i p_j u R,\qquad
          P(x)=K_*+4\alpha^2 c x+\alpha^2 x^2 .
$$
无弱端时 $P_0=P(x)$。说明为何可分别识别 $u,R$ 及 $s$。每条 $i$ 腿到源给 $u$，$j$ 腿到源给 $R$。未接源的每个固定腿必须与另一标记的一腿相接。故按固定系数，展开形如
$$
               D_0(s)+uR D_1(s)+u^2 R^2 D_2(s).
$$
先取 $\theta=0$。由[磁链](../tensor/apply.md#结论)和[允许磁窗](../offdiagonal/window.md#结论)，去高斯后得 $P(p_i p_j uv)$，独立于 $y$。具体两枚二荷成圈给 $K_*$，同一磁对承载两次标记给 $4\alpha^2 c\,p_i p_j uv$，两对各一枚给 $\alpha^2(p_i p_j uv)^2$。$uv$ 与 $s$ 作为多项式变量独立，故上述三个 $D$ 均为常数。转动 $j$ 时只改 $R$，因为 $n\cdot n=0$ 及 $\bar z\cdot n=1$。这证明所述 $P_0$。

一枚弱端时，若该臂未经过标记，它接一枚源给 $v$。其余配分按[被动平面表 (1)](../arrival/passive.md#结论)恢复为原图配分，故得 $vP(x)$。具体先取 $\theta=0$，将弱端和它的终端都染第三色。未接标记的附加第三色源对有 $k$ 对时，再加 $2k$ 枚第三色腿，除以 $(2k+1)!!$，恰是在同一弱桥后放 $k$ 条无标记的普通桥，平面源仍可任取固定磁阶。所引式给出与无弱桥相同的逐点系数，且允许先取绝对值再对分离位置积分。若该文将 $V(f,f)$ 归一为一，乘回相应幂即可。按上段 $s$ 与 $uv$ 独立的论证，再转到一般 $\theta$。

若弱臂经过标记，则或者一路读两枚，或者剩下一枚在新内桥上读。这些表在余下磁对所给高斯因子除回后均没有额外的 $s$ 依赖，由[弱桥末图](../arrival/linear.md#结论)及[普通编号高矩](../arrival/mark.md#固定数目的普通编号有时间高矩)，按两格点求和时标记乘积由总定标时间平方上控，再用 Cauchy。因而有常数 $b_{ij},d_{ij},b_{ji},d_{ji}$ 使
$$
       P_1=vP(x)+R(b_{ij}+d_{ij}x)
                             +\theta^2 u(b_{ji}+d_{ji}x) .         \tag{4}
$$
这里字母仅表示所取的四个系数，非[不同终窗的双臂量](discriminant.md)。例如 $b_{ij}=4\int T_{i\to j}\,d\mu_{wf}/(\lambda b^2)$ 的极限。$d_{ij}$ 来自仅切 $i$ 的弱臂和仅切 $j$ 的另一条内桥。另两个系数的 $\theta^2$ 来自外腿先到 $j$ 的内积。此处不需要 $b_{ij}$ 的逐格识别。

## 两枚弱端与一次实场平移

在双弱端使用[全部接合法 (4)–(6)](passive.md#把直接桥和两条接入臂分开)。当 $n=z+\bar z+\mathrm i\sqrt2 Z$ 时已经证明 $D_{ij}(s)=A_i Q_j$、$D_{ji}(s)=A_j Q_i$，其中 $Q_i=\alpha p_i^2$ 以极限记。该处圈项 $J_{ij}(s)$ 也只有常数。确实令 $u=0$，扣去 $R^2 A_i Q_j$ 与 $vR$ 的项，余下恰为 $v^2 J_{ij}(y^2/2)$，由该处 (6) 及更高 $y$ 次数消失可知它不依赖 $y$。这些是各指定去色表的系数，不涉及角度。恢复 $\theta$，把含 $z_w$ 或 $z_{w'}$ 直接接到 $j$ 的项合并，得
$$
 \begin{aligned}
    P_2={}&v^2\left[J_{ij}
              +\frac{H_{ij}}{p_i p_j}x+\alpha^2 x^2\right]\\
       &+vR\, W_{ij}(f)+
                 \alpha p_j^2R^2\left(A_i+C_i p_i uv\right)
                   +\theta^2 S(u,v,R,\theta).
 \end{aligned}                                                       \tag{5}
$$
$S$ 为多项式。第一行的 $H_{ij}$ 从两臂都接源、另有一条内桥通过 $i,j$ 得到。该内桥从正源经 $i,j$ 到负源，反读交换两端，两个相同磁窗只记一个方向。每枚标记有两种标签分派，恰给 $H_{ij}$ 中的四。$vR$ 来自一臂先 $i$ 后 $j$。$R^2uv$ 用[双臂一访后新桥的一访 (7)](passive.md#去掉两枚标记的间隙)，这里 $C_i p_i$ 等于该文 $C_i$。余下项至少有一次外端接 $j$。两枚标记同在直接桥上的项已由稀疏性消去。

现在固定 $\Im x>0$，任选 $v=\pm\mathrm i$ 和 $\epsilon>0$，令
$$
           u=\frac{x}{\mathrm i\epsilon p_i},\qquad
           y=\frac{\epsilon/p_j-\Im v}{\sqrt2\theta}.
$$
此时 $\Re u>0$，$y$ 为实，$\theta\to0$ 后 $R\to\mathrm i\epsilon/p_j$，故 (4)–(5) 中的 $p_i p_j uR$ 趋于所给的 $x$。在 (3) 先令 $\theta\to0$，再令 $\epsilon\downarrow0$。只余
$$
           \Re\left(
              v\left[J_{ij}+\frac{H_{ij}}{p_i p_j}x+\alpha^2 x^2\right]
                   \overline{P(x)}\right)\ge0,\qquad v=\pm\mathrm i .
$$
方括号与 $P(x)$ 的比在任一分母非零的小开集上是实值全纯函数，故为常数。最高次相同即得常数一。这证明 (1) 的聚点式。各项由[分离上界](pinned.md#两枚互离标签)控制，故如有格点平均的正误差可从中选出上述违例列。最后在 (5) 原式取 $\theta=0$ 即得 (2)。
