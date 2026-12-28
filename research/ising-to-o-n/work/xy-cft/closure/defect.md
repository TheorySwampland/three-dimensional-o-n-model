# 真实矩阵穿过壳荷时的首阶差

**原格研究推导，待复核。** C162 在 [C159](carrier.md#两个网边) 的窗口用 [C161](identify.md#结论) 的 $V_3,\lambda,W_3,P_I$。令 $\ell=\log b$，$T_j=T_3(t_j,\ell)$，$a>0$ 满足 $|e_j|\asymp a$。沿一列 $e_j/a\to y$，$y$ 为非磁三次正底的真实对称向量。以下 $I$ 可为单个物理荷，在实对称空间 $S$ 上则只用完整轨道之并。

## 结论

在完整三次层置
$$
          \Pi_{I,j}=\lambda_{3,t_j}(F_{I,j} W_3(t_j)).
$$
用 $\mathcal Y(n;y)$ 表基点的原点三次标签 $u$ 与单位向量 $n$ 处的 $y$ 相乘后，在原点取径向展开的三次系数所给的线性矩阵。记 $B_{\rm all}(y)=\int_{\mathbb S^2}\mathcal Y(n;y)\,d\Omega(n)$，$\int d\Omega=4\pi$。则
$$
 \boxed{\begin{aligned}
       \Pi_{I,j}&\longrightarrow P_I ,\\
       \Pi_{I,j+1}T_j-T_j\Pi_{I,j}
                     &=a\ell[P_I,B_{\rm all}(y)]+o(a).
 \end{aligned}}                                                     \tag{1}
$$
$\Pi_{I,j}$ 在实际格上不假设是投影。压到 $S$ 时 $T_j$ 保持 $S$ 与其余部，$I$ 若保持 $S$，故将 $\Pi_{I,j}$ 换成其压缩、$B_{\rm all}(y)$ 换成 $B(y)=4\pi\mathcal C(y)$ 即得同式。压缩后不需要对壳本身作群平均。误差对窗口中任取的 $j$ 一致，只须在右边用 $e_j/a$ 的正底投影代替其极限。

## 准确行固定后的差

第一行就是 C161。用[列与行的同一终止壁](../extended/terminal.md#一张固定的远壁)，有
$$
 \begin{aligned}
      W_3(t_{j+1})T_j&=e^{3\ell}W_3(t_j),\\
      \lambda_{3,t_{j+1}}&=e^{-3\ell}T_j\lambda_{3,t_j}.
 \end{aligned}
$$
点列可在两壳内任选更小的固定壁读，准确换算仍成立。故第二行的左边准确等于
$$
        T_j\lambda_{3,t_j}\big((F_{I,j+1}-F_{I,j}) W_3(t_j)\big).   \tag{2}
$$
$T_j\to1$。由 [C160 (1)](separator.md#相邻两道壳)，可把括号内再乘
$\sum_{\mathcal N}H_v$，只付 $O(d^{2\gamma-10\alpha})=o(a)$。即使本轮的外壳在本单位较远，也可将 $\lambda$ 先换至更大的固定壁读，至多多付固定常数。

固定 $\epsilon>0$，略去距任一边界小于 $\epsilon$ 的活动位置。因 $U$ 是两立方体间的闭壳，所略去的格数至多 $C R^3(\epsilon+\epsilon_d+R^{-1})$。按 [C159 (3)](carrier.md#换回原来的支付) 给各活动一只与中心分离的**固定**比例壁，两枚 $F$ 只用模界，故总费用为 $O(a)(\epsilon+o(1))$。这里要说明当活动自身与壳相交时仍可付该费用。$H_v$ 本身逐值非负，(3) 的左边就是那只四倍自由盒内的期望。先在中心的固定壁给 $W_3$ 作预测，取绝对值，再去掉 $F$ 的模，才切开活动的小盒。常数与 $\epsilon$ 无关。

## 一枚活动的精确值

余下 $z=v/R$ 在两壳间的分离紧集。按 [C115 (2)](shell.md#单枚的整份系数) 与 [C137](hull.md#两种峰)，
$$
          R^3 H_v/a=\tau^*_{v p} W_3(t_j)y+o_m(1)
$$
在半宽小于 $\epsilon h_j/20$ 的定比壁成立，$p$ 是本次字母格长。小壁须避开所有其它读数，$\epsilon$ 在本步固定。于是按位置求和后除以 $a$，代换的全部误差仍为 $o(1)$。

令中心输入 $u$ 有荷 $\chi$，拆 $y=\sum_\theta y_\theta$。配 $y_\theta(z)$ 时两壳的内荷分别为 $\chi,\chi+\theta$。按 [C161 (1)](identify.md#结论)，读数差可换成
$$
                \mathbf1_{\{\chi+\theta\in I\}}
                            -\mathbf1_{\{\chi\in I\}} .
$$
剩下的两点由[准确行 (6)](../extended/terminal.md#带投影的全纯读数)在基点读出。取任一充分大的固定观察球后再换回原单位即可。因两点和输出的能量都是三次，按伸缩恰为
$$
                  |z|_2^{-3}\mathcal Y(z/|z|_2;y_\theta)u .
$$
输出荷为 $\chi+\theta$，所以上述两指示之差即在此矩阵元上取 $[P_I,\mathcal Y]$。此处 $|z|_2$ 为欧氏模。所有极限在固定分离紧集一致。故按 $R^{-3}$ 求和得到相应体积分，再送 $\epsilon\downarrow0$ 无代价。若内立方体沿射线 $n$ 的端点半径为 $r(n)$，则外立方体为 $b r(n)$，有
$$
              \int_{r(n)}^{b r(n)}s^{-3}s^2\,ds=\ell .
$$
这给 (1)。在 $S$ 的两端，三次标签都是[标量初级](../extended/alphabet.md#真格与球图)，$\mathcal Y$ 的压缩与方向无关，值为正三角形的对称张量 $\mathcal C(y)$。立方体的形状没有改变立体角常数。
