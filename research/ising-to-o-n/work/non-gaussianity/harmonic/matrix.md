# 多份真实后验之间的矩阵耦合

**研究推导，待复核。** [两份后验配分](coupled.md)中恒等耦合可以换成预先给定的非局部矩阵，还可同时加入任意固定多份后验样本、每份上的实色线性场与一类同层增边。这里没有对预定矩阵要求空间连续性。关键在于[两份森林积分](contraction.md#两份森林积分)只用每条边各自的行、列积分。

## 结论

用[后验全阶矩](weighted.md#结论)的模型和次序。三维最近邻单位球面，零场，固定有限整数 $N\ge3$，在偶周期磁化率端点取指定周期极限，沿 $3/2<\rho<2$ 宽二荷纪录。取固定精度上限 $T$ 的任意自适应试验，可预给一张有固定空带的真面，$\mathcal F$ 为整份记录。仍以 $m,H$ 表给定同一记录后的匹配高斯均值、协方差，$A$ 为无条件原协方差。

给定 $\mathcal F$ 后取 $h$ 份独立的真实后验样本，记 $X_i=U_i-m$。另取同样份数的独立参考后验，即中心化后各为 $\mathcal N(0,H)$。$h$ 固定。给
$$
       V(X)=\sum_{i=1}^h(v_i^{\mathsf T}X_i+
                   \tfrac12 X_i^{\mathsf T} B_i X_i)
                    +\sum_{i<j} X_i^{\mathsf T}Q_{ij} X_j .
$$
允许
$$
 \begin{aligned}
       Q_{ij}&=t_{ij}P_{ij}+L_{ij},\\
       B_i&=D_i+\sum_{\ell=1}^d a_{i\ell}
                                 P_{i\ell}' A (P_{i\ell}')^{\mathsf T}.
 \end{aligned}
$$
其中 $d$ 固定。$P_{ij},P_{i\ell}'$ 均为预定的实矩阵，各自的行绝对和、列绝对和至多一，允许随格距改变。其余参数可以是看完记录以后的复数、向量或矩阵，$D_i$ 对称，满足
$$
       \max_{i,j,\ell}
       (|t_{ij}|,\|L_{ij}\|_{S_3},\|v_i\|,|a_{i\ell}|,\|D_i\|_{\rm HS})
                                                         \le\delta .
$$
例如可对格点作任意置换、对每点作预定正交变换或在两层取不同的空间平均，固定颜色数产生的有界行列和用常数吸收。

写 $P,Q$ 为真实与参考律。给定任意 $1\le p<\infty$，可取 $\delta>0$ 只依赖 $p,h,d,T$ 及模型、纪录和几何的固定参数，使
$$
 \boxed{\qquad
     \mathcal R(V)=
        \frac{\mathbb E_P[e^{V(X)}\mid\mathcal F]}
             {\mathbb E_Q[e^{V(X)}\mid\mathcal F]},\qquad
     \mathbb E_P\sup_V|\mathcal R(V)|^p\le C,\qquad
     \mathbb E_P\sup_V|\mathcal R(V)-1|^p\to0\quad\text{在 W 下}.
       \qquad}                                                      \tag{1}
$$
W 表方差单位下每个磁标度子列极限满足 Wick 四点。上确界取遍允许的记录后参数，收敛对预定矩阵和试验一致。次数固定的复导数仍可在较小圆盘内使用。分母也可按 $H$ 的块对角直和直接作高斯积分，任一层 $\operatorname{tr}(H B_i)$ 无需有界。

## 一条边所需的估计

先用整盒的 $l=1$。[内部收缩 (1)](contraction.md#结论)中，插入的矩阵 $F$ 只须对其归一核 $f=R^3 F$ 满足
$$
            \sup_x\int |f(x,y)|^{3/2}d\mu(y)
           +\sup_y\int |f(x,y)|^{3/2}d\mu(x)\le C,                 \tag{2}
$$
这里 $x,y$ 包含颜色，$d\mu$ 是 $R^{-3}$ 倍计数。确实在该文 (3) 的 $V_J$ 中用 $|f_e|^{3/2}$ 代替各匹配边，第二份图中对应边的幂仍为 $1/2$。不同边可使用不同的函数，平行边按多重图保留。(6) 的森林凸包证明逐字适用，多重边的两条平行边也算成圈。遇零分母只在所有匹配边非零的部分作 Cauchy 即可。

写 $\mathcal P$ 为任一预定的实矩阵，绝对行列和至多一。把[短距切分](weighted.md#初图磁核的短距部分) $A=F_\epsilon+D_\epsilon$ 在两边乘 $\mathcal P,\mathcal P^{\mathsf T}$。仍有
$$
 \begin{gathered}
     F'=\mathcal P F_\epsilon\mathcal P^{\mathsf T}\succeq0,\qquad
     \|F'\|_{S_3}\le C\epsilon^\eta,\qquad
     \|\mathcal P D_\epsilon\mathcal P^{\mathsf T}\|_{\rm HS}
                                             \le C_\epsilon ,\\
     \text{矩阵 }\ \epsilon^{-\eta}F'\ \text{满足 (2)} .
 \end{gathered}                                                     \tag{3}
$$
最后一项因左乘是各行的有界绝对组合，右乘在行的 $\ell^{3/2}$ 上收缩。$A$ 本身也有同样的断言，取 $\epsilon^\eta=1$。满足 (2) 的归一核在作有限次矩阵合成时只需付常数的指数次，因各行列的一次范数有界，归一核合成正是按 $d\mu$ 积分。故[磁核二次权的证明](weighted.md#初图磁核的短距部分)所用的预解级数也满足 (2)。其中高斯对数余项用 $\|F'\|_{S_3},\|A\|_{S_3}$ 直接求四阶及更高迹。

由 (3)，[附加二次权的全阶界及收敛](weighted.md#结论)允许把 $a V_A$ 换成固定多项 $a_\ell V_{\mathcal P_\ell A\mathcal P_\ell^{\mathsf T}}$ 的和。确实该文的短距估计与预测均值比较只用 (3)、小指数矩和正半定性。长距项的有界二范数足够作无偏估计。系数和范数上界相应缩小固定倍数。

## 选择纯跨层收缩

置 $\Sigma=H^{\oplus h}$，$\mathcal Q$ 为对角块零、上三角块 $Q_{ij}$、下三角块相应转置的对称阵。用 $\Pi$ 表删除对角块。取对角块为零的复对称阵 $J$，满足
$$
            J=\mathcal Q+\Pi\big[J\Sigma J(I+\Sigma J)^{-1}\big].
                                                                    \tag{4}
$$
当 $\delta$ 足够小时，右侧在算子范数 $\le C_h\delta$ 的球上为压缩自映射。确实 $\|\Pi\|_{\rm op\to op}\le2$，$\|\Sigma\|_{\rm op}$ 有界，非线性项及其导数分别为 $O(\delta^2)$ 和 $O(\delta)$。因 $\|\Sigma\|_{S_3}$ 有界且 $\Pi$ 在同一 Schatten 类上至多付二（对角块保留可按各层独立正负号共轭平均），还有
$$
                         \|J-\mathcal Q\|_{S_3}\le C\delta^2 .
$$

现在 $S=J(I+\Sigma J)^{-1}$ 的非对角块恰为所需耦合。将对角块记为 $-F_i$，则
$$
         F_i=\sum_{j\ne i} t_{ij}^2 P_{ij} A P_{ij}^{\mathsf T}
                       +E_i,\qquad \|E_i\|_{\rm HS}\le C\delta^2 .  \tag{5}
$$
下三角使用 $t_{ji}=t_{ij}$ 和 $P_{ji}=P_{ij}^{\mathsf T}$。确实三次以上的级数项至少有两份 $\Sigma$。二次项中 $J_{ij}-t_{ij}P_{ij}$ 的三范数至多 $C\delta$，再配一份 $H$ 即可。最后 $\|H-A\|_{\rm HS}\le C_{T,b}$。结合 (3)，可以在每一层使用附加权
$$
          \Psi_i(X_i)=v_i^{\mathsf T}X_i+
          \tfrac12\left(X_i^{\mathsf T}(F_i+B_i)X_i-
                                 \operatorname{tr}((F_i+B_i)H)\right).
$$

## 各层的矩列

按[纯跨层 Wick 展开](coupled.md#改成纯跨层的-wick-收缩)，先计算 $e^{X^{\mathsf T}S X/2}$，$X$ 在这里表示全部层的拼接。乘回各份 $e^{\Psi_i}$ 和确定性的迹因子，再对各独立后验积分。真实与参考的比值消去同一个行列式和迹因子。留下的两个级数中，分别使用真实或参考的附权矩列 $C^{(i)}$。

给每条层边分配重数 $n_{ij}=n_{ji}\ge0$，$i<j$，写 $k_i=\sum_{j\ne i}n_{ij}$ 及 $n=\sum_{i<j}n_{ij}$。相应一项是沿每条边用 $J_{ij}$ 收缩 $n_{ij}$ 次，把各层的 $C^{(i)}_{k_i}$ 全部收完，再除以 $\prod_{i<j} n_{ij}!$。这是[双层所用的系数](overlap.md#展开独立层的-wick-排序)在每条边上分别展开的结果。其模至多
$$
       \frac{\prod_i\sqrt{k_i!}}{\prod_{i<j} n_{ij}!}
                        \left(\frac{\|J\|_{\rm op}}r\right)^n
                           \prod_i\|C^{(i)}\|_r
       \le \left(\frac{h\|J\|_{\rm op}}r\right)^n
                           \prod_i\|C^{(i)}\|_r .                   \tag{6}
$$
先把收缩矩阵作用在各自的一个端口，每个求和指标只出现两次，按指标逐个 Cauchy 即得第一步。第二步将各层的多项式系数分别开根号。半径 $r$ 选为各层在 $hp$ 阶下能共用者。每个 $n$ 只有固定次多项式个重数表，故 $h\|J\|/r$ 充分小时绝对可和。期望与展开的等式如[恢复两份真实信号](coupled.md#恢复两份真实信号)，先在 $J$ 上乘复标量取系数。参考积分在闭单位盘的一邻域有界于每个固定格距，真实后验在固定记录后有界支撑。

参考层的矩列范数逐记录有确定性上界。其零阶项各为 $1+O(\delta^2)$，因为附加权已减去二次均值，给定记录后其二阶和更高矩可由高斯积分一致控制。因此参考级数逐记录为 $1+O(\delta)$，可使模长至少为 $1/2$。真实级数用 (6) 及 Hölder 即得 (1) 的上界。逐层用真实、参考矩列的差作望远镜求和，W 下得到 (1) 的收敛。上确界再用固定格距的可数稠密选择。

## 直接耦合镜像两侧

另取[两张真层](overlap.md#结论)的几何与 $l,b,b_0,\alpha$，两层直接取独立或关于真面的镜像。未给报告，不扣任何均值。$P$ 是预定实矩阵，行列绝对和至多一。令 $Q=tP$。则该文 (1) 原样成立，(2) 的主项改成
$$
                      \tfrac12 t^2\operatorname{tr}(A P A P^{\mathsf T}).
$$
固定 $b$ 后取充分小的 $|t|$，结论仍有[同格距的精确高斯比较](overlap.md#同格距的精确高斯比较)。

确实任意一项 $P A P^{\mathsf T}$ 或 $P^{\mathsf T} A P$ 的归一核都满足[两份森林积分 (4)](contraction.md#两份森林积分)所需的 $0\le u\le3/2$ 行列界。$u=1,3/2$ 时分别用 $\ell^1,\ell^{3/2}$ 收缩，其他指数用 Hölder 与体积界。更多 $A$ 按一次行列和付 $Cl$。于是原来的两层 Wick 展开中，内部边保持薄层幂，外部边保持绝对值算子界，直接给出所说的 (1)。迹级数中高于二的项均含至少三枚 $A$，用 Schatten Hölder 及原来的 $\operatorname{tr} A^3$ 即可。对 W 的固定阶比较，将每条外部边按 $B_{12}=tP+O(t^2)$ 展开，余核满足上述归一行列界。对 $P$ 边的两个端点，用权 $R^{-3}|P(x,y)|$ 积分，这份测度的两边缘均被原位置测度支配。故任一侧的不同标号近碰撞体积仍为 $O(\delta_0^3)$，$\delta_0$ 为所去掉的定标距离。取 $\rho(1+\epsilon)<2$，所有其余边的归一核由 Jensen 或 Hölder 仍有一致的 $3(1+\epsilon)/2$ 次行列积分界。由[原来的去尾论证](overlap.md#同格距的精确高斯比较)，结论随之成立。
