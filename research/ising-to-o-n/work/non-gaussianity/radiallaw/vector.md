# 从两个缩窗插入提取一根实向量场

**研究推导，待复核。** 用[全体磁多项式](ordinary.md)的设定和共同子列。令 $Q^{ab}$ 为下式在空间测试意义下的联合极限，
$$
      Q_s^{ab}(x)=\frac1{\tau}
         \operatorname{tf}\big(\mathbf S_{p_{r,x}}
                    \mathbf S_{p_{r,x}}^{\mathsf T}\big)_{ab},
       \qquad p_{r,x}=\tau_{[sx]}p_r.
$$
$\mathbf X$ 是全部宏观磁窗的牛顿高斯，$G(x)=1/|x|$，$\mathcal X=\sigma(\mathbf X)$。使用光滑紧支测试，先在可数稠密表上选共同极限，二阶连续性给其余测试。可用[平均高矩 (5)](patch.md#用高阶消矩核预测)给任意固定阶的收敛和一致可积。$b$ 在系数位置表示[空间公式](space.md)的常数，实色指标以下改用 $i,j$。

## 结论

在同一空间上存在向量场 $V$，由 $\mathbf X,Q$ 作二阶极限构造，满足
$$
   \boxed{\begin{aligned}
        \mathbb E[V_i(f)\mid\mathcal X]&=0,\\
        \mathbb E[V_i(f)V_j(g)\mid\mathcal X]
               &=\mathbf1_{i=j} \iint f(x)H(x-y)g(y)\,dx\,dy,\\
       Q&=\operatorname{tf}\big(b{:}\mathbf X\mathbf X^{\mathsf T}{:}
                           +\mathbf X V^{\mathsf T}
                           +V\mathbf X^{\mathsf T}\big).
   \end{aligned}}                                                     \tag{1}
$$
后式为任意测试下真实二阶均方等式，含 $V$ 的积由两腿平滑后取极限。特别 $H$ 除了反射正也是普通协方差核。这里**没有**证明 $V$ 高斯、独立，亦没有证明 $H$ 为零。这是体内而非镜面上的条件二次式。

对不同实轴 $i,j$，非负光滑紧支概率母窗 $\eta$，写 $\mathbf X_{j,\epsilon}(x)=\mathbf X_j(\eta_{\epsilon,x})$，$C_\eta=\int\eta(u)|u|^{-1}du$。具体有
$$
  \boxed{\qquad
     U_i(h):=b\,\mathbf X_i(h)+V_i(h)
       =\lim_{\epsilon\downarrow0}
                      \frac\epsilon{C_\eta}
                         \int h(x)Q^{ij}(x)\mathbf X_{j,\epsilon}(x)\,dx .
         \qquad}                                                    \tag{2}
$$
换另一根 $j$ 得同一二阶极限。

## 磁条件矩

先置 $R=Q-b\operatorname{tf}{:\mathbf X\mathbf X^{\mathsf T}:}$。按[收缩单插入](hit.md#原图物理插入式)或[单向源归一](source.md#任意有限图列)，
$$
                      \mathbb E[R\mid\mathcal X]=0 .
$$
确实按磁窗中心将 $Q_s$ 积分，正的磁窗源上所需的二次核由[收缩式 (1)](contract.md#结论)给出。对互离点的普通三点也可直接用该式。若测试同时包含来自不同方向的磁窗，在每个固定 $x$ 用[单向源归一](source.md#任意有限图列)即可，先使所有支撑与 $x$ 有间隙，再用[位置积分](ordinary.md#位置积分和真实张量)的同一近对处理。后者用卷积后的普通腿及其最近邻界，因此允许普通窗在 $x$ 附近也有支撑。

对每一实对称无迹 $T,S$，
$$
 \mathbb E[(T:R(x))(S:R(y))\mid\mathcal X]
          =4H(x-y)\big(T\mathbf X(x)\big)\cdot\big(S\mathbf X(y)\big).
                                                                    \tag{3}
$$
式子在分别作位置测试后使用。说明为什么可由[两个插入 (1)](ordinary.md#结论)推出。先取 $T=uu^{\mathsf T}$、$S=\bar u\bar u^{\mathsf T}$，$u=(e_1+\mathrm i e_2)/\sqrt2$，这正是该式的第一行去掉磁投影。允许同时转动 $u$ 和 $\bar u$，因为磁场测试可用任意实色。所有这些张量积在复数上线性张成两份无迹对称矩阵的全张量积。确实对偶多项式若在 $u,\bar u$ 上为零，齐次性让 $u$ 取任一复零锥上的点。在非奇点用局部全纯坐标及其共轭展开，系数逐项为零，故在两份独立的零锥的乘积开片上为零。$N\ge3$ 时零锥不可约，在整个乘积上为零。又 $uu^{\mathsf T}$ 张成一份无迹空间，得到所说的张成。相同论证见[两枚三荷的张成](../replica/vanishing.md#三枚三荷的分离费用)。

(3) 右侧按高斯二重积分和均值给出。因 $|H|\lesssim G$，均值的积分核是 $O(G^2)$，二阶矩是几条度数至多二的 $G$ 圈积分，均局部可积。联同任意磁多项式相乘，按 Wick 展开仍有绝对可积的核。由[全体磁多项式](ordinary.md)和高斯多项式稠密性便得条件等式。各积分也可通过在两变量上取有限和先验地定义。固定 $\epsilon$ 的光滑核可用有限和逼近，二阶误差由[平均高矩](patch.md#用高阶消矩核预测)和磁矩控制，故 (2) 右侧固定平滑时亦有意义。

## 余项的收缩

取 $i\ne j$，定义
$$
     V_{i,j,\epsilon}(h)=\frac\epsilon{C_\eta}
                         \int h(x)R^{ij}(x)\mathbf X_{j,\epsilon}(x)\,dx .
$$
计算两份条件内积时，按 (3) 暂把 $R^{ij}(x)$ 记成
$\mathbf X_i(x)e_j+\mathbf X_j(x)e_i$，把两份向量点积再乘 $H(x-y)$。这是代数计算，尚未使用 $H$ 的正定性。于是 $V_{i,j,\epsilon}$ 的相应向量为
$$
      e_i+\frac\epsilon{C_\eta}
              \left(e_j{:\mathbf X_i(x)\mathbf X_{j,\epsilon}(x):}
                    +e_i{:\mathbf X_j(x)\mathbf X_{j,\epsilon}(x):}\right).
                                                                    \tag{4}
$$
常数项来自 $G*\eta_\epsilon(0)=C_\eta/\epsilon$。

对任意固定磁多项式 $P$，读两份以上形式，平滑宽度分别为 $\epsilon,\epsilon'$。在 (3) 取期望时，(4) 的所有带 Wick 项都消失。只有一个位置用 Wick 时，该处两根腿都须接外面的固定磁窗，只付常数乘 $\epsilon$ 或 $\epsilon'$。若两个位置都用 Wick，且至多一条边跨两点，连同 $H$ 后仍至多是局部平方可积核的乘积，另有 $\epsilon\epsilon'$。若两条边都跨点，有一条至少带着宽度 $\epsilon\vee\epsilon'$ 的平滑；余下一条按 $C/|x-y|$ 控制。故在固定紧区上总费用至多
$$
    C\epsilon\epsilon'\int_{|z|\le C}
            \frac{dz}{|z|^2(|z|+\epsilon\vee\epsilon')}
                          =o(1).
$$
这也说明固定平滑时上述条件计算的积分合法。因此
$$
 \lim_{\epsilon,\epsilon'\downarrow0}
        \mathbb E[P\,V_{i,j,\epsilon}(f)V_{k,l,\epsilon'}(g)]
               =\mathbf1_{i=k}\mathbb E[P]\iint f(x)H(x-y)g(y)\,dx\,dy .
                                                                    \tag{5}
$$
先用 $P=1$ 得二阶 Cauchy 及与辅助轴无关，定义 $V_i(f)$。同时 $H$ 为正定核。$P$ 换成任一磁多项式的模平方给在该权下的二阶 Cauchy。对有限批 $V_i(f)$ 的任一实线性组合 $L$，(5) 让 $L^2$ 加权后每个有限磁窗表的各阶矩均等于原高斯矩乘 $\mathbb E L^2$，高斯矩唯一性和极化即给 (1) 的条件二阶式。一次条件均值由 $R$ 的零条件均值传递。

在主项中，$\epsilon \mathbf X_i(x)\mathbf X_j(x)\mathbf X_{j,\epsilon}(x)/C_\eta$ 去掉一次缩并所余的三次 Wick 项，积分后的平方范数同样至多 $C\epsilon^2(1+|\log\epsilon|)$，由上面三条边的估计。一次缩并正好给 $\mathbf X_i$。故 (2) 成立。

## 恢复矩阵本身

现在可在二次矩计算中引入一份与 $\mathbf X$ 独立、协方差为 $H$ 的参考中心高斯向量场 $\widehat V$。由 (3)，若只用至多两份 $R$，再乘任意磁多项式，所有积分矩均与
$$
           \widehat R=\operatorname{tf}
                    (\mathbf X\widehat V^{\mathsf T}
                                  +\widehat V\mathbf X^{\mathsf T})
$$
相同。参考积由独立性和 $|H|G$ 局部可积作二阶极限；也可由普通高斯矩提升至全部固定阶。在这个参考计算里，对 $\widehat R$ 作 (4) 的收缩极限就是 $\widehat V$，常数项和余项的计算不变。因 (5) 允许保留磁多项式，这种至多两份的比较于是可同时保留 $R$ 和 $V$，按合计次数至多二来计。

固定平滑宽度 $\delta$，把 $R$ 减去
$\operatorname{tf}(\mathbf X_\delta V_\delta^{\mathsf T}
                          +V_\delta\mathbf X_\delta^{\mathsf T})$
后对任一紧支测试积分，取平方均值。该量只需上述比较，在参考场上随 $\delta\downarrow0$ 趋零，实际亦然。故得 (1) 的最后一式。使用参考场只为计算二次误差。

## 每根实轴上的符号系数

在格点上给定绝对值和[逐轴 FK 开边](../reconnect/sign.md#两轴的独立符号)，用 $\sigma_c$ 表 $i$ 轴开块 $c$ 的独立符号，$u_c(p_{r,x})$ 表该块在该窗的磁质量，$v_D$ 表 $j$ 轴同样的块质量。对 $h\ge0$，(2) 在固定 $\epsilon$ 时对 $j$ 轴符号取条件平均，得到
$$
       \sum_c\sigma_c\, a_{c,\epsilon}(h),\qquad
       a_{c,\epsilon}(h)=\frac\epsilon{C_\eta\tau}
              \int h(x)u_c(p_{r,x})
                   \sum_D v_D(p_{r,x})v_D([\eta_{\epsilon,x}]_s)\,dx
                       \ge0 .                                      \tag{6}
$$
固定平滑时的格点积分可先用 $[sx]$ 的格胞位置。用有限和逼近积分时，可按各格胞替换 $\mathbf X_{j,\epsilon}$ 为最近网点的光滑窗，误差由支撑内测试窗的光滑性、平均高矩和符号比较控制。具体地，两个核的差先按每枚普通标签取绝对值，再用非负大窗乘网距上控；对应二次矩的展开由实色配对非负，或用固定窗高矩控制。

取第三根实轴 $l\notin\{i,j\}$，用 $l$ 替换 $j$ 的相应格点读数不读 $j$ 轴符号。两者在先格距后 $\epsilon$ 的二阶范数差趋零，因 (5) 及主项计算。故 (6) 与条件平均前的差也在上述意义下趋零，正交投影误差至多为前两者之差。于是 $U_i$ 有保留原 $i$ 轴开块的非负线性符号表示，所指的是 (6) 的迭代二阶逼近。尚不能据此将 $a_{c,\epsilon}(h)$ 逐块换成 $b\,u_c([h]_s)$，特别是在原磁质量趋零的块上。
