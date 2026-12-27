# 随实际参照变化的低层递推和有限柱观测

**研究推导，待复核。** 取[真壁模板](mobile.md)及[微观位移平均](carrier.md)。本页用 $E$ 表对称非真空的磁层至三，维数 $r_*$。给第 $i$ 层的一批标准字母输入
$$
                          U_i=\mathfrak A_i^* f_i .
$$
对 $l\ge1$，定义 $r_*\times r_*$ 矩阵 $M_{i,l}$ 及字母函数列 $L_{i,l}$，
$$
 \begin{aligned}
    X_{i,l}&=R_{i+l:i+1} A_i f_i,\qquad
                M_{i,l}= C_{i+l}^{-1}g_{i+l} X_{i,l},\\
    L_{i,1}&=\mathcal P_i U_i,\qquad
    L_{i,l+1}=\mathcal P_{i+l}(L_{i,l}-U_{i+l}M_{i,l}) .
 \end{aligned}                                                       \tag{1}
$$
先进入下一层，再在每一层扣去该处的原输入 $U$。不在输入起点就扣除。$R_{j:i}$ 等如[位移差的选择](phase.md)。

## 实际上界和固定长度的极限

对 $1\le l\le C_*L$，有固定 $\sigma,c>0$ 和任一层权 $m$ 所需的常数 $C_m$，使
$$
 \boxed{\quad
                \|M_{i,l}\|+\|L_{i,l}\|_{1+\sigma,m;q_{i+l}}
                                      \le C_m e^{-c l}.
          \quad}                                                    \tag{2}
$$
确实第一步用[私人核递推 (1)](carrier.md#两种位移集合)，$X_{i,1}$ 为物理项，零和项真壁范数有共同上盖。以后物理项正是 $X_{i,l}$，因 $U_{i+l}M_{i,l}$ 的物理制备是 $f_{i+l}C_{i+l}^{-1}g_{i+l} X_{i,l}$。于是[真实收缩 (2)](mobile.md#场模板及移动投影)及私人核的收缩给两项的真壁一阶指数小，模上界至多 $C_1^l$。按[位移差 (6)](phase.md#去掉每层新产生的低项)的末段插值到稍高矩和指数空间尾，即得 (2)。只在初步以前使用 $f_i$ 的有界制备版本。

在 $q$ 端窗口每个固定 $l$、每个允许起点上，上述两份量均有共同极限 $M_l,L_l$，后者在任意固定半宽的柱投影及任意固定矩下读取。该断言针对 $q$ 端所有位置趋近 $Q$ 且在当前通道上的重启深度趋于无穷的情形。明确这些极限如下。

* 令 $K_{i,l}=b^{3l}E_\mu[g_{i+l} f_i]$，$K_{i,0}=C_i$。由[内外模板的选择](mobile.md#场模板及移动投影)，
$$
                  K_{i,l}\to K_l=g(b^3 b^{-D_Q})^l f,
$$
    其中 $g,f$ 是 $Q$ 的半径 $L_0$ 球面上的行、列，$D_Q$ 是磁能量，真空已去掉。按首次扣除分组，有
$$
                     K_{i,l}=\sum_{j=1}^{l} K_{i+j,l-j}M_{i,j}.
$$
    每步只用真角的塔式，因 $g$ 在读出的本壁以外、$f$ 在壁内。于是 $M_{i,l}$ 有所述极限，无须先假定原格壁状态的强收敛。
* $U_i$ 的极限是
$$
       U=\mathcal R\int_{[-1/2,1/2]^3}
                         \tau_x\mathcal D_{\epsilon_0}\,f^{\rm prep}\,d^3x .
$$
    $\mathcal R$ 为给定全体固定字母的条件期望，$f^{\rm prep}$ 为内端真实制备在自己的壁单位的磁极限。在固定盒上先读有限字母，条件概率有正底。由窗口和字母的联合收敛以及微观位移在本胞中的均匀求和即得，空间尾用[终端环 (2)](carrier.md#两种位移集合)。每个固定 $l$ 的 $\mathcal P_{i+l:i} U_i$ 同样成立，先用塔式把给定字母换成相应终端字母。于是 $L_l$ 由式 (1) 中的 $U,\mathcal P=\mathcal P_{q_Q},M_l$ 的相同递推给出。固定 $l$ 时所有模有共同上界，故上述收敛加指数空间尾允许在稍低阶的任意固定层权中比较。对 $0<\lambda'\le3$，
$$
         J_{\lambda'} U=(\epsilon_0 L_0)^{\lambda'} f_{\lambda'},
              \qquad f_{\lambda'}=\Pi_{\lambda'}^{D_Q} f .          \tag{3}
$$
    实际上该对称带只有初级标量，平移不改它的读数，见[低带平移 (2)](../modulus/packet.md#低能读数在一步下封闭)。真空以中心化去掉。这里 $J$ 用[局部能量 (3)](../modulus/label.md#从一格字母读到全部有限能带)。


## 观测的行矩阵

设 $\mathcal B_q$ 为[真实一步的配对 (3)](../equator/columnpair.md#取一份连续的局部泛函)。可选定有限个有界柱 $F_\beta$，使
$$
   H(z)=1-\sum_{l\ge1}z^l M_l,\qquad
      O(z)=\sum_{l\ge1}z^l
                   \big(\mathcal B_{q_Q}(F_\beta,L_l)\big)_\beta
$$
在某个 $|z|<1+c$ 上存在全纯矩阵 $A(z),B(z)$，满足
$$
 \boxed{\qquad A(z) H(z)+B(z) O(z)=1 .\qquad}                       \tag{4}
$$
若无所选低层，矩阵及以下线性观测均为空。

由 (2) 两个级数在盘内收敛。写 $C=K_0$，
$$
        H(z)^{-1}=C^{-1}\sum_{l\ge0} z^l K_l
                      =C^{-1}g(1-z b^{3-D_Q})^{-1} f .             \tag{5}
$$
等式先在零附近由 $K_l$ 的递推得到。缩盘后，右边在盘内只有 $z_{\lambda'}=b^{\lambda'-3}$ 处的单极，留数只涉及 $g_{\lambda'} f_{\lambda'}$。这里 $0<\lambda'\le3$ 且在对称磁带内，半径仍大于一。没有其它逆矩阵奇点。

记 $L(z)=\sum_{l\ge1}z^l L_l$。由 (1)
$$
                (1-z\mathcal P)L(z)=z\mathcal P U H(z).
$$
逐项在[弱矩势谱](../modulus/moment.md)的空间内使用，因 (2) 保持某个共同 $1+\sigma$ 及任意层权，至多一次运算可先略降矩。给 $v\in\ker H(z_{\lambda'})$，有
$$
 \begin{aligned}
    \mathcal P L(z_{\lambda'}) v
                          &=b^{3-\lambda'} L(z_{\lambda'}) v,\\
    J_{\lambda'} L(z_{\lambda'})v
                   &=-z_{\lambda'} J_{\lambda'} U H'(z_{\lambda'}) v.
 \end{aligned}                                                       \tag{6}
$$
第二式先在 $z\ne z_{\lambda'}$ 用 $J_{\lambda'}\mathcal P=b^{3-\lambda'}J_{\lambda'}$，再取极限。对于非零 $v$，第二行不为零。否则由 (3) 有 $f_{\lambda'}H'(z_{\lambda'})v=0$，但在 $H^{-1}(z)H(z)v=v$ 取极限，按 (5) 就会得到 $v=0$。由[高层余项 (3)](../equator/reverse.md#势在取梯度以前的估计)，(6) 第一行的非零向量正是该层的右提升。确实对固定次数先逐步应用 $\mathcal P$，再按该式直接取高次幂，不反复损失指数。

还要说明 $\mathcal B_{q_Q}$ 以固定柱检测这些右提升。取 $Y$ 为一次粗输出，$A$ 为细表。因为所选通道不用中央细字母，$Y$ 给定 $A_{\ne0}$ 后不再使用 $A_0$。记 $p_c=q_Q(A_0=c\mid A_{\ne0})$。对任意根外柱 $g_0$ 和参考字母 $a$，取
$$
          F=g_0\left(\mathbf1_{\{A_0=c\}}/p_c
                                -\mathbf1_{\{A_0=a\}}/p_a\right).
$$
于是 $\mathcal L F=0$。该 $F$ 由正底和真实完整环有任意固定矩的指数空间尾。故任一上述提升 $Z$ 有
$$
              \mathcal B_{q_Q}(F,Z)
                     = E_{q_Q}[g_0\,\partial_c Z] .
$$
按[绝对可和的协方差 (4)](../equator/columnpair.md#取一份连续的局部泛函)，两边均可由有限截断得到。右提升的根梯度在[严格低层](../pruning/relevant.md#结论)和[三次层](../modulus/detect.md)均单射，故可用有限个这样的 $F$ 检出，进一步截为固定柱仍保持单射。这样 $O(z_{\lambda'})$ 在每个 $\ker H(z_{\lambda'})$ 上单射。

在这些有限个点指定 $B(z_{\lambda'})$ 使 $B(z_{\lambda'})O(z_{\lambda'})$ 在各自的核上为恒等，再用矩阵值多项式插值。于是
$$
                A(z)=(1-B(z)O(z))H(z)^{-1}
$$
因 (5) 只有单极且留数的像在核上而全纯，得 (4)。特别 $A,B$ 在零附近的幂级数都只有非负次数，系数按几何级数衰减。取实系数即可。

## 有限步观测的稳定性

实际矩阵 $O_{i,l}=(\mathcal B_{q_{i+l}}(F_\beta,L_{i,l}))_\beta$ 有共同指数上盖，且在固定 $l$ 有上述系数极限。前一断言用 (2) 和[局部泛函 (4)](../equator/columnpair.md#取一份连续的局部泛函)，后一断言先对 $F_\beta$ 的粗预测、$L_{i,l}$ 作固定盒截断，条件概率有正底，继而用同一协方差证明的空间尾放开盒。必要时略减共同衰减率。于是对任何 $0<c_1<c$ 充分小，移动矩阵与上述固定系数的差，在 $e^{c_1 l}$ 加权的绝对和中趋零。这个结论允许对不同的 $i,l$ 逐步取上确界，只要所用的窗口各处都趋于 $Q$ 且在当前规则上的重启深度趋于无穷。
