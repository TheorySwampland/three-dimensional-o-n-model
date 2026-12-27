# 假想开温带中几乎处处的球外预测幂

研究推导，待复核。三维最近邻零场自由 XY。以下在 $\beta_\chi\le\beta\le\beta_c$ 用[同温度原格输入](../thresholdshell/inherit.md)。若两个起点不同，则对其间 Lebesgue 几乎每个 $\beta$，每个 $0<\delta<3$ 及每份固定的中性局部三角多项式 $U$ 都有
$$
 \boxed{\qquad
    \|P_R(U-E U)\|_p\le C_{\beta,\delta,U,p}R^{-3+\delta}
                       \quad(1\le p<\infty).
 \qquad}                                                           \tag{1}
$$
此处要求 $U$ 在内部反射下也不变，即取中性余弦词的实线性组合。$P_R$ 读取欧氏球 $B_R$ 外的**全部真角**。特别在该温度，两个相距 $R$ 的最近邻键协方差为 $O_\delta(R^{-6+\delta})$，带任意严格小于三次的距离矩可和。

同样的证明给逐温度判别。只要某一固定局部余弦词对某个 $\rho<3$ 有无界的 $R^\rho$ 倍球外二阶范数，就会在一列尺度上的**真实最近邻**热响应中出现严格正幂。此处不需要 W 或[全部磁聚点不动](plant.md)。

## 同温度的用法

[历史记录](history.md)的证明只用 H、全格平移和反射、全尺度相对幂、有限图 Wick，以及分别从这些输入给出的同温度单镜传递与磁分箱。具体地，柱曲率和严格小接线给六短臂，普通二点严格上下幂和两阶接线给分段分隔、白表紧性及共同面芽。用[闭温带第一、二式](../thresholdshell/inherit.md)及该页最后一节，可以逐温度使用这些证明。所有常数均可依赖 $\beta$。在不动场处再应用[记录上的定号](unit.md)，其中有限带的紧性、真应力和两腿系数用同温度的柱曲率、接线、逐聚点 Ward 及不动场共形性；同步读数的平方可积性由普通幂的严格余量保证。故[从角对回到真键](plant.md)也可逐温度用，仍须其条件 (F)。下面对 (1) 的证明本身只需前一部分。

## 一个投影必能由有限枚磁腿读到

先固定中性余弦词 $U=C_q$，扣除全格均值后取范数 $D(R)$。固定 $0<\rho<3$，若 $R^\rho D(R)$ 无界，取二进 $R$ 的新最大值至无穷，再取磁场收敛列。按[整球范数 (2)](history.md)，$V=(U-EU)/D(R)$ 在球外的预测强二阶趋于非零 $v_1$。由于这是极限球外磁变量，存在有限张实非负光滑窗 $f_1,\ldots,f_k$，支撑紧含于 $\{|x|>1\}$，以及 $\sigma_i=\pm1,\ \sum_i\sigma_i=0$，使
$$
    H_R=R^{-3k}\sum_{\mathbf x}
          \prod_i f_i(x_i/R)
             \cos\left(\sum_i\sigma_i\theta_{x_i}\right),\qquad
           E[V H_R]/g_R^{k/2}\longrightarrow b>0.                  \tag{2}
$$
确实固定窗有所有阶 Wick 界和实指数矩，柱多项式在二阶稠密。对内部群平均只剩上述中性余弦词，窗函数的正负可用非负窗线性组合表示。每一项在原格上配对非负，由 [Ginibre 平方](../solid/hinge.md#两种荷)知所取非零极限为正。非负窗可选自预先固定的可数稠密族。无需先知道两磁点已足够。

对某个固定 $\epsilon>0$，把 $U$ 平移任意 $l\in Q_{\epsilon R}$，(2) 左侧用同一分母仍至少为 $b/2$，只需取足够大的该列半径。事实上可固定 $U$ 只反向平移外窗；归一磁窗的各阶矩在位置上等度连续，仍可配同一个单位二阶预测。

在每个平移盒中用[全正中性改路 (3)](plant.md#从固定角表到指定真键)，固定一枚相应平移的真实最近邻键 $e_l$。以正窗权求和再用凹性得
$$
 \operatorname{Cov}(E_{e_l},H_R)
             \ge c_\lambda\left[D(R)g_R^{k/2}\right]^{1/(1-\lambda)}
                       \qquad(0<\lambda<1).
$$
又 $0<E H_R\le C_\beta g_R^{k/2}$，由逐色 Wick 和盒和比较。于是
$$
 \boxed{\quad
     \sum_{l\in Q_{\epsilon R}}
             \frac{\operatorname{Cov}(E_{e_l},H_R)}{E H_R}
         \gtrsim R^{\,3-(\rho+3k\lambda/4)/(1-\lambda)} .
        \quad}                                                     \tag{3}
$$
用了 $g_R\gtrsim_\beta R^{-3/2}$ 及记录上的 $D(R)\gtrsim R^{-\rho}$。选 $\lambda$ 足够小，右侧至少是 $R^{(3-\rho)/2}$ 乘正常数。
## 积分不需要交换无限体积微分

固定 $[a,b]\subset[\beta_\chi,\beta_c]$。为保证分母有显式幂次下界，另取
$$
                \widetilde H_R=\prod_{i=1}^k
                         \left(R^{-3}\sum_x f_i(x/R)\cos\theta_x\right).
$$
它含原 $H_R$ 的固定正倍数，余下项均有非负均值及协方差，非中性项两者为零。由同一 Wick 上界，(2) 的下界和 (3) 对它仍成立。以下 $H_R$ 一律换作 $\widetilde H_R$，则
$$
      \int_a^b\sum_{e}
             \frac{\operatorname{Cov}_\beta(E_e,H_R)}
                           {E_\beta H_R}\,d\beta
               \le\log\frac{E_b H_R}{E_a H_R}
               \le C_{a,H}(1+\log R).                             \tag{4}
$$
先在有限自由图取真实温导，由符号非负和 Fatou 取极限。上端期望有界。下端将 $k$ 枚第一色腿任选配对。每对第一色乘积展开为两个余弦之和的一半，Ginibre 正关联给
$E_a\widetilde H_R\gtrsim g_R(a)^{k/2}$，用各对正窗上的普通二点下界即可。

按二进 $R$ 对 (4) 使用 Markov 不等式和 Borel–Cantelli，对几乎每个 $\beta$，所有这些可数测试的整格和均至多 $O_{\beta,H}((1+\log R)^3)$。这与 (3) 冲突。故 $R^\rho D(R)$ 有界。可数个局部表和有理 $\rho<3$ 共用满测集。任意 $p$ 由[位置平均及点值 (3)](history.md#先恢复高阶可积性)得到，直接取有界的 $H=\sup_{r\ge1}r^\rho D(r)+s^\rho$，其证明只需此前历史上盖。有限线性组合用三角不等式，两端取互离球外预测给键协方差断言。

特别地，[条件 (F)](plant.md)在该开区间至多于零测集成立。若 $\beta_\chi<\beta_c$，对几乎每个夹在其间的温度，必有非固定磁聚点。不能用长区间内密度一的共形窗口直接替代 (F)。
