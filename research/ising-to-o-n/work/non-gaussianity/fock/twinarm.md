# 两次位置分在两条角臂上时没有近对损失

**研究推导，待复核。** 取[首碰的同档插值](splitnorm.md)的等幂情形，$N\ge5$，$p=9/8$，无需 W。即 $\lambda=15/8$，$R=H^{1+o(1)},\ a_R=H^{-\lambda+o(1)}$，在所用各档有 $a_l\lesssim_* l^{-\lambda}$。取原振幅上的两条共表 $i\to j$ 角臂 $P_1,P_2$，$V_1,V_2$ 为它们各自的去重真迹。积分 $\mathcal I$ 含可见轴的 $K_{ij}$，总质量 $m\lesssim_* H^{-3\lambda}$。仍称 $E$ 为边长 $O(H)$ 的格胞中远离 $i,j$ 至少 $cH$ 的预定子集，$i,j$ 距窗和相互距离也至少为 $cH$。

## 不限两次位置的距离

用[换色以后的磁腿](quadruple.md#计算窗标签) $B_k^\circ$，令
$$
 Z_d=\sum_{k\in E\cap V_d} B_k^\circ F_{ik},
 \qquad
 Q_b^\times=\mathcal I\!
        \sum_{\substack{k\in E\cap V_1\\ l\in E\cap V_2}}
                         B_k^\circ B_l^\circ F_{ik}^b .
$$
两处可恰好相同。则
$$
     \boxed{\quad
       Q_0^\times\lesssim_* H^{-21/4},\quad
       Q_5^\times\lesssim_* H^{-57/8},\quad
       \mathcal I Z_1Z_2\lesssim_* H^{-6}.
                         \quad}                                    \tag{1}
$$
从而
$$
              \mathcal I\sqrt{Z_1 Z_2}\lesssim_* H^{-31\lambda/10}
                                                                    \tag{2}
$$
恰是首碰一次矩所需的齐次幂。末式仅需对 (1) 和总质量用 Cauchy。

证明时各在所指定的臂删一次入步，[四处周序取号](relay.md#两次取样)恒可取 $i,k,j,l$ 依次为正、负、正、负。按 $x=1\vee|k-l|$ 的二进档求和。

* 零次时四根指定边都跨越 $cH$。第二平面按[两种去窗方向](relay.md#两次取样)取几何平均，给 $C_* A x^{-\lambda/2}$，其中 $A=\sqrt{a_R}$。可见边再付 $C_* H^{-\lambda}$。本档合计上界为
  $$
                      C_* H^3 x^3 A H^{-5\lambda} x^{-\lambda/2}.
  $$
* 五次时，两种输出 $H'+i-k,\ H'-5i+5k$ 的配重是 $5/6,1/6$，这里 $H'$ 表周序交替的二荷表。首项在 $k,l$ 同号，至少五条角边全跨 $cH$。次项把各处原位自配放在末尾以后，仍有五条角边，其中至多两条连接 $k,l$。因此平均至多三分之一条短边，本档上界为
  $$
            C_* H^3 x^3 A H^{-(6-1/3)\lambda}
                                      x^{-(1/3+1/2)\lambda}.
  $$

两处相同时，按臂保留两次删步和全部标号。首项在该点为五根同号外腿，次项回并两组标签以后允许至多两条短边，和上面一致。所有邻腿先按实际搭档移回再估计，第二平面若也在同点配对就只取常数。因 $3-5\lambda/6>0$，两项都在 $x\asymp H$ 收住。代入 $A=H^{-\lambda/2+o(1)}$ 得到 (1) 前两式。最后用 $2 F_{ik}F_{il}\le F_{ik}^2+F_{il}^2$，交换两臂，按 $3/5,2/5$ 插值即得末式。全程没有要求两臂步列互离。

## 大贡献只能来自其中一条臂

若 $\mathcal I(Z_1+Z_2)\ge H^{-31\lambda/10+\epsilon+o(1)}$，$\epsilon>0$，则按 $Z_1+Z_2$ 偏置以后，较小一份所占比例的均值至多 $H^{-\epsilon+o(1)}$，由 (2) 即得。这也控制了落在两臂公共点的质量，因共同项在两份中都出现。

进一步，若按[集中半径 (3)–(4)](splitnorm.md#若等幂的一次矩过大)取得有同样下界的 $F_{ik}$ 档，$\tau=H^{-a+o(1)}$，令 $Z'_d$ 表该档的两份和，$S$ 表两臂并集上的和。按 $S$ 偏置的概率记为 $\nu$。则
$$
       \boxed{\qquad
             \mathbb E_\nu\frac{\sqrt{Z'_1 Z'_2}}S
             \lesssim_* H^{-5\epsilon/2} .
              \qquad}                                             \tag{3}
$$
只在 $S>0$ 定义商。确实 $\mathcal I Z'_1Z'_2\lesssim \tau^{-3}Q_5^\times$，故左侧至多为
$$
          \frac{C\sqrt{m\tau^{-3}Q_5^\times}}{\mathcal I S}
               \lesssim_* H^{-9/16+3a/2-\epsilon}
               \lesssim_* H^{-5\epsilon/2},
$$
末步用 $a\le 3/8-\epsilon$。这说明在偏置后的同一张表和同一对角臂上，两次独立取位置，除幂小概率外，两次都只属于同一条臂。选中哪条臂可依赖整份记录。(3) 没有排除这种不均衡。
