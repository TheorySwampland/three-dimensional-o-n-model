# 固定邻域平均的任意阶负矩

研究推导，待复核。沿用[冻结小场](frozen.md)的四分量记号，$m_*(\beta)=0$，$\beta\in\mathcal D_4$。在固定 $0<q<\beta$ 下抽取无单点势的平面表 $a_i$，条件圆周另加 $uX_i^2+hX_i$，$u>0$ 固定，$h\downarrow0$。取有限偶周期先验证。对固定立方体 $B$ 写
$$
           M_B(a)=|B|^{-1}\sum_{x\in B}\langle X_x\rangle_a.
$$

## 结论

对每一 $z>0$，存在只读 $z,\beta,q,u$ 的固定边长，使该边长或更大的任意固定 $B$ 有
$$
          \boxed{\qquad \lambda_{0,q}^\Lambda M_B^{-z}
                                              \le h^{-o(1)}.\qquad}   \tag{1}
$$
周期在固定 $h$ 后取充分大。对任意周期聚点的自由圆周读数同样成立，按[有限图截断 (3)](frozen.md#送到自由图)对固定 $B$ 内各点使用即可。这里 $B$ 不能依靠单点极小振幅的负矩而任取为单点。

## 改变内盒的费用

写 $\ell_i=1-\log a_i$，固定整数 $R$，令 $D=w+Q_R$，$S=w+(Q_{R+1}\setminus Q_R)$。设 $B$ 连通且点数大于 $|D|$。改变 $D$ 中任意一批 $a$，有
$$
       M_B(a')/M_B(a)
                \le C_{B,R}\exp\left(C_0\sum_{j\in S}\ell_j\right),    \tag{2}
$$
指数前的 $C_0$ 不读 $B,R$。

确实，记删去 $D$ 后单位角纵向两点和均值为 $G,m$，原半径在 $D^c$ 保持不变。$S$ 中任意两点可用简单路相接，故
$$
    G_{ij}\ge c^{|S|}\prod_{k\in S}a_k,\qquad
             m_i\ge G_{ij}m_j,\qquad m_i\ge c h\sqrt{a_i}
                   \qquad (i,j\in S).
$$
用[单步与换根 (2)](../disorder/band.md#读一条带标记的路)，沿路相乘即可。对于 $x\notin D$，凡通到场的路不进 $D$ 者，质量至多为 $m_x$。其余路取首次进入的边，若到场前又出 $D$，还取末次离开的边。按同页分段核，对不受限制的中间段取一，故改动后的单位角均值至多为
$$
              m_x+C_R\sum_{i\in S} G_{xi}(h+\sum_{j\in S}m_j).
$$
末段在 $D$ 内通到场时把末枚场腿再标出，给 $C_R h$。由 $G_{xi}m_i\le m_x$，对这些点得到 (2)。对于 $x\in B\cap D$，取末次离开的边或末端场腿，得上界 $C_R(h+\sum_{j\in S}m_j)$。此时 $B$ 中有一点 $k\in S$，可用 $\sqrt{a_k}m_k/|B|$ 作 $M_B(a)$ 下界。指数中每个 $\ell_j$ 只须用固定次数，得 (2)。

## 内盒的局部差

记 $F=M_B^{-z}$，$1<p<3/2$，$V_D=\sum_{i\in D}\ell_i$，$V_S$ 类似。令 $F^T$ 为将 $T$ 中各 $a_i$ 同时提升至至少 $1/2$ 后的 $F$，$\delta_T=F-F^T$，单点写 $\delta_i$。在 $\lambda=\lambda_{0,q'}^\Lambda$ 上计算，$q/2\le q'\le q$。给定 $D$ 外表的条件均值记为 $E_D$。有
$$
      \sum_{i\in D} E_D[\ell_i^p\delta_i]
           \le (C_{B,R,z}+C_z V_S^p)\,E_D\delta_D .                    \tag{3}
$$
这里及下文 $C_z$ 可读固定模型参数和 $p$，不读 $R,B$。

先说明 $V_D$ 在固定 $i$ 的 $\delta_i$ 权下的上尾。取 $T\subset D$，在 $a_j<1/4$ 恰为 $j\in T$ 的部分，固定 $D\setminus T$ 的取值。将 $T$ 各坐标改为 $1/3$ 至 $3/8$ 的任意值，记新表为 $b$。则
$$
       \delta_i(a)\le C_{B,R,z}\exp(C_z V_S)\,\delta_i(b).
$$
写出 $\delta_i$ 是 $z M_B^{-z-1}\partial_i M_B$ 从本点值到 $1/2$ 的积分，超过阈值的情形按零计。负幂项两表之比用 (2)。导数乘配分平方后关于所有半径有非负系数，见[单点估计 (2)](negative.md#对数的坐标代价)，增加 $T\setminus\{i\}$ 的坐标时只损失局部配分比常数。若 $i\in T$，还须比较积分区间。额外的低端区间导数至多为 $[3/8,1/2]$ 上任一导数乘常数，仍通过同一非负展开。于是上述比较成立。$E_D$ 密度同乘积均匀律之比介于依赖 $R$ 的两个正常数之间。按 $T$ 分拆，分别对 $b_T$ 平均并积分 $a_T$，由均匀先验对 $\ell_i$ 有指数矩，得
$$
       E_D[V_D^p\mathbf1_{V_D>L}\delta_i]
                \le C_{B,R,z}\exp(C_z V_S-c L) E_D\delta_i
$$
其中 $c$ 绝对。取 $L=C_z' V_S$ 足够大，求和时用 $\delta_i\le\delta_D$，有限点数因子并入常数项。$V_D\le L$ 时直接用 $\sum_{i\in D}\ell_i^p\delta_i\le V_D^p\delta_D$，没有点数因子。这证明 (3)。

## 用壳控制全表的协方差

先记单点协方差 $A_i=\operatorname{Cov}_\lambda(F,\ell_i^p)$，以及 $B_i=\operatorname{Cov}_\lambda(F,-a_i)$。两者非负。固定所有其它坐标时对应的条件协方差为 $A_i^*,B_i^*$。它们平均后分别不超过前两者，由格条件和全协方差公式即可。对 $j\notin D$ 有
$$
         \lambda(\ell_j^p\delta_D)
                   \le C\lambda\delta_D+C A_j .                    \tag{4}
$$
事实上 $a_j\ge1/2$ 的部分直接取界。在低端把 $a_j$ 提至 $b\in[3/4,1]$，有 $\delta_D(a_j)\le F(a_j)-F(b)+\delta_D(b)$。取 $b$ 的高段条件律平均。第一项乘 $\ell_j^p$ 的条件积分由 $C A_j^*$ 控制，因为 $\ell(a_j)^p-\ell(b)^p\ge c\ell(a_j)^p$，第二项用单点条件密度界即可。

还有 $\lambda\delta_D\le C_R\sum_{i\in D}B_i$。给定外表后先改用独立均匀测度，只损失局部密度因子。将所有低值提升到独立高段 $[3/4,1]$，按任意点序望远镜求差。较早点的分布仍有依赖 $R$ 的密度上界，当前点的低高段差由条件协方差 $C B_i^*$ 控制。再将其余坐标测度换回并平均外表即可。

对单点的 $A_i$，有
$$
        A_i\le C\left[B_i+\sum_{e\ni i}\operatorname{Cov}_\lambda(F,H_e)
                             +\lambda(\ell_i^p\delta_i)\right] .      \tag{5}
$$
$H_e$ 为被动平面条件点积。用[小半径分解 (3)](../disorder/sprinkle.md#辅助的径向权)作用于递增的 $-F$，单坐标测试取 $-\ell_i^p$。高端阈值核比较不变。低端关于配分的两项仍分别由 $C B_i$ 和 $C\sum_{e\ni i}\operatorname{Cov}(F,H_e)$ 控制，因低端阈值核不超过 $C r(1+|\log r|)^p$，且两次条件比较只要求 $-F$ 递增。剩下的低端导数项为
$$
       \int_0^{1/4} k(r)P_r(-\partial_r F)\,dr
                          \le C\lambda(\ell_i^p\delta_i).
$$
确实 $k(r)\le C\int_0^r\ell(t)^p dt$，固定其余坐标后换序即可。此处 $P_r$ 是给定 $a_i=r$ 的其余表分布，同其余表边缘有统一密度比界。$|B|>z+1$ 时由 $M_B\ge c h |B|^{-1}\sum_{i\in B}a_i$ 与单点密度界足以保证上述可积性，也可先截断 $F$ 再恢复。

由 (3)、(4) 和 $V_S^p\le |S|^{p-1}\sum_{j\in S}\ell_j^p$，对所有内盒求和再除以 $|D|$ 得
$$
       \sum_i\lambda(\ell_i^p\delta_i)
        \le C_{B,R,z}\sum_i B_i+
                   C_z\frac{|S|^p}{|D|}\sum_i A_i .
$$
令 $R$ 充分大，再取 $B$ 点数大于 $|D|+z+1$。由于 $|S|^p/|D|=O(R^{2p-3})$，(5) 代入后可吸收最后一项。用[被动边比较 (2)](passive.md#不动活动平面的上尾比较)，得到
$$
       \sum_i A_i\le C_{B,z}\sum_e\operatorname{Cov}_\lambda(F,H_e)
                         =-C_{B,z}\partial_{q'}\lambda F .             \tag{6}
$$
这里取 $R$ 在 $B$ 之前，因而 (2) 至 (4) 中壳项的系数不能读 $B$。

## 应用反向水平带

反设存在 $\eta>0$ 和任意小的 $h$，在任意大周期有 $\lambda_{0,q}^\Lambda F\ge h^{-\eta}$。令 $L=\log(1/h)$。这一下界向 $q/2\le q'\le q$ 都成立，由格条件。另一方面 $\lambda F\le C_{B,z}h^{-z}$。由 (6) 除以 $\lambda F$ 后积分，可选 $q'$ 使 $\sum_i A_i/(\lambda F)\le C L$。用[同阶改动 (1)](band.md#只付同阶的对数)耦合普通表和 $F$ 倾斜表，除去概率至多 $1/4$ 的部分，改动量至多 $C' L$。在倾斜表上，$M_B>h^{\eta/(2z)}$ 的概率至多为 $h^{\eta/2}$。普通表上各个 $B$ 内实磁化都以趋一概率至少为任意确定正幂 $h^\epsilon$，由[冻结小场 (1)](frozen.md#结论)在 $q/2$ 取界再单调比较。选择周期时先保证这一项。

固定 $o\in B$。倾斜表上的单位角磁化 $m_o$ 至多为 $C\sqrt{a_o}$，由本点条件角场模的上界即得。故 $m_o^2\le C |B|M_B$。在上述耦合的公共好事件上，低表单位角磁化至多为 $e^{-c L}$，高表单位角磁化至少为 $h^\epsilon$。[反向水平带 (2)](band.md#从很低到不很高)给出一个不依赖 $\epsilon$ 的 $c_1>0$，使后者至多为 $e^{-c_1 L}$。先取 $\epsilon<c_1$ 即得矛盾，证明 (1)。
