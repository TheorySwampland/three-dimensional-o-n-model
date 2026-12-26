# 逐点转角不能承担两端之间的补偿

**条件定理，研究推导待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$ 的真实时间零面，假设[非零全格距磁场极限](../normalization.md#只需要哪一种唯一性)。本页用严格磁维数下界在一张平面上同时读取对数多档的二次磁量。结果限制[模四总指标的预测](quarter.md)中线性相位的使用，也给出等时相位曲率的对数下界。不假设共形性、压强或格点收敛率。

## 定理

平面格点单位为一，取两个边长至少 $cR$、相距至多 $CR$ 的不交坐标方块 $A,B$，$R\ge2$。$\alpha_j$ 为任意实转角表，在 $A,B$ 分别恒为 $\alpha,\beta$。记 $\delta=|e^{i\alpha}-e^{i\beta}|>0$。取含两块的边长 $O_{c,C}(R)$ 的坐标矩形 $Q$，以下只需每块内的一块边长 $cR$ 的方块。记 $p$ 为 $Q$ 内真实平面角边缘，$p'$ 为按表逐点转过 $\alpha_j$ 后的边缘。以亲和度 $\operatorname{Aff}(p,p')=\int\sqrt{dp\,dp'}$ 表示任意共同参考下的平方根内积。有
$$
 \boxed{\quad
    \operatorname{Aff}(p,p')\le \frac{C'}{\delta\sqrt{\log R}} .
     \quad}                                                        \tag{1}
$$
常数不依赖中间的角表，允许各点任意选择。若原方块没有给出大小上限，就在其最近处各取上述小方块，$Q$ 只要能装下所用的部分即可。

对整平面上有限支撑的转角表，读全部有关点的[角动量](flow.md)。由 (1)，
$$
     \left|\mathbb E e^{i\sum_j\alpha_j n_j}\right|
                        \le \frac{C'}{\delta\sqrt{\log R}}.          \tag{2}
$$
事实上左端是相应局域转角酉的真空矩阵元，见[平方根平面态](../../ising-ii/plane.md)。在两向量上只读 $Q$ 内的角度，由 Cauchy–Schwarz 即有 (1) 的上界。只要有限支撑的实数表 $f$ 在两块分别为 $1,0$，就有
$$
                  \operatorname{Var}\left(\sum_j f_j n_j\right)
                                          \ge c'\log R              \tag{3}
$$
对充分大 $R$ 成立。取 $\alpha_j=\lambda f_j$，$\lambda=K/\sqrt{\log R}$，固定 $K$ 充分大，使 (2) 的右端至多一半，再用 $1-\cos x\le x^2/2$ 即得。各 $n_j$ 的均值由反号对称为零，二阶矩由[单点尾](volume.md#任意短边界)保证。

## 平面二次量

写 $z_x=e^{i\theta_x}$，$G(x-y)=\mathbb E z_x\bar z_y$，并置
$$
          g_s=b(1/s)^2,\qquad 1<q_-<2\Delta<q_+<2 .
$$
由[全列的分离核与尺度律 (3)、(4)](../normalization.md#标度和指数)，对 $1\le s\le t$ 有
$$
        c(s/t)^{q_+}\le g_t/g_s\le C(s/t)^{q_-} .
$$
对每个固定 $C_0$，$|x|\le C_0s$ 时有 $G(x)\ge c_{C_0}g_s$，$s\le |x|\le C_0s$ 时也有对应上界。确实先在单位环用一致收敛，再按二进倍率迭代，固定小尺度用正相关和非零近邻二点。特别在**二维**时间零面，
$$
       \sum_{|x|\le C_0s}G(x)\le C_{C_0}s^2g_s                       \tag{4}
$$
因为 $q_+<2$。

对 $s=2^k$ 取边长 $s$ 的坐标方格划分，同档的两张相邻格记作有向边 $e=(D,E)$，每边只取一个方向。令
$$
          X_e=\frac1{s^4 g_s}\sum_{x\in D,y\in E}
                                  a_e(x,y) z_x\bar z_y ,
                      \qquad |a_e(x,y)|\le1 .
$$
任取有限多档、每档有限多条边及任意复系数 $c_e$，则
$$
       \mathbb E\left|\sum_e c_e(X_e-\mathbb EX_e)\right|^2
                                      \le C\sum_e |c_e|^2 .         \tag{5}
$$
逐点转过任意角表后仍有同一个常数，因为可以把相位吸收到 $a_e$ 中。

确实，由[复 Wick 比较](../../loop/overlap.md#极点以内)与[余弦的 Ginibre 正相关](../../os/cluster.md)，
$$
 \left|\mathbb E(z_x\bar z_y z_u\bar z_v)-G(x-y)G(u-v)\right|
    \le G(x-u)G(y-v)+G(x-v)G(y-u).
$$
上界直接由 Wick 得到。对下界，将第二对交换后与原式相加，两项和非负，再对交换后的项用 Wick。

取 $e,e'$ 的格长分别为 $s\le t$，两条边的中心相距 $d$。用 (4) 对两枚大格中的点先求和，得到协方差绝对值至多 $C g_t/g_s$。若 $d\ge 10t$，每个跨边二点至多为 $C g_t(d/t)^{-q_-}$。合起来，
$$
          |\operatorname{Cov}(X_e,\overline{X_{e'}})|
               \le C (s/t)^{q_-}(1+d/t)^{-2q_-}.
$$
在 $e'$ 上求和时空间因子的总量有界，在 $e$ 上求和则至多为 $C(t/s)^2$，因为 $2q_->2$。用两份行和、列和的几何平均控制该矩阵的算子范数，得到 $C(s/t)^{q_--1}$。再对二进档求和即得 (5)。这一步需要严格的 $2\Delta>1$。

## 识别转角

在每档 $s\le c_0 R$ 取 $Q$ 中的整格及两两相邻关系，$c_0$ 取得充分小，全体整格组成一张宽高均为 $R/s$ 同阶的矩形格网。记
$$
            v_D=s^{-2}\sum_{x\in D}e^{i\alpha_x}.
$$
各有固定正比例的格子完全落在两端内部，所以
$$
                    \sum_{e=(D,E)} |v_D-v_E|^2\ge c_1\delta^2 .      \tag{6}
$$
这是格网的离散 Poincaré 不等式。沿每行再沿每列作望远镜和 Cauchy，整网对均值的平方差和至多为右端边差和的 $C(R/s)^2$ 倍。前者由两端的已知值至少为 $c(R/s)^2\delta^2$。

对每组 $x,y$ 令 $a_e(x,y)$ 的辐角抵消 $e^{i(\alpha_x-\alpha_y)}-1$ 的辐角，零处任取。由 $G$ 的下界，
$$
       m_e:=\mathbb E_{p'}X_e-\mathbb E_p X_e
         \ge c s^{-4}\sum_{x\in D,y\in E}|e^{i\alpha_x}-e^{i\alpha_y}|
         \ge c |v_D-v_E| .
$$
取 $Z=\Re\sum_e m_e X_e$，求和用全部上述档。两期望相差 $L=\sum_e m_e^2\ge c\delta^2\log R$，而分别在两律下方差均至多 $CL$。以中点作二选一判别，两边误判概率各至多 $C/L$。在两个事件上分别用 Cauchy–Schwarz 即得 (1)。有限小尺度用亲和度至多一补齐。

## 对开缝的限制

在[单流预测 (3)](quarter.md#单份真实流上的判据)中，若未测的两片各含上述一块，任何只依赖有限个中间点的单一线性相位
$$
        w(g)=e^{i\theta_0+i\sum_{j\in M} t_j g_j}
$$
同 $i^{N_A}$ 的配对均为 $O((\log R)^{-1/2})$。这里 $A$ 及 $M$ 所测点有限。对总系数绝对值为 $o(\sqrt{\log R})$ 的线性相位组合仍趋零。只需线性相位的支撑有限，系数及位置可以随 $R$ 任取。若在大反射盒中先计算，对固定 $R$ 可凭 $Q$ 内角边缘的总变差收敛取相同上极限，不要求优化角表有共同极限。

这个限制适用于任意固定正相对缝宽，因而不能靠先将格距送零再令缝宽趋零消掉。它没有排除依赖整张表的非线性预测，也没有限制改在其它基上作秩一测量。
