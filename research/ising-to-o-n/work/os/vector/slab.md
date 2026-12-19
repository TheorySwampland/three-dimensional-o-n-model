# 正边界磁化与两端扭转刚度

考虑三维最近邻 XY 铁磁单位自旋，$X_x=\cos\theta_x$，$Y_x=\sin\theta_x$，取固定的有限 $\beta>0$。记 $g(y)=\langle s_0\cdot s_y\rangle$ 为全空间自由态二点函数，$X_R=\sum_{Q_R}g$，$m_R^+$ 为半径 $R$ 立方体正边界的中心纵向磁化。$X$ 作自旋坐标或带整数下标作磁化率的意义由下标区分。

## 有限图恒等式

在柱体

$$
 D_R=[-R,R]\times[-2R,2R]^2\cap\mathbb Z^3
$$

保留内部最近邻边，仅在上下两端面施场 $u=\beta\mathbf1_{\{x_1=R\}}$、$v=\beta\mathbf1_{\{x_1=-R\}}$，侧面自由。令 $Z(\alpha,\gamma)$ 为两端源方向分别在角 $\alpha,\gamma$ 的配分函数，不带额外端面间的直接相互作用。写 $h=u+v$，$K_h(i,j)=\langle Y_iY_j\rangle_h$。定义

$$
 T_R=-\left.\partial_\alpha^2\log Z(\alpha,0)\right|_{\alpha=0}
 =\left.\partial_\alpha\partial_\gamma\log Z(\alpha,\gamma)\right|_{0,0}
 =u^\mathsf T K_h v .
$$

第一等式使用共同旋转不变性，第二等式由直接微分。此量正是[相对转角配分函数](../../lee/phase/angle.md)和[扭转曲率比较](../../lee/phase/rayleigh.md)中的两源读数。

设 $W$ 为中央层 $x_1=0$ 上全部自旋，令

$$
 B(W)=\mathbb E_h\left[\sum_i u_iY_i\,\middle|\,W\right].
$$

给定 $W$，最近邻 Gibbs 权分成两个互为镜像的独立半柱。因此下端得分 $\sum_i v_iY_i$ 的条件均值也是 $B(W)$，且

$$
 \mathbb E_h B=0,\qquad \mathbb E_h B^2=T_R.
 \tag{1}
$$

两端同时转动时，$W$ 的边缘概率密度在零角处的对数导数正是 $2B(W)$，故中央层记录共同角度的 Fisher 信息为 $4T_R$。这一步对任意两个条件独立的镜像半图成立。

取中央层上任意实系数 $f_i$。对 $\sum f_iY_i$ 的期望作共同转角微分，一方面得到纵向磁化之和，另一方面得到其与两端得分之和的协方差。条件化和 (1) 给出

$$
 \left(\sum_i f_i\langle X_i\rangle_h\right)^2
 =4\left(\mathbb E_h\left[B(W)\sum_i f_iY_i\right]\right)^2
 \le 4T_R f^\mathsf T K_h f.
 \tag{2}
$$

因此可用真正的远端扭转刚度代替[直接格点旋转](infrared.md)的局部梯度平方和。反射形成两个独立半柱不可少。把同一层的原始流方差直接换成两个分离闭面的协方差，一般不满足 (1)。

## 从六面化到双端

正场横向比较与共同转角恒等式给

$$
 m(h)=K_h h,\qquad 0\le K_{h+w}(i,j)\le K_h(i,j)\quad(h,w\ge0).
$$

具体见[逐点响应](../../lee/response.md)。因而对任意非负场列表逐点有 $m(\sum_a h_a)\le\sum_a m(h_a)$。把 $Q_R$ 上正边界的纵场按三对相反面分组，棱角处每个缺失近邻按所属面计一次。由立方对称，中心磁化至多是单独第一对面的贡献之三倍。

将这个仅第一对面施场的小盒沿中央层平移到任一 $(0,y)$，$|y|_\infty\le R$。平移后的盒子包含在 $D_R$，两端面分别包含于大柱的对应端面。加新顶点、铁磁键和非负纵场时，原点任一纵向磁化由 XY 余弦 Ginibre 不等式不减。于是

$$
 \langle X_{(0,y)}\rangle_h\ge m_R^+/3\qquad(|y|_\infty\le R).
$$

点积键的这个单调性只在 XY 使用。把 (2) 的 $f$ 取为中央层方块 $A=\{(0,y):|y|_\infty\le R\}$ 的指示函数，$K_h\le K_0\le g/2$ 逐项成立，第二步是自由图增边单调性。得到

$$
 \boxed{
 (m_R^+)^2\le \frac{18 T_R}{(2R+1)^2}
       \sum_{|y|_\infty\le 2R} g(0,y).
 }
 \tag{3}
$$

点积写法 $g(0,y)$ 在此指位移 $(0,y)\in\mathbb Z^3$ 的全空间相关。更一般地，可对 $A$ 上的所有非负总质量一的 $f$ 优化二次型 (2)。

若以 $\lambda$ 倍端面场代替 $u,v$，以上推导原样控制相应的六面 $\lambda$ 倍边界磁化。对原边界，$T_R$ 可由 [Rayleigh 单调性](../../lee/phase/rayleigh.md) 以两端场趋无穷的相位曲率上界。对 $T_R$ 本身施加线性角度插值，只给 $T_R\le C\beta R$。式 (3) 的益处在于没有预先丢掉由长程关联抵消的那部分梯度代价。

## 临界用途与尚缺的估计

在[自由磁化率阈值与磁化阈值之间](../../infrared/sharpness/extension.md)，$g(x)\le C X_s/s^3$ 对 $|x|_\infty=s$ 成立。分二维方壳求和有

$$
 (m_R^+)^2\le \frac{C T_R}{R^2}
 \left(1+\sum_{s=1}^{2R}\frac{X_s}{s^2}\right).
 \tag{4}
$$

若沿某些半径有 $X_s/X_R\le C(s/R)^{1+\epsilon}$ 对 $1\le s\le R$ 成立，结合滑动上界控制 $R\le s\le2R$ 可得

$$
 (m_R^+)^2\le C_\epsilon T_R X_R/R^3 .
 \tag{5}
$$

半径 $s=1$ 的比较也吸收了 (4) 中的常数。例如在 $X_R/R^{1+\epsilon}$ 的二进历史纪录上即满足此前提。若[红外振幅](infrared.md)为正，则 $X_R\asymp R^2$，式 (5) 对每个 $R$ 成立，指数可取 $1+\epsilon=2$。

特别地，若红外振幅为正，则**必有 $T_R\to\infty$**。否则取有界子列，在 $Q_{3R}$ 左右各选固定正比例大小的互离窗口，窗口间距离大于 $R$。以一个窗口的非负涂抹为外场源，另一窗口内每个点的响应由将其周围 $Q_R$ 外的场全部钉死控制在 $m_R^+$ 以下。这里用 XY 的纵场单调性，先在有限大盒做再取自由极限。正红外振幅下每条固定形状的分离窗口协方差在方差单位中有一致正下界，因为规范场沿全格距收敛为非退化高斯自由场。由 (5) 和[逐点响应的四阶缺口判据](../../lee/response.md)，该有界子列上存在非零的归一化四阶亏损，与高斯极限矛盾。具体计算如下。

取固定光滑非负非零的两个凸起 $a,b$，支撑在上述缩放窗口。令 $F=\sum_i a(i/R)X_i$，$V=\mathbb E F^2$，$c_j=\mathbb E[X_j F]$。此时 $V\asymp R^5$ 且 $\sum_j b(j/R)c_j\asymp R^5$。若 $T_R$ 有界，$m_R^+\le C R^{-1/2}$。对固定 $t>0$，
$$
 \sum_j b(j/R)\,\mathbb E_{t a/\sqrt V}X_j\le C' R^{5/2}.
$$
而若 $F/\sqrt V$ 高斯收敛，则[逐点响应](../../lee/response.md)给 $\mathbb E_{t a/\sqrt V}X_j\ge(1-o(1))t c_j/\sqrt V$，对 $c_j>0$ 一致。两式取固定足够大的 $t$ 冲突。也可直接用 (1) 型的次高斯一致可积性，将这个指数倾斜测试送到两个联合高斯涂抹的极限。

因此在标准比例的双端柱中，只要 $\liminf T_R<\infty$，便能排除正红外振幅。更一般地，在满足 (5) 并有宏观分离协方差下界的半径序列上，$T_R$ 一致有界便足以给出非高斯子列。此文未证所需的柱体刚度上界。

[两源混合压强方法](twist.md)另给出一个略宽柱体的完整体积估计及直接的四阶缺口下界，不需要对小尺度磁化率另加条件。
