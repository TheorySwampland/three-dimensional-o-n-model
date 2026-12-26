# 六阶检验中的协方差权

**研究推导，待复核。** 在[各阶检验](../overlap/hierarchy.md)的第六阶，保留全部输入上的协方差耗散，得到带内三、四阶大响应所必需的方向和权。还有一种取法，给费用增加一项以消去全部五阶与三阶之间的交叉，只留下三阶与一个特定后验二次型的乘积。两种检验各用一次试验，终时可不同。

## 有限维漂移

用[五阶耗散](fifth.md#常速报告)的常速报告和线性反馈，不要求初始反号对称。输入写成 $X$，输出为 $U_s$。以
$$
    C=\kappa_2(X),\qquad A=\kappa_3(X),\qquad B=\kappa_4(X)
$$
表示当前后验的带内累积量，输入个数由一到五的输出累积量依次记为
$$
    g,\ H,\ J,\ L,\ M,\qquad
        M=\kappa_s(U_s,X,X,X,X,X).
$$
张量的第 $j$ 枚**输入**上作用 $C$ 记作 $C_j$。范数取全部有序坐标及各个输出的平方和开根。定义
$$
\begin{gathered}
 P=\operatorname{tr}(CH^2),\quad F=\operatorname{tr}(C^2H^2),\quad
 G=\operatorname{tr}(CHCH),\quad D=\langle J,C_1 J\rangle ,\\
 S=I+C,\qquad S^{[r]}=I+\tfrac14\sum_{j=1}^r C_j
                      \quad(1\le r\le4).
\end{gathered}
$$
每个迹按输出求和。用 $\circ$ 表示收缩一枚共同输入后对全部保留的输入作对称平均，例如
$$
  (A\circ H)_{ijk}
      =\tfrac13\sum_x(A_{ijx}H_{xk}+A_{ikx}H_{xj}+A_{jkx}H_{xi}).
$$

取 $\eta=0$ 或 $1$，令
$$
 E_\eta=|g|^2+\tfrac12|H|^2+
           \tfrac16(|J|^2+3P)+\tfrac1{24}(|L|^2+6\eta D).
$$
定义两个都非负的检验量
$$
\begin{aligned}
 Z_0&=\tfrac34\left|(S^{[4]})^{-1/2}
                 \left(\tfrac12 A\circ J+\tfrac13 B\circ H\right)\right|^2,\\
 Z_1&=\tfrac34|A\circ H|^2+
              \tfrac13\left|(S^{[4]})^{-1/2}(B\circ H)\right|^2 .
\end{aligned}
$$
则瞬时漂移率满足
$$
 \boxed{\quad
  \mathcal D E_\eta\le 12 E_\eta+
            \tfrac1{24}|M|^2+Z_\eta-
                    |S_1 H|^2-\tfrac12 |S_1^{1/2}J|^2 .
       \quad}                                                       \tag{1}
$$
这里 $S_1$ 表示只在第一枚输入作用 $S$。

### 消去一份交叉

由[逐阶分组](../overlap/hierarchy.md#耗散的计算)，
$$
 \begin{aligned}
    \mathcal D|L|^2={}&|M|^2-8\langle L,C_1L\rangle
           -12\langle L,A\circ J\rangle-8\langle L,B\circ H\rangle,\\
    \mathcal D D={}&\langle L,C_1L\rangle+2\langle L,A\circ J\rangle
                   -3|C_1J|^2-4\langle J,C_1 C_2 J\rangle
                   -6\langle C_1 J,A\circ H\rangle .
 \end{aligned}                                                      \tag{2}
$$
确实 $dC$ 的漂移 $-C^2$ 给一份 $-|C_1J|^2$。两份 $dJ$ 的漂移各在三个输入上给一份负 $C$，并各给 $-3A\circ H$。两份 $dJ$ 的乘积给 $L$ 的协方差权，$dC$ 与 $dJ$ 的两份乘积给正号交叉。这样在 $\eta=1$ 时，(2) 第二行乘六加到第一行，$L$ 与 $A\circ J$ 的交叉精确消去。

前三个齐次项的总漂移由[五阶公式 (1)](fifth.md#常速报告)给出，等于
$$
        |H|^2+\tfrac12|J|^2+\tfrac16 |L|^2
                      -2P-\tfrac12 D-\tfrac32 F-G .
$$
其中 $-2P-\tfrac32 F-G\le |H|^2-|S_1H|^2$。对四次项，在 $\eta=0$ 时令 $Y=\tfrac12 A\circ J+\tfrac13 B\circ H$，则
$$
      -\tfrac13\langle L,C_1L\rangle-\langle L,Y\rangle
                     \le \tfrac13|L|^2+Z_0 .
$$
这用 $L$ 的对称性把 $I+C_1$ 的二次型换成 $S^{[4]}$。在 $\eta=1$ 时，余下的 $L$ 项同理至多为
$$
           \tfrac1{12}|L|^2+
                       \tfrac13|(S^{[4]})^{-1/2}(B\circ H)|^2.
$$
再用
$$
   -\tfrac34|C_1J|^2-\tfrac32\langle C_1J,A\circ H\rangle
                         \le\tfrac34|A\circ H|^2,\qquad
          \langle J,C_1 C_2 J\rangle\ge0 .
$$
把 $\tfrac12|J|^2-\tfrac12D$ 写作 $|J|^2-\tfrac12|S_1^{1/2}J|^2$，剩下 $2|H|^2+|J|^2+\tfrac12|L|^2\le12 E_\eta$，得到 (1)。

## 真实首达位置

取三维零场最近邻单位球面，固定有限整数 $N\ge3$，偶周期磁化率端点的周期极限态、W、宽二荷纪录及多质量分支。完全采用[真实报告和虚拟剂量](../overlap/dose.md#一般的逐次试验)的 $d,t,q,U,b,\beta$ 及首达位置。记 $D_*=td\to\infty$，$a>0$ 为充分小的固定常数，$\sigma=aD_*$。在每个状态和剩余虚拟剂量表 $V$ 上取
$$
          X=\sqrt{V/\sigma}\,q,\qquad
          U_s=U+b_s q,\qquad Q(v)=\sigma E_\eta.
$$
下标零均在 $V=tI$ 和 $b_0=\beta$ 下读取。固定 $\eta$ 和充分小的 $\delta>0$，充分大 $R$ 时有以下选择。

* 初图满足
$$
     \sigma\big(|J_0|^2+\eta D_0\big)\ge 2\delta .                   \tag{3}
$$
* 或者有一次上述真实报告，在统一的正概率事件上同时有[终时条件 (2)、(3)、(5)](../overlap/dose.md#终时条件)，其中选 $h=D_*$，并且
$$
    \boxed{\quad
      E_\eta\le C_*\delta/\sigma,\qquad
      \tfrac1{24}|M|^2+Z_\eta
            \ge c\delta D_*/\sigma^2+|S_1H|^2+\tfrac12|S_1^{1/2}J|^2 .
      \quad}                                                       \tag{4}
$$
所有输入权和协方差权都取自同一终时。$V$ 的零项不需取逆。第一种取法 $\eta=0$ 沿用原来的初图四阶门槛。第二种在 (3) 另付一份 $D_0$，换得 (4) 中的三、四阶带内项都只经 $H$ 读入。

确实，$Q$ 是非负齐次项之和，次数一到四。初值中 $H_0,L_0$ 因反号对称为零，$\sigma|g_0|^2=o(1)$ 由[初始回归](../overlap/startup.md#初始回归)得。若 (3) 不成立，则 $Q_0\le\delta$。用所引终时试验，记 $F_i$ 为包含虚拟减量的逐点漂移率。冻结 $V$ 后，按速率 $v_i$ 的真实报告相当于对 $X$ 作常速报告后将时间加速 $\sigma$ 倍。在这一时刻用 $U_s$ 作起始输出，只作瞬时反馈，因 $\sigma g X=\operatorname{Cov}_s(U_s,q)Vq$，恰与实际外腿导数相同。预测和反馈方差的总漂移率是 $\sigma |g|^2$。虚拟表同时以 $v_i'=-v_i$ 减去各次项的次数倍，故
$$
           c_0\delta D_*\le\sum_i v_i F_i
                            \le \sigma^2\mathcal D E_\eta .
$$
按所引 (5)，$Q(v)\le C_*\delta$ 的常数与 $a$ 无关，网格可依赖 $a$。取 $12C_* a<c_0/2$，代入 (1) 即得 (4)。

### 带内算子

将 $A$ 视为从单输入到双输入的算子，$B$ 类似。若 (4) 中 $\tfrac1{24}|M|^2<c\delta D_*/(2\sigma^2)$，以下三种范数中须有相应一项至少为某个绝对正数。
$$
 \begin{array}{c|c}
   \text{取法}&\text{可出现的范数}\\ \hline
   \eta=0&\|(S^{[2]})^{-1/2}A S^{-1/2}\|_{\rm op}
                  \quad\text{或}\quad\|(S^{[3]})^{-1/2} B S^{-1}\|_{\rm op}\\
   \eta=1&\|A S^{-1}\|_{\rm op}
                  \quad\text{或}\quad\|(S^{[3]})^{-1/2} B S^{-1}\|_{\rm op}
 \end{array}                                                       \tag{5}
$$
例如对 $B\circ H$，对称化与 $(S^{[4]})^{-1/2}$ 交换且不会增加范数。在未对称化的乘积中可先将 $S^{[4]}$ 减为 $S^{[3]}$，再由 (5) 中的算子范数乘 $|S_1 H|$ 控制。其余两项同理。相比仅用整张带内张量的无权范数，当响应方向的协方差大时，(4) 保留了额外门槛。

这还未推出纯粹的六阶下界。(4) 要求的是带内累积量在特定外腿响应上的作用，未排除这些作用足以产生预测。
