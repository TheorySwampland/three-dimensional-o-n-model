# 相邻两处的混色旋转核只付根点的振幅响应

**研究推导，待复核。** 取[最近邻比较](twinlocal.md)的有限图，两块 $A,B$ 的维数 $d,e$ 各为一或二。写 $r_i=|s_{i,A}|^2,\ q_i=r_i-d/N$，用不含 $\sqrt2$ 的实色。设
$$
    A_{ij}=s_{i,A}\cdot s_{j,A},\qquad
    B_{ij}=s_{i,B}\cdot s_{j,B},\qquad T_{ij}=A_{ij}B_{ij}.
$$
$T$ 与[径向散度](../reconnect/divergence.md#可在报告前计算的矩阵)的 $B^0$ 只差固定因子。设 $F=dX_f^2,\ G=-eY_f^2$，$f$ 为任意非负磁窗，$X,Y$ 各在一块内。$P$ 可取其中任一。以下不对两位置以外的后验场强加上界。

## 有号比较

允许对一份原样本乘逐点正因子 $\exp(\phi_i(r_i))$，$\phi_i$ 光滑。也允许对两份原样本乘 $\exp(\phi_i(r_i+r_i'))$，此时要求 $\phi_i$ 凹，仍记所得概率为 $\pi$。记
$$
      L_i=\sup |\phi_i'|+\sup|\phi_i''|,
      \qquad D_{ij}=(1-r_i)A_{ij}-r_i B_{ij}+2r_i .
$$
导数区间按单本或双本取 $[0,1]$ 或 $[0,2]$。有
$$
   \boxed{\begin{aligned}
       \sum_{j\sim i} J_{ij}
             |\operatorname{Cov}_\pi(P,T_{ij})|
            &\le C\sum_{j\sim i}J_{ij}\operatorname{Cov}_\pi(P,D_{ij})
                 \le C'(1+L_i)\operatorname{Cov}_\pi(P,q_i),\\
       \sum_{j\sim i}J_{ij}
                 |\mathbb E_\pi P^- T_{ij}^-|
            &\le C\sum_{j\sim i}J_{ij}\mathbb E_\pi P^- D_{ij}^-
                 \le C'(1+L_i)a_i^P .
   \end{aligned}}                                                    \tag{1}
$$
首行对单本，次行对双本，减号上标指两份差除以 $\sqrt2$，$a_i^P=\mathbb E_\pi P^- q_i^-$。常数只需度界、耦合上界和分量数。特别一位滤过中 $L_i$ 一致有界。同样的左端可以加入 $j=i$ 的项，因 $T_{ii}=r_i(1-r_i)$，其 Lipschitz 常数为一。

## 固定振幅

以小写 $a,b$ 暂记 $A_{ij},B_{ij}$ 的条件角均值。两块独立，$a\ge0$ 逐坐标不减，$b\ge0$ 逐坐标不增。还有
$$
                          a\le C r_i,\qquad b\le C(1-r_i).
$$
例如固定其它方向，第一块在 $i$ 的单位方向只见模至多 $C\sqrt{r_i}$ 的实场，均值的模至多该场的模，由对场的一阶导数是方差且零场均值为零。恢复该点振幅并乘其它点的物理方向即得。

因此取共同的充分大 $C$，条件均值
$$
         C\big[(1-r_i)a-r_i b+2r_i\big]\pm ab
$$
逐坐标不减。对 $a$ 的系数为 $C(1-r_i)\pm b\ge0$，对 $b$ 的系数为 $-C r_i\pm a\le0$，另有 $r_i$ 的直接导数 $C(2-a-b)\ge0$。条件于振幅时，$P$ 与 $C D_{ij}\pm T_{ij}$ 的协方差非负。确实 $F$ 只读第一块，所得为 $(C(1-r_i)\pm b)\operatorname{Cov}_r(F,A_{ij})$，由 Griffiths 或圆周 Ginibre 非负。$G$ 用第二块，负号也相应翻转。这里圆周的单实轴平方与一条内积的条件协方差可先对共同角作均匀平均。

以全协方差公式即可得 (1) 中第一个比较。双本用 $(r,1-r')$ 的格条件和交换性。实际上双本中 $P^-$ 与第一份 $C D_{ij}\pm T_{ij}$ 也各有非负协方差，对第二份则各有非正协方差。

## 单点分部

令 $R$ 为单本时的 $P$，或双本时的 $P^-$。在第一份固定单位方向，以 $r_i(1-r_i)$ 乘密度作一次分部。两端的 Beta 权乘这一因子后为零，得
$$
 \begin{aligned}
     \sum_{j\sim i}J_{ij}\operatorname{Cov}_\pi(R,D_{ij})
       =&\left(N+2\sum_{j\sim i}J_{ij}\right)
                         \operatorname{Cov}_\pi(R,r_i)\\
        &-2\operatorname{Cov}_\pi(R,r_i(1-r_i)\phi_i')
          -2\mathbb E_\pi[r_i(1-r_i)\partial_{r_i}R].
 \end{aligned}                                                       \tag{2}
$$
$\phi_i'$ 在相应的 $r_i$ 或 $r_i+r'_i$ 取值。最后一项非正，因为第一份 $F$ 的导数为 $d f_i X_i X_f/r_i$，第一份 $G$ 为 $e f_i Y_iY_f/(1-r_i)$，给定振幅后均值都非负。$r_i(1-r_i)\phi_i'+L_i r_i$ 在 $r_i$ 上不减。在双本还随 $1-r_i'$ 不减，因为 $\phi_i$ 凹。故第二行的协方差项至多 $2L_i\operatorname{Cov}_\pi(R,r_i)$。双本时左端乘 $\sqrt2$ 即换成差，右端 $\sqrt2\operatorname{Cov}_\pi(R,r_i)=a_i^P$，得 (1)。

对有限个格点、有限支撑的附加场和固定磁窗可由偶周期盒传到该温度的热力学极限。(1) 直接控制双本中 $\mathbb E_\pi[(F-G)^- T_{ij}^-]$ 的绝对值，费用为 $C(1+L_i)(a_i^F+a_i^G)$。这里使用了相邻边的实际耦合；对远点不能在 (2) 中直接添入那条边。
