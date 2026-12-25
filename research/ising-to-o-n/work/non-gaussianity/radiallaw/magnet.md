# 用高斯均值配平一般矩阵势

**研究推导，待复核。** 沿用[共纵轴的矩阵势公式](matrix.md)的假设、单位和记号。固定有限 $N\ge3$。直接桥的测度为 $d\nu=2d\mu_{ww}/h$，$L$ 为其定标占用，$\widehat\nu$ 再取余图重抽；$D_T^q$ 及 $\mathbf Y$ 为余图真张量和磁场。沿桥从起点到末点按从左至右的正号取矩阵乘积 $U(T)$。$C$ 为实对称无迹常矩阵，$T$ 为光滑紧支实对称无迹矩阵势，$C:U=\operatorname{tr}(C^{\mathsf T}U)$。

## 结论

在固定阶矩聚点中，
$$
 \boxed{\quad
    \int C:U(T)\ e^{D_T^q+\mathbf Y(\mathbf F)}\,d\widehat\nu
                    =A_C(T)\mathcal Z(T,\mathbf F) .
       \quad}                                                       \tag{1}
$$
左边按 $C:(U(T)-I)$ 读，故只须在至少一枚时间权下取极限。$\mathcal Z$ 为真空高斯的 Wick 张量及磁源的指数，$A_C(T)$ 是[矩阵式 (1)](matrix.md#矩阵势公式)的无磁系数。此式尚未把直接桥的时间与余图真张量分开。

对两条接入臂，任意 $N\ge3$ 都有[两份时空占用的联合式](matrix.md#结论)。特别在两条臂均有时间时，它们按从各实际终端出发的两条独立无限布朗运动读出**联合次序**。

## 直接项至多二次

在[矩阵式 (1)](matrix.md#矩阵势公式)的左边先沿两根外腿展开。除去直接项，其余各项必先开到两枚磁源。扣除余图真空因子后，这些项在磁源上恰为二次式。具体写 $\mathbf F=\sum_i u_i f_i$，$u_i$ 为常向量，$f_i$ 为标量窗，记
$$
        P(T,\mathbf F)=
           \sum_{i,j}\int u_i^{\mathsf T} U_1(T)^{\mathsf T} C U_2(T) u_j
                              \,d\pi_{f_i f_j}.
$$
两枚有编号磁端的接法抵消二次阶乘。此处用[接入余图取等](higher.md#结论)与其磁矩的集中，可同时保留任意固定数目的路径标记。按[联合占用参考律](jointtime.md#结论)所得的 $P^0$ 正是矩阵式的两个磁源项之和。因此
$$
   \frac{\int C:U(T)e^{D_T^q+\mathbf Y(\mathbf F)}\,d\widehat\nu}
           {\mathcal Z(T,\mathbf F)}
            =A_C(T)+P^0(T,\mathbf F)-P(T,\mathbf F).                 \tag{2}
$$
本段没有假设两臂的时空占用已经联合识别。

此式先按各固定系数使用，再可在矩聚点中对支撑固定、强度足够小的 $T$ 及任意固定实磁源直接使用。事实上取固定非负大窗 $v$ 覆盖各张量势，则 $L(v)d\widehat\nu$ 下 $L(v)$ 和每一给定方向的余图张量均有局部小指数，见[共用单位](joint.md#结论)、[带时间的指数](remote.md#直接远桥上有标记的指数)，分解各矩阵势再用 Hölder 即可。磁场有[高斯律](finite.md#结论)。矩阵乘积的 $k$ 次项范数至多 $L(\|T\|)^k/k!$，零阶被 $C$ 消掉。接入式的时钟有同样的小指数。因而上述级数可绝对求和，关于任意一条磁源直线都给整函数。

## 配平高斯指数

取一组正交实轴对 $(a_j,b_j)$，令
$$
               R_j=a_j a_j^{\mathsf T}-b_j b_j^{\mathsf T}
$$
张成全部实对称无迹矩阵。每对轴只要求这两根相互正交。写 $T=t T_0$，$t>0$ 小，$T_0=\sum_j u_j R_j$。设有 $m$ 份，取非负光滑紧支大窗 $v$ 使
$$
               v\ge 1_{\operatorname{supp}T_0}
                              +\|T_0\|+m\max_j|u_j| .
$$
将 $T$ 写成 $2m$ 项的算术平均，依次为
$$
            T_{j,+}=t(v+m u_j)R_j,\qquad
            T_{j,-}=t(v-m u_j)(-R_j).
$$
简写为 $T_l=v_l R_l'$。每一 $v_l\ge\|T\|$，且 $R_l'$ 仍是两根实轴的投影之差。沿每一条路径有
$$
    |C:U(T)|\le C_0(e^{L(\|T\|)}-1)
                    \le 2C_0\left(\prod_l\sinh L(v_l)\right)^{1/(2m)} .
$$
这可在矩聚点直接使用。更精确地，在 $L(v)d\widehat\nu$ 下将各项除去 $L(v)$，按有序积分取极限。当该时长为零时，可对第一次时间的位置另保留归一化的概率测度 $v\,dL/L(v)$。余下的所有高次项在除去一次时长后均为零，故逐路不等式仍成立。

现在令
$$
       H=(I-\alpha G T)^{-1}G\mathbf F,\qquad
       \mathbf F_l=\mathbf F+\alpha(T-T_l)H .
$$
在包含所有支撑的固定盒上，牛顿卷积行和有界，$t$ 小时逆算子可由收敛级数定义。$H$ 光滑，由牛顿方程及内点正则性逐次得到，或在光滑势下逐次求导。于是 $\mathbf F_l$ 仍为光滑紧支，且
$$
            \overline{\mathbf F_l}=\mathbf F,\qquad
               (I-\alpha G T_l)^{-1}G\mathbf F_l=H,
$$
其中上横线表算术平均。高斯积分或按开放链作 Wick 展开给
$$
          \frac{\mathcal Z(T_l,\mathbf F_l)}{\mathcal Z(T_l,0)}
                    =\exp\bigg(\frac12\int \mathbf F_l\cdot H\bigg) .
$$
因此这些磁源相对因子的几何平均**等于** $\mathcal Z(T,\mathbf F)/\mathcal Z(T,0)$。

按 Hölder，(2) 左边的绝对值至多为
$$
 \frac{2C_0}{\mathcal Z(T,\mathbf F)}
      \prod_l
       \left(\int \sinh L(v_l)
                         e^{D_{T_l}^q+\mathbf Y(\mathbf F_l)}
                                      d\widehat\nu\right)^{1/(2m)} .
$$
每一项都是[对角两色的直接桥式 (4)](jointtime.md#直接桥的余图磁窗)，因为将两色换到任一对正交实轴时真空及桥后的余图都旋转不变。故上界是只依赖于所取势与 $C$ 的常数，与实磁源无关。沿任意实磁源直线令强度趋于无穷，(2) 强迫 $P=P^0$，同时给出 (1)。再取 $t$ 的各阶即得所有原始系数。配平 $\mathbf F_l$ 是此处要点，直接在各项使用同一个磁源通常会留下增长的二次指数。

## 拼接两臂

将 $P=P^0$ 在磁窗上极化，利用两根外腿对称。取 $T=\operatorname{diag}(S,-\operatorname{tr}S,0)$，$C=\operatorname{diag}(I_2,-2,0)$ 并仅用第一块的两枚磁源，得到任意二阶对称势的式子
$$
         \int U_1(S)^{\mathsf T}U_2(S)\,d\pi_{pq}
           =\int U_1(S)^{\mathsf T}U_2(S)\,d\pi_{pq}^{\rm ref}.       \tag{3}
$$
由[单臂次序及两份占用](matrix.md#结论)可扣除恰有一臂为空的两格。余下两条臂均有时间，左边的转置表示从第一内端反读到外端，再沿第二条回到第二内端。于是 (3) 正是[拼接矩阵识别](../positive/order.md#一条路径和两条路径的拼接)所需的全部输入，参考质量 $c$，可保留两内端位置。若 $c=0$ 则无须这一步。

如所引证明，对拼接的时空占用先用常数衰减和两枚切口得到连续代表，再用二阶矩阵在无三重交的闭集上识别分段。参考侧两段独立，接缝在无穷远，两端实际内点均可保留，故全部条件相同。拼接极限只有一个时刻在无穷远，两段各自的空间占用又由已知联合律具有无界支撑，故接缝只能是该唯一时刻。这样得到所有 $N\ge3$ 的两臂联合式。
