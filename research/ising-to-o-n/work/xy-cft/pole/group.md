# 在一个真二荷与任意净二荷词之间放磁中介

**研究推导，待复核。** 仍取[近对上界](word.md)的三维临界自由 XY、普通全尺度超一次增长及无高斯子列。取 $P=2x$ 在原点，$T$ 为内团的净二荷词，$m+2$ 枚正腿及 $m$ 枚负腿在半径 $C r$ 内。所有标签彼此以及距 $x$ 都相隔至少 $c r$。外团 $Q$ 为净二荷词，$n+2$ 枚正腿及 $n$ 枚负腿彼此间距与 $h$ 同阶，距原点与 $R$ 同阶，$h\ll R$。另允许 $Q$ 只有两枚正腿，彼此可重合，此时 $h$ 取间距与一的较大者，可以与 $R$ 同阶。写
$$
   L_R=b_R^2 g_h^n/\kappa_h,\qquad
   B_r=b_r g_r^{m+1},\qquad A_r=g_r^m/\kappa_r .
$$
允许在 $L_R$ 中乘任意上下有界的正常数。$S$ 为两枚普通正腿，位置各距 $x$ 与 $s$ 同阶，$r\ll s\ll R$，两腿可以任意接近。

## 净零的内团

有
$$
      F(P,T)=C(P-T)\asymp B_r,\qquad
      F(T,Q)\lesssim A_r L_R .                                       \tag{1}
$$
后一式由[两团上界](word.md#两团上界)直接得到。前一式先在真实配对中将两枚 $x$ 连同其两枚伙伴合为一组，用[真二荷逐腿反射](../../large-charge/pointmirror.md#反射和链)，费用 $C b_r g_r$，余下每条边至多 $C g_r$。为得下界，取两枚 $T$ 中的正腿与两枚 $x$ 组成第一份中性表。它由[分离三点下界 (1)](../../embedding/association/harmonic-bridge.md#结论)付至少 $c b_r g_r$。余表任意配成普通偶极。以[双副本乘积下界](../../infrared/charged.md#证明)逐个加入，因加入时两种取向都已有同阶上界，故得下界。

## 中介与两团分离

有相对费用的分解
$$
   \boxed{\qquad
    |C(P-T+Q-S)-F(P,T)F(Q,S)|
          \lesssim \sqrt{g_s/g_r}\, B_r L_R/\kappa_s .
          \qquad}                                                   \tag{2}
$$
下面估计 $P-T$ 与 $\pm(Q-S)$ 跨组的真实配对。在两种符号下，[各组内部配对的总权](../stress/ring.md#保留真实配对)至多为 $F(P,T)F(Q,S)$。由 Ginibre，两份总权之和至少为这个乘积的两倍。故把两种跨组配对都控制在 (2) 右边即足够。

先给 $P$ 整个两腿以权 $b_r$，$T,S,Q$ 的每枚普通腿各赋 $\sqrt{g_r},\sqrt{g_s},\sqrt{g_h}$。全部权的积乘
$$
                      q_* = b_R^2/(b_s b_h)
$$
恰为 (2) 右边去掉 $\sqrt{g_s/g_r}$ 的量级。无论取哪种符号，远团中有至少两枚原正腿必须接往另外两团，取两条这样的边作一组，尽可能多取接到 $x$ 的边，称为指定边。

* 若无指定边触及 $x$，则指定组费用至多为 $C b_R^2/(\kappa_s\kappa_h)$，因为它们的另外两个端点均在半径 $O(s)$ 内。比起组内各腿的权乘积，这给出因子 $C q_*$，每有一根来自 $T$ 的腿可多取 $\sqrt{g_s/g_r}$。$x$ 的两根腿与伙伴另为一组，余下各自为普通对。
* 在非指定的组中，每根普通边费用至多为其两端权之积的常数倍，且若从 $T$ 跨到 $S$ 或 $Q$ 则另有 $\sqrt{g_s/g_r}$。$x$ 的两伙伴都在 $T$ 时用 $C b_r g_r$。若有一枚伙伴在外，设两伙伴距 $x$ 分别与 $l\le L$ 同阶，$l,L\in\{r,s,R\}$。
  由[一访上界 (1)](../../embedding/association/residence-power.md#结论)，费用至多 $C b_l g_L$。而
$$
          b_l g_L\lesssim b_r\sqrt{g_l g_L}\sqrt{g_s/g_r}
$$
  因为 $b_l/b_r\lesssim g_l/g_r$ 且 $L\ge s$。由 $g_R\lesssim g_h$，这也有需要的额外因子。故无指定边触及 $x$ 的跨组配对已全部处理。

指定边触及 $x$ 只可能在 $P-T-Q+S$ 中发生。两根都触及时，指定组至多付 $C b_R^2/\kappa_h$，除以组内权 $b_r g_h$ 多得 $b_s/b_r\lesssim g_s/g_r$。若恰一根触及，将 $x$ 的另一根也放入指定组，其伙伴 $u$ 必在 $T$。记第二根指定边近端为 $v\in S$ 或 $v\in -T$，远端两腿为 $D=y+y'$。由[六点式 (2)](interval.md#四个窄团的相对误差)，
$$
  G_{xy} C(P+v-D-u)
        \le F(P,D)C(x+v-y-u)+F(P,y+u)F(D,x+v).
$$
两项依次至多为
$$
       C\frac{b_R^2}{\kappa_h} g_R g_r,\qquad
       C b_r g_R \frac{b_R^2}{\kappa_h\kappa_s}.
$$
除回 $G_{xy}$，用 $g_r\kappa_s\lesssim b_r$，合计至多 $C b_r b_R^2/(\kappa_h\kappa_s)$。组内权乘积至少 $c b_r g_h\sqrt{g_r g_s}$，除后仍得 $C q_*\sqrt{g_s/g_r}$。这就证明了 (2)。全程只用有限次按组抽取，允许两枚远端同址且有标号。

## 三个内积估计

取[定向数 Gram 矩阵](gram.md#有限图内积)，$e=N_{P-Q}$，$v_T=N_{P+Q-2T}$，$[\ ,\ ]$ 表原内积除以 $L_R$。因只用荷表相加，(1) 中的三种内积恒等式适用于本页的有符号表。以独立的平滑概率小窗分别平均 $T$ 内各腿，窗口在各自的位置附近，保持全部固定分离条件；另以一份光滑紧支概率平均 $S$ 两腿。这里平滑窗都按本团尺度缩放。置
$$
         V_r=g_r^{-2m-2}\operatorname{av}_T v_T,\qquad
         U_s=g_s^{-2}\operatorname{av}_S v_S .
$$
则 $[V_r,V_r]$ 与 $[U_s,U_s]$ 均一致有界，且
$$
 \begin{split}
 [V_r,U_s]={}&g_r^{-2m-2} g_s^{-2} L_R^{-1}
       \operatorname{av}_{T,S} F(P,T)F(T,S)F(S,Q)+O(\sqrt{g_s/g_r}).
 \end{split}                                                        \tag{3}
$$
最后一式由 (2) 及 $F(T,S)\lesssim A_r b_s g_s$ 直接得到。

第一份平方范数中，内积所含
$C(P+Q-T-T')\lesssim L_R g_r^{2m+2}$。事实上与 (2) 同样指定两条从 $Q$ 原正腿到近处的边，必不碰到同号的 $x$。此时无须取增益，全部近点的尺度均为 $r$，且各任一正负腿的相对距离仍有固定下界。$x$ 的两伙伴另行处理即可。另一因子 $F(T,T')$ 按普通 Wick 和行和估计在平均后至多 $C g_r^{2m+2}$，不同配对边用不同抽样变量。两式相乘即得第一份范数界。第二份只需去掉负腿并换用尺度 $s$。这里直接平均的是向量，未对一个固定的 $T$ 逐项放大其对角范数。
