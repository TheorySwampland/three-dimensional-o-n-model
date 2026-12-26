# 任一非高斯实现列都在一次局部三次预测上严格胜过全格线性预测

三维最近邻零场自由 XY 取 $\beta_\chi$。令 $G(x)=\mathbb E(s_0\cdot s_x)$，$X_L=\sum_{Q_L}G$，$b_L^2=X_L/L^3$。取一条沿 $L\to\infty$ 在该单位上收敛到非高斯磁场的列。任意非高斯实现列均可再取这样的子列，相差正常数。这里**不需要**全格距极限、柱曲率界或标度律。以下为研究推导，待复核。

## 结论

在任意报告域 $H$ 上读
$$
                  Y_i=\sqrt\lambda\,s_i+W_i,\qquad
                  \lambda=t/X_L,\qquad 0<t_0\le t\le t_1<\infty .
$$
$W_i$ 是独立二维标准高斯。记 $m_i$ 为第一分量 $s_i^1$ 对整份报告的真实预测，$m_i^{\rm lin}$ 为对所有报告分量的最佳线性预测。取全格报告时，有一张仅用距原点 $O(L)$ 格步内的第一色报告的**单个线性窗** $U_L$，其指定平移可依赖 $L,t$，满足
$$
             |\mathbb E[(s_0^1-m_0^{\rm lin})U_L^3]|
                                   \ge c\, b_L,\qquad
                       \mathbb E|U_L|^6\le C .
                                                                    \tag{1}
$$
因此只在全格最佳线性预测上追加一个 $U_L^3$ 的倍数，就能令均方误差再降 $c' b_L^2$。特别有
$$
          \boxed{\qquad
             \mathbb E|m_0-m_0^{\rm lin}|^2\ge c'b_L^2 .
             \qquad}                                               \tag{2}
$$

若 $H$ 是边长 $R\ge C_0 L$ 的有限原格立方体，$C_0$ 为合适的固定常数，记 $\Sigma_H$ 为原始真角向量 $s_H$ 的协方差矩阵。则
$$
 \boxed{\begin{aligned}
       \lambda\sum_{i\in H}\mathbb E|m_i-m_i^{\rm lin}|^2
                                          &\ge c(R/L)^3,\\
       D\big(\mathcal L(Y_H)\Vert
                        \mathcal N(0,I+\lambda\Sigma_H)\big)
                                          &\ge c(R/L)^3 .
 \end{aligned}}                                                     \tag{3}
$$
这两项给出了带噪观测里可直接辨别的非高斯贡献，参考已经匹配完整二点。先验始终为全格自由态的边缘。

## 一个有四阶亏损的差窗

记 $f_L^0(x)=L^{-3/2}f(x/L)$，取固定非零非负光滑紧支函数 $f$。由[非高斯与四窗](../../os/gaussian.md)，
$$
            \limsup_L\kappa_4\left(X_L^{-1/2}
                        \sum_x f_L^0(x)s_x^1\right)<0 .
$$
取 $a=\lfloor A L\rfloor$，$P_a$ 为 $Q_a$ 上的均匀格平均卷积，以 $A$ 为充分大的固定常数。改取
$$
                               f_L=(1-P_a)^2 f_L^0.
$$
同一严格亏损保持。事实上，$P_a f_L^0$ 和 $P_a^2 f_L^0$ 都支在半径 $C a$ 内，逐点至多 $C L^{3/2}/a^3$。各自相应自旋和除以 $\sqrt{X_L}$ 后，方差至多 $C (L/a)^3 X_{C a}/X_L\le C'/A$，用[滑动红外](../../infrared/scale.md#fejér-核与滑动红外界)。[实色 Wick 界](../../os/cluster.md)给固定高阶矩同一范数上界，故可先选 $A$ 大再固定。

先设 $H$ 包含 $f_L$ 的支撑。置
$$
                   U=\sum_i f_L(i)Y_i^1 .
$$
于是 $\kappa_4(U)\le-c t^2$，因独立高斯无四次累积量。$U$ 的六次矩一致有界，直接用 $\|f_L\|_2\le C$ 及同一磁窗矩界。

## 只需一次三次项

先用有限报告域。写 $C=(G(i-j)/2)_{i,j\in H}$，$Y^1$ 是第一色表。两色线性空间正交，所以
$$
        \sqrt\lambda\,m^{\rm lin}
                         =\lambda C(I+\lambda C)^{-1}Y^1 .
$$
令 $D_i=\sqrt\lambda(m_i-m_i^{\rm lin})$，$h=(I+\lambda C)f_L$。则
$$
                 \boxed{\quad
                   \sum_i h_i\mathbb E[D_i U^3]=\kappa_4(U).
                         \quad}                                    \tag{4}
$$
由 $D=(I+\lambda C)^{-1}Y^1-\mathbb E[W^1\mid Y]$，第一项给 $\mathbb E U^4$，第二项按高斯分部积分给 $3(h,f_L)\mathbb E U^2$，而 $(h,f_L)=\mathbb E U^2$。还由投影空间嵌套，
$$
                        \mathbb E D D^{\mathsf T}\preceq\lambda C.
                                                                    \tag{5}
$$

为把 (4) 限制到有限比例的局部项，以下给出空间界。$h$ 就是全格卷积 $f_L+\lambda G*f_L/2$ 截到 $H$。在 $|x|_\infty\le C_1 L$ 上有 $|h_x|\le C L^{-3/2}$，用系数上界和 $X_{C_2L}\lesssim X_L$。$C_1$ 充分大时，对 $r\ge C_1L$，有
$$
                \sup_{r\le|x|_\infty\le2r}|h_x|
                       \le C L^{-3/2}(L/r)^5 .                     \tag{6}
$$
确实，$(1-P_a)$ 是对称二阶差分的一半的平均，符号取反。对 $(1-P_a)^2 G$ 作四次差分，按[分离点四阶差商](../../ward/flux/chart.md#结论)，模至多 $C(a/r)^4 X_r/r^3$。长度 $O(a)$ 的位移可逐轴拆成单位步，对每段二阶差使用两枚一阶差，全部中间点仍距零至少 $r/2$。乘 $\lambda\|f_L^0\|_1\lesssim L^{3/2}/X_L$，用 $X_r/X_L\lesssim(r/L)^2$ 即得 (6)。特别 $\|h\|_1\le C L^{3/2}$，$\|h\|_2\le C$。

以 $h^{(r)}$ 表 $h$ 在上述二进壳的限制，由 (5)、(6) 及二点行和，
$$
         \mathbb E|(h^{(r)},D)|^2
             \le C\lambda X_{4r}\|h^{(r)}\|_2^2\le C'(L/r)^5.
$$
乘 $U^3$ 后按 Cauchy 并对各壳求和，可取固定 $C_3$ 使 (4) 中只保留 $Q_{C_3L}$ 内的点时，左侧绝对值仍至少为 $c t_0^2/2$。这是对所有包含窗支撑的有限 $H$ 一致的。

## 单点、体积与相对熵

沿报告域增加到全格，真实预测和线性预测分别由条件均值鞅和嵌套闭线性空间投影在均方收敛。故刚得到的有限比例盒下界保持。用 $\|h\|_1\le C L^{3/2}$，盒内至少有一个 $x$ 满足
$$
              |\mathbb E[D_x U^3]|\ge c'L^{-3/2}.
$$
同时平移使 $x$ 为原点，取相应的平移窗为 $U_L$。因 $U$ 已由报告给出，$m_x$ 可换回 $s_x^1$，除以 $\sqrt\lambda$ 即证 (1)。用最小二乘加这一项，均方误差的下降恰为 (1) 左侧平方除以 $\mathbb E U_L^6$。

在有限盒 $H$ 中，改用 $\|h\|_2\le C$ 和 Cauchy，得每个内含的 $Q_{C_3L}$ 中
$$
                   \sum_{i\in Q_{C_3L}}\mathbb E|D_i|^2\ge c'>0 .
$$
可在 $H$ 内排下至少 $c(R/L)^3$ 个互不相交的平移盒，这就证明 (3) 第一式。

最后取相对熵对 $t$ 的导数。因为真实报告和匹配高斯的对数参考差是二次多项式，(3) 第二式左侧等于真实报告及匹配高斯各自相对纯噪声的熵差。用[条件均值导数](../entropy/posterior.md#两类观测)，高斯的后验预测正是同一线性预测，其二阶矩只看协方差。由正交性，导数恰为
$$
      \frac1{2t}\sum_{k=1,2}\sum_{i\in H}
              \lambda\,\mathbb E|m_i^k-(m_i^k)^{\rm lin}|^2 .
$$
用 $[t_0/2,t_1]$ 的第一式并在 $[t/2,t]$ 积分，得第二式。推导中 $t_0,t_1$ 固定，可同时应用于随 $L$ 变的 $t$。
