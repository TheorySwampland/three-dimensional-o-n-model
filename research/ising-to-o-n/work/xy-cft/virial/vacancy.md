# 两端有向电流的乘积比较与两次删边的配分比

**条件定理，研究推导待复核。** 取[完整物理电流](current.md)的三维最近邻自由 XY、$\beta_\chi$ 和非零磁场全格距极限。在 $P-Q=2x-2y$ 下取单份有向物理电流，$|x-y|=R$。在两个端点各自的 $h$ 盒内读全部有向重数，$1\le h<R/10$。于右盒反向，再各自平移到零点。记联合律为 $\pi$，记[无穷远电流 (1)](current.md#真二荷向外的完整物理电流记录)在 $h$ 盒上的律为 $\sigma$。

令 $A,B$ 为所读的两组无向边。用 $Z,Z_A,Z_B,Z_{AB}$ 分别记原图、只删 $A$、只删 $B$、删两者的配分。固定几何先取自由盒穷竭，用配分之比。置
$$
         D=\frac{Z Z_{AB}}{Z_A Z_B}\ge1,\qquad a=\log(R/h).
$$
则
$$
     \boxed{\qquad
       \|\pi-\sigma\otimes\sigma\|_{\rm TV}
                          \lesssim a^{-1/2}+\sqrt{\log D}.
           \qquad}                                                  \tag{1}
$$
若另加[标准柱曲率界](../../os/vector/twist.md)，右边可只取 $C a^{-1/2}$。只用磁场全格距极限时，对任意 $\delta>0$，也可在
$$
                    h\le R^{D_2/2-\delta}
$$
下只取 $C_\delta a^{-1/2}$，其中 $D_2$ 是[真二荷维数](../pole/harmonic.md#结论)。记录可作联合处理，不只允许乘积形式的测试。

## 先删两组边

写 $X,Y$ 为两张有向重数表，$Y$ 已经换向。用[局部展开](current.md#先固定全部有向重数)的记号 $w_X,w_Y$，$P_X=P-\partial X$，$Q_Y=Q-\partial Y$。同时读两份时的权是 $w_{XY}=D w_X w_Y$。令 $C_A,C_B,C_{AB}$ 为各自删边图上的归一磁矩，$M=K(x-y)$。则
$$
                 M\pi(X,Y)=w_{XY} C_{AB}(P_X-Q_Y).
$$
对每个 $X,Y$ 在删去 $A,B$ 的图上取[定向内积](../pole/gram.md#有限图内积)，再以 $w_{XY}$ 作直和。记
$$
       e=N_{P_X-Q_Y},\qquad V_s=L_s^{-1}
                       \operatorname{av}_{z\sim\pi_s}N_{P_X+Q_Y-4z}.
$$
$s$ 取 $0.95a\le\log(s/h)\le0.96a$ 的全部二幂。$\pi_s$ 为距 $x$ 量级 $s$ 的[真终点窗](barycenter.md)，$L_s=\operatorname{av}_z K(x-z)$。以下设 $a$ 足够大，$D\le2$。

对任意联合事件 $E$，有 $(\mathbf1_E e,e)=M\pi(E)$，且
$$
       (\mathbf1_E e,V_s)=L_s^{-1}\operatorname{av}_z
                     \sum_{(X,Y)\in E} w_{XY}
                  C_{AB}(P_X-2z) C_{AB}(Q_Y-2z).                  \tag{2}
$$

两个因子分别增边至 $C_A,C_B$，每个 $z$ 上得到两份独立的真终点电流律，系数为 $D K(x-z)K(y-z)/L_s$。若暂不增边，对所有 $X,Y$ 求和则由
$$
     \sum_X w_X C_{AB}(P_X-2z)=D^{-1} C_B(P-2z)
$$
及交换 $A,B$ 的同一式，得到
$$
                (e,V_s)=\frac1{D L_s}\operatorname{av}_z
                             C_B(P-2z) C_A(Q-2z).                   \tag{3}
$$
两次删边只在 (2) 的因子间分开时产生这个配分比。

[两端的根闭迹小孔估计](decouple.md#单独恢复前缀)仍适用。事实上 $C_B(P-2z)$ 的损失只计根闭迹从 $x$ 出发在 $z$ 有时间标记且触及 $y+Q_h$，$C_A(Q-2z)$ 的损失反向同理。由于 $b_s/b_R\lesssim(R/s)^2$，
$$
        M(1-C/a)/D\le (e,V_s)\le M(1+C/a)D .
$$
因此 (2) 中增边的总损失至多 $CM(a^{-1}+\log D)$。用[单端的完整读取](current.md)，增边后再除 $M$ 所得的测度与 $\sigma\otimes\sigma$ 相差 $O(a^{-1/2}+\log D)$。

最后
$$
 (V_s,V_t)
       \le(L_s L_t)^{-1}\operatorname{av}_{z,w}
                  K(z-w)C(P+Q-2z-2w) .
$$
这里 $C_{AB}(2z-2w)$ 可以直接增边。另一因子 $C_{AB}(P_X+Q_Y-2z-2w)$ 以 $w_{XY}$ 将两张表都按正号恢复。右端已是[真中介混合](root.md#保留外端的额外二荷因子)里同一上界。取上述各 $V_s$ 的等权平均 $V$，得
$$
       \|V\|^2\le M(1+C/a),\qquad
       \|e-V\|^2\lesssim M(a^{-1}+\log D).
$$
对 $(\mathbf1_E e,e-V)$ 用 Cauchy 并代回 (2)，得到 (1)。

## 只用磁全列时的删边价格

实际有
$$
                      0\le\log D\lesssim h^4 b_R^2 .              \tag{4}
$$
下界来自各组耦合的交叉偏导非负，即余弦的 Ginibre 不等式。由同一个不等式，删边集扩大时 $\log D$ 不减。可将两组分别增至所有接触本组 $h$ 盒的边。这时一旦切开跨出盒的边，内部配分就与另一组删边无关，于是扩大后的 $\log D$ 恰等于两组**仅保留跨出盒的边**时的值。此时两组大小分别为 $O(h^2)$。

对两组各自的一条边 $u v,\,z w$，在任意插值图 $J$ 上有
$$
    0\le \operatorname{Cov}_J(s_u\cdot s_v,s_z\cdot s_w)
            \le \tfrac12 C_J(u+v-z-w)\lesssim b_R^2 .
$$
中间式见[普通桥的删路公式 (2)](../pressure/mass.md#在原测度保留一条配对)，只用有限图上非负的普通二点损失。末项增边至全格，再将两处相邻标签分别并到一点，用[有限荷换位](../../embedding/energy.md#有界电荷的局部换位)和二荷的固定倍率比较。沿两组边各积分一次即得 (4)。$b_R=R^{-D_2+o(1)}$，故有陈述中的幂宽度。

若有标准柱曲率界，改用[分离删边 (2)](../smoothing/pair.md#反向比较的方向)。具体地把 $D$ 写成在 $G\setminus A$ 与 $G\setminus(A\cup B)$ 上分别对加回 $A$ 的 Boltzmann 因子取均值之比。该因子非负，仅读 $x$ 盒；对 $B$ 用[小盒删边 (2)](../smoothing/strip.md#接线后删去远处小盒)得 $\log D\lesssim (h/R)^{1+\eta}$，其中 $\eta>0$。于是 (1) 只保留 $C a^{-1/2}$ 即可。
