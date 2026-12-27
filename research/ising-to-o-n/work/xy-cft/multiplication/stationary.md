# 驻定有限代数的盒对数自动具有指数四角差

**固定共形聚点上的推导，待复核。** 设 $qK=q$ 是[匹配的固定字母律](../relative/matched.md#结果)，$H\in\mathcal S_\infty\otimes\mathfrak n$ 在有限局部系数代数 $\mathcal A$ 上满足[驻定根方程 (3)](../relative/formal.md#输入的精确意义)，$\mathfrak n^{m+1}=0$。令 $\nu$ 为其唯一归一不变泛函，已知 $\nu K=\nu$ 及单点 DLR。取
$$
                D_\Lambda=\nu_\Lambda/q_\Lambda,\qquad
                L_\Lambda=\log D_\Lambda .
$$
两式在有限盒逐原子定义，实部为一和零。用任意固定的系数范数。

对 $\Lambda=B_N$ 和任何有限 $p>1$，有
$$
     \boxed{\begin{aligned}
        \|D_{B_N}\|_p+\|L_{B_N}\|_p&\le C_p(1+N)^{a_p},\\
               E|\delta_\square L_{B_N}|
                      &\le CM(1+N)^C e^{-c g}.
      \end{aligned}}                                                \tag{1}
$$
第二行采用[四角 (8)](../armmotion/rectangle.md#其它矩与量词)的定义，改写区 $U=B_u$、$V\subset B_N\setminus B_v$，$g=v-u$，每一角受 $M q_{B_N}$ 支配，允许次概率。平移中心不影响常数。特别 (1) 可以直接作为[实际 Taylor 余项](remainder.md#多项式输入)的低阶数据。这里 $H$ 本身仅假定各固定实矩的层比任意负幂小，无需指数局部的势提升。

## 泛函只损失固定幂

对任意 $s>1$ 有某个 $a_s<\infty$，使
$$
                        |\nu F|\le C_s |F|_{s,a_s}
                                                                    \tag{2}
$$
于 $\mathcal S_\infty$，范数为[实矩层权](../relative/graded.md#按阶的空间)。实部 $q$ 直接成立。按极大理想升阶，使用 $\nu\mathscr L_H=\nu$。每个正阶系数在中心化测试上的方程，右侧是低阶泛函作用于至少有一次势插入的后验系数，左侧是该阶泛函作用于 $(1-\mathcal L)F$。选 $1<s'<s$，用低阶 (2) 在 $s'$，再用[混合估计 (5)](../relative/graded.md#有限阶混合算子)将 $1/s'-1/s$ 等分给至多 $m$ 个插入。所有势均有相应固定高矩。中心化实逆在 $s$ 由[真实指数收缩 (4)](../relative/graded.md#反向指数收敛保留)只损失有限层权，常数由归一性决定。由此得 (2)。在支于 $B_N$ 的测试上只付 $C_s(1+N)^{a_s+1}$ 乘 $s$ 阶矩，有限维对偶给 (1) 第一行的密度部分，有限多项式给对数部分。

## 先消去内盒的全部势

将势按 $B_r$ 分解为 $H_r$，置
$$
        W_U=\sum_{i,r:(i+B_r)\cap U\ne\varnothing}\tau_i H_r,\qquad
          \nu^\circ(F)=\nu(e^{-W_U}F).
$$
上式是有限次乘法的形式表达。每项势平移只用半宽 $u+2r$，平移数至多 $C(1+u+r)^3$。故在每个给定层权和矩下，$W_U$ 的范数至多为 $u$ 的固定多项式。把 $r>l$ 的项去掉后，误差至多为 $C_J(1+u)^A(1+l)^{-J}$，其中 $A$ 可与任意 $J$ 无关，同样适用于有限指数。由 (2) 和 Hölder，
$$
                 |\nu^\circ(F)|\le C(1+u)^A |F|_{s,A}
$$
对任一固定 $s>1$，$A$ 可依赖 $s$。

对精确有限盒 $U$，有
$$
                \nu^\circ(F)
                       =\nu^\circ(E_q[F\mid A_{U^c}])               \tag{3}
$$
于柱测试。确实，消去 $W_U$ 后每个 $x\in U$ 的正式单点条件比恰为原 $q$ 的条件比，因为所有涉及它的势均已扣掉。同[固定盒形式条件化](taylor.md#固定盒的形式条件化)，列出 $U$ 的每份赋值，将相应泛函除以实部给定外部的概率。沿单点改写这份外部泛函相等，求和即得 (3)。每份实概率在此固定盒有严格正底，及由完整外环分隔给出的指数柱逼近。这里不把逐赋值概率的倒数带到下面的定量估计。

写 $D^\circ_\Lambda=\nu^\circ_\Lambda/q_\Lambda$。则
$$
       \|D^\circ_\Lambda-
                 E_q[D^\circ_\Lambda\mid A_{\Lambda\setminus U}]\|_1
                                    \le C(1+N)^A e^{-c g}.         \tag{4}
$$
对任意模至多一的 $\Lambda$ 测试 $F$，由 (3) 只要把 $\nu^\circ$ 作用于
$$
         E_q[F\mid A_{U^c}]
                      -E_q[F\mid A_{\Lambda\setminus U}].
$$
它在每个固定 $s$ 阶矩中至多 $C_s(1+N)^C e^{-c_s(N-u)}$，由完整环的平均条件总变差。给定环时 $F$ 仍可依赖整环，因为估的是内表全条件律的平均距离。用 $B_j\setminus U$ 代替 $U^c$，$j\ge N$ 时亦给指数 $e^{-c_s(j-u)}$ 的逼近。故全部所需层权只多付 $N$ 的固定幂，得到 (4)。与 (2) 的有限盒矩界插值，(4) 在任意固定有限矩中仍指数小。

令 $W_{U,g}$ 表只留 $r\le g/4$ 的和，支撑不碰 $V$。由前述截断误差及 (2) 对 $\Lambda$ 上的测试取对偶，对任意固定 $p>1$ 有
$$
       \|D^\circ_\Lambda-e^{-W_{U,g}}D_\Lambda\|_p
               \le C_{J,p}(1+N)^{A_p}(1+g)^{-J}
                        \qquad(J>0).
$$
这里 $A_p$ 也可独立于 $J$。因各形式密度实部为一，转为对数只需固定高矩和 Hölder。与 (4) 合并可将 $L_\Lambda$ 写成 $W_{U,g}$ 加一项只读 $\Lambda\setminus U$ 的函数及上述类型误差。前两项的四角差分别为零，故
$$
              E|\delta_\square L_\Lambda|
                 \le M C_J(1+N)^A(1+g)^{-J}
                      \qquad(J>0),\quad A\ \text{固定}.             \tag{5}
$$

## 沿驻定链升为指数

按 $\mathfrak n^k/\mathfrak n^{k+1}$ 归纳。固定系数分裂，单步细表 $B_{bN+(b-1)/2}$ 生成粗表 $B_N$，由 $\nu K=\nu$，
$$
       L_{B_N}(Y)
           = \log E_{qK}\!\left[
                  \exp L_{B_{bN+(b-1)/2}}(A)\mid Y_{B_N}\right].
$$
在当前阶，线性项就是细表同阶的条件预测。其余只有低阶项组成的条件累积量，按归纳假设及[条件累积量 (4)](slice.md#条件累积量仍有四角差)已满足 (1)。若系数分裂不是分次，低阶乘积可以落到更高阶，这一估计仍逐项适用。

为处理线性项，用[祖先四角的矩形耦合](../armmotion/rectangle.md#让中间的细字母完全相同)。在第 $j$ 步取宽度 $\lfloor c_*gb^j/(1+j)^2\rfloor$ 退让。对 $g$ 超过固定常数，取 $c_*$ 小使余下间隙至少 $gb^j/2$。失败部分由 (1) 第一行与 Hölder，低阶累积量由刚证上界，费用合计至多
$$
     C M (1+N)^C\sum_{j\ge0} b^{Cj}
                        \exp\{-cgb^j/(1+j)^2\}
                    \le C' M(1+N)^C e^{-c' g}.
$$
成功部分递到任意深度 $T$，仍为次概率，每角受同一 $M$ 倍上盖，前面不出现倍增系数。用 (5) 而非真实割线的概率比终止，剩余至多
$$
             M C_J (1+N)^A b^{AT} (1+g b^T/2)^{-J}.
$$
取 $J>A$ 后送 $T\to\infty$。小 $g$ 用矩上盖。得到 (1)。这个步骤只需精确驻定的有限代数与已经给出的快速层尾；若把 (5) 用在两份实际律的差再除可能很小的步长，则不再是同一个极限。
