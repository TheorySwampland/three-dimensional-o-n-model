# 同一枚有限损失的自配和任意弱端

**有限图推导，待复核。** 零场铁磁 XY 图，可有任意确定半径。也可用球面模型中给定平面平方振幅以后的角图。这里**不要求高斯性，不要求二荷上界**。三、四分量的物理图见[两轴场的检验](../armmass/physical.md)，在该情形先比较物理损失再换成实际概率。本页直接比较指定普通桥上的有界损失。

## 任意终窗的逐行比较

以 $G$ 表含实际半径的磁二点，$V(w,F)=w^{\mathsf T}G F$。给非负速率 $v$，写
$$
     L(w,F)=\int (1-e^{-T^\gamma(v)})\,d\mu_{w,F}(\gamma).
$$
更一般可取 $L=G-\mathbb E G_q$，其中 $q$ 是任意逐点降低的平方振幅表，随机性不依赖于端窗。前式由[普通桥删圈](../traceaxis/active.md#时间衰减)正是此形式。允许将边强也减小，但保持铁磁。各项 $0\le L(i,j)\le G_{ij}$。

给定非负窗 $F$，定义
$$
              P_i=V(i,F),\qquad r_i=\frac{L(i,F)}{P_i}.
$$
在零分母处取零。任意 $w\ge0$ 及 $D$ 同时有
$$
  \boxed{\quad \sum_{i\in D} r_i F_i G(w,i)
       \le L(w,F\mathbf1_D)+\sqrt{2 L(w,F)V(w,F\mathbf1_D)} .\quad} \tag{1}
$$
故对 $0<a\le1$，
$$
       L(w,F)\ge \frac{a^2}{(1+\sqrt2)^2}
                             V(w,F\mathbf1_{\{r_i\ge a\}}).        \tag{2}
$$

确实，在[两图正弦比较 (1)–(2)](../slow/nested.md#一项带着二点差的行列式估计)取 $h_i=F_i\mathbf1_D(i)/P_i$。这里删去零分母不影响结果，非零 $F_i$ 处的零半径点可以直接去掉。对一张确定的 $q$，行列式线性项是
$$
   \sum_{i\in D}\frac{F_i}{P_i}
       [G_q(w,i)P_i-G(w,i)G_q(i,F)] .
$$
平方上界是 $2[V(w,F)-G_q(w,F)]$ 乘
$$
        \sum_{i\in D}\frac{F_i}{P_i}G(w,i)
                         \sum_{j\in D}G_q(i,j)F_j
                              \le V(w,F\mathbf1_D).
$$
末步为角度 Ginibre。取平均后用 Jensen 即 (1)，因所写行列式的平均恰为 (1) 两个线性项之差。取 $D=\{r_i\ge a\}$ 并用 $L(w,F\mathbf1_D)\le\min(L(w,F),V(w,F\mathbf1_D))$ 得 (2)。

## 同一个集合检验所有弱端

若 $V(F,F)>0,\ L(F,F)\ge bV(F,F)$，则给定 $0<\eta<b$ 可取 $S$，令 $p=F\mathbf1_S$，使
$$
 \boxed{\quad
   L(p,p)\ge L(F,F)-\eta V(F,F),\qquad
   L(w,p)\ge\frac{\eta^2}{4(1+\sqrt2)^2}V(w,p)
                   \quad(\text{所有 }w\ge0).
  \quad}                                                           \tag{3}
$$
在 $0\le h\le F$ 上最大化 $L(h,h)-\eta V(h,F)$，取一枚最大点 $h$。在 $S=\{h_i>0\}$ 作向下变动得
$$
        L(i,p)\ge L(i,h)\ge(\eta/2)V(i,F)\ge (\eta/2)V(i,p).
$$
第一步由 $p\ge h$ 且 $L$ 逐项非负。最大值不低于代入 $F$，得 (3) 首式。末式直接对 $p$ 用 (2)。特别若 $L$ 是按 $v$ 的实际损失，取 $c=\eta^2/[8(1+\sqrt2)^2]$ 即有
$$
        \mu_{w,p}\{T^\gamma(v)\ge c\}\ge c V(w,p).
$$
所有常数与图、非零半径的下界和弱端权重无关。这里的速率仍为全表 $v$。若要求只在 $S$ 内计时，并且留下的是一访更新的像的大部分，则另见[逐行预留](damped.md)。

## 对一列壳的直接应用

在[角图上的局部试验 (2)](../slow/visit.md#结论)中，不变动尺度、末图、旧轨迹及其例外集合。对每个合格指标取 $F=F_s,\ v=\mathbf1_{D_s}/m_s$。由该处常数，$L(F,F)$ 有正底，$V(F,F)$ 有固定上界。取统一的 $\eta$ 后，可在每个合格指标选 $S_s\subset D_s$，$p_s=F_s\mathbf1_{S_s}$ 满足
$$
        V(p_s,p_s)\ge c,\qquad
        \mu_{w,p_s}\{T^\gamma(D_s)\ge c m_s\}\ge c V(w,p_s)
                                                    \quad(w\ge0).
$$
选择可取可测版本，例如直接在所有有限子集上按固定顺序检验自配下界和逐行条件。这适用于每个固定有限 $N\ge3$ 的条件角图。尚须将可选终窗与筛选预算中已指定的真终点相连。
