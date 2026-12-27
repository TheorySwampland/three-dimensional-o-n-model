# 两个独立前缀在远距的径向混合导数只付真三荷和一小幂磁核

**研究推导，待复核。** 取[当前磁响应预算](budget.md#三维纪录)的三维零场最近邻球面、偶周期磁化率端点原温度周期热力学极限与共同纪录，限 $N=3,4$。无须 W。用 $g=g_R,\ k=k_R$，$f$ 为同一非负光滑磁窗，含 $1/(R^3\sqrt g)$。取互离的定标盒 $A,B$，两者和 $f$ 的支撑能用一张坐标面留严格空带。所有占时和平方半径均用原单位。

## 两条路

在原图读两条独立的 $f\to f$ 普通桥，未归一，记时间为 $t,s$，位置为 $i,j$。各自前缀占时为 $T,U$，置
$$
     p=\mathbf1-T,\qquad p'=\mathbf1-U,\qquad q=\mathbf1-T-U,
       \qquad M=V_p(i,f),\quad M'=V_{p'}(j,f).
$$
以 $H(q)$ 为方向配分乘各点的平方半径的 $N/2-1$ 次幂。记 $\mathcal E$ 为下列事件，
$$
      i/R\in A,\quad j/R\in B,\quad
      \operatorname{supp}T\cap\operatorname{supp}U=\varnothing,
      \qquad H(q)H(\mathbf1)\ge e^{-l}H(p)H(p') ,
$$
$l\ge0$。只在此事件取
$$
       W=\frac{\langle z_i^2\bar z_j^2\rangle_q}{q_i^2q_j^2},
$$
其它置零。$W$ 在本页只表上述二荷核。由[混合偏导界 (2)](heat.md#混合导数只付不同点的二荷)，两处径向混合导数的模在 $\mathcal E$ 上至多 $C W$。

有
$$
     \boxed{\quad
       \limsup_{\rm vol}\mathbb E_{\rm ind}
            \iint W\,dt\,ds
                           \ \lesssim\ e^l R^6 k\,g^{1/5}.
                \quad}                                             \tag{1}
$$
若另限 $\max(M,M')\ge L g^{1/10}$ 或 $\min(M,M')\le g^{1/10}/L$，其中 $L\ge1$，右边还可乘 $L^{-1/2}$。在 $g=R^{-15/8+o(1)},\ k=R^{-45/8+o(1)}$ 时，(1) 为 $e^l R^{o(1)}$。两路的当前磁响应都受制于同一个水平 $g^{1/10}$。本页只控制一档远距，且两条路各有两个同窗端，未换成给定单点终端。

## 在标记处先切开

用同一符号 $W,M,M'$ 表给定两段 $f\to i,f\to j$ 后的量。以
$$
          \mathcal L(F)=\frac1{R^6 g}\sum_{i/R\in A,j/R\in B}
                         \int F\,d\mu_{fi}\,d\mu_{fj}
$$
计两前段，均含最后停留。按[切口密度 (4)](../traceaxis/active.md#普通链的绝对时间)，(1) 左边为 $R^6 g\,\mathcal L(W M M')$ 的体积上极限。下列上界均指相同上极限，
$$
   \boxed{\qquad
     \mathcal L(W)\lesssim e^l k/g,\qquad
     \mathcal L(W M^{5/2})+\mathcal L(W (M')^{5/2})
                          \lesssim e^l k/g^{3/4}.
           \qquad}                                                  \tag{2}
$$
将两份响应分别除以 $g^{1/10}$，三项即有共同的上界 $C e^l k/g$。按 $1/5,2/5,2/5$ 用 Hölder 即得 (1)。在大响应事件上对两响应的乘积多取 $1/2$ 次较大响应，两个幂之和仍至多 $5/2$；小响应时直接提出 $1/L$，另一个响应只需一次。故也得所述限制版。

先换两段到同表，代价至多 $e^l$。将末图二荷接回，得到两处三腿的指定表 $(fi,fj,ij,ij)$ 乘二。逆平方用[逆幂的支付](../stair/outer.md#不截中段的一个额外因子)，只改常数。每一份原图指定表为 $O(k)$，由[真实三荷混色上界 (1)](exterior.md#分离上界)及 $k_{cR}\lesssim_c k_R$。故得 (2) 首项。这里没有用普通配对另拆去两枚窗腿。

## 只合并第二段

固定第一段。对 $p$ 中实际半径写
$$
      B_{ji}=\langle z_j^3\bar z_i^2\bar z_f\rangle_p,\quad
      C_{ji}=\langle z_j^3\bar z_i^3|z_f|^2\rangle_p,\quad
      A_{ji}=\langle z_j^3\bar z_i\bar z_f^2\rangle_p .
$$
则
$$
          \int W\,d\mu_{fj}\lesssim e^l p_i^{-2} B_{ji},
               \qquad B_{ji}^2 M^2\le C_{ji} A_{ji}.               \tag{3}
$$
首式将第二段改到 $p$ 上，余图中的二荷有两种配法。第一段在 $j$ 处未用时间，故 $p_j=1$。放开第二段限制，乘回 $q_i^{-2}q_j^{-2}$ 的代价至多 $C p_i^{-2}$。确实在 $p$ 图的完整表 $B_{ji}$ 上，余量相对 $p_i,p_j$ 的 Beta 参数各有至少 $N/2+2$，故除掉平方仅多接合数的固定次幂。把相应的一两颗星放大固定倍数吸收这个多项式，真空配分只差常数；在放大后的表上解除配法限制，再用[固定阶平衡表 (8)](../traceaxis/slope.md#积分两侧的导数)将半径降回，整个平衡矩也只差常数。前节的两处逆幂可在同一办法中以原图一次处理。

次式给定 $p$ 中第一平面振幅，按[双角和差](../slow/angle.md#有限图)对 $3j-2i-u$ 及 $i-v$ 用
$$
      C(3j-2i-u) C(i-v)
          \le \sqrt{C(3j-i-u-v)\, C(3j-3i-u+v)} .
$$
此行 $C$ 为条件角矩，遇正负同点的半径因子仍先保留。$i$ 处若因抵消少去一对实半径，乘回 $p_i$ 只会更小。按 $f_u f_v$ 求和并用 Cauchy。两条件角矩随平面振幅同向，故由[两块格条件](../../os/vector/cluster.md#振幅单调差与正链权)其均值之积不大于乘积的均值。再对右边用 Cauchy 即得 (3)。

## 含窗中性对的一项

对每对位置有
$$
          \int p_i^{-3} C_{ji}\,d\mu_{fi}
                         \lesssim \sqrt g\, k .                    \tag{4}
$$
把第一条桥接为一根正交实轴 $X=\sqrt2s^3$，即在原图左边的表上另添 $X_f X_i$。逆三次幂在 $i$ 处由余表三根同号标签支付，同 (3) 首式。给定原图平面振幅，正交轴二点与平面角矩反向。由格条件可将正交轴以 $V(i,f)\lesssim\sqrt g$ 提出，余下 $\langle z_j^3\bar z_i^3|z_f|^2\rangle$ 再用真实三荷分离上界，得 (4)。特别若先为吸收重数放大星，反向比较后两份平衡矩可各自用半径导数降回。

## 留下实际的两次时间

余下一项有
$$
       \frac1{R^6}\sum_{i/R\in A,j/R\in B}
          \int p_i^{-1} A_{ji} M^3\,d\mu_{fi}
                                \lesssim k .                       \tag{5}
$$
在 $p$ 上将 $A_{ji}$ 的三条编号臂中一条从 $i$ 接到 $j$，再以另一条续到 $f$，留下第三条在末图中接 $j$ 到 $f$。连接第一前段以后得到完整的 $f\to f$ 主桥和两次时间切口。具体地，(5) 左边恰为
$$
     \frac6{R^6}\int d\mu_{ff}
          \int_{I_t/R\in A}\frac{V_{q_t}(I_t,f)^3}{q_{t,I_t}}\,dt
          \int_{\substack{s>t\\I_s/R\in B}} V_{q_*}(I_s,f)\,ds .
$$
第一枚切口的分母只在此前的余表中取。放开次序后按[三次时间预算 (2)](budget.md#三维纪录)对两个积分用 Cauchy，得 (5)。

最后按 (3) 上控 $W M^{5/2}$ 的第二段积分，除 $e^l$ 后至多为
$$
                   C\sqrt{p_i^{-3}C_{ji}}\,
                         \sqrt{p_i^{-1}A_{ji}M^3}.
$$
对第一段及位置平均应用 (4)–(5)，再除以 $g$，得 (2) 中所需的 $k/g^{3/4}$。交换两段给另一项。这个证明全程保留原图的真实三荷，不要求四阶磁亏损有正底。
