# 短段起点的截幅读数与自由槽

**研究推导，待复核。** 验证[短段响应 (2)](../positive/response.md#起点的两份估计)中只用一份起点指示的两个估计。允许每个目标读数先截幅，再求平移差。低次时将自由槽分频，在总频率很高的部分只需读数有界。在较低的频率上，自由槽都可用支撑很小的局部基向量表示，因而保留的目标读数仍能一起作消矩。较高次时，另取一次仅使用后方资料的粗格筛选。这个起点筛选和长段筛选不必互相包含。

## 条件和结论

采用[额外报告](../positive/retake.md#设定)的三维最近邻 $N=3,4$、周期端点零场 $\mu$、开关先验 $\nu$、二荷纪录及归一化。这里
$$
   \rho=1+\eta,\quad b_s\lesssim b_R(R/s)^\rho,\quad
   Y=R^3b_R^2,\qquad X=R/n\ge n^{1/1000}.
$$
取一份[长段试验](../positive/response.md#参数)以及其中一份短段。短段开始时的实际资料 $\mathcal Y_a$ 允许含开关，记 $E_a$ 为原先验下的相应条件期望。取真面为 $x=0$，以 $\mathcal P$ 表该面及后方全部真实自旋。早期报告和开关磁窗只用该侧自旋以及独立的种子。于是给出 $\mathcal P$ 后前方的预测就是零场的。目标中心在 $x=D$，短段的全部自由槽取自预定点集 $\mathcal S$，满足
$$
       D\asymp X n^{\delta_0},\qquad
          cX\le x\le D-cX\quad (x\in\mathcal S).
$$
位置总直径 $O(R)$，$c>0$ 固定。写 $Q=q_{\mathcal S}/\sqrt Y$。

设 $G$ 为长段保留事件，$T_a^G(z)$ 为 $\log E_a^G e^{z\cdot Q}$ 的三次截断，$E_a^G$ 再给出 $G$。令 $W_j$ 为
$$
          \mathcal W(z)=\exp(z\cdot Q-T_a^G(z))
$$
在原点的 $j$ 阶导数，不除阶乘。使用的长段条件只有
$$
       E_a\mathbf1_G\ge 1/2,\qquad
       \|K_b^G(Q)\|_{S_4}\le C n^{-(1-\delta_0)\delta/2}
                                         \quad (b=2,3),             \tag{1}
$$
其中 $K_b^G$ 是相应累积量，按一槽对其余槽展开。$\delta$ 是长段的区间标号指数。后一条件由[停止前的低阶界](junction.md#参数)给出，因全部自由槽可放入有界个长度 $O(D)$ 的二进区间。这里 $G$ 可读取未来。

按[短段的参数](../positive/response.md#只保留较高次数的试验)取
$$
 \begin{gathered}
   M=\lceil n^d\rceil,\qquad m=2\lceil n^\beta/2\rceil,
        \qquad 0<\beta<\alpha<d,\\
   \kappa<d<\min\{1/(4A+4),\delta/1000\},\qquad
           0<\delta_0<\beta/10 .
 \end{gathered}
$$
长段的 $A$ 已取到充分大。$\eta>0$ 最后取得充分小，允许依赖上述常数。以下 $v_1,v_2$ 是两个正的固定半径，可用该页取值，$n$ 充分大的门槛可依赖它们。

在至多 $Cn^2$ 个中心上取[同页窗口](../positive/retake.md#设定) $A_i$，支撑半径至多 $c'X$，$c'$ 充分小。允许改成任意支撑在相应窗口的局部函数 $U_i$，仅要求
$$
       |U_i|\le n^{0.001\beta}.
$$
特别可取 $A_i$ 在此高度的双侧截幅。给定切向 $y$，取
$$
       T_i=\sum_t a_{i,t}\tau_{t e_y}U_i,\qquad
                      F_J=\prod_{i\in J}T_i .
$$
位移 $t$ 为偶数，$|t|\le C X n^{\delta_0/2}$，权的总绝对量至多 $C_k$，对低于固定 $k$ 次的多项式消矩。$|J|=m$，其中不同中心的 $y$ 坐标相隔至少 $5D$。

对任意预定 $P$，取固定的 $k$ 充分大。存在一份指示 $h$，只用 $\mathcal P$ 和 $\mathcal Y_a$，对全部 $J$ 相同，满足 $\Pr_\nu(h=0)\le e^{-n^\xi}$，某个固定 $\xi>0$。除 $\nu$ 概率 $O_P(n^{-P})$ 的历史外，在 (1) 成立时同时有
$$
 \boxed{\begin{aligned}
      \sum_{j=0}^M
        \frac{\|E_a[h W_jW_j^\top]\|_{S_4}}{j!\,v_1^{2j}}
                              &\le e^{n^\alpha/8},\\
      \sum_{j=0}^M
          \frac{\|E_a[hF_J W_j]\|_{\rm HS}}{\sqrt{j!}\,v_2^j}
                              &\le n^{-0.02\beta m}
                                     \quad\text{对全部可用 }J .
 \end{aligned}}                                                    \tag{2}
$$
这里 $\xi$ 不需大于 $\beta$。第一式也可用于整个直和的四阶 Schatten 范数，因为正矩阵 $E_a[hYY^\top]$ 的非零谱等于从各阶到条件二阶空间的算子和其伴随反向相乘的非零谱，反向相乘恰为每阶正矩阵之和。两式都容许各阶再乘任意模不超过一的确定性对角权，特别是该响应估计所用的 $\sqrt{\rho_j}$。

## 不带目标的粗界

记
$$
       V(z)=\log\mu e^{z\cdot Q},\qquad
       \mathcal A(z)=e^{z\cdot Q-V(z)} .
$$
下标仍表示原点导数。由[真面投影 (1)](fine.md#设置和结论)取 $W=D$，$g\asymp X$，不指定任何高频槽，得到
$$
      \big\|\|E_\mu[\mathcal A_j\mid\mathcal P]\|_{\rm HS}
                    \big\|_{2,\mu}\le n^{Cj}\qquad(1\le j\le2M).
$$
因为 $R/D,D/X,j$ 都至多是 $n$ 的固定幂。用开关先验相对零场的自旋边缘二阶密度、条件 Jensen 及 Markov，除 $O_P(n^{-P})$ 的历史外，
$$
      \|E_a[h\mathcal A_j]\|_{\rm HS}\le n^{C_P j}
                  \qquad(1\le j\le2M) .                          \tag{3}
$$
这里可先将真面预测取范数再给实际资料作条件期望，故一切仅用后方的 $0\le h\le1$ 同时成立。下文的粗界常数与截幅标记的消矩阶 $k$ 无关。

两列表的恒等式为
$$
  E_a[\mathcal A(z)\mathcal A(w)]=(E_a\mathcal A)(z+w)
                         e^{V(z+w)-V(z)-V(w)} .
$$
取每列 $b\le3$ 次导数，余表用 (3)，跨列的零场累积量块用[不分频的算子界](fine.md#设置和结论)或[低阶核](../positive/bulk.md#低阶核)。因此对任意单位方向 $L$，
$$
          (E_a|\langle L,\mathcal A_b\rangle|^2)^{1/2}
                                         \le n^{C_P}.              \tag{4}
$$
按 (1) 及 Cauchy，$\|E_a^G\mathcal A_b\|_{\rm HS}\le 2n^{C_P}$。在 $\log E_a^G\mathcal A$ 逐阶求导，故 $T_a^G-V$ 的前三阶导数都有同型 Hilbert–Schmidt 界。四阶至 $2M$ 阶的零场核用[全盒估计](../positive/bulk.md#结论)，得到
$$
       \|(\exp(V-T_a^G))_j\|_{\rm HS}\le n^{C_P j}
                                      \quad(1\le j\le2M).
                                                                    \tag{5}
$$
分拆及排列至多损失 $(Cj)^{Cj}$。

由 $\mathcal W=\mathcal A\exp(V-T_a^G)$，(3) 对 $\mathcal W$ 也成立。把两列恒等式中的 $\mathcal A,V$ 换成 $\mathcal W,T_a^G$，余表用这个界，跨列二、三阶块用 (1)，按[四阶 Schatten 范数的乘法](junction.md#四阶-schatten-范数)可得
$$
       \|E_a[hW_jW_j^\top]\|_{S_4}^{1/2}\le n^{C_P j}
                                      \quad(1\le j\le M).          \tag{6}
$$
在两列恒等式的期望里加入同一个 $h$ 时，右端只需把余表换成带 $h$ 的期望。这里没有要求未校正的三阶核具有有界的 Hilbert–Schmidt 范数。

## 自由槽少于目标数的一半

证明对每个给定的 $B_0>0$，固定 $k$ 充分大时，除概率 $O_P(n^{-P})$ 外，
$$
       \|E_a[hF_J\mathcal A_j]\|_{\rm HS}\le n^{-B_0m},
            \qquad 0\le j<m/2                                      \tag{7}
$$
对所有 $J$ 和后方权都成立。先在零场证明真面投影的二阶界。

按[极细频带的算子界 (5)](subspace.md#极细一端的算子界)取每槽的二进分解。这一次全部槽只用该页的例外槽版本。在边长 $d_0\asymp X$ 的完整二进格胞开始，令 $d_0\le cX/100$，把 $\mathcal S$ 扩成碰到的整胞，最后再压缩。用逐奇偶类、固定次数的多项式投影 $P_s$，次数取足以应用[多槽估计](fine.md)。每份频带是 $P_{d_0}$ 或 $P_{s/2}-P_s$，相应边长分别为 $d_0$ 或 $s$。给一份乘积频带，写 $d_i$ 为第 $i$ 槽的边长，$A_{\boldsymbol d}$ 为压到该份的零场 $\mathcal A_j$。记
$$
                 D_{\boldsymbol d}=\sum_i\log_n(R/d_i).
$$
有
$$
       \left\|\,
       \left\|E_\mu[A_{\boldsymbol d}A_{\boldsymbol d}^{\top}
                         \mid\mathcal P]\right\|_{\rm op}
                    \,\right\|_{2,\mu}
                        \le n^{Cj-c_1 D_{\boldsymbol d}}             \tag{8}
$$
某个 $c_1>0$。具体可用两列 $\mathcal A$ 的恒等式对 $\mathcal P$ 取条件期望。余表用[真面频带界 (1)](fine.md#设置和结论)取 $W=D,g=cX/2$；固定一个小的正指数，例如 $1/20$，只对 $d_i\le\min(g/8,W(R/W)^{-1/20})$ 且为差分的槽用增益。跨列块对相同的槽用该页 (2)。每个遗漏的 $R/d_i$ 和全部 $R/W$ 都至多为 $n$ 的固定幂。取算子范数的乘积后，在真面上只须对余表取二阶矩。因此与该[频带证明](subspace.md#极细一端的算子界)相同，分拆数和全部遗漏的代价都计入 $n^{Cj}$。

### 总频率高的部分

给任意单位方向先对 $\mathcal P$ 用条件 Cauchy，取方向上确界。于是
$$
    \big\|\|E_\mu[F_J A_{\boldsymbol d}\mid\mathcal P]\|_{\rm HS}
             \big\|_{2,\mu}
        \le (C_k n^{0.001\beta})^m n^{Cj-c_1D_{\boldsymbol d}/2}.
$$
这里使用 $F_J$ 的确定上界，与目标的具体形式无关。每槽有 $\sum_{d_i}(d_i/R)^{c_1/4}\le C$，故对 $D_{\boldsymbol d}>B_1m$ 的频带求和可得到任意指定的 $n^{-B_2m}$，只须 $B_1$ 充分大。$B_1$ 可先于 $k$ 选择。

### 其余频带

现在 $D_{\boldsymbol d}\le B_1m$。频带数至多 $(C B_1m\log n+2)^j$，每份的维数至多 $C^j n^{3B_1 m}$。各槽取逐格胞正交基。因此在每个乘积基向量上，$\mathcal A_j$ 只需要 $j$ 枚线性插入 $L_i\cdot Q$，其中 $\|L_i\|_2=1$，各支在一枚边长 $\le d_0$ 的格胞内。按[正权的矩 (2)](../positive/distant.md#未投影的加权和)和全盒核的行和至多 $CY$，有
$$
                         \|L_i\cdot Q\|_{p,\mu}\le C p .
$$
由多线性，应用到乘积基向量的 Appell 张量是这些读数的 Appell 乘积。记为 $Z$。当 $j=0$ 时只有一份空乘积 $Z=1$。

按整面 Markov 性，对反射 $\Theta$ 有
$$
         \big\|E_\mu[F_J Z\mid\mathcal P]\big\|_2^2
                        =\mu[(F_J Z)\Theta(F_J Z)].
$$
若某一目标的 $y$ 坐标离一枚线性插入的格胞中心在该轴上不到 $2.2D$，则在两侧都暂不对该目标用消矩。每枚线性插入最多使一个目标如此。保留的目标共有至少 $2(m-j)>m$ 枚，两侧分别计数。按[标记的几何](../positive/orthogonal.md#标记与分拆)，这些目标沿 $x+y$ 的支撑投影分别与其余插入相隔至少 $c_1'D$。具体地，两侧同标号的差是 $2D+o(D)$。两个目标不同标号时，从 $5D$ 扣除至多 $2D+o(D)$。与任一格胞比较时则从 $2.2D$ 扣除至多 $2D+o(D)$。所有支撑直径和平移均为 $o(D)$。

将 $Z,\Theta Z$ 展开，所得普通矩的系数及组合数连同各读数用 Hölder 的代价至多 $(Cm)^{Cm}$。对保留的目标用[分离插入的消矩 (5)](../positive/branching.md#分离的消矩误差)，其余目标只按绝对系数，于是
$$
       \big\|E_\mu[F_J Z\mid\mathcal P]\big\|_2^2
        \le (Cm)^{Cm}(C_k n^{0.001\beta})^{2m}
                              (C_k n^{-k\delta_0/4})^{m}.
$$
先给 $B_2$ 和 $B_1$，再选固定的 $k$，支付全部维数和频带数以后，仍可在二阶范数上得到 $n^{-B_2m}$。同高频部分合计，由开关密度二阶界、条件 Jensen 和 Markov，再支付全部 $\le(Cn^2)^m$ 个表及 $m$ 个阶数即得 (7)。如在 (3) 中，最后给实际资料作投影前可先取真面预测的范数，故仍允许任一后方权。

## 余下各阶的同一次筛选

令 $m/2\le j\le M$。在[粗细混合](subspace.md#结论)和[恢复坐标](fold.md#设定及结论)中取
$$
      W\asymp D,\qquad g\asymp X,\qquad
          N=R/W,\qquad A_j=2+\log_j N .
$$
不取例外槽，不用同面层。$W/g\lesssim n^{\delta_0}\ll j^3$。$A_j$ 在固定的 $[1/(2d),4/\beta]$ 内，下端已经充分大。所引估计可在此范围一致使用。具体地，[镜像矩 (2)](exchange.md#平移校正)中的 $W/g\le N^\sigma$、$Cj\le N^{\kappa_*}$ 和[薄层核 (5)](fold.md#仍有许多槽在薄层的零场累积量)转成 $j^{-100r}$ 的条件按下端选取。其余损失 $N^{C(\epsilon'+\eta)j}$ 和粗估计里的 $N^C$ 按上端选取。这里 $\epsilon'>0$ 是该镜像矩中的格胞指数，与划分高低次数试验的指数无关。把 $\epsilon',\eta$ 取充分小即可。

将全部候选普通槽按二进深度扩充到[完整格胞](exchange.md#设置)，记相应粗坐标的直和为 $U$。用[粗格筛选 (3)](../positive/prune.md#一段内的结论)在时段只含起点 $a$ 的情形，实际资料为 $\mathcal Y_a$，真实资料再给出 $\mathcal P$。该处起点和终点相同，实际中心移动为零。每层的 $R/w\le C j^{A_j+1}$，层数 $O(\log j)$，所以[同页的适用条件](../positive/prune.md#适用的粗格)成立。这里要求在实际历史下逐点揭示仍有正关联，正是[开关先验及逐点倾斜](../cascade/switch.md#两个相反方向的开关)的用途。

让 $h$ 为这些 $j$ 所给指示的交，只用 $\mathcal P$ 和 $\mathcal Y_a$。失败率之和至多 $e^{-n^\xi}$，某个固定 $\xi>0$。除去同样形式的小概率，全部 $j$ 同时满足
$$
    \left(E_a^{\otimes2}hh'
          |(m_U-u)\cdot(m'_U-u)|^{2r}\right)^{1/(2r)}
               \le j^{0.53},\qquad 1\le r\le 2j ,
$$
其中 $m_U=E_\mu[U\mid\mathcal P]$、$u=E_a U$，撇表示在同一实际资料下的独立样本。取交只会减小非负矩。另由 Markov，除指数小例外外，$E_a(1-h)\le e^{-n^\xi/2}$。

### 长段的中心可以保持不动

现在证明，同时对 $m/2\le j\le M$ 有
$$
        \|E_a[hW_j W_j^\top]\|_{S_4}^{1/2}
                                     \le j^{0.38j}                  \tag{9}
$$
除去的实际历史总概率为 $O_P(n^{-P})$。这里引用[恢复坐标 (3)–(4)](fold.md#设定及结论)的证明并说明 $G$ 与 $h$ 没有包含关系时所需的变化。

由 $d<\delta/1000$，(1) 给出该处需要的 $j^{-200}$，甚至可用四阶 Schatten 范数。先按所引页 (3) 估计
$$
          \Phi(z)=\mathcal A(z)e^{-z\cdot E_a Q},
                  \qquad Z_a(z)=E_a[h\Phi(z)].
$$
其结论只需上面的交叠界。允许对各个 $j$ 分别取任意固定的 $O(j^{-P'})$ 例外，再用 $j\ge m/2$ 选择充分大的 $P'$。

在[低阶校正的升幂](fold.md#低阶校正的升幂估计)处，对 $b=1,2,3$ 及该处方向 $L$ 用 $p=2\lfloor j/(2b)\rfloor$，将原 Jensen 步换成
$$
 \begin{aligned}
     |\langle L,E_a^G\Phi_b\rangle|
       &\le 2\big(E_a[h|\langle L,\Phi_b\rangle|^p]\big)^{1/p}
               +2 E_a[(1-h)|\langle L,\Phi_b\rangle|]\\
       &\le 2\big(E_a[h|\langle L,\Phi_b\rangle|^p]\big)^{1/p}
                               +n^{C_P}e^{-n^\xi/4}.
 \end{aligned}
$$
第二项用 (3) 的一阶及 (4) 逐阶相乘后作 Cauchy。由于只有 $b\le3$，这项不需要 $p$ 阶矩。第一项由[所引页 (10)](fold.md#低阶校正的升幂估计)用同一份 $Z_a$ 处理，得到的幂严格小于该页 (9) 右端，足以支付常数和上式第二项。随后[逐阶读出](fold.md#逐阶读出)的论证不变。

所以按[乘回当前中心 (12)](fold.md#乘回当前中心)，$X_a(z)=E_a[h\mathcal W(z)]$ 在 $r\le2j$ 阶的 Hilbert–Schmidt 范数至多 $j^{0.35r+0.003j}$。最后直接使用该页 (13) 的带 $h$ 的两列恒等式，无须将左端改为 $E_a^G$。按[四阶 Schatten 范数](junction.md#四阶-schatten-范数)把余表和跨列块的范数相乘，余表仍可用 Hilbert–Schmidt 范数，跨列块每份付 $j^{-200}$。这就得到 (9)。

## 合计

在 $j<m/2$ 时，(6) 给 (2) 第一式的贡献至多 $e^{C_P m\log n}$。第二式用 (7) 及 (5) 乘回 $\exp(V-T_a^G)$。先确定 (5) 的 $C_P$，再取 $B_0$ 充分大，该段贡献至多 $n^{-m}$。

在 $j\ge m/2$ 时，(9) 除以 $\sqrt{j!}\,v_l^j$ 至多为 $j^{-0.11j}$，$l=1,2$ 皆然。第一式的相应平方可直接求和。对第二式逐方向使用条件 Cauchy，
$$
         \|E_a[hF_J W_j]\|_{\rm HS}
             \le(C_k n^{0.001\beta})^m
                          \|E_a[hW_jW_j^\top]\|_{\rm op}^{1/2}.
$$
因 $j\ge m/2$ 且 $\log j\ge (1-o(1))\beta\log n$，第二式的这部分小于 $n^{-0.04\beta m}$。再用 $\alpha>\beta$ 即得 (2)。

在[只保留较高次数试验](../positive/response.md#只保留较高次数的试验)时，以本页 $h$ 作为该处唯一的起点指示，$H$ 只要求长段高次数试验通过。由于目标已预先截幅，读数的确定性大小和四阶条件都满足，不用将目标再次加入 $H$。应用[额外报告 (1)](../positive/retake.md#设定)时，所用共同事件可取 $\{h=1\}\cap H$。它只须有多项式小的失败率，故本页不要求 $e^{-n^\xi}$ 支付稀疏表的数量。
