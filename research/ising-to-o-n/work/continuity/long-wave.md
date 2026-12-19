# 有序相中纵向红外振幅的消失

取三维最近邻铁磁 XY 的全零角边界态，记 $X_x=\cos\theta_x$，$s_x=(X_x,\sin\theta_x)$，$m=m(\beta)>0$。用[齐向纯态的红外涨落](spin-wave.md)中的 $A_L,A_T$ 定标。

[球谐与振幅秩一](transverse.md#圆周的单点论证)已经去掉下述可和性假设，得到每个有序温度上的纵向零振幅。这里保留从温度导数控制固定中性读数的独立论证。

**定理。** 若格点纵向磁化对温度的局部响应可和，即
$$
 \sum_{x\in\mathbb Z^3}\operatorname{Cov}^+(X_x,C_e)<\infty,
 \qquad C_e=\cos(\theta_u-\theta_v),\quad e=\{u,v\}
                                                               \tag{1}
$$
对一条最近邻边成立，则 $A_L=0$。这覆盖 Lebesgue 几乎处处的 $\beta>\beta_m$。因此在这些温度，$R^{-5/2}$ 归一化下只有垂直于自发磁化的非零高斯自由场，且 $A_T\ge m^2/\rho$。

证明不需要对 (1) 的和有统一上界。其中心步骤是将任一**固定**局部中性观测的长波响应剔除，再用[任意块标量的红外界](block.md)消去随块大小递减的二次误差。若只用普通 Cauchy–Schwarz，第二步会损失一个随外测试尺度增长的因子。

## 温度的满测集

写 $m_L(\beta)$ 为原点在半径 $L$ 盒、盒外固定零角时的磁化。对任意内边集 $E$，
$$
 0\le\sum_{e\in E}\operatorname{Cov}_L^+(X_0,C_e)
       \le m_L'(\beta).
$$
这由 Ginibre 非负性，边界场的求导也是非负项。在任意有限闭区间 $[a,b]\subset(0,\infty)$ 上积分，先令盒增大，再沿有限边集穷竭，得到
$$
 \int_a^b\sum_e\operatorname{Cov}^+_\beta(X_0,C_e)\,d\beta
       \le m(b)-m(a)\le1 .
$$
平移和立方对称给 (1) 在所述满测集上成立。

## 固定的中性观测

固定满足 (1) 的温度。先取有限边组 $E$ 和 $0\le d_e\le\beta$，令
$$
 F_d=\exp(-\textstyle\sum_{e\in E}d_e C_e),\qquad D=\sum_{e\in E}d_e .
$$
有
$$
 |\operatorname{Cov}^+(X_x,F_d)|
 \le e^{3D}\sum_{e\in E}d_e\operatorname{Cov}^+(X_x,C_e).
                                                               \tag{2}
$$
事实上把各边耦合改为 $\beta-t d_e$，$0\le t\le1$。在有限正边界盒内，$\operatorname{Cov}_t(X_x,C_e)Z_t^2$ 的双角展开具有非负系数，见[有限降耦合比较](../infrared/sharpness/extension.md#有限降耦合下的相等传递)。此处 $X_x$ 可视为通向固定角的余弦。故该分子不增，且 $Z_t\ge e^{-D}Z_0$。积分 $m_x(t)$ 的导数，再乘 $\langle F_d\rangle\le e^D$，取无限体积极限即得 (2)。因此 $F_d$ 与 $X_x$ 的协方差可和。

令 $\overline F$ 表示观测量 $F$ 关于原点的带符号坐标置换平均。写
$$
 P_R=R^{-5/2}\sum_{x\in Q_R}(X_x-m),\qquad
 L_R(F)=R^{-5/2}\sum_{x\in Q_R} (F_x-\mathbb E F).
$$
由 (2) 有 $\mathbb E[P_R L_R(\overline F_d)]\to0$，因为未定标的双和至多为固定常数乘 $|Q_R|$。对固定 $E$，线性组合可一致逼近 $\prod_{e\in E}C_e$，例如取 $\prod_e(1-e^{-\epsilon C_e})/\epsilon^{|E|}$。把逼近式和目标都作上述立方平均，由[块标量估计 (1)](block.md)得 $L_R$ 作用在误差上时的 $L^2$ 范数由与 $R$ 无关的固定常数乘一致误差控制。$P_R$ 自身二阶矩有界。先取 $R$ 的上极限再送 $\epsilon\downarrow0$，得
$$
 \lim_{R\to\infty}\mathbb E[P_R L_R(\textstyle\prod_{e\in E}C_e)]=0.
$$
这里可去掉立方平均，因为该双和本身在立方作用下不变。

给定两点 $u,v$，选一条有限简单路径连接它们，令 $E$ 为其边集。上述乘积展开成非负系数的余弦和，其中含正系数的 $s_u\cdot s_v$。每个 Fourier 余弦项与 $X_x$ 的协方差皆非负，故
$$
 \mathbb E[P_R L_R(s_u\cdot s_v)]\longrightarrow0 .              \tag{3}
$$
路径长度在取极限前固定，证明没有把路径展开的系数视为与长度无关。

## 块磁化的平方

令 $U_r=|Q_r|^{-1}\sum_{x\in Q_r}s_x$。由 (3)，固定 $r$ 时，$\mathbb E[P_R L_R(|U_r|^2)]\to0$。而
$$
 |U_r|^2=m^2+2m(U_r^1-m)+V_r,\qquad V_r=|U_r-m e_1|^2 .
$$
由[纯态估计 (3)](spin-wave.md#齐向态的协方差)和二点红外上界，$\|V_r\|_2\le C_\beta/r$。这是因为均匀的非负块权在横向核下的方差为 $O(1/r)$，纵横两分量都有相应的次高斯矩界。$V_r$ 是立方不变的实变量，所以
$$
 \sup_{R\ge r+1}\|L_R(V_r)\|_2\le C_\beta r^{-1/2}.             \tag{4}
$$
固定 $r$ 时 $\|L_R(U_r^1)-P_R\|_2\to0$。可直接对每个有界平移造成的 $O_r(R^2)$ 个边缘点使用 $|X_x|\le1$。因此
$$
 2m\limsup_{R\to\infty}\|P_R\|_2^2
 \le C_\beta r^{-1/2}.
$$
送 $r\to\infty$ 即得纵向盒平均在此定标下消失。纵向中心化协方差逐项非负，故任意支在单位盒内的光滑测试的方差也消失，由 (1) 的假设推出 $A_L=0$。

该证明还给出反向限制。若某有序温度的 $A_L>0$，一切足够大但固定的立方块的磁化平方都必须对远纵场有非零的 $R^{-5}$ 双和读数，最近邻能量与磁化的协方差不能可和。未排除零测集上的这一分支。
