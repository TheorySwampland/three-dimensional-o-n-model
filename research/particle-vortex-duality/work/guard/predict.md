# 调制磁源的二次上界与盒壁信息量

**研究推导，待复核。** 固定[对偶边量的记号](theta.md)，质量 $t$ 在本层零磁源压强可微点。$X$ 是实际单位磁通，$Y=c(D\theta-2\pi k)$ 是 Poisson 对偶变量。记 $C_X(q)$、$C_Y(q)$ 为无限体积平移协方差乘子，使用统一的正向对偶边起点。由[两份测度的恒等式 (3)](../lattice/maxwell.md#定理一有涡线代价的-villain-权)，
$$
                 0\preceq C_X(q)\preceq c I_3,\qquad
                 C_Y(q)=c I_3-C_X(q).
$$
中点约定只改变共同的对角相位。令 $A_n$ 为边长 $n$ 偶正方环面上任意有共同上界的实边表，也可以随机，与真空独立。令原点均匀移动后的局部极限为平稳表 $A$，$d\Lambda$ 为其**不减均值**的三分量平移谱矩阵，取 $\int\operatorname{tr}d\Lambda=\mathbb E|A(0)|^2$。记绝对连续和奇异部分为 $d\Lambda_a,d\Lambda_s$，按归一 Haar 测度分解。

## 结论

对任何实数 $h_n\ne0$ 趋零，有
$$
 \boxed{\quad
      \limsup_n\frac{2}{n^3 h_n^2}
                \mathbb E_{A_n}\log \mathbb E_{\mathbb P_n}
                           e^{h_n(A_n,X)}
        \le \int\operatorname{tr}(C_X\,d\Lambda_a)
                        +c\int \operatorname{tr}d\Lambda_s .
 \quad}                                                             \tag{1}
$$
这里要求 $A_n$ 的局部极限存在，否则先取相应子列。该式不把有界可测乘子限制到低维频率集上。没有对 $h_n$ 相对于体积的下界。若谱近于零且奇异总质量很小，右边可用[定层零动量系数](../current/zone.md#结论)控制。常表本身只给出平凡上界，后面用[反射后的标记](fold.md)改变所用的表。

## 留下一层盒壁

先固定大整数 $l$。取边长 $l$ 的不交立方铺分，最后一个不足整块的余带舍去。格胞编号使用对偶站点，模长、整数键及角按固定相对偏移放入各胞。每盒中距外侧至少四格的变量全作内变量。$\mathcal E_D$ 是读数 $Y$ 涉及这些内变量的边集，既含内整数键，也含有内角的边。$\mathcal E_D$ 都在本盒，遗漏的只是 $O(l^2)$ 边。给定全部外变量，各内盒条件独立，按[局部权 (2)](bessel.md#局部律和条件公式)计算。写
$$
       V_D(a)=\operatorname{Var}\left(
                   \sum_{\mathcal E_D} a_eY_e\ \bigg|\ \text{外部}
                                    \right) .
$$
它只用一个固定厚度的外壁，且只需要壁上 $\rho,Y$。确实取包含所有相邻外变量、连通且有内部连接树的外壳，沿壳内边的 $Y/c$ 模 $2\pi$ 恢复全部外角至一个共同相位，再恢复所需的整数边。整体相位改变可在内积分中吸收。条件核关于这些外值在可行域上连续，角过缝时改代表元并重编号相邻整数即可。反号不改变 $V_D$。在壁数据的紧集上，模长离零、$Y$ 有界，内积分的固定阶矩一致有界。此处 $l$ 固定。

取外壁的连续反号偶切口 $0\le\chi_M\le1$，支在上述紧片，随 $M$ 单调趋于一。对任意所允许的 $a$，给定外部，内盒特征函数的模至多
$$
           \exp\{-\tfrac12 h_n^2\chi_M V_D(a)
                                  +C_{l,M}|h_n|^3\}.
$$
这是在紧片上按三阶余项展开，紧片外用一。对所有外部积分，按[Poisson 式 (1)](theta.md)得
$$
 \begin{aligned}
   \log\mathbb E_{\mathbb P_n} e^{h_n(a,X)}
        &\le \tfrac12 c h_n^2\|a\|^2
             +\log\mathbb E_{\mathbb Q_n}
                \exp[-\tfrac12 h_n^2\sum_D\chi_M V_D(a)]
             +C_{l,M}n^3|h_n|^3 .
 \end{aligned}                                                       \tag{2}
$$
未读到的边只贡献模一的给定相位。保持条件方差而直接取无偏期望会把 Jensen 的方向用反，故还要处理第二项的概率改变。

给定 $a$ 按这项指数归一改权为 $\nu_{n,a}$。该项至多
$-\tfrac12 h_n^2\sum_D\mathbb E_{\nu_{n,a}}\chi_M V_D(a)$，
由相对熵非负。因每项有界，熵密度至多 $C_{l,M} h_n^2$。于是[对偶局部律 (1)](bessel.md#局部律和条件公式)给出在极限中计算这个盒均值时可将 $\nu_{n,a}$ 换回无偏 $\mu$。具体地，标记保留 $a$ 和铺分的相位。在平移平均后取经验聚点，给定标记在每个反号偶的局部读数上得到 $\mu$。若 $a$ 随机，保留其原来的边缘，在每个 $a$ 下归一，联合熵相对 $\mathcal L(A_n)\otimes\mathbb Q_n$ 正是条件熵平均。上述证明中的条件熵、带系数探针和对标记的测试都可以先给定 $a$ 再积分，因为所有上界对它一致。

可以先在 (2) 对铺分的 $l^3$ 种平移取等权平均，铺分相位便与标记独立。未满的薄带只损失固定 $l$ 下趋零的比例，按有界读数即可。送 $n\to\infty$ 再送 $M\to\infty$，(1) 左边至多
$$
                  c\int\operatorname{tr}d\Lambda
                              - l^{-3}\mathbb E_A\mathbb E_\mu V_D(A).
                                                                    \tag{3}
$$

## 盒壁只能预测面积阶的总平方

$Z$ 是所有 $\mathcal E_D$ 上 $Y$ 的向量，$W$ 表 $V_D$ 所需的外壁数据。对偶全体变量中，为使 $Z$ 和外壁只通过真实相交项关联，要注意它们可以共用外角。下文改用一份严格在内区的 $Z_0$，删去触壁的 $O(l^2)$ 边。写
$$
       C_D^0=\mathbb E_\mu\big[\mathbb E_\mu(Z_0\mid W)
                                 \mathbb E_\mu(Z_0\mid W)^\mathsf T\big].
$$
则
$$
                  0\preceq C_D^0\preceq cI,\qquad
                  \operatorname{tr} C_D^0\le C l^2 .                \tag{4}
$$
第一条由二阶界。由[次高斯 (3)](theta.md#熵密度为零时的一侧结论)，固定外壁时的相对熵与二次型变分给
$$
       \|\mathbb E(Z_0\mid W)\|^2
                 \le 2c\,\operatorname{Ent}(\mathcal L(Z_0\mid W)
                                                       \mid\mathcal L(Z_0)).
$$
右边期望为 $2c$ 倍互信息。它至多是 (2) 所用对偶局部模型在严格分隔两部分数据的一个切口两边的互信息。先在有限周期算，记 $Q$ 为联合律，$Q'$ 为两边边缘之积，$V_\partial$ 是负对数权中跨缝项。由直接展开，
$$
        \operatorname{Ent}(Q\mid Q')+\operatorname{Ent}(Q'\mid Q)
                                  =(\mathbb E_{Q'}-\mathbb E_Q)V_\partial.
$$
对偶角和整数是无硬约束的乘积底测度，允许此切分。每个跨缝项在两律下的绝对一阶矩有共同上界。角有界，整数键用 (3) 所据的次高斯估计。模长有[定层四次尾](../gauge/comparison.md#局部有限次展开)，给定其余变量时，单点模长受裸径向律从下方随机控制，因为 Bessel 因子不减，故 $\log\rho$ 有所有固定阶矩。最后由 $I_j(z)\le e^z$ 和级数首项下界，$|\log I_{|j|}(\rho\rho')|$ 至多
$$
            C(1+\rho\rho'+ |j|^2+ |j|\,|\log\rho|
                                           + |j|\,|\log\rho'|).
$$
同样控制乘积边缘。切口面积为 $O(l^2)$。数据处理不等式及相对熵的弱下半连续性给无限体积的 (4)。把删去的边加回预测向量时，其对角元各自至多 $c$，故整个
$C_D=\mathbb E_\mu[\mathbb E_\mu(Z\mid W)\mathbb E_\mu(Z\mid W)^\mathsf T]$
仍满足 (4)。

## 低频以外也适用的取极限

$\mu$ 的平均条件协方差矩阵等于 $C_Y$ 在 $\mathcal E_D$ 上的压缩减 $C_D$，自身半正定。对 $A$ 平均即与其不减均值的二点矩阵取迹积，故可先去掉 $d\Lambda_s$ 对这项的贡献，得到下界。在 $d\Lambda_a$ 中再只留有界矩阵密度 $L(q)\le B I_3$ 的部分，例如把原密度的各本征值截于 $B$。在盒内其压缩也至多 $B I$，所以 (4) 的损失除以体积至多 $C B/l$。

对 $C_Y$ 的压缩项，用完整立方代替 $\mathcal E_D$，按两个算子范数及边界秩只付 $O(B/l)$。两个压缩乘积的单位体积迹趋于
$\int\operatorname{tr}(C_Y(q)L(q))\,d^3q/(2\pi)^3$。
两个有界乘子都有平方可和的 Fourier 系数，逐差位移计数再用 Cauchy 即可。先送 $l\to\infty$，再以单调收敛去 $B$，得到
$$
       \liminf_l l^{-3}\mathbb E_A\mathbb E_\mu V_D(A)
                         \ge\int\operatorname{tr}(C_Y\,d\Lambda_a).
$$
代回 (3) 即证 (1)。
