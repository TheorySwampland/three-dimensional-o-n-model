# 一张固定有隙表的真实两场导数

**条件定理，研究推导待复核。** 在三维最近邻自由 XY 的伸缩不动场上。给定 $P_i,Q_i\to P$，$b_i\downarrow0$ 和[磁资料的链式距离](../comparison/gate.md#任意有限次试验) $d_m^\circ$，$m\ge6$。假设
$$
       d_m^\circ(P_i,Q_i)=O(b_i),\qquad
       \frac{\mathbf E_{Q_i}F-\mathbf E_{P_i}F}{b_i}
                    \longrightarrow\mathcal V_P(A)(F)              \tag{1}
$$
在单项内互离的全部普通磁窗多项式成立，$A$ 为[普通实标量初级](../secant/stationary.md)的内部不变磁向量，能量三。采用[允许磁维数改变的单位](variable.md)，不要求 $\lambda_A=0$。

令 $C$ 是[边缘积分 (1)](../membrane/abel.md#结论)适用的一份有界有隙条件信息，或一份正距普通互信息，允许一端为整外部。$G$ 表其真实梯度，$F_C(\tau,y;A)$ 为[正时距初级响应](../selection/euclid.md)。记
$$
                   {\cal I}_C(A)=
               \int_0^\infty\!\int_{\mathbb R^2}
                              F_C(\tau,y;A)\,dy\,d\tau .
$$
使用上述边缘积分条件时要求绝对可积及该文的薄带条件。

## 额外的仪器预算

**适用限制。** 以下幂预算在[固定同心盘至整外部](obstruction.md)已经不可能。此处保留推导以分出各步费用。完整回路请用[不限制门费增长的真实读数版](criterion.md)。

假设磁空间为完整物理空间。指定足够大的固定 $L$，使 $p_L$ 按[局部变化 (4)](compatible.md#直接比较)计费并控制门传播到图阶四。取
$$
       0\le\nu<
            \min\left(\frac{2}{5(8m+7)},\frac1{2(L+3)}\right).
                                                                    \tag{2}
$$
对每个 $i$ 要求存在同一套[局部门的前缀检测](duet.md#唯一计费的操作)，用在三个场 $P_i,Q_i,P$ 上。第 $n$ 级取 $\epsilon_n=2^{-n-2}$，要求

* 在这三个场上都满足[三处精度 (1)](compatible.md#三个检测端可使用相同精度)，以 $\epsilon_n$ 为上界；
* 在基场 $P$ 上另有[激发态一侧精度 (1)](precision.md)，误差取 $2\epsilon_n$。普通互信息无需此项；
* 至第 $n$ 级的累计 $p_L$ 至多 $C_0\epsilon_n^{-\nu}$，常数可以依赖这个有隙几何，不依赖 $n,i$。

用三份场和额外输入的有限精度仪器总能取得，按[两场的交替扩大](duet.md#两次选取即足够)多做一轮即可。这里未证明第三项所需的费用增长上界。不同的 $i$ 可以用完全不同的门及辅助阶数。

结论为
$$
       \boxed{\qquad
          \lim_i\frac{C(Q_i)-C(P_i)}{b_i}
                           =2\operatorname{Re}{\cal I}_C(A).
               \qquad}                                             \tag{3}
$$

## 先送实际作用的分层差商

把同一前缀用在任一场 $R$ 上所得的矩阵条件信息写作 $C_{i,n}(R)$，$T_{i,n}=C_{i,n}-C_{i,n-1}$。第零级取零。由[逐级四项](tower.md#四个小量)，每个差在两端都是四项至多 $O(\epsilon_n)$ 的条件信息的有号和，首层常数允许依赖几何。取[前缀熵 (2)](circuit.md#前缀约束)的 $s=2$，故 $a=3/5$。于是
$$
      |T_{i,n}(Q_i)-T_{i,n}(P_i)|
                 \le C d_m^\circ(P_i,Q_i)
                             \epsilon_n^{2/5-(8m+7)\nu}.            \tag{4}
$$
这在除以 $b_i$ 后仍是可和的一致上盖。若只要实际差商而非沿 $n$ 的无穷和，可将每份表缩到首个 $\epsilon_n\le b_i^{1+\eta}$，$\eta>0$ 任意固定。因余下的检测误差至多 $O(\epsilon_n)$，在 (4) 外只多 $O(b_i^\eta)$。这里并未假定全角的共同预算。

## 任意固定费用内共同的一阶式

令 $\mathcal B$ 为普通磁矩在[一致加差商范数](series.md#在一致加差商范数中展开)中的闭线性包。$D_i:f\mapsto[f(Q_i)-f(P_i)]/b_i$ 是其上的一致有界线性泛函。根据 (1)，其极限 $D_A$ 在 $\mathcal B$ 上存在，而且在任一紧集上一致收敛。

每个固定 $n$，$\{C_{i,n}:i\ge1\}$ 在 $\mathcal B$ 中相对紧，由[前缀熵的差商逼近](circuit.md#任意阶数共同的差商逼近)。因此
$$
                 D_i C_{i,n}-D_A C_{i,n}\longrightarrow0.           \tag{5}
$$
右边的 $D_A$ 在各份固定试验上恰由[实际矩阵变分](retarded.md#公式)与[局部减项](variable.md#一枚校正磁场的图界)计算。这里先对任意一份固定表使用公式，再以 (5) 处理表随 $i$ 变化。为说明从矩阵到熵，即使基场上的矩阵有核，两个输出间 Bures 距离是 $O(b_i)$。取最优纯化并在有限维中取聚点，按[固定级的割线](slope.md#固定级的割线)得到在极限支撑上的矩阵对数配对，核上取零。故可以只用实际矩阵的变化量计算 $D_A$，而不对有核处的矩阵熵假设通常意义下的 Fréchet 导数。

## 再送检测精度

在基场中按[向边界收窄的时间开关 (3)](../membrane/switch.md#片和目标)，把 $D_A C_{i,n}$ 分为初态和三个局部变化。局部项由[同一精度的式 (4)](compatible.md#直接比较)上盖为
$$
                C\epsilon_n^{1/2-(L+3)\nu}
                                     \sqrt{\log(e/\epsilon_n)} .
$$
初态贡献为 $2\operatorname{Re}\langle G_{i,n},v_\Gamma\rangle$，$G_{i,n}$ 是该次仪器在 $P$ 上的梯度。按[初态贡献 (7)](../membrane/abel.md#真实磁门的初态贡献)，取 $j=2$、时间正则化宽度 $\epsilon_n^{1/8}$，三项误差分别至多
$$
     O\!\left(\epsilon_n^{1/4}
          +\epsilon_n^{3/16-(8+8/3)\nu}
          +\epsilon_n^{\delta/8}\right)
$$
，$\delta>0$ 来自该文的边缘积分。普通互信息的同一误差仅更小。所有幂均严格正，由 (2) 及 $m\ge6$。这就得到
$$
             \sup_i |D_A C_{i,n}
                   -2\operatorname{Re}{\cal I}_C(A)|=o(1).
$$
有限表的版本在上式只取已经包含第 $n$ 级的 $i$。对真实差商先按 (4) 固定 $n$ 控制舍弃尾，用 (5) 送 $i$，最后令 $n$ 趋无穷，即证 (3)。
