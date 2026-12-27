# 有限阶对数只留一次弱矩及一份外端

**研究推导，待复核。** 采用[一格插入](mark.md#给第一次导数指定一格)的记号及 (1)–(3)，取 $1\le m\le n$。记 $p=\nu_0$，$L_\Lambda=\log(\nu(A_\Lambda)/p(A_\Lambda))$ 按 $A_m$ 作形式对数。对 $j<m$ 的正阶假设
$$
        \left\|\frac{[t^j]\nu(A_{B_R})}{p(A_{B_R})}
                         \right\|_{v,p}\le C(1+R)^C               \tag{1}
$$
可以在所需的固定高矩 $v$ 取到。下文先指定所有目标阶数与有限矩，(1) 及所引的高矩均只须向上增加有限次。更换指数时可将 $y$ 的同一邻域缩小。$m=1$ 无此项假设。

## 从一枚标记到局部势

置
$$
     h_{i,\Lambda,j}=\frac1j[t^{j-1}]
                        \frac{M_i(A_\Lambda)}{\nu(A_\Lambda)},
       \qquad 1\le j\le m .
$$
外部标记相同定义。由[密度 (2)](mark.md#给第一次导数指定一格)及 (1)，这些函数在 $L^{7/4}(p)$ 至多为 $C(1+R)^C$，因为只有一枚标记用到二阶。对 $\Lambda'\subset\Lambda$，假定 $\Lambda'$ 中一条完整带把标记与 $\Lambda\setminus\Lambda'$ 隔开，宽度 $H$，则
$$
  \boxed{\qquad
      \|h_{i,\Lambda,j}-h_{i,\Lambda',j}\|_{3/2,p}
                             \le C(1+R)^C e^{-cH}.
    \qquad}                                                        \tag{2}
$$
外部标记固定同一分界也可用此式。

确实取 $X=A_{\Lambda\setminus\Lambda'}$，$Y=A_{\Lambda'}$，按
$$
       \frac{M(X,Y)}{\nu(X,Y)}-\frac{M(Y)}{\nu(Y)}
           =\frac{D(X,Y)}{p(X,Y)p(Y)}
                     \frac{p(X,Y)}{\nu(X,Y)}\frac{p(Y)}{\nu(Y)}
$$
计算。对每个 $l\le j-1$，
$$
  E_p\left|\frac{[t^l]D(X,Y)}{p(X,Y)p(Y)}\right|^{1/2}
     =\sum_y\sum_x \sqrt{p(x\mid y)|[t^l]D(x,y)|}
     \le C(1+R)^C e^{-cH}.
$$
末式用 Cauchy 及[标记子式 (3)](mark.md#给第一次导数指定一格)。其余倒数系数由 (1) 给固定高矩的多项式。用 Hölder 先得差的 $1/4$ 阶指数界，再与 $7/4$ 阶插值。这一步没有要求已知第 $m$ 阶的高矩。

取 $i+B_l$ 逐次增大，在增量上用 (2)。得到群不变的 $H_j=\lim_l h_{0,B_l,j}$，在 $3/2$ 阶有指数空间尾。平移副本在以 $i$ 为心的盒子上给 $\tau_i H_j$。有限表 $\Lambda$ 包含 $i+B_l$ 时先同此小盒比较，故
$$
          \|h_{i,\Lambda,j}-\tau_i H_j\|_{3/2,p}
                   \le C(1+R)^C e^{-cl}.                           \tag{3}
$$
同一构造同时给出各阶，$H_j$ 不随取到哪一个更高阶变化。

## 整盒上一次换掉内端

令 $\Lambda,C,\Omega$ 分别是粗盒 $B_{8N},B_{2N},B_{4N}$ 的全部细字母。取 $R$ 为 $\Lambda$ 半宽。将[微分 (1)](mark.md#给第一次导数指定一格)除以 $\nu(A_\Lambda)$，第 $j-1$ 阶再除以 $j$。在 $\Omega$ 内使用 (3)。在 $B_{2R}\setminus\Omega$ 中的每枚标记及整个 $M_{\rm out}$，把给定表从 $\Lambda$ 一次减到 $\Lambda\setminus C$，用 (2) 及 $C$ 与 $\Omega^c$ 间的完整带。于是有只读 $\Lambda\setminus C$ 的 $D_{N,j}$，使
$$
     [t^j]L_\Lambda=\sum_{i\in\Omega}\tau_i H_j+D_{N,j}
                                    +O_{L^{3/2}(p)}(e^{-cN}).       \tag{4}
$$
特别 $D_{N,j}$ 在该矩下为 $N$ 的多项式量级。没有依次改写内盒中的各个字母。

低阶另给不变的 $W_j$ 满足 $\partial H_j=\partial W_j$，$1\le j<m$。$\partial$ 为[对所有平移求和的根梯度](../weakform/upgrade.md#三次方权的势和根)。设 $W_j$ 在所需固定高矩有充分高的多项式层权，置 $W_m=H_m$。$\Pi_N$ 为给 $B_N$ 的条件平均。可取**同一**只读 $\Lambda\setminus C$ 的多项式 $B_\partial(t)$，使
$$
 \boxed{\begin{split}
       &L_\Lambda=\sum_{i\in\Omega}\tau_i\Pi_N W(t)
                                  +B_\partial(t)+E_N(t),\qquad
                  W(t)=\sum_{j=1}^m t^j W_j ,\\
       &\|[t^j]B_\partial\|_{u_j,p}\le C(1+N)^C,\qquad
           \|[t^j]E_N\|_{u_j,p}\le C_D(1+N)^{-D}.
 \end{split}}                                                      \tag{5}
$$
其中 $D$ 为预定任意数，低阶 $u_j$ 为预定任意有限高矩，$u_m=3/2$。第 $m$ 阶误差可取指数小。

证明低阶替换。写 $Z=H_j-W_j$，用给 $C^c$ 的两份独立条件样本。两样本只在 $C$ 中有差，故
$$
                         \sum_{i\in\mathbb Z^3}
                               \delta(\tau_i Z)=0
$$
几乎处处，由单点正底、逐位根总差为零及有限改写的绝对连续性。对每个 $N$ 先固定这个有限盒使用等式即可，不取其最小概率倒数作上盖。余项 $i\notin\Omega$ 在两样本间的差只须取半径至少 $\operatorname{dist}(i,C)$ 的层尾。对各边缘直接用 $p$，按 $i$ 求和后的 $3/2$ 阶小于任意预定负幂。故 $\sum_{i\in\Omega}\tau_i Z$ 与其给 $C^c$ 的条件平均也只差此量。

为保证外端只读原来的有限表，前一段的条件重抽需再作一次处理。记
$$
            F=[t^j]L_\Lambda-\sum_{i\in\Omega}\tau_i\Pi_N W_j .
$$
这是 $\Lambda$ 内可读的函数。刚证 $F$ 在 $3/2$ 阶离给 $C^c$ 的预测为任意负幂。给定 $\Lambda\setminus C$ 后，$C$ 内的全部字母与 $\Lambda^c$ 间有完整宽带，故
$$
  E[F\mid C^c]-E[F\mid\Lambda\setminus C]
                           =O_{L^{3/2}}(e^{-cN})
$$
对有足够高矩多项式界的 $F$ 成立。确实其外部给定部分可直接带作参数，按[条件总变差](../tag/local.md#结论)先截幅再插值。最后取
$$
                  [t^j]B_\partial=E[F\mid\Lambda\setminus C] .
$$
同一 $F$ 在高矩的多项式界由 (1) 和 $W_j$ 直接给出。故低阶换到任意所需 $u_j$ 只须在更高固定矩与 $3/2$ 阶之间插值。第 $m$ 阶直接用 (4)，截去 $H_m$ 的指数尾即够。也可以同样取外端投影。

这里关键是重抽以后给 $C^c$ 的预测尚能读取 $\Lambda^c$。只从 $\partial Z=0$ 并不能断定这个预测是有限外部函数。利用整条已给的宽带才能将条件收回到真正所需的有限外端。
