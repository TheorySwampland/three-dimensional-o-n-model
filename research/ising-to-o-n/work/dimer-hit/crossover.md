# 高斯候选的双层临界窗口

以下给出一条带有明确前提的极限定理。若单层立方体磁化的归一化四阶亏损沿某列趋零，且该列二点平方核没有微观质量损失，则在相应双层模型的高斯极点，有一个可显式描述的放大模式。余下空间模式贡献一个确定的行列式。该推导可用于排除高斯候选的检验，并未证明这样的单层序列确实存在。

## 假设与结论

取三维临界自由态、立方体 $D_R=\{1,\ldots,R\}^3$、$n=R^3$，用[双层极点比较](edge.md)的记号。具体为单分量协方差 $C$、$\lambda=\|C|_{D_R}\|_{\rm op}$、$K=C|_{D_R}/\lambda$、$Y_i=s_i/\sqrt\lambda$、$Kv=v$、$v>0$、$\|v\|_2=1$。写
$$
M=\sum_i v_i Y_i,\qquad d=-\kappa_4(M^1)/3,\qquad
W=\sum_i Y_i\cdot Y'_i,\qquad U=M\cdot M',
$$
$$
Z(q)=\mathbb E e^{qW},\qquad Z_0=\mathbb E e^U.
$$
两层在未加权前为独立副本。取 $N=2$，回到 Ising 时取 $N=1$。假设沿所给列 $R\to\infty$ 有

* $d\to0$。
* [平方尾部条件](highpass.md)式 (6) 成立。这里只用其中的矩阵后果，即 $c/\sqrt n\le v_i\le C_0/\sqrt n$、$K_{ij}\ge c v_i v_j$、$(K^2)_{ij}\le C_0 v_i v_j$、$\|K-P_{R,k}KP_{R,k}\|_{\rm F}\to0$（先取 $R$ 上极限，再令 $k\to\infty$），以及 $\|K\|_{\rm F}$ 在任意相对宽度趋零的对角带内一致趋零。

后一个假设使得 $K$ 的特征值 $1=\lambda_1\ge\lambda_2\ge\cdots$ 在 $j\ge2$ 一致小于 $1$，且 $\sum_j \lambda_j^2$ 一致有界。按[重叠极点下界](../loop/overlap.md)写
$$
\mathbb E e^{h M^1}=\prod_j (1+p_j h^2/2),\qquad \sum p_j=1,\qquad \sum p_j^2=d .
$$
将 $a_{R,j}=p_j/\sqrt d$ 递减排列。总能再取子列，使每个 $a_{R,j}\to a_j$。置
$$
\mathcal L(u)=\exp\left(-\frac{1-\sum_j a_j^2}{8}|u|^4\right)
\prod_j\big(1+a_j|u|^2/2\big)\exp(-a_j |u|^2/2),\qquad
\mathcal Z=\int_{\mathbb R^N}\mathcal L(u)^2\,du .
$$
此处 $\sum a_j^2\le1$。

**定理。** 在任何上述子列上成立
$$
\boxed{
 d^{N/4}Z_0\longrightarrow (2\pi)^{-N/2}\mathcal Z,
 \qquad \frac{Z(1)}{Z_0}=
 \prod_{j\ge2}(1-\lambda_j^2)^{-N/2}+o(1).}
\tag{1}
$$
以 $e^W/Z(1)$ 作为两副本联合律相对于乘积律的密度，在此律下
$$
(d^{1/4}M,d^{1/4}M',\sqrt d\,W)
\ \Longrightarrow\ (u,u,|u|^2),
\qquad u\sim\mathcal Z^{-1}\mathcal L(u)^2\,du.
\tag{2}
$$
有只依赖上述一致常数的 $s_0>0$，使每个 $|s|<s_0$ 都满足
$$
\frac{Z(1+s\sqrt d)}{Z(1)}
\longrightarrow
\frac1{\mathcal Z}\int e^{s|u|^2}\mathcal L(u)^2\,du .
\tag{3}
$$
若 $\max_j p_j=o(\sqrt d)$，则 $\mathcal L(u)^2=e^{-|u|^4/4}$。一般没有这个假设，也不排除最大的 Lee–Yang 权与 $\sqrt d$ 同阶。式 (2) 的有序模式来自双层耦合的临界调节，并非所研究的单层临界自旋本身。

## 大实场的局部误差

先对单层施加 $h v$ 方向的实场，即用 $e^{h M^1}$ 倾斜，$h\ge0$。记实向均值 $m_i(h)$、纵横两个中心化协方差 $L_h,T_h$（Ising 只有纵向）。坐标均为 $Y$ 单位。XY 由[正场的分量比较](../lee/response.md)得
$$
0\le L_h\le T_h\le K\qquad\text{逐项}.
$$
Ising 用普通 GHS 得 $0\le L_h\le K$。这些比较对任意逐点非负的实场都成立，也适用于给定有限窗口上的自由极限。XY 可先旋转整体，让场方向变成第一分量。各层有限矩与有限场导数在热力学极限按有界连续期望之比传递。

固定 $u\in\mathbb R^N\setminus\{0\}$，取 $h=d^{-1/4}|u|$。要证明
$$
\|m(h)-h v\|_2=o(1),\qquad
\|K-L_h\|_{\mathrm F}+\|K-T_h\|_{\mathrm F}=o(1).                 \tag{4}
$$
直接对 Lee–Yang 乘积的一阶、二阶导数估计，得
$$
0\le h-v^{\mathsf T}m(h)
=\sum_j \frac{p_j^2 h^3/2}{1+p_j h^2/2}\le h^3d/2,
\qquad 0\le1-v^{\mathsf T}L_h v\le 3h^2d/2.
$$
后一式配合逐项界，给出协方差差值的 $v_i v_j$ 加权 $L^1$ 范数趋零。对角带以外 $K_{ij}\le C_\delta/n$，由[两尺度估计](../infrared/scale.md)逐项可得；对角带内用平方尾部。因此有 (4) 的协方差结论。

均值还需避免把误差集中到少数点。对非负向量场强 $b$，令
$D_i(b)=(K b)_i-\mathbb E_b Y_i^1$，其中 $\mathbb E_b$ 的指数为 $\sum_j b_j Y_j^1$。由上面的纵向比较，$D_i$ 递增且 $0\le\partial_jD_i\le K_{ij}$。暂时把 $K$ 和 $Y$ 用同一单位延伸到全格，对于有限源而言比较依然成立。

令 $b=hv$，切除厚度为 $\lceil\delta R\rceil$ 的边界层得 $b^\circ$。由 $\sum_j K_{ij}^2\le C_0 v_i^2$ 和边界顶点数上界，
$$
0\le D_i(b)-D_i(b^\circ)\le C h v_i \sqrt\delta
$$
对固定 $0<\delta<1/4$ 与充分大 $R$ 成立。每个 $i$ 有至少 $c \delta^3 n$ 个位移 $t$ 满足 $|t|_\infty\le\lceil\delta R\rceil$、$i+t\in D_R$。对这些位移，平移后的核心源支撑仍在盒内并受 $C_1 hv$ 控制。故
$D_i(b^\circ)\le D_{i+t}(C_1 hv)$，只用平移不变性和单调性。把右侧平均，并再次用同一探针的 Lee–Yang 界，得
$$
\sup_i \frac{D_i(hv)}{h v_i}
\le C\sqrt\delta+C\delta^{-3}h^2 d .
$$
先令 $R\to\infty$ 再令 $\delta\downarrow0$ 可使右侧趋零。于是
$$
\sum_i D_i(hv)^2
\le o(h)\sum_i v_iD_i(hv)\le o(h^4d)=o(1).
$$
这证明 (4)。这里核心源的平移使用的是**无限体积自由态**，不能直接对一个被物理边界截断的观测盒平移。

## 正场下的中心化读数

对任意有限组系数满足 $|b_i|\le C v_i$ 的宏观线性读数，在上面的大实场下减去均值后，其联合分布渐近为与 $K$ 具有同样协方差的独立分量高斯场的读数。此处渐近可理解为沿任意协方差收敛的子列发生弱收敛。

用 Cramér–Wold，只需一个向量系数 $b_i\in\mathbb R^N$。考虑
$$
F(t)=\log\mathbb E_h\exp\left(t\sum_i b_i\cdot Y_i\right).
$$
在 $|t|<c h$ 的复圆盘内，可选取一致小的 $c>0$ 使每个点的复场满足多元 Lee–Yang 无零点条件。对 XY 而言，第一分量加减第二分量乘 $\mathrm i$ 的实部都正；Ising 只需第一分量实部正。见[荷变量的正半平面证明](../lee/response.md)。未施场的点先补一个趋零的正实场，用 Hurwitz 定理与 $t=0$ 处正值。这样 $F$ 有 $F(0)=0$ 的全纯支。取模后将实场逐点对齐，再用[实场方向界](pole.md)中普通 Wick 的一步（无需严格裕度），得 $\Re F(t)\le C' h^2$，因为实场长度向量的二范数为 $O(h)$，且分母至少为一。于是由正实部函数的 Taylor 系数界，或 Borel–Carathéodory 接 Cauchy 估计，$k$ 次系数绝对值至多 $2C'h^2/(ch)^k$。固定 $t$ 上三阶及以上部分趋零。线性项由中心化消去，二阶项由 (4) 给出，纵横交叉项为零。由此得所述高斯逼近。

写两份在同一个场中的独立样本为 $Y,Y'$，并令 $\widehat Y,\widehat Y'$ 分别减去其均值。若 $P=P_{R,k}$ 为[块平均投影](highpass.md)，则
$$
\mathbb E_{h,h}|\widehat Y^{\mathsf T}(I-P)\widehat Y'|^2
=\sum_{D=L_h,T_h}\operatorname{tr}((I-P)D(I-P)D).
$$
上式转置表示同时作分量内积，Ising 只取一项。由 (4) 和块逼近，右边在先取上极限再令 $k\to\infty$ 时为零。每个固定块的单位平均向量逐项受 $C_k v$ 控制。因而 $\widehat Y\cdot\widehat Y'$ 与两层最高模式的中心化读数可以同时作高斯逼近。对照高斯场本身也有相同的块逼近误差。$\|L_h\|_{\rm op},\|T_h\|_{\rm op}\le1$ 由逐项界得到，故 (4) 的均值控制还允许在 $W-U$ 中把中心化场换回原场，误差在 $L^2$ 中为 $o(1)$，因为 $I-vv^{\mathsf T}$ 消去 $h v$。

进一步抽取使每个 $\lambda_j$ 收敛的子列，记极限为 $\ell_j$，平方尾紧给出 $\ell^2$ 收敛。上述结论具体为
$$
 (M-h e_1,M'-h e_1,W-U)
 \Longrightarrow (G_1,G'_1,\mathcal R),\qquad
 \mathcal R=\sum_{j\ge2}\ell_j G_j\cdot G'_j,                       \tag{5}
$$
其中所有 $G_j,G'_j$ 为独立 $N$ 维标准实高斯向量，和在 $L^2$ 中收敛。理由是可以先比较任意有界 Lipschitz 函数在块近似下的期望，固定块数时由有限维高斯逼近处理，随后减小块逼近误差。维数固定而协方差尚未收敛时，对任一子列都可再抽协方差收敛子列，因而原比较误差趋零。最后在精确高斯场中沿 $K$ 的谱基展开，得到 (5)。

## 秩一倾斜的辅助场

由高斯积分
$$
e^U=\pi^{-N/2}\int_{\mathbb R^N}
 e^{-|h|^2+h\cdot(M+M')-|M-M'|^2/4}\,dh .
$$
令 $h=d^{-1/4}u$，外场方向按需要旋转。定义
$$
L_R(u)=e^{-|h|^2/2}\mathbb E e^{h\cdot M}
=\prod_j(1+a_{R,j}|u|^2/2)e^{-a_{R,j}|u|^2/2}.
$$
由 $\sum_j a_{R,j}^2=1$，取对数并在小权尾部展开到二阶，余项绝对值至多 $C_u\sup_{j>k} a_{R,j}$，此最大值至多 $1/\sqrt k$。故 $L_R(u)\to\mathcal L(u)$。并且 $x-\log(1+x)\ge x^2/(2+2x)$ 给出
$$
0<L_R(u)\le\exp\left(-\frac{|u|^4}{8+4|u|^2}\right).
$$
因此在 $d^{N/4}Z_0$ 的积分中可用支配收敛。由 (5) 与
$\mathbb E\exp(-|G_1-G'_1|^2/4)=2^{-N/2}$，得到 (1) 第一式。对同一积分插入任意有界连续函数，得到在秩一倾斜律 $\nu_0=e^U\mu/Z_0$ 下
$$
(d^{1/4}M,d^{1/4}M',\sqrt d\,W,W-U)
\Longrightarrow(u,u,|u|^2,\mathcal R),
$$
其中 $u$ 的律为 (2)，且与 $\mathcal R$ 独立。这里 $\mu$ 表示未扰动两层的乘积概率。$u=0$ 处没有使用大场逼近，它是积分中的零测集。

## 从秩一到局部竖直耦合

写 $\nu=e^W\mu/Z(1)$。由[单模式剖面](profile.md)的 $0\le\operatorname{tr} B-b\le C$ 和正张量主化 $Z(1)\ge Z_0$，有
$$
0\le D_{\rm KL}(\nu\Vert\nu_0)
=N(\operatorname{tr}B-b)-\log(Z(1)/Z_0)\le NC.
$$
因此 $d\nu/d\nu_0$ 在 $\nu_0$ 下统一可积，因为 $x\log x$ 在 $x\ge0$ 上有下界且在正无穷超线性。由[定量极点比较](edge.md)及 (1) 第一式，$Z(1)/Z_0$ 一致有界，所以 $e^{W-U}$ 也在 $\nu_0$ 下统一可积。对 (5) 中余模式的指数作截断后再去掉截断，得到
$$
\frac{Z(1)}{Z_0}\longrightarrow \mathbb E e^{\mathcal R}
=\prod_{j\ge2}(1-\ell_j^2)^{-N/2}.
$$
最后一步用一致谱隙与平方可和性，部分和的指数在某个大于一的 $L^p$ 中一致有界。行列式在此类序列上对谱的 $\ell^2$ 收敛连续。右边换回 $\lambda_j$ 的乘积，误差必沿原序列趋零，因为任意子列都有满足以上谱收敛的子列。这证明 (1) 第二式。对同一换测度过程加入 (2) 左侧的有界连续测试，余模式的因子因独立而抵消，给出 (2)。

最后，由[极点邻域界](edge.md)及 $Z(1)\gtrsim d^{-N/4}$，某个 $s_1>0$ 使 $\mathbb E_\nu e^{s_1\sqrt d\,W}$ 一致有界；负参数端 $\mathbb E_\nu e^{-s_1\sqrt d\,W}\le1$，取 $s_1\le1$ 即可。对 $|s|<s_1$ 用统一可积性得到 (3)。同理可收敛全部关于 $\sqrt d\,W$ 的矩。关于 $d^{1/4}M$ 的矩由剖面的 Wick 上界传递。特别
$$
N\sqrt d\, b\longrightarrow \mathcal Z^{-1}\int |u|^2\mathcal L(u)^2\,du .
$$
