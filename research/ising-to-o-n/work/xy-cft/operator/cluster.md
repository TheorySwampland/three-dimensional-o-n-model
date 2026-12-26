# 每一点只用自己附近的无标号开簇

**条件原格推导，待复核。** 另给[一轴振幅恢复](axis.md)中的 W 和标准柱曲率 H。这一版不用振幅，也不必给同一簇在观测盒外的接线。把白表后验协方差化成**局部开闭**的后验协方差。白表保持原来的双色自旋报告，后验始终按这份真报告计算。

## 可见的号

取两个固定有界长方体 $D\Subset D^+$，沿用 $N,w=N^{-3/2}/\sqrt{g_N}$、$q=2\Delta$。在 $D^+$ 内读
$$
                  Y_i=\sqrt{t_i}\, w s_i+W_i,\qquad
                              0<c_0\le t_i\le C_0 .
$$
可在另一固定有界盒内增加任意同类报告，精度有共同上界。给原自旋用[普通两色 FK](../erasure/radius.md#单边估计)独立补开，噪声仍独立。取
$$
          \frac{3-2\Delta}{3-\Delta}<\kappa<1,\qquad
                R=\lfloor N^\kappa\rfloor .
$$
对 $i/N\in D$ 及颜色 $a$，令 $C_i^a$ 为只沿 $Q_R(i)$ 内本色开边到达的簇，$H_i^a$ 为其触及边界的事件。设置
$$
   T_i^a=w s_i^a,\qquad
   F_i^a=\frac{\pi w}4\mathbf1_{H_i^a}
                 \operatorname{sgn}\left(\sum_{j\in C_i^a}
                                           \frac{Y_j^a}{\sqrt{t_j}}\right).
$$
则对任意固定 $1\le p<\infty$，
$$
 \boxed{\qquad
      \left\|\left\|\operatorname{Cov}(T\mid Y)
                        -\operatorname{Cov}(F\mid Y)
              \right\|_{\rm HS}\right\|_{L^p}\longrightarrow0 .
       \qquad}                                                     \tag{1}
$$
只须使用 $O(N^{\kappa-1})$ 的物理邻域。右边的 $F$ 对给定报告后只剩各点所需的本色开闭未知。此处的协方差是**对这些未知开闭求的**，并非把开闭另给报告接收者后的量。

## 给出局部簇即可赋号

写 $\sigma_i^a=\operatorname{sgn}s_i^a$、$r_i^a=|s_i^a|$。在触壁事件上，由[局部体积下尾](../erasure/thin.md#未标记横簇的局部体积下尾)，除去比 $N$ 的任意负幂小的概率，有
$$
             |C_i^a|\ge\sum_{j\in C_i^a}r_j^a
                              \ge R^{3-\Delta-\epsilon}
$$
对任意固定小 $\epsilon>0$。给定全开闭而未给振幅后，在每点给定其它振幅时 $r_i^a\ge1/2$ 的概率一致离零，见[簇分区的上界](divide.md#只用分区的上界)。同一论证给 $\sum_{j\in C_i^a}r_j^a\ge c |C_i^a|$，除去概率 $C e^{-c'|C_i^a|}$。可先在有限自由图作条件估计，局部簇由有限条边给定，故送全格无碍。此时报告和的均值乘本色号至少 $c w |C_i^a|$，噪声方差至多 $c_0^{-1}|C_i^a|$。因为
$$
             w^2 R^{3-\Delta-\epsilon}
                  = N^{-3+2\Delta+\kappa(3-\Delta-\epsilon)+o(1)}
$$
以严格正幂增长，所有所用点可同时正确赋号，错误概率小于任意负幂。因而在 (1) 中可先以真实 $\sigma_i^a$ 替代多数号，原格坐标数和向量模都只有多项式代价。

## 两种被删除的向量

逐点将 $T-F$ 分成下列两项及刚才的赋号误差，
$$
        B_i^a=w(s_i^a-\pi\sigma_i^a/4),\qquad
        D_i^a=\tfrac{\pi w}4\sigma_i^a\mathbf1_{(H_i^a)^c}.
$$
对 $J=B,D$ 各取两份独立真实样本，记为 $J,J'$。有
$$
             E\langle J,J'\rangle^2=\|E J^{\otimes2}\|_{\rm HS}^2
                                  \longrightarrow0 .                \tag{2}
$$
对 $B$，由[三次以上谐波](../risk/binary.md#二值磁窗)，同色二点绝对值至多 $C w^2 G(i-j)^3$，异色为零，平方和至多 $C N^3 w^4=o(1)$。对 $D$，先固定开闭和振幅，号按各全图簇独立公平。若 $H_i^a$ 不发生，该点全图簇包含在 $Q_R(i)$ 内。因此二点在距离超过 $R$ 时为零，在其它位置不超过 $C w^2 E[\sigma_i^a\sigma_j^a]\le C' w^2 G(i-j)$，用[符号矩 (4)](../risk/mask.md#混合符号矩)。异色仍为零。二点平方的归一和在 $R/N\to0$ 的带内由[强平方收敛](../endpoint/strict.md#结论)趋零。

上述两向量各有全部固定阶的重叠指数矩，
$$
                    \sup_N E e^{L|\langle J,J'\rangle|}<\infty
                                       \qquad(L<\infty).            \tag{3}
$$
事实上在 $D$ 的任一项混合矩中，固定全图开闭及振幅后，签号平均只留下每个带色簇内个数均偶的项，删掉所有不触壁指示函数即可用未截断符号矩上盖。对 $B$，写成 $\sigma_i^a$ 乘有界振幅函数，取绝对值也可用相同方法上盖。再由[混合符号矩 (4)](../risk/mask.md#混合符号矩)，真号张量逐项至多同阶单色磁张量乘 $C^k$。允许两色在同一点同时出现，该证明只用两组坐标各自的点列。用[磁张量阶乘增益](../arm/moment.md#全阶与报告)得到
$$
                    \|E J^{\otimes k}\|_{\rm HS}
                      \le C^k(k!)^{1/2-\epsilon_0},
$$
连同 $e^{|x|}\le e^x+e^{-x}$ 给 (3)。

## 回到没有给开闭的整表

写 $S$ 为全部观测信号，$Y=S+W$，$p(Y)$ 为其对纯噪声 $\gamma$ 的密度。高斯积分给
$$
 \int\left\|p(y) E[J^{\otimes 2}\mid Y=y]\right\|_{\rm HS}^2
                                       \,d\gamma(y)
        =E\left[e^{\langle S,S'\rangle}\langle J,J'\rangle^2\right]
                                      \longrightarrow0 .            \tag{4}
$$
对 $S$ 有与 (3) 相同的重叠界，故用 (2)、(3) 与一致可积性即可。该式立即控制真实律下一阶后验范数，因为分母被报告密度消去。若取更高矩，只须对分子使用[带插入的 Hermite 估计](../arm/moment.md#全阶与报告)。所用 $E[J^{\otimes2}\otimes S^{\otimes k}]$ 的范数平方为两份重叠乘积的均值，用 Cauchy 及阶乘增益得到 $C^{k+1}(k!)^{1/2-\epsilon_0}$，可减小 $\epsilon_0$。该文的正负密度矩因而给任意高的固定阶上盖，再插值即得 (4) 所对应的真实律任意固定阶收敛。

最后对给定 $Y$ 后的两个向量 $P,Q$ 有
$$
   \|E[P Q^\top\mid Y]\|_{\rm HS}^2
       \le \|E[P P^\top\mid Y]\|_{\rm HS}
          \|E[Q Q^\top\mid Y]\|_{\rm HS} .
$$
这是在条件独立双样本中对两枚重叠作 Cauchy。取中心化向量后也成立。将 $T$ 和所删向量逐项代入，用 $T$ 的条件二阶矩在固定盒上有各阶上盖，即得 (1)。特别只用 (2)–(4) 的 $B$ 项，不假设 H，就可在同一真实报告后将协方差中的自旋全部换成 $\pi/4$ 倍的两色真号。

(1) 允许在原格固定几何上代换单时刻算子范数，再送格距。仍须估计开闭的真实后验相关，它可能跨越许多自然盒。这里只取得读数的局部表示。
