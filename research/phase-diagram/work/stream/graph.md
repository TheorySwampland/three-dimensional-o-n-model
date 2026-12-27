# 两键相界的统一斜率和无余项的磁化比较

研究证明候选，待复核。三维最近邻，$N=3,4$，用[活动平面](cone.md)的 $\gamma\ge\kappa>0$、$u\ge0$、被动场 $h\ge0$。记活动场 $t\ge0$ 的磁化为 $M_t$，$M_0=\mathcal M$ 指体压强的右导数。参数在紧范围，两键有正底。以下常数在 $t,h\downarrow0$ 时一致。

## 不再需要预留场深度

有 $0<c<1<C$，当 $s>0$ 充分小时，
$$
 \boxed{\begin{aligned}
 M_t(\gamma,\kappa,u+c s,h)
    &\le M_t(\gamma,\kappa-s,u,h)
        \le M_t(\gamma,\kappa,u+C s,h),\\
 \mathcal M(\gamma,\kappa,u+c s,h)
    &\le \mathcal M(\gamma+s,\kappa,u,h)
        \le \mathcal M(\gamma,\kappa,u+C s,h) .
 \end{aligned}}                                                     \tag{1}
$$
第一行也适用于有限周期的任意 $t$，以及任一活动角词均值。两行都可用零活动场的周期二点代替，因而可用周期磁化率及其上确界代替。不要求在等强处磁化为零。特别对四分量，[单点易面比较 (4)](cone.md#在各条参数路线上读出磁化)和[实际转移](stroke.md#去掉被动实场)的上侧现在没有误差。

第一行在有限周期直接积分[被动总响应 (1)](full.md)，对磁化取 $F=X_0$。三分量时同一结论由[单轴符号比较](../axis/comparison.md#标量比较)的条件表证明给出，给定 $a$ 后活动角词的均值只需随表递增。以 $t$ 为变量积分后取体极限，再取相应割线，右导数也保留比较。两行的有限零场二点比较中，活动键上侧使用[真键网格比较](step.md)或[三分量版](axis.md)连同[单点势及被动场的扩充](cone.md#真响应)。额外的 $E[P_x\cdot P_y]$ 项由[外腿本点 (2)](full.md#权的符号与正活动场)给出 $C d_x$ 吸收。所用常数先在额外一个固定单点势余量上选择，再限定 $s$ 足够小。

为将第二行传至体磁化，三份参数在 $s>0$ 时都有严格易面差 $\gamma-\kappa+u>0$。把零活动场的有限二点比较分别平均成固定盒上活动平均的模平方，先送周期，再送固定盒的边长，由[严格易面上的周期极限](../track/phase.md#周期极限)得磁化平方比较，取平方根即得。这里不必用有限周期的零活动场一阶导数。

## 相界

定义
$$
        A_h(\kappa,u)=\inf\{\gamma\ge\kappa:
                           \mathcal M(\gamma,\kappa,u,h)>0\}.
$$
对 $\kappa$ 在任意正紧段、$u$ 在任意非负紧段、$h$ 从零至充分小的固定常数，有
$$
 \boxed{\begin{aligned}
   c(\kappa_2-\kappa_1)
      &\le A_h(\kappa_2,u)-A_h(\kappa_1,u)
                      \le C(\kappa_2-\kappa_1),\\
   \max\{\kappa,A_h(\kappa,u)-C s\}
      &\le A_h(\kappa,u+s)
                   \le\max\{\kappa,A_h(\kappa,u)-c s\}
 \end{aligned}}                                                     \tag{2}
$$
其中 $\kappa_2\ge\kappa_1$，$s\ge0$，两端均在所取范围内。对固定 $h$ 只需相界有统一上界。小 $h$ 时该上界由[有序点附近的剖面](../approach/profile.md)在一个较高的各向同性有序点略增活动键、再用被动键的反向及单点势的单调性得到。

写 $m(\gamma,\kappa,u)=\mathcal M(\gamma,\kappa,u,h)$。活动键及单点势增大时 $m$ 不减，被动键增大时不增。对小 $s>0$，由 (1) 得到
$$
      m(\gamma+c s,\kappa,u)
          \le m(\gamma,\kappa-s,u)
          \le m(\gamma+C s,\kappa,u)
                 \qquad(\gamma\ge\kappa).
$$
已重新选取常数。从 $\kappa-s$ 的有序点 $\gamma_0$ 出发，取 $\gamma=\gamma_0$ 时若 $\gamma_0\ge\kappa$，直接用右式。若 $\gamma_0<\kappa$，则取 $\gamma=\kappa$，另付至多 $s$。这给第一行上界。从 $\kappa$ 处的有序点 $\gamma_0$ 出发，若 $\gamma_0\ge\kappa+c s$，取 $\gamma=\gamma_0-cs$ 用左式。若 $\kappa\le\gamma_0<\kappa+cs$，上式的 $\gamma\ge\kappa$ 不够，这时改在 $\kappa-s$ 的点 $\gamma_0-cs$ 降被动键的途中同时降活动键。具体地，沿
$$
       (\gamma(r),\kappa(r))=(\gamma_0-cr,\kappa-r),\qquad 0\le r\le s
$$
用有限周期的两个导数比较，$c$ 取充分小则所有活动二点不减。若起点在等强零势边，先把 $\gamma_0$ 右移任意小量，之后全程严格易面。以固定盒的平方传到 $m$，再取有序起点的下确界，得到第一行下界。第二行同理直接用 (1) 的活动和单点比较，若要减掉的活动增量越过 $\kappa$，上界处使用 $\gamma=\kappa$，下界处直接使用定义。大段分割成小段即可。

同一证明对 $S=\infty$ 的活动发散相界也成立，完全使用有限周期二点及其上确界。这里两种相界在 $h=0$ 已由[发散区域](../track/boundary.md)识别，在 $h>0$ 时本页没有从斜率比较推断它们相等。取 $u=0$，(2) 加强了[正场边界的斜率上界](../approach/gate.md#左侧与右侧)，没有给出 $\partial_\kappa A_h$ 和一的大小关系。各向同性阈值及无重入仍需这个方向上的新输入。
