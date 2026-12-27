# 相邻层的均方费用和固定矩阵方向

**研究推导，待复核。** 保留[固定矩阵坐标](coordinate.md)的全部构造。本页只在需要处使用两场矩阵态的 Bures 距离平方和，并把每一层的矩阵差商换成固定边缘的普通标量导数。下文不要求统一控制所有高阶矩阵态的相对差商。

## 一份均方费用

仍记 $t=t_{\ell n}=\varepsilon_{\ell,n-1}$，$K=1+\log d_{\ell n}+\log_+(1/t)$，$u_{\ell n}$ 为该层固定矩阵态在各输出槽分别取酉后的最小 Bures 距离。只保留 $c_\ell\ne0$ 的项。定义
$$
       \boxed{\qquad
         \mathfrak e(P,Q)^2=\sum_{\ell,n}|c_\ell|
                      \min\{ t_{\ell n},K_{\ell n}u_{\ell n}(P,Q)^2\}.
            \qquad}                                                 \tag{1}
$$
由 $\sum |c_\ell| t_{\ell n}<\infty$，各项平方根是连续伪距离，故 $\mathfrak e$ 也是连续伪距离。由于 $\sum |c_\ell|t_{\ell n}^{2/3}<\infty$，还有 $\mathfrak e\le C\mathfrak d$。

每一块按[固定坐标的中点处理](coordinate.md#连续伪距离)，在 $\sqrt K u<\sqrt t$ 时记中点一阶项为 $L_{\ell n}$，其余为零。设 $b_{\ell n}=\min(\sqrt t,\sqrt K u)$，则
$$
 \begin{aligned}
       |T_{\ell n}(Q)-T_{\ell n}(P)|+|L_{\ell n}|
                                &\le C\sqrt t\, b_{\ell n},\\
       |T_{\ell n}(Q)-T_{\ell n}(P)-L_{\ell n}|
                                &\le C b_{\ell n}^2 .
 \end{aligned}                                                       \tag{2}
$$
确实活动块由[小条件信息上界](triple.md#只按第一槽阶数计费)及[矩阵中点式](midpoint.md#不需最小本征值的二次余项)给出，非活动块的每项条件信息本身为 $O(t)$。故对任一指标集 $J$，
$$
 \begin{aligned}
   \sum_J |c_\ell|
     \big(|T_{\ell n}(Q)-T_{\ell n}(P)|+|L_{\ell n}|\big)
        &\le C\left(\sum_J|c_\ell|t_{\ell n}\right)^{1/2}\mathfrak e,\\
     \left|2[m(Q)-m(P)]-\sum_{\ell,n}c_\ell L_{\ell n}\right|
        &\le C \mathfrak e^2 .
 \end{aligned}                                                       \tag{3}
$$
于是[固定幂迹的一阶逼近 (1)](coordinate.md#结论)中的 $\mathfrak d$ 可全部换成 $\mathfrak e$。先按 (3) 舍共同尾，再用 $u_{\ell n}\le C_{\ell n}\mathfrak e$ 逐个逼近保留的块即可。

## 一次真实差商

设 $P_i,Q_i\to P$，$a_i>0$ 趋零，
$$
                       \mathfrak e(P_i,Q_i)=O(a_i) .                 \tag{4}
$$
各块分别对齐矩阵酉，并在需要时再共同换基，使两份矩阵态都趋于 $\rho_{\ell n}(P)$。由[跨场连续性](slot.md#共同阶数和跨场连续性)，这样的基总能选取。每一块在固定有限维，且 $u_{\ell n}=O_{\ell n}(a_i)$。故对角取子列，全部矩阵差商可以同时收敛，
$$
            a_i^{-1}[\rho_{\ell n}(Q_i)-\rho_{\ell n}(P_i)]
                                      \longrightarrow w_{\ell n}.
$$
不要求不同块在这次取基后仍严格相容。

对任一固定的三槽或旧边缘熵的有号和 $T(\rho)=\sum_S b_S S(\rho_S)$，写
$$
       \partial T_\rho(w)=-\sum_S b_S\operatorname{Tr}(w_S\log\rho_S),
$$
核上对数设为零。沿该子列，有
$$
           \boxed{\quad
             \frac{2[m(Q_i)-m(P_i)]}{a_i}
                   \longrightarrow \sum_{\ell,n}c_\ell
                         \partial T_{\ell n,\rho_{\ell n}(P)}(w_{\ell n}) .
                  \quad}                                           \tag{5}
$$
这是将[固定纯化的导数 (4)](slope.md#固定级的割线)与 (3) 联用。只有候选差商需 (4)，每一项的极限均可从固定矩阵上读取。级数绝对收敛，指标集 $J$ 上的绝对尾受
$C(\sum_J |c_\ell| t_{\ell n})^{1/2}\limsup_i\mathfrak e(P_i,Q_i)/a_i$ 控制。由旧边缘只差逐槽酉，给定 $\ell$ 后，
$$
  \sum_{n\le N}\partial T_{\ell n,\rho_{\ell n}(P)}(w_{\ell n})
             =\partial C_{\rho_{\ell N}(P)}(w_{\ell N}),             \tag{6}
$$
右端是保留第 $N$ 级三槽时单个条件信息的导数。事实上在实际标量差商上逐级相加正好抵消，再取固定 $N$ 极限。变换基时出现的任意逐槽无穷小共轭在这两个公式中也消失。

## 不要求每一层的平方速度逐项受控

对 (4) 的一项直接充分条件是，能用同一组非负数 $b_{\ell n}$ 使
$$
             \sqrt{K_{\ell n}}\,
                      u_{\ell n}(P_i,Q_i)\le a_i b_{\ell n},
       \qquad \sum |c_\ell| b_{\ell n}^2<\infty .
$$
只在有限前缀上给出第一个上盖也可以，只要舍弃部分的 $\sum |c_\ell|t_{\ell n}\le C a_i^2$。更一般，(1) 直接容许不同的块在不同 $i$ 处分配不同的费用，只有总平方和要控制。各次 Bures 距离也可由任意共同矩阵纯化的范数差或任一方向的矩阵相对熵平方根上盖。这里没有假设两场整个连续真空之间有有限的相对熵。

若 $P(u)$ 为一条场曲线，且存在可积函数 $g\ge0$ 使
$$
             \mathfrak e(P(s),P(t))\le\int_s^t g(u)\,du\quad(s<t),
$$
则 $m(P(u))$ 及每个 $T_{\ell n}(P(u))$ 都绝对连续，前者的导数在几乎处处为后者导数乘 $c_\ell/2$ 的绝对可和级数，余尾有 (3) 中 $\mathfrak e$ 换 $g(u)$ 的上盖。确实逐个固定标量取导数，在共同的满测集上对差商应用 (3) 即可。尚未证明任意两个不动场可以由这样的曲线连接。

## 对旧槽重复计费的限制

这里的平方和有一个额外后果。若保留 (1) 的权重，(4) 实际上迫使**所有固定级的标量差商都为零**。这是因为同一 $\ell$ 上 $u_{\ell n}$ 随 $n$ 不减。遗忘新槽是偏迹，一组各槽独立的酉也随之只留下旧槽上的酉。$K_{\ell n}$ 同样不减。对任意固定的 $n_0$ 和 $j\ge n_0$，在 $i$ 充分大时从 $n_0$ 到 $j$ 的有限项都小于各自的截断值。因此
$$
       \mathfrak e(P_i,Q_i)^2
          \ \ge\ |c_\ell|(j-n_0+1)K_{\ell n_0}
                           u_{\ell n_0}(P_i,Q_i)^2 .
$$
先送 $i$ 到无穷再送 $j$ 到无穷，得到 $u_{\ell n_0}=o(\mathfrak e)$。在 $\mathfrak e=0$ 时直接读成 $u_{\ell n_0}=0$。由 (3) 的可求和余尾，
$$
           |m(Q)-m(P)|=o(\mathfrak e(P,Q))\qquad
                                    (\mathfrak e(P,Q)\downarrow0).
$$
同理可得 $\mathfrak d$ 下的结论。特别，先前的固定级割线公式在 (1) 的费用下有效，但这项费用对非零方向会重复计算旧信息。要允许固定级有非零方向，可给各级费用以递减权，见[改变逐级权重](weight.md)。
