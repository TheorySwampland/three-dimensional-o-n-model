# 由四点响应控制二点响应比

取[四点路径余量](ursell-path.md)的有限零场铁磁 Ising 图。$G_{rs}=\langle\sigma_r\sigma_s\rangle$，对固定边 $e=xy$ 的强度作偏导 $'$，令
$$
 V=-U(o,g,j,k),\qquad
 A=G_{oj}G_{gk}+G_{ok}G_{gj},\qquad p=G_{og}.
$$
本节先取四个标号互异。则
$$
 \boxed{\qquad
     2V'\ge p^2 A'-2p p' A .
 \qquad}                                                           \tag{1}
$$
另外两种划分也有同样的式子，且 $o,g$ 这一对可换成 $j,k$。因此在 $p\ge\delta>0$ 时，若
$A'\ge(2+\epsilon)A p'/p$，则 $V'\ge \delta^2\epsilon A'/(4+2\epsilon)$。这只用四点中的两点间相关，不要求它们有直接边。

## 连接哪一侧的差

在 $\lambda_{rs}$ 中记 $C_r,C_s$ 为包含 $r,s$ 的两个不同分量。这份未归一化测度可等价地取双流，源分别为 $r,s,x,y$ 及空，限制 $r,s$ 不连通，再除以真空配分平方。质量为 $G'_{rs}$。四标号中另取一点 $a$，则有
$$
 \boxed{\quad
   \lambda_{rs}(a\in C_r)-\lambda_{rs}(a\in C_s)
                =G_{ra}G'_{sa}-G_{sa}G'_{ra}.
 \quad}                                                           \tag{2}
$$
事实上右侧等于
$$
         G_{ra}\langle\sigma_s\sigma_a\sigma_x\sigma_y\rangle
          -G_{sa}\langle\sigma_r\sigma_a\sigma_x\sigma_y\rangle .
$$
在第一项的两份电流中，第一份的 $r,a$ 总有连接。选并图中一条确定连接路换色，得到第一份无源，第二份带 $r,s,x,y$，保留 $r,a$ 连通的限制。第二项同理保留 $s,a$ 连通的限制。当 $r,s$ 连通时两限制相同，故相消。剩下正是 (2)，微分边的端点可以和其它标号重合。

还可给不取差时的条件公式。固定 $C_s=T$ 以及 $s$ 所配的微分边端点 $y$，另一端点为 $x$。余下 $C_r$ 是在删去 $T$ 的图上，源为 $r,x$ 及空的双流中含 $r$ 的分量。因此
$$
    \Pr(a\in C_r\mid T,x,y)
          =\frac{G_{ra}^{\bar T}G_{xa}^{\bar T}}{G_{rx}^{\bar T}}
          \ge (G_{ra}^{\bar T})^2 .
$$
分母只在有正质量的条件上读取。等号在余图内切换 $x,a$，下界是 Griffiths。去掉 $\bar T$ 的右端未由这一步得到。

## 同时比较四条交叉边

将 (2) 用于[路径余量 (5)](ursell-path.md#两个带标号的分量)。每个无序标号对 $\{r,s\}$ 的余对记为 $\{a,b\}$，则得到
$$
       2V'\ge\sum_{\{r,s\}}
         G_{ab}\max_{z\in\{a,b\}}
                    |G_{rz}G'_{sz}-G_{sz}G'_{rz}| .                 \tag{3}
$$
这里的总和有六项，按所选四个标号求和。右侧在有关二点皆正时就是用三角中的两条边比较其对数导数差，再乘三条相关。

例如，为控制 $p^2G_{gk}G'_{oj}$，在 $\{r,s\}=\{g,j\}$ 取 $z=o$。由 $G_{ok}\ge p G_{gk}$，
$$
  p^2G_{gk}G'_{oj}
       \le G_{ok}|pG'_{oj}-G_{oj}p'|+ p p' G_{oj}G_{gk}.
$$
其余三条交叉边同理使用 (3) 的不同项。相加得到 (1)。因此任何使 $V'/A'$ 很小而 $p$ 不小的图列，都必须把交叉响应的正部限制在 $p$ 的相对响应所允许的范围。相反，当各二点的对数导数都相同时 (3) 右端为零，尚不能由此给出一般的严格系数。

## 一项可检验的充分条件

记 $P=G_{og}G_{oj}G_{ok}$。若对同一微分边有
$$
                         V'\ge c P'
$$
且交换 $o,g$ 后仍成立，那么 $V'\ge c p^2 A'/2$。确实 $P'$ 中保留导数落在两条交叉边上的项，利用 $G_{oj}\ge p G_{gj}$，交换后相加即可。

一个更强的候选是任一指定根 $o$ 都有 $V'\ge\tfrac23 P'$。它等价于只在 $o$ 加上外场 $h>0$、$\tanh h=1/\sqrt3$ 时，$g,j,k$ 的三阶累积量关于该边强的导数非正。因为在单点场 $h$ 下
$$
       -\kappa_3(\sigma_g,\sigma_j,\sigma_k)
                      = (\tanh h)V-2(\tanh h)^3 P .
$$
上式仅由奇数矩乘入根符号以及偶数矩不变得到。GHS 给出累积量本身的符号，未直接给出这个导数的符号。因此本段只是尚待证明的加强方向。
