# 临界标记数附近的条件核

研究推导，待复核。此页及[两条链的次序](order.md)、[重复相交的补回](excess.md)用来确定[固定阶阈值](scale.md)在充分大阶的精确值。这里的临界数指固定 $\alpha$ 的矩阵标记数，与晶格临界温度无关。

令 $A=D^{-1}$ 为[有向导数](bridge.md)中的逆 $M$ 矩阵，不必对称。以下先取所有项正，按行除以对角元，故 $A_{xx}=1$。按正对角矩阵左右乘只将各 $p$ 及每个固定端点的 $H,R$ 乘相应正因子，从路径公式或微分的变量替换可知。非负而有零项的情形在定理末尾处理。

取 $\alpha$ 充分大，$s=|S|\le\alpha+3$。假设对所有 $T\subsetneq S$、所有端点有 $R^T_{ij;kl}\ge0$。不假设 $S$ 上亦然。所有 $O(\cdot)$ 和隐常数均为绝对的，大参数只有 $\alpha$。

## 记号及基础界

记 $H=H^S$，对两对端点定义
$$
 \begin{aligned}
 B^T_{ab,cd}
    &=\sum_\gamma w^T_{ab}(\gamma) H^{T\setminus\gamma}_{cd},\\
 X^T_{ab,cd}
    &=H^T_{ab}H^T_{cd}-B^T_{ab,cd},\\
 T_{ab}(x;U)&=\sum_{\gamma\ni x} w^U_{ab}(\gamma)
                              \qquad (x\in U\subseteq S).
 \end{aligned}
$$
同样用 $T_{ab}(x,y;U)$ 表示标记 $x,y$ 都出现在列中的权。列的首末端点是外标签，出现只看内部标记。$B,X,T_{ab}$ 省去集合时在 $S$ 上计算。写 $U_{xy}=A_{xy}A_{yx}\in[0,1]$，令
$$
      b_x=\alpha^{-1}\sum_{y\in S,\ y\ne x} U_{xy},\qquad
      b=\alpha^{-1}\sum_{x\in S} b_x .
$$

由[路径碰撞公式 (3)–(4)](scale.md#路径碰到同一个标记)的证明，对 $T\subseteq S$ 和 $x\in T$，有
$$
 \begin{gathered}
  H^T_{ab}\ge H^{T-x}_{ab},\quad
  R^T_{ij;kl}=B^T_{ik,lj}-\alpha X^T_{ij,lk}\le H^T_{ik}H^T_{lj},\\
   0\le X^T_{ab,cd}\le\sum_{x\in T} T_{ab}(x;T)T_{cd}(x;T),\\
   T_{ab}(x;T)\le
       \frac{H^{T-x}_{ax} H^{T-x}_{xb}}{\alpha H^{T-x}_{xx}} .
 \end{gathered}                                                       \tag{1}
$$
这些都不需要 $R^S$ 的下界。下面反复使用
$$
 \begin{aligned}
  A_{ij}\le H^T_{ij}&\le 3A_{ij},\\
  H^T_{ix}H^T_{xj}&\le e^{10/\alpha} H^T_{xx}H^T_{ij},\\
  H^T_{ij}&\le(1+e^{10/\alpha}/\alpha)H^{T-x}_{ij}
                                               \quad(x\in T).
 \end{aligned}                                                       \tag{2}
$$
确实按 $|T|$ 归纳，用 (1) 和真子集的第二行估计[单步增量 (3)](scale.md#路径碰到同一个标记)，先得第三行及第一行，因为
$(1+e^{10/\alpha}/\alpha)^s\le3$。再作[只动对角的格林核](scale.md#一个只动对角的格林核)，将该处 $a$ 换成 $2/\alpha$，足以给第二行，因为 $2\log((1+a)/(1-a))=(8+o(1))/\alpha$。

对 $T\subseteq S$，(1) 中的两个标记权可用 $C A_{ax}A_{xb}/\alpha$ 和
$$
        T_{ab}(x,y;T)\le
       C\alpha^{-2}\big(A_{ax}A_{xy}A_{yb}
                            +A_{ay}A_{yx}A_{xb}\big)
                   \qquad(x\ne y)                                    \tag{3}
$$
上估。第二式第一项只计先 $x$ 后 $y$。在两处断路，解绑后的三段按序取，下一段只能用尚未取走的标记。删去 $x,y$ 先付 $p_{T-x-y}/p_T\le\alpha^{-2}$，余下每个路径和至多相应的 $H^T$，即得。由此还有
$$
            \sum_{\gamma\ni x} |\gamma|\,w^T_{ab}(\gamma)
                     \le C A_{ax} A_{xb}/\alpha,                     \tag{4}
$$
其中 $|\gamma|$ 为内部标记数。只须对第二个标记求和并用 $A_{ay}A_{yx}\le A_{ax}$ 等格林核比较。

## 端点和待添标记重合时

令 $x\in S$，$T\subseteq S-x$。有
$$
 \boxed{\quad
  H^T_{xx}=1+O(b_x),\qquad
  H^{T+x}_{ix}/H^T_{ix},\ H^{T+x}_{xj}/H^T_{xj}
           =1+1/\alpha+O(b_x/\alpha).
       \quad}                                                        \tag{5}
$$
第一项由[首标记展开](bridge.md#一条简单路径)和 (2) 直接得到。对第二项，只需
$$
     0\le H^T_{ix}H^T_{xx}-R^T_{ix;xx}
          = (1+\alpha) X^T_{ix,xx}
          \le C H^T_{ix}H^T_{xx}\, b_x .
$$
最后一步用 (1)、$T_{xx}(y;T)\le C U_{xy}/\alpha$ 及 $T_{ix}(y;T)\le C H^T_{ix}/\alpha$。再用单步增量。首指标重合时也完全一样。

因此令 $u=(\alpha+1)^{-2}$，$D_*=H_{ik}H_{lj}$，有
$$
 \boxed{\quad
 \sum_{x\in S}\frac{T_{ab}(x)T_{cd}(x)}{D_*}
 \le u\sum_{x\in S}\frac{H_{ix}H_{xk}}{H_{xx} H_{ik}}
                     \frac{H_{lx}H_{xj}}{H_{xx} H_{lj}}
                +O(b/\alpha^2),
       \quad}                                                        \tag{6}
$$
其中 $(ab,cd)$ 可取 $(ik,lj)$ 或 $(ij,lk)$。这是 (1) 末行按 (5) 移回 $S$，单处的四个分子和两个分母合出 $(1+1/\alpha)^{-2}$。单个误差由 (2) 为 $O(b_x/\alpha^3)$。

## 同一个有向格林核的精度

令 $V$ 为对角阵，$V_{xx}=\mathbf1_{x\in S}/(\alpha H_{xx})$，令 $G=(D-V)^{-1}$。则
$$
       G_{ij}\le C A_{ij},\qquad
       |H_{ij}-G_{ij}|\le C (b/\alpha) A_{ij}.                       \tag{7}
$$
事实上 (2) 中对角扰动的论证已给 $G\le C A$。在 $H=A+\sum_{x\in S} A_{\cdot x} H^{S-x}_{x\cdot}/(\alpha H^{S-x}_{xx})$ 中，按 (5) 把分子、分母都换成全表量，公因子相消。余项至多
$$
        C\alpha^{-2}\sum_{x\in S} A_{ix} A_{xj}b_x
                          \le C(b/\alpha) A_{ij} .
$$
左乘逐项非负的 $(I-AV)^{-1}$，对误差上界有 $(I-AV)^{-1} A=G$，得证。

对任意端点，$G$ 杀去 $x$ 后至少为 $A$ 杀去 $x$ 的结果。确实两者的相应主精度矩阵只差非负对角，逆的差由两个逐项非负逆矩阵夹该对角阵给出。故根据 (7)，
$$
       \boxed{\qquad
        \frac{H_{ix} H_{xk}}{H_{xx} H_{ik}}
          \le 1-c\left(1-\frac{A_{ix}A_{xk}}{A_{ik}}\right)
                     + C b/\alpha .
           \qquad}                                                  \tag{8}
$$
在 (2)、(5)、(7)、(8) 中，若对全表 $S$ 换用其子集，$b_x,b$ 仍可沿用原上界。
