# 分离小片仍读不到传过整圈的同一份振幅

**研究推导，待复核。** 取[任意分离小片](portspace.md)的 $N=3,4$、偶周期磁化率端点及 $1<\rho<3/2$ 纪录。即便不假定 W，整圈的实际次数表也传递一份不消失的振幅。它在全部固定半径、相隔固定比例的小片联合读数的线性包上，投影却趋于零。这说明去掉这些读数以后，剩余项仍须允许[原判据](appell.md#所需的估计)所给的整份一阶尺度。

## 结论

用根盒 $C$ 和全部穿过扩大盒的实色次数 $M$。置 $n=\# C$，$b=b_R$，$W=\sqrt n\,b$，取
$$
                 U=\frac{1}{n b}\sum_{i\in C}q_i .
$$
在扩大盒外另取一座边长 $R$ 的格盒 $B$，离全部内点及割边的距离都与 $R$ 可比，可沿第一轴移开一大固定倍数 $R$。置
$$
       V=\frac{1}{\# B\,b}\sum_{i\in B}q_i,\qquad
       F=\mathbb E[V\mid M],\qquad H=(\mathbb E[q_i\mid M])_{i\in C}.
$$
以上按次数及平方表的真实联合概率计算。则
$$
 \boxed{\begin{gathered}
        \sup_R(\|U\|_p+\|V\|_p+\|F\|_p)<\infty
                         \qquad (p<\infty\text{ 固定}),\\
        \mathbb E[UF]\ge c,\qquad
                  \|\Pi_{L,\eta}F\|_2+\|\Pi_{L,\eta}U\|_2\to0
                         \qquad (L,\eta\text{ 固定}),\\
        \liminf_R W^{-1}\mathbb E
                     |H-\Pi_{L,\eta}H|_{\ell^2(C)}>0 .
 \end{gathered}}                                                    \tag{1}
$$
同一份 $F$ 适用于所有固定的 $L,\eta$。每一份 $F$ 的二阶范数有正下界，且与内盒整体振幅保持固定正相关。

## 推导

$U$ 的矩由[跨因子收缩 (4)](appell.md#一份跨因子收缩)取各份一阶并与范数一的常向量相配得到。$V$ 用[二荷盒矩](../../large-charge/tensorhardy.md#结论)和 $2\rho<3$，$F$ 再用条件 Jensen。内外任取 $i\in C,\ j\in B$，由[同点两团下界](../onset/pin.md#结论)有
$\langle z_i^2\bar z_j^2\rangle\gtrsim b^2$，所用纪录也满足该页任取 $3/2<\rho'<3$ 的合格条件。按旋转，$\mathbb E[q_iq_j]$ 是这一二荷值的固定正常数倍。因[实色端口](../plateau/port.md#局域表示)给内外平方表条件独立，
$$
                         \mathbb E[UF]=\mathbb E[UV]\ge c .
$$

对 $U$，用[分离小片的上界 (1)](portspace.md#结论)保留 $R b$ 因子，配常向量即得 $\|\Pi_{L,\eta} U\|_2\lesssim_{L,\eta} R b$。对 $F$，投影与 $V$ 相同。[按片数付费](portgap.md#按片数付费)及[重置差分](portspace.md#任意重置值的差分)原样适用。具体只需把[分离实色估计 (2)](portgap.md#再带整个内盒)中的内表 $A$ 换成 $V$，删去 $W_j^k$。用到的只有 $V$ 的固定阶矩和各片都能分别以正比例空带与 $B$ 分开，两者均已满足。仍得 $\|\Pi_{L,\eta}F\|_2\lesssim_{L,\eta} R b$。按[二荷红外消失](../summable/charge.md#结论)，这两份投影都趋零。

最后 $\|\mathbb E[U\mid M]\|_2$ 由与 $F$ 的内积有正下界，其四阶矩有上界，故一次范数也有正下界。减去 $\Pi_{L,\eta}U$ 后仍然成立。将 $H-\Pi_{L,\eta}H$ 与单位常向量相配再除以 $W$，得到的恰是这份标量差。于是得到 (1) 的末式。特别不能把本页的下界用作超过 $W$ 的证据，也不能仅靠有限批局部读数的稠密性去掉分离假设。
