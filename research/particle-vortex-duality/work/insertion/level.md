# 从高斯涨落到长度阶的守恒流概率

**条件定理，研究推导待复核。** 采用[整个磁隙管域](tube.md)的全格连续真空流 $X$、$a_2>0$、$0<\mu<\infty$。以下把 $Z_L:F\mapsto X(F(\cdot/L))$ 视作 $\mathbb R^3$ 上的向量随机分布，记
$$
           Q(F)=a_2\int|\operatorname{curl}F|^2,\qquad
           d(F)=\inf_{\phi\in C_c^\infty}\|F+\nabla\phi\|_\infty .
$$
测试均为实光滑紧支。开闭集可用分布的弱或强对偶拓扑。

* 若 $r_L\to\infty,\ r_L=o(\sqrt L)$，则 $Z_L/(r_L\sqrt L)$ 满足速度 $r_L^2$ 的完整大偏差原理，好的率函数为
  $$
      \boxed{\quad
        J_0(Y)=\min_{\operatorname{curl}B=Y}
                          \frac{\|B\|_2^2}{2 a_2}.
          \quad}                                                      \tag{1}
  $$
* 对 $Z_L/L$，有速度 $L$ 的闭集上界
  $$
    \boxed{\begin{split}
         \limsup_{L\to\infty} L^{-1}\log\Pr(Z_L/L\in C)
                         &\le-\inf_{Y\in C}J_\mu(Y),\\
          J_\mu(Y)&=\min_{Y=\operatorname{curl}B+N,\ \operatorname{div}N=0}
                    \left\{\frac{\|B\|_2^2}{2a_2}
                                      +\mu\|N\|_{\rm TV}\right\}.
      \end{split}}                                                     \tag{2}
  $$
  对 $Y=a_2\operatorname{curl}\operatorname{curl}F$ 且 $d(F)<\mu$，每个含 $Y$ 的开集 $O$ 有
  $$
             \liminf_{L\to\infty}L^{-1}\log\Pr(Z_L/L\in O)
                      \ge-J_\mu(Y)=-Q(F)/2 .                         \tag{3}
  $$

这里 $B$ 为实平方可积向量场，$N$ 为有限实向量 Radon 测度，$\|N\|_{\rm TV}$ 用欧氏向量长度，等式与守恒在分布意义下解释，无可行项时取 $+\infty$。式 (2) 中总变差项的系数正是物理磁质量。没有证明在最优表示必须用 $N\ne0$ 时的一般开集下界，特别未将任意实向量测度认作可由一个整数回路事件产生。

## 两个凸共轭

由[固定小剂量式](maxwell.md)，
$$
         \lim_L r_L^{-2}\log\mathbb E
            \exp\{(r_L/\sqrt L)Z_L(F)\}=Q(F)/2 .
$$
由[完整 Maxwell 主项](interior.md)，$L^{-1}\log\mathbb E e^{Z_L(F)}\to Q(F)/2$ 于 $d(F)<\mu$。所以指数上界分别使用
$$
       \sup_F\{\langle Y,F\rangle-Q(F)/2\},\qquad
       \sup_{d(F)<\mu}\{\langle Y,F\rangle-Q(F)/2\}.                   \tag{4}
$$
若 $Y$ 不守恒，两式均为无穷大，因为测试可加任意倍梯度。守恒时第二式等于改用 $\|F\|_\infty<\mu$ 或 $\|F\|_\infty\le\mu$ 的上确界。

第一式是 (1)，由对 $\operatorname{curl}F$ 的平方可积对偶即可。说明第二式的反向。先允许 (2) 中 $N$ 不要求守恒，以 $\widetilde J$ 表此时的极小值。其次水平集是 $L^2$ 弱紧球与向量测度全变差球的弱星紧乘积中闭集的连续像，按分布弱拓扑取值。因此极小值在有限时取到，$\widetilde J$ 凸且下半连续。对任一测试 $F$，
$$
        \sup_Y(\langle Y,F\rangle-\widetilde J(Y))
               =Q(F)/2+\mathbf1^{\infty}_{\{\|F\|_\infty>\mu\}},
$$
最后一项在所示集合内为 $+\infty$，之外为零。这只需分别优化 $B$ 和 $N$，测度项允许在某一位置取与 $F$ 平行的点质量。用凸闭上图的分离定理再取共轭即得 (4) 的第二式在守恒 $Y$ 处等于 $\widetilde J(Y)$。此时 $N$ 必守恒，故得到 (2)。两式的次水平集事实上强紧，因为弱紧球到分布空间的上述映射在球上也强连续。给任意有界光滑测试集，其旋度在 $L^2$ 中、其本身在 $C_0$ 中均预紧，逐个测试的收敛可用有限网格改为在所给集合上一致收敛。

## 指数紧性与上界

记归一化后的读数为 $Y_L$，相应速度为 $v_L$。在任一固定紧盒上，测试的 $C^2$ 范数足够小时，
$$
              v_L^{-1}\log\mathbb E e^{\pm v_L Y_L(F)}
                                                   \le C_{\rm 盒}
$$
于 $r_L/\sqrt L\le1$ 和 $L\ge1$。这用[线性上界 (1)](linear.md)及连续极限，小范数门槛可依赖于盒。若需处理遍历所有紧盒的可数估计，上述小范数可取同一常数，因 (1) 的剂量门槛只需逐个分量小于 $m_0/4$，支撑大小只改变上界常数。也可用固定物理大小的平移盒及其较大光滑切口，生成局部有限覆盖。

按[分布指数紧性](deviation.md#压强界与分布紧性)对每个盒内置切口乘周期平面波，把剂量按 $(1+|k|)^{-2}$ 缩小。若第 $j$ 个盒的所有系数除以 $(1+|k|)^3$ 后限制在 $C(a+j+1)$ 内，违背概率至多 $C' e^{-v_L(a+j)}$，取同形平移盒及固定大 $C$。逐盒逐频求和得到速度 $v_L$ 的指数紧性。各局部系数集合在 $H^{-6}$ 中紧，局部分布经固定单位分割合并回全空间时强连续，因为每组有界测试只遇到有限个盒。于是由 (4) 的单测试指数上界、紧集有限覆盖及指数紧性得所需闭集上界。

## 倾斜与逼近

给定允许的 $F$，在两种归一化上均按 $e^{v_L Y_L(F)}$ 倾斜。由于每一固定测试方向的小实邻域中归一对数矩都趋于 $Q/2$，倾斜后任意有限组测试都指数集中到
$$
                          Y_F=a_2\operatorname{curl}
                                            \operatorname{curl} F .
$$
确实对每个测试 $U$ 用 $F\pm tU$ 两点的对数增压和指数上界，再取充分小的 $t>0$。换回原概率，弱邻域代价至多 $\langle Y_F,F\rangle-Q(F)/2=Q(F)/2$，它也是 (4) 在该点的值。由指数紧性转到强开集，见[强弱开集换算](deviation.md#以横向分片实现压强折点两侧的混合)。这给出 (3)，且允许在 $d(F)=\mu$ 时先换成 $(1-\delta)F$ 再令 $\delta\downarrow0$。

对 (1) 的任一有限代价 $Y$，其最小范数代表 $B$ 在光滑紧支旋度的 $L^2$ 闭包内，因为对此子空间的正交分量旋度为零，可直接删除。取 $a_2\operatorname{curl} F_j\to B$，则 $Y_{F_j}\to Y$ 在分布强拓扑成立，$Q(F_j)/2\to J_0(Y)$。故第一种归一化有完整开集下界。
