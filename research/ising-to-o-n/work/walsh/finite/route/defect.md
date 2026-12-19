# 反射缝上的偶荷插入

沿用[反射和双盖](torus.md)的任意有限图、边标记 $b$ 和反射 $R$，本页取零场。写 $Z_R,Z,Z_{\sim}$ 为反射图、普通图、双盖配分，$\Theta=Z_R/Z$，$Q=Z_{\sim}/Z^2$。记 $z_x=e^{i\theta_x}$，$z^q=\prod_x z_x^{q_x}$，$q\in\mathbb Z^V$，定义

$$
M_q=\langle z^q\rangle_R,\qquad
T_q=\langle z^q\overline{(z')^q}\rangle_{\sim}.
$$

第二式用两张的对应位置。两者非负，因为边指数均为正系数乘余弦字符，Fourier 展开后角积分只留平衡项。整体加 $\pi$ 的对称性给出 $\sum q_x$ 为奇数时 $M_q=0$。

## 唯一奇圈

用原图单层普通配对圈样本，$k_x$ 是 $x$ 的半度，$v_x(L)$ 是圈 $L$ 在 $x$ 使用的配对数。记 $N$ 为 $b$ 总和奇的圈数，在 $N=1$ 时记唯一的奇圈为 $L_*$。有

$$
\boxed{\quad
\Theta M_{2e_x}
=\mathbb E\left[\mathbf1_{N=1}\frac{v_x(L_*)}{k_x+1}\right].
\quad}\tag{1}
$$

在反射积分中插入 $z_x^2$，即在 $x$ 加两条向量为 $u=(1,i)$ 的标号腿。因 $u^{\mathsf T}u=0$，这两腿不能互配。把它们所接的两条内半边重新配起来，恰好给出一个原样本和在 $x$ 选定的一对。每个选择有两种接腿顺序，球面矩系数多 $1/[2(k_x+1)]$。被选中的圈改成两腿之间的路，其权为 $u^{\mathsf T}R^{b(L)}u$，奇圈给二、偶圈给零。其余圈必须全偶，故得 (1)。特别地

$$
\Theta\sum_x M_{2e_x}=\mathbb E\left[\mathbf1_{N=1}
 \sum_x\frac{v_x(L_*)}{k_x+1}\right].
$$

此处计数的是恰一奇圈的样本，一般不能改成奇圈总长度期望。

## 偶荷矩阵

在[双层共同边次数](torus.md#两次矩) $m$ 上，记

$$
I_m^R(2q)=\int z^{2q}
\prod_{e=xy}\cos(\theta_x-(-1)^{b_e}\theta_y)^{m_e}\,d\theta,
\qquad d_q(m)=I_m^R(2q)/I_m(0).
$$

分母是无反射无插入的积分，只在共同分布的支撑上计算。则

$$
\boxed{\quad
\mathbb E d_q=Q T_q,\qquad
\mathbb E d_q d_r=\Theta^2 M_{q+r}M_{q-r}.\quad}\tag{2}
$$

实际上，两张角 $\alpha+\delta,\alpha-\delta$ 上分别插入 $q,-q$，换页时只有差角反射，外荷全落在差角上，给出第一式。两份反射图分别插入 $q+r,q-r$ 时，两层均反射，外荷变成 $2q,2r$，得到第二式。两套新荷均逐点为偶数，故各点须为偶度。此时普通积分 $I_m(0)$ 严格正，因为任一欧拉定向给正贡献。

取 $r=q$ 得 $\mathbb E d_q^2=\Theta^2M_{2q}$。再用 $q=0$ 与 $q=e_x$ 时得到的随机向量正交，置

$$
A_{xy}=M_{e_x+e_y}M_{e_x-e_y},\qquad t_x=T_{e_x}.
$$

则 $A$ 半正定，$t$ 在其值域内，且以 $A^+$ 表示 Moore–Penrose 逆时有

$$
\boxed{\quad Q^2(1+t^{\mathsf T}A^+t)\le\Theta^2.\quad} \tag{3}
$$

这就是常数一投影到 $d_0$ 及 $\{d_{e_x}\}$ 张成空间所得的 Bessel 不等式。其中 $A_{xy}=\langle X_x X_y\rangle_R^2-\langle Y_x Y_y\rangle_R^2$。只取一个点给 $Q^2t_x^2\le(\Theta^2-Q^2)M_{2e_x}$。式 (1) 和 (3) 可在同一图上使用，没有把双层共同边次数律等同于单层圈律。

## 单点分布

固定欧拉多重图 $m$，在 $x$ 以外各点配对，留下若干不碰 $x$ 的闭圈和从 $x$ 回到 $x$ 的段。按每个闭圈乘二、每段乘一的普通权归一。令 $F$ 表示不碰 $x$ 的圈均为偶圈，$B$ 为 $b$ 总和奇的段数。给定这些数据，反射积分中每个奇段贡献 $\cos(2\theta_x)$，偶段贡献一。因此

$$
d_{j e_x}(m)=
\mathbb E\left[\mathbf1_F 2^{-B}\binom{B}{(B-j)/2}\,\middle|\,m\right],\qquad j\in\mathbb Z, \tag{4}
$$

非整数或超界下标给零。尤其 $\sum_jd_{j e_x}\le1$，$d_{e_x}\le1/2$。和 (2) 联用给

$$
\Theta^2 M_{2e_x}\le Q t_x/2.
$$

在 (4) 的同一 $m$ 上，$d_0$ 与 $d_{e_x}$ 不能同时非零，因为 $F$ 下 $B$ 的奇偶性由 $\sum_e b_em_e$ 决定。

## 桥接的符号

取两个独立有限图，各自带反射标记。用一条普通强度 $J$ 的桥连接两图指定点，分别以 $a,b$ 表示这两点。普通图配分多因子 $I_0(J)$，这里 $I_j$ 是变形 Bessel 函数。双盖多两条桥，分开桥两边后各图独立整体旋转不变，只留下两条桥上相反的荷，故

$$
\frac{Q_{\rm joined}}{Q_1Q_2}
=1+2\sum_{j\ge1}
\left(\frac{I_j(J)}{I_0(J)}\right)^2 T^{(1)}_{j e_a}T^{(2)}_{j e_b}.
$$

同理反射图只有偶荷，给出

$$
\frac{\Theta_{\rm joined}}{\Theta_1\Theta_2}
=1+2\sum_{j\ge1}
\frac{I_{2j}(J)}{I_0(J)} M^{(1)}_{2j e_a}M^{(2)}_{2j e_b}.
$$

若两图各为一个正强度环且各带一道反射缝，两式在 $J>0$ 时均严格大于一。第一式因两份双盖连通，第二式例如由 (1) 取每边恰一副本即可。故新增普通边未必使 $Q$ 或 $\Theta$ 下降，即使新增边是一条桥。此现象也可在原来已有小正强度的桥上比较，由公式或连续性即可。以上恒等式还没有给出三维临界立方体上的一致下界。
