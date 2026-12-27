# 两根任意弱腿的全分量高矩，另保留一枚直连切口

**研究推导，待复核。** 在[真面入口的有效图](gatehouse.md#结论)，任意固定 $N\ge3$、$3/2<\rho<3$、$B_s\lesssim b_s$。不需 W 及严格向外幂。本页以直连一访与双臂质量之和计费。用[双臂](../harmonic/companions.md#单位及结论)的单位，在同一份合格报告的当前图 $q$ 上给任意非负弱端 $U,P$，写
$$
 \begin{gathered}
   g=g_s,\quad b=b_s,\quad c=b/g,\quad F=\mathbf1_D/(s^3\sqrt g),
      \qquad L_E=T_E/(s^3 b),\qquad L=L_D,\\
   \mu=\mu^q_{U,P},\qquad
   \Pi=(U\to F,P\to F),\qquad
   \Xi=(U\to P,F\to F),\\
   A=\int L\,d\mu,\qquad M=\|\Pi\|=\tfrac12 C_q(U+P-F-F).
 \end{gathered}
$$
$D$ 是边长 $s$ 的固定格胞。括号内是两条指定普通桥共用格点时间，均未归一。对 $\Pi$ 记 $H_E=L_E^1+L_E^2,\ H=H_D$；对 $\Xi$ 记直连路时间为 $L$，另一条为 $L'_E,\ L'=L'_D$。

## 结论

任给 $p\ge1$ 及 $0<\sigma<(3-\rho)/3$。对任意 $E\subset D$，令 $\lambda=|E|/s^3$。在[同一入口例外约定](gatehouse.md#结论)下，
$$
 \boxed{\begin{aligned}
   \int L_E^p\,d\mu+\int H_E^p\,d\Pi+\int L (L'_E)^p\,d\Xi
               &\lesssim_{p,\sigma}\lambda^{p\sigma}(M+A)
                                      &&(p\text{ 充分大}),\\
    \int L^p\,d\mu+\int H^p\,d\Pi+\int L(1+(L')^p)\,d\Xi
               &\lesssim_p M+A       &&(p\ge1),\\
   \tfrac12 C_q(U+P-F-F\mathbf1_E)
               &\lesssim_\sigma A+\lambda^\sigma(M+A).
 \end{aligned}}                                                       \tag{1}
$$
第一行的充分大下限允许依赖 $\sigma$，$p$ 取实数。全程不付直连总质量和两个单臂二点的乘积。对 $E$ 的选择在读这批新桥以前作出。与[低阶实场法](../harmonic/pricefield.md#直连桥作旧路)相比，这里把额外普通桥的一访留在待吸收量里，并把它的高矩纳入同一分格。

## 待吸收量

记 $D_-=\sum_i \mathbf1_D(i)\bar z_i^2/(s^3 b)$，$z$ 始终含图上实际半径。置
$$
    Z=M+A+\int H^2\,d\Pi+\int L L'\,d\Xi .
$$
先有
$$
             \int L\,d\Xi\lesssim A+\int H\,d\Pi\lesssim Z .          \tag{2}
$$
确实在 $B=z_U z_P\bar z_i^2$ 用[附加普通边 (1)](deduct.md#指定一条额外的普通边)，乘 $\mathbf1_D(i)/(s^3b)$ 求和。读完 $B$ 的链与直接桥在 $i$ 的切口只差倍数二。[按正 $F$ 的伙伴分类](../rise/price.md#一枚共同负腿)给
$$
     \langle z_U z_P D_- z_F\bar z_F\rangle_q
                        = 2\int L\,d\Xi+2\int H\,d\Pi .
$$
取 $\epsilon=1/2$ 吸收第一项，用 $V_q(F,F)\lesssim1$ 即得。将 $D$ 换成 $E$ 只限制切口而保留 $F$，(2) 第一不等式仍逐位置成立。

对于 $a=0,1,2$，$0\le l\le3$ 且 $2a+l\ge2$，有
$$
         \langle z_U z_P D_-^a \bar z_F^{\,l} z_F^{\,2a+l-2}\rangle_q
                                \lesssim Z .                       \tag{3}
$$
照[一次取出整张低阶表](../harmonic/companions.md#一次取出整张低阶表)，用
$$
      P_j(t)=\left\langle B_j
                  \exp\{D_-+t(z_F+\bar z_F)\}\right\rangle_q,
        \qquad B_0=1,\ B_2=z_U z_P .
$$
[一侧二次热源交错](../overlap/heat.md#保留稳定性与两种符号)适用全分量，且 $P_0(0)=1,\ [t^2]P_0=V_q(F,F)+\int L\,d\mu^q_{F,F}\lesssim1$，由[有效图 (1)](gatehouse.md#结论)。插入 $z_U,z_P$，中间为奇式有一原点根，故 $P_2$ 按 $t^2$ 只多一枚异常根。每个固定次系数至多 $C(P_2(0)+[t^2]P_2)$。常数项为 $2A$，按[两次切口的恒等式 (4)](../harmonic/companions.md#一次取出整张低阶表)，
$$
 [t^2]P_2=M+2\int L\,d\Xi+2\int H\,d\Pi
                     +2\int L L'\,d\Xi+4\int L^1 L^2\,d\Pi .
$$
右端由 (2) 至多 $C Z$。各项系数非负，故得 (3)。

## 所有普通负窗选成同一个

按固定大整数 $J$ 分格，$B\subset D$ 是一座边长 $d=s/J^j$ 的子胞，记 $r=s/d$。有 $k$ 个标记 $x_i$ 在 $B$，允许另有一枚标记 $y$ 在整个 $D$，记总数为 $n=k$ 或 $k+1$。要求所有标记互距至少 $d/J$。$n$ 为奇数。对所有标记合写 $x_i$，令 $I_i=\delta_{x_i}/\sqrt g$，取 $|I|=(n+1)/2$ 枚正标记，
$$
   S=2\sum_{i\in I} I_i-2\sum_{i\notin I} I_i,\qquad
                  P_e=S-U-P+e(F-F),\qquad e=0,1 .
$$
正负相同的窗仍是实际两根腿。对 $E$ 中的 $k$ 个胞内标记及额外标记求和，有
$$
  \frac{\sum^* C_q(P_e)}{d^{3k}s^{3(n-k)}}
       \lesssim_{k,J} r^{30}(c r^\rho)^n Z\,
                             \min(1,\lambda r^3)^{k-4},
              \qquad k\ge5.                                        \tag{4}
$$

无额外标记时 $Y=\mathbf1_B/(d^3\sqrt{a_d})$；有额外标记时再加一个相同单位的 $d$ 盒指示，盒子在 $D$ 内且含 $y$。在每处正标记都用这**同一窗**作伙伴。写 $R_d=\sqrt{a_d/g}$，由[普通分母](gatehouse.md#同时取每个子胞的模板)
$$
        C_q\left(\sum_{i\in I}(I_i-Y)\right)\gtrsim_{k,J}R_d^{|I|},
                  \qquad V_q(I_i,Y)\lesssim R_d .
$$
确实每处仍可留朝所属盒内部的小八分体，交叉点有 $d/J$ 间隙；普通配对的上界由[磁行](entrance.md#结论)和盒和。$R_d\gtrsim1$。

按[同时交换两根弱腿](../rise/tandem.md#同时交换两根弱腿)，与该普通表交换，冻结各 $i\in I$ 一枚正腿，移出 $-U,-P$，用[固定次数的共同交换 (1)](../../xy-cft/endpoint/groups.md#共同交换)。第二表同时收到 $A_0\subset I$ 中各点另一枚正真腿和 $e'\le e$ 枚正 $F$，并送回 $r'=2-|A_0|-e'\ge0$ 枚负 $Y$。两张输出为
$$
 \begin{aligned}
  & S-\sum_{i\in A_0}I_i+(e-e')F-eF-r'Y ,\\
  & 2\sum_{i\in A_0}I_i+\sum_{i\in I\setminus A_0}I_i
                                  +e'F-U-P-(|I|-r')Y .
 \end{aligned}
$$
在第二张对 $I\setminus A_0$ 的单枚正腿用[共同负窗 (2)](deduct.md#有共同负窗时抽出一枚普通正腿)，直到只留至多两枚，记为 $A_1$。每次付 $C_k R_d$，由分母消去。$A_0$ 的两枚真腿始终放在固定部分，不抽取。余下各张表的 $Y$ 共至多六枚，按 $Y\le C r^3 F$ 放大，付 $C r^{18}$。此后 $Y$ 不再依赖 $y$。

第一表由[逐布局角词 (1)](clearance.md#位置和单位)及[原图界 (2)](dualcell.md#结论)，对每个双荷支付 $C B_d/g\lesssim c r^\rho$，对每枚真单腿支付 $C R_d\lesssim r^{\rho/2}$，故至多 $C c^{n-|A_0|}r^{\rho n}$。第二表仅依赖 $A_0\cup A_1$ 至多四个位置，把它们各自放大到全盒平均，至多付 $r^{12}$。其余 $k$ 枚内标记中至少 $k-4$ 枚可各取一次小集折扣。$A_0$ 每处的平均给 $c\bar D_-$，$A_1$ 每处给 $z_F$，即 (3) 的共轭，$a=|A_0|,\ l=|A_1|+e'$。这就证明 (4)，不指定所剥去的真配法。

## 分离额外切口

设 $U_j$ 分别为如下三个量对所有第 $j$ 层子胞 $B$ 的和：
$$
      \int L_{E\cap B}^k\,d\mu,\qquad
      \int (H_{E\cap B})^k\,d\Pi,\qquad
      \int L(L'_{E\cap B})^k\,d\Xi .
$$
前两式取 $k$ 奇，末式取 $k$ 偶。第二式可先换成逐臂幂之和，两者只差固定倍数。在末式先按实际时间在直连桥上取出一枚全盒切口 $y$，保留此位置。现在于所测路径的 $E\cap B$ 时段独立取 $k$ 枚标记。除彼此互距至少 $d/J$ 外，末式还要求每一枚都离 $y$ 至少 $d/J$。若分离事件的条件概率小于一半，近点对或靠近固定 $y$ 的并集给一子胞有固定比例时间，故付 $C_k U_{j+1}$，常数与 $J$ 无关。此步保留原有直连切口，所以无需对它与新标记重合时的奇性作估计。

否则只付两倍分离部分。按[交替号切口](../twoplane/weak.md#分格自洽)，前两式用 (4) 的 $n=k$ 和 $e=0,1$。末式取 $n=k+1,\ e=1$，因直连切口是正二荷，另一桥有偶数枚切口，正负二荷等多，两个 $F$ 端取一正一负。每个指定配法只在原始联合测度上切开，放宽为相应的完整非负磁矩。于是
$$
      U_j\le C_k U_{j+1}
        + C_{k,J} r^{33+\rho-k(3-\rho)} Z\,
                               \min(1,\lambda r^3)^{k-4}.
$$
这里恢复 $g^n$，除以 $(s^3 b)^n$，用位置数 $d^{3k}s^{3(n-k)}$，再乘 $r^3$ 个子胞。

取 $k$ 充分大，使 $k-4\ge\sigma k$ 且 $33+\rho-k(3-\rho-3\sigma)<-1$，再取 $J>C_k+1$。底层传回至多 $C s^4 Z/(s^3b)^k$，确实每个小胞的原始时间有固定上界，测度单位分别用 $\int L\,d\mu=A$ 保留一次时间，或用 $M$、(2)。用 $\lambda\ge s^{-3}$ 及 $s^3 b\gtrsim s^{3-\rho}$ 吸收。逐层求和得到三个 $U_0\lesssim \lambda^{\sigma k} Z$。

最后在 $E=D$ 时先对 $\Pi$ 由零次插至二次，使 $\int H^2\,d\Pi\le\epsilon Z+C_\epsilon M$。再由 (2) 第一式及 Cauchy，$\int L\,d\Xi\le C(A+\sqrt{MZ})$，它也至多为 $\epsilon Z+C_\epsilon(M+A)$。在 $L\,d\Xi$ 下由零次插到一次，故 $\int L L'\,d\Xi\le\epsilon Z+C_\epsilon(M+A)$，先选取足够小的零次系数即可。吸收得 $Z\lesssim M+A$。各自相同奇偶的充分大整数之间插值给第一行。直连桥由一次、其余由零次插值给第二行。

## 终点边缘

取[共同负腿的交换](../rise/price.md#一枚共同负腿)，$C_q(2F-2i)\gtrsim b$ 由[一次时间的正底](gatehouse.md#一次时间的正底)。在其第一项按正 $F$ 的伙伴分类后，涉及指定普通边的地方改用 (2) 的逐位置形式，即有
$$
  \tfrac12 C_q(U+P-F-F\mathbf1_E)
        \lesssim \int L_E\,d\mu+\int H_E\,d\Pi .
$$
对后一项从大阶用 Hölder 和第一行降到一次，得到 (1) 末行。本页尚未将 $M+A$ 换成单独的 $A$。
