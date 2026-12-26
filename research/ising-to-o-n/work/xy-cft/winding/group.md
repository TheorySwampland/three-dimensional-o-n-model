# 任意同号内团的真实反射范数与磁窗

**条件推导，待复核。** 用[任意固定真荷](crown.md)的三维最近邻临界自由 XY 及同样的条件。即非零全格距磁场极限，另加[自由环的正场压强检验](replace.md#结论)，或改加标准柱曲率有界及[整格正场压强检验](pressure.md)。无须共形。

$P=x_1+\cdots+x_k$ 是任意 $k$ 枚正腿，$x_i\in Q_{R/4}$。允许重合、任意嵌套的相对尺度、任意随 $R$ 变化的几何。记 $a_R=\sqrt{G(Re_1)}$，$E_R=Q_{2R}\setminus Q_{\lfloor R/2\rfloor}$，$\vartheta$ 为关于第一坐标 $2R$ 的整格反射。写
$$
       m_P=C_{\partial Q_R}(P),\qquad
       F_P=\frac1{(R^3 a_R)^k}
                     \sum_{y_1,\ldots,y_k\in E_R}
                               C\left(P-\sum_j y_j\right).
$$
则有
$$
       \boxed{\qquad
          \|z^P\|_\vartheta:=\sqrt{C(P-\vartheta P)}
                    \ \le\ m_P\ \le\ C_k F_P .
              \qquad}                                              \tag{1}
$$

式 (1) 只需正场压强检验本身。给定 $\partial Q_R$ 及镜像盒界后，两座内盒条件独立，$z^P$ 的条件均值模至多为 $m_P$，由[任意角度与全正比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)。这给首步。对 $\partial Q_R$ 用[多片递归 (2)](crown.md#从一座硬盒到同一外壳上的多座硬盒)，只取该式的第一步。其证明只要求 $k$ 枚同号明腿均不在待处理盒的十倍空间内。所有这些空间都留在 $E_R$ 中，故对任意给定的 $P$ 都成立。这就给出第二步。
