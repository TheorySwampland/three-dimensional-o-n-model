# 两条开迹在同一小盒内的乘积

**研究推导，待复核。** 将[重复相遇的比较](square.md)在一处的两枚接合分别放到两点。这样远距离只剩普通横向核的平方和。然后把估计用于[同终点检验](contact.md)的真实交点，需要在交点的四条分支中找到两条在附近有足够时间的分支。

## 一枚盒的两处标记

沿用[有限图](square.md#有限图)。对一族盒 $C$ 和实际开迹记
$$
 r_\gamma(C)=\sum_{x\in C} R_{\gamma,x},\qquad
 I^*_{\gamma\eta}=\sum_C r_\gamma(C)r_\eta(C),\qquad
 Q^*=E\sum_{\gamma\ne\eta}(I^*_{\gamma\eta})^2 .
$$
$S^*_C=\sum_{\gamma\ne\eta} r_\gamma(C)r_\eta(C)$，$s^*_C=E[S^*_C\mid n]$。对 $C,D$ 不交，有
$$
\boxed{\begin{aligned}
 &2E\sum_{\gamma\ne\eta}r_\gamma(C)r_\eta(C)r_\gamma(D)r_\eta(D)
                  +E[(S^*_C-s^*_C)(S^*_D-s^*_D)]\\
 &\hspace{6mm}\le
 2\sum_{x,y\in C,\ u,v\in D}
       \langle \sin(\theta_x+\theta_y)\sin(\theta_u+\theta_v)\rangle_h^2.
\end{aligned}}                                                     \tag{1}
$$
其中盒内两点可重合。

确实，在差角上插入 $\cos(2\delta_x+2\delta_y)$，两处各拆一枚接合。在一条开迹上选中两处时，有一段将两个同号标记相连而得零，单独一处落在闭圈上也为零。余者正给 $S^*_C$ 中的 $(x,y)$ 项。若 $x=y$ 直接用四腿拆法。分别在差、和角上插入这类标记，给 $E s^*_C s^*_D$，在物理两份图上对应
$$
       \sum_{x,y,u,v} \langle z_x z_y\bar z_u\bar z_v\rangle_h
                            \langle z_x z_y z_u z_v\rangle_h .
$$
都在差角上插入时，对每张同样的位置表得到上面两项各自平方的平均。按[四腿收缩](square.md#有限图)保留下两盒各自标记两条不同开迹的项，若两盒标到同一对，收缩为二。其余保留项收缩为一。相减即得 (1)。

另有
$$
  0\le \langle X_xY_y X_uY_v\rangle_h
      \le (G_0(x,u)+m_xm_u)K_h(y,v),                               \tag{2}
$$
$G_0$ 为零场单分量核。先抽 $y$ 至 $v$ 的实色路，在余图读 $X_x X_u$，用[纵横核比较](../arm/vacuum.md#记号与抽路)与正向增边即可。

## 齐次场

取[上一文](square.md#小盒内的相遇质量)的三维临界模型、全格距磁极限、齐次正场 $h$。现在取 $s$ 使
$$
                c_0 a_s\le M=M(h)\le\epsilon_0 a_s .
$$
先取边长为 $s$ 的大倍数的立方环面。用边长 $s$ 的小盒划分，$C$ 遍历每座小盒以相同中心放大为三倍的结果。于是每点只属于有界多盒。写 $V$ 为点数，
$$
       \chi=M/h,\qquad B_h=\sum_{x\in\mathbb Z^3}K_h(0,x)^2,
           \qquad e=\frac{B_h}{M^2\chi},\qquad q=hM s^3 .
$$
则有
$$
  \boxed{\qquad
       \limsup_{\rm vol}\frac{hM Q^*}{V(s^3 M^4)^2}
                     \lesssim q+e .
          \qquad}                                                  \tag{3}
$$
特别当 $q\to0$，右端趋零。确实 $\chi/(s^3a_s^2)\asymp q^{-1}$，对每个固定大 $L$，半径 $Ls$ 内平方和至多 $C_Ls^3 a_s^4$，由 $4\Delta<3$。外部用 $\sup_{|x|>Ls}K_h(0,x)\lesssim a_{Ls}^2$ 乘总和，送 $L\to\infty$ 即可。

先对远盒对用 (1)，取两盒间隔至少 $s$。此时展开正弦和角后对每项用 (2)。固定位置后热力学极限中第一因子至多 $C M^2$。可先固定 $h,s$ 送体积到无穷再对距离求和，因为第一因子有常数上界，第二因子有[正场一致指数尾](../../lee/screen.md#正场统一衰减)。所以远盒右端合计除以 $V$ 后上极限至多 $Cs^6 M^4 B_h$。

近盒对只须控制 $E(S^*_C)^2$，同[近对另计 (3)](square.md#有限图)。用 $S^*_C\le(\sum_\gamma r_\gamma(C))^2$。按[有符号环的条件平均](../amplitude/share.md#不同开迹和两种重叠)与 Jensen，
$$
   E\left(\sum_\gamma r_\gamma(C)\right)^4
            \le \left\langle\left(\sum_{i\in C}
                      \cos(\theta_i-\theta'_i)\right)^4\right\rangle_h .
$$
撇号表示独立同律的第二份。右端展开成四处各任取正负号的普通荷矩的平方，再对符号求平均。由[非负场中的实色路](../arm/vacuum.md#双边指数)或直接对每条腿读其是否接场，任一符号表的磁矩至多为普通 Wick 配对和，允许单腿付 $M$，每对付全格零场点积。此处先取固定 $s$ 下物理矩的热力学极限。平方后用 $4\Delta<3$ 逐对求和，得上极限至多 $C(s^3 M^2)^4$。每盒只配有界多个近盒，故它们的合计除以 $V$ 给 $C s^9 M^8$。两项相加得 (3)。

## 回到真正的相遇点

对每枚所选的真实同点相遇，拆开所用的两段，得到四条到场端的分支。令 $C$ 为该点所在小盒的三倍放大。沿每条分支求 $C$ 中段份额的总和，不含拆开的这两段。若至少两条分支各有至少 $t s^3 M^2$ 的总和，称该标记合格，$0<t<1$。每条的实际段份额保留，故合格性不依赖于拆开后怎样补回。令 $S_C$ 是未放大小盒中全部标记权重，即该小盒上 $S_x$ 的和，$S^{\rm bad}$ 为全图不合格的总权重。取 $A$ 为[同终点量](contact.md#交点上的两次配对)，点权取一。对任意 $H\ge1$，
$$
   \boxed{\quad
      \limsup_{\rm vol}\frac A{V b_s^2}
       \lesssim \limsup_{\rm vol}\frac{E S^{\rm bad}}{V b_s^2}
                      + H^{-1}+H t^{-2}\sqrt{q+e}.
         \quad}                                                    \tag{4}
$$

事实上，在合格部分，固定一个拆开结果和所保留的四条分支。任选四枚场端中的一对 $a,b$，三种补法中恰有一种将它们配到一起。另有两种补法使它们分开。在三种补法中至少两种能把所选的两条长分支分给不同开迹。因此至少一种既将 $a,b$ 分开，又使两条开迹在 $C$ 各有 $t s^3 M^2$ 以上的份额。标记所在位置对不同补法仍有相同总权，因拆开的两段在单纯形中只需交换段号，或先积分它们的份额乘积。乘 $p_{ab}$ 并求和，于是合格部分的 $A$ 至多为
$$
       E\sum_C\sum_{\gamma\ne\eta}
            p_{\gamma\eta}^{\rm out}
             I_{\gamma\eta}(C)
       \mathbf1_{\{r_\gamma(C),r_\eta(C)\ge t s^3 M^2\}},
$$
其中 $I(C)$ 只读未放大小盒的真实交点，$p^{\rm out}$ 同[交点式 (2)](contact.md#交点上的两次配对)。在原来的 $A$ 中丢去的不合格标记至多付 $2E S^{\rm bad}$。

在输出中删去 $S_C>H s^3 b_s^2$ 的小盒。由 $p_{\gamma\eta}^{\rm out}\le2$ 和[真实相遇的局部矩](square.md#小盒内的相遇质量)，这部分除以 $V$ 的上极限至多 $C b_s^2/H$。其它小盒用 $I_{\gamma\eta}(C)\le S_C$，指示用两条开迹的份额乘积除以 $(t s^3 M^2)^2$。用 $\sum_{\gamma\ne\eta}(p_{\gamma\eta}^{\rm out})^2\le4N$，剩余贡献至多
$$
           \frac{2 H s^3 b_s^2}{(t s^3 M^2)^2}
                                  \sqrt{(EN)Q^*}.
$$
$EN/V\to hM$，故 (3) 给 (4)。

在 $q\to0$ 时，若先取体积、再取所选的场强序列、最后送 $t\downarrow0$，不合格项在 $V b_s^2$ 单位下趋零，就得到 $A/(V b_s^2)$ 的相同消失。该条件只涉及交点附近的时间，不需要事前把两条迹在该处的分支分别分配好。即使有此消失，[二次谐波导数式](contact.md#齐次场的检验)中的协方差还须处理。
