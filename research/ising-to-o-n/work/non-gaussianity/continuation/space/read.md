# 从一个副本的振幅表读出真正的双层重叠

**研究推导，待复核。** 此处同时用到[可积纪录下的带场预测](../weight/README.md#临界设定与量词)与[双层极点](../planes/pressure.md#假设与尺度)。固定 $N=3,4$，假设四点 Wick 反设及可积二荷纪录，取共同子列，临界态为偶周期磁化率阈值处的周期极限。格距、振幅、荷的单位同前，所有读表在[充分大的有限周期图](../trace/posterior.md#单层实验)上作。由端点的平移不变态唯一性，高温侧平移不变极限也给出这个态。

先说明所用的[平方尾条件 (6)](../../../dimer-hit/highpass.md#临界自由态上的充分输入)在这里自动满足。记 $1<\rho_0<3/2$ 为可积纪录指数。在[普通增长 (1)](../../twoplane/regular.md#结论)中用较大指数 $3/2<\theta<3$ 构造 $B(r)$。于是
$$
 B(r)\lesssim b_R(R/r)^{\rho_0},\quad b_R/g_R\lesssim B(r)/g_r,
 \quad g_r\lesssim g_R(R/r)^{\rho_0}\quad(1\le r\le R).
$$
所以 $X_R\asymp R^3g_R$，近对角普通二点的平方和除以 $R^3g_R^2$ 在半径 $\delta R$ 内的上极限至多 $C\delta^{3-2\rho_0}$，原点可按半径一支付。

## 结论

以 $Y_i$ 表方窗内的自旋除以单色协方差算子范数的平方根，$K$ 为所获单色协方差，$Kv=v>0,\ \|v\|_2=1$。记
$$
 M=\sum_i v_iY_i,\quad d=1-\mathbb E_0(M^1)^4/3,\quad
 \eta=d^{1/4},\quad\tau=\eta^2,\qquad T_R=\tau\sum_iY_i{Y'_i}^{\mathsf T}.
$$
这里 $d\to0$ 见[主窗的收敛](../weight/apply.md#主窗的收敛)。两份独立的原始零场样本按 $e^W$ 倾斜归一得 $\mathbb Q$，$W=\operatorname{tr}T_R/\tau$，所有轴均参与。

取正交分解 $A\oplus B=\mathbb R^N$，各维数 $k_b\le2$，投影为 $P_b$，$b=A,B$。记
$$
      x_b=\operatorname{tr}(P_b T_R)=\tau W_b,\quad S=x_A+x_B,
      \quad a_i=|P_A s_i|^2 .
$$
$a$ 只取**第一层**。给定该表，对每块选任一单位轴 $e_b$，算原单层零场下的
$$
        Z_b(h\mid a)=\mathbb E_0[e^{h e_b\cdot M}\mid a] .
$$
则对每个固定 $z>0$，于实际 $\mathbb Q$ 概率下
$$
   \boxed{\quad
        \tau\log Z_b(z/\eta\mid a)
                  -z\sqrt{(x_b)_+}\longrightarrow0 .
   \quad}                                                            \tag{1}
$$
可以同时取 $z$ 在右半平面任一紧集上，使用正轴实对数的解析延拓。只取 $z=1$ 就能从表估计两块重叠。换用第二层的表 $a'$ 也成立。

另取任意固定非负非零光滑紧支测试 $w$。令 $F_m$ 为[主磁窗](../weight/apply.md#主窗的收敛)在单色 $\sqrt2\,s^1$ 单位下的连续权，$p=G F_m$，$\alpha$ 为磁链系数，$B_*=\alpha\int wp^2>0$。从第一层的局部读数构造
$$
 C_R(w)=\frac{2\tau}{B_* R^3 b_R}
         \sum_i w(i/R)(s_i s_i^{\mathsf T}-I/N).
$$
有
$$
       \boxed{\quad
       C_R(w)-\left(T_R-\frac{S}{N}I\right)\longrightarrow0
              \quad\text{于 }\mathbb Q\text{ 概率}.
         \quad}                                                       \tag{2}
$$
所以除去标量部分，连任意一个远离方窗的固定小体窗也能读到同一矩阵。这里的小体窗仍先在连续空间固定。取有限个坐标分块即可从第一层用 (1) 取得整份 $T_R$，或用一个分块读总迹并用 (2) 读其余部分。

## 带着表和次数替换第二层

给定第一层的 $a$。令 $\Gamma$ 是与 $Y'$ 同协方差的独立高斯场，用 $W_b^G$ 表示相应重叠。对每组非负整数 $n_b$，
$$
   0\le\mathbb E_0\left[\prod_b W_b^{n_b}\mid a\right]
       \le \mathbb E_0\left[\prod_b (W_b^G)^{n_b}\mid a\right] .        \tag{3}
$$
确实按位置展开，第一层在每块内用球面配对给出非负链权。每条配对收缩后只给第二层指定块的一枚点积。由[单层表比较](../spectrum/amplitude.md#全耦合的一份表由单层混合实场控制)的[点积 Wick 上界](../../../dimer-hit/vector.md#任意阶点积比较)，可对每个块分配作比较。特别，未要求所有指定实色的混合矩都受同色 Wick 逐项上控。

两端除以 $\prod n_b!$，乘 $\pi_0(da)$，以各自总质量归一，得表和次数的两种联合概率 $\mathcal P,\mathcal G$。$\mathcal P$ 的表边缘是 $\mathbb Q$ 的表边缘。两总质量都与 $\eta^{-N}$ 同阶，由[极点主项下界](../planes/pressure.md#矩阵极限)及下述高斯积分。因此在整个表和次数空间上 $\mathcal P\le C\mathcal G$。

写 $H=K-vv^{\mathsf T}$，$Q_b(L)=\sum_{ij} L_{ij}(P_bY_i)\cdot(P_bY_j)$。在 $\mathcal G$ 下可以先以 $\exp(\sum_b Q_b(K)/2)$ 倾斜第一层，给定它后抽独立
$$
               n_b=2\,{\rm Pois}(Q_b(K)/2).
$$
线性化 $\sum_b Q_b(vv^{\mathsf T})/2=|M|^2/2$。乘 $\eta^N$ 后第一层的未归一测度可写成
$$
 (2\pi)^{-N/2}\int_{\mathbb R^N}
        r_R(|u|^2)\,du\, e^{\sum_b Q_b(H)/2}\,d\mathbb P_{u/\eta},
 \qquad r_R(|u|^2)=e^{-|u|^2/(2\tau)}\mathbb E_0 e^{u\cdot M/\eta},
$$
其中 $\mathbb P_{u/\eta}$ 表示单层归一实场律。对固定 $u$，该场下 $\eta M\to u$ 且 $\tau\sum_b Q_b(H)\to0$ 于概率。由[余模式估计](../../../dimer-hit/transverse.md#两种高斯积分)，某个 $p_0>1$ 下有
$$
       \mathbb E_{u/\eta} e^{p_0\sum_b Q_b(H)/2}
                            \le C/r_R(|u|^2).
$$
故任意在几乎处处固定 $u$ 下消失的事件，加上此指数权后仍可忽略，先 Hölder 再用 $r_R(|u|^2)^{1-1/p_0}$ 的可积控制函数。控制函数来自[实场亏损函数](../spectrum/amplitude.md#全耦合的一份表由单层混合实场控制)在大球外的一致高斯尾。Poisson 条件方差遂给出 $\tau n_b-|P_bu|^2\to0$ 于概率。

在该场下由[多块预测 (2)](../weight/joint.md#同时预测)，几乎处处固定 $u$ 时 $\tau\log Z_b(z/\eta\mid a)\to z|P_b u|$。另由[二荷均值和集中](pole.md#一访的损失)及[临界系数](../weight/apply.md#系数及实际观测)，
$$
            \operatorname{tr}(P_A C_R(w))
                      \ \longrightarrow\ |P_Au|^2-(k_A/N)|u|^2 .
$$
确实在 $u$ 方向取第一轴，对每个横向轴取实部二荷除以场强平方，得极限 $B_*/2$。横向无迹部分是这些读数之差及其旋转，纵横混合项为虚部。线性组合即给任意无迹矩阵的均值和集中。上式左边只用表 $a$，因为 $\operatorname{tr}P_A(s_i s_i^{\mathsf T}-I/N)=a_i-k_A/N$。

因此 (1)、(2) 的投影迹版本将 $x_b$ 换成 $\tau n_b$ 后在 $\mathcal G$ 下成立，遂在 $\mathcal P$ 下成立。此步只转移两次读数差的收敛，未将 $u$ 本身赋给真实双层样本。

## 从次数回到重叠

对任何有界表函数 $f_R$ 和固定 $h_b\ge0$，有
$$
 \mathbb E_{\mathcal P} f_R(a)e^{-\sum_b h_b\tau n_b}
   =\mathbb E_{\mathbb Q} f_R(a)
                 \exp\left(\sum_b(e^{-h_b\tau}-1)W_b\right).
$$
右边指数因子在二阶范数一致有界，因竖边强度 $2e^{-h_b\tau}-1$ 最终都在 $[0,1]$，可按非负次数展开。故对一致有界的 $f_R$ 可把因子换成 $e^{-\sum_b h_b(x_b)_+}$，用重叠紧性及其极限半正定性。以任意上述表读数的有界连续函数作 $f_R$，表读数已由次数版本给出紧性。Laplace 唯一性使联合聚点相同，即得 (1) 及 (2) 的投影迹结论。解析紧收敛可取右半平面可数紧穷竭上的一致拓扑，此时次数版本也给出所需紧性。

二维投影张成全体实对称矩阵。事实上若一个对称矩阵与全部二维投影迹内积为零，则在其特征基中任意对特征值之和为零。固定有限个张成投影，分别作上述转移，再用 $T_R$ 的反对称部分依概率趋零，即得 (2)。论证适用于每个分块各自的表，不依赖于同时给定互不相容的多张表后的条件独立性。
