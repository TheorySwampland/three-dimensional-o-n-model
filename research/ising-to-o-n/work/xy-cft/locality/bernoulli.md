# 从稀疏子表的正乘积界到整张表的相对熵下界

**研究推导，待复核。** 以下用独立稀疏抽取构造似然测试。关键是只在抽出的子表上要求小行和，且把抽样条件化造成的损失压到整张表的平方行和。可用于一阶共形响应的熵检测。

## 结论

在两种律 $\mu,\nu$ 下读 $N$ 个非负变量 $F_i$。设 $G$ 为非负对称矩阵，对角为零，
$$
      R=\max_i\sum_j G_{ij},\qquad L=\max_i\sum_j G_{ij}^2 .
$$
固定常数 $C,\delta>0$，要求
$$
   E_\nu F_i=1,\qquad E_\mu F_i^2\le C,\qquad
          |\operatorname{Cov}_\mu(F_i,F_j)|\le C G_{ij}^2\quad(i\ne j).
$$
称 $I$ 合格若 $G_{I,I}$ 每行和至多 $\delta$。只对合格集要求
$$
                E_\nu\prod_{i\in I}F_i
                       \le\exp\left(C\sum_{i,j\in I}G_{ij}^2\right).
                                                                    \tag{1}
$$
则存在仅依赖 $C,\delta$ 的 $c,C'>0$，对 $0<p\le c/(1+R)$，
$$
  \boxed{\quad
     D(\mu\Vert\nu)\ \ge\
             p\sum_i(E_\mu F_i-1)-C'Np^2(1+L).
         \quad}                                                     \tag{2}
$$
熵可只取 $F$ 表的边缘。若 $E_\mu F_i$ 一致大于一，首项以行和的一次倒数计。即使各差趋零，仍只须差值大过 $p(1+L)$。

## 截断和重抽

令 $I$ 按各址概率 $p$ 独立取样。记 $B(I)=C\sum_{i,j\in I}G_{ij}^2$，
$$
       H_i=\min(F_i,1/(2p)),\qquad
       U=E_I\bigg[\mathbf1_{I\text{ 合格}}e^{-B(I)}
                                      \prod_{i\in I}H_i\bigg].
$$
由 (1)，$E_\nu U\le1$；空集项给 $U>0$。故 $D(\mu\Vert\nu)\ge E_\mu\log U$。对给定表把抽样概率换成
$$
        t_i=\frac{pH_i}{1-p+pH_i},\qquad
        t_i\le1/2,\quad t_i\le2pF_i
$$
其中取 $p\le1/2$。用 $P_t,E_t$ 表这个乘积律。恰有
$$
       U=\prod_i(1-p+pH_i)\ E_t[\mathbf1_{I\text{ 合格}}e^{-B(I)}].
$$
第一项的对数取均值至少为
$p\sum_i(E_\mu F_i-1)-C_1 Np^2$，由 $E_\mu(F_i-H_i)\le2p E_\mu F_i^2$ 和 $\log(1+x)\ge x-C_2x^2$ 于 $x\ge-1/2$。

后面两个因子均随 $I$ 递减，故正关联，可以逐坐标条件化并用一元同向单调函数协方差非负证明。由 Jensen，
$$
      -E_\mu\log E_t[e^{-B(I)}]\le E_\mu E_t B(I)
                  \le C_3 p^2\sum_{i,j} G_{ij}^2 .
$$
合格也是逐址递减事件的交。再用乘积律的正关联及 $t_i\le1/2$，
$$
   -\log P_t(I\text{ 合格})
           \le 2\sum_i t_i\ P_t\!\left(\sum_{j\in I}G_{ij}>\delta\right).
                                                                    \tag{3}
$$
这里 $G_{ii}=0$，所以第 $i$ 点是否选中与该行和独立。

## 随机行和的两次估计

先给定报告，$t$ 下的第 $i$ 行和方差至多 $\sum_j t_j G_{ij}^2$，均值至多
$M_i=2p\sum_j G_{ij}F_j$。故 (3) 的每项去掉常数后至多
$$
          t_i\mathbf1_{M_i>\delta/2}
                        +4\delta^{-2}t_i\sum_j t_j G_{ij}^2.
$$
第二项在 $\mu$ 下期望至多 $C_4 p^2 L$。选 $c$ 充分小使 $E_\mu M_i\le\delta/4$。由协方差矩阵的绝对行和至多 $C(1+L)$，
$$
            \operatorname{Var}_\mu M_i\le C_5 p^2 L(1+L).
$$
故第一项的期望用 Cauchy 至多 $C_6 p^2(1+L)$。求和即得 (2)。这个估计没有在一次抽样的全图上使用有界最大行和，也不要求试验变量有一致上界。

## 条件独立的单比特读数

若 $F_i$ 是原量 $V_i\ge0$ 的局部无偏报告，各报告给定原资料后独立，则无重复指标的乘积期望与不同指标的协方差都不变。只须再有 $E_\mu F_i^2\le C$。例如给各址一枚公开独立门槛 $Z_i$，密度为 $(1+z)^{-2}\mathbf1_{z>0}$，只回答一位 $\mathbf1_{V_i>Z_i}$。取
$$
                      F_i=(1+Z_i)^2\mathbf1_{V_i>Z_i}.
$$
则 $E[F_i\mid V_i]=V_i$，$E[F_i^2\mid V_i]\le C(V_i+V_i^3)$。有三阶矩时因此可对公开门槛和各一位回答的联合律应用 (2)。门槛的律在两端相同，故同一下界适用于给定门槛后的相对熵平均。
