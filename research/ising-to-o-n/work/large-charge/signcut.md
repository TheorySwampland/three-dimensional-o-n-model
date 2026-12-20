# 双副本的界面奇偶条件与荷二预测的集中

三维最近邻零场铁磁 XY，$\beta=\beta_\chi$。记 $z=e^{i\theta}$，$q=\cos 2\theta$，$K(v)=\langle z_v^2\bar z_0^2\rangle$，$k(r)=K(re_1)$，无限体积均取自由态。取两份独立自旋，第二份加撇，写
$$
 Q_v=q_v+q'_v,\qquad x=Re_1,\qquad b^2=k(2R).
$$
在对称自由盒 $\Lambda_N=[-N,N]^3\cap\mathbb Z^3$ 上切开第一坐标零面 $\Pi$。以下构造一个概率律 $\nu_N$，界面记录 $\xi$ 包含两套角的振幅和四种符号的奇偶数据。给定记录有一个右半盒的正概率律，以 $\mathbb E_\xi$ 表示其期望。$Q_v$ 可以在此律下直接读取。置
$$
 t(\xi)=b^{-1}\mathbb E_\xi Q_x .
$$
先固定 $R$ 让 $N\to\infty$。若[平坦磁谱](projectionlimit.md)的 $S(2R)/S(R)\to1$ 沿全部二进半径成立，则在[界面预测](interfaceprediction.md)选出的无穷列半径上
$$
 \boxed{\quad
 \lim_{L\to\infty}\liminf_R\liminf_N
 \int_{|t|>L}t^2\,d\nu_N\ \ge\ \frac13 ,
 \qquad
 \lim_N\int t^2\,d\nu_N=1 .
 \quad}                                                            \tag{1}
$$
特别是，在该分支上界面奇偶记录所给的归一化预测平方不一致可积。对每个固定 $0<\delta<1/8$，令 $x'=x+\lfloor\delta R\rfloor e_2$。还有
$$
 \boxed{\quad
 \limsup_{L\to\infty}\limsup_R\limsup_N
 \frac{1}{b^2}\int_{|t|>L}
    \operatorname{Cov}_\xi(Q_x,Q_{x'})\,d\nu_N
 \ \le\ -\frac13+C\sqrt\delta .
 \quad}                                                            \tag{2}
$$
$C$ 与 $\delta$ 无关。因而若能在该列上把这种条件负协方差的积分控制为 $o(b^2)$，便能排除磁谱全列平坦。单纯振幅预测的[一致可积性](interfaceprediction.md)用到条件正关联，界面奇偶条件改变了这一步。

## 两套角和界面正表示

在每个顶点用独立 Haar 角 $\alpha,\gamma$ 生成
$\theta=\alpha+\gamma,\ \theta'=\alpha-\gamma$。这是环面的满同态，推前是两份独立 Haar。双份边权为
$$
 \exp\{2\beta\cos(\alpha_i-\alpha_j)\cos(\gamma_i-\gamma_j)\}.
$$
每个顶点记录 $|\cos\alpha|,|\cos\gamma|$，它们决定两个正弦的绝对值。给定这些幅度，基准测度下两角各自正弦和余弦的四个符号是独立均匀的。忽略零测的坐标轴。对符号取 Walsh 基，即由四种符号的任意子集作乘积，系数用均匀概率取内积。

给右半盒所有面内边半权，其他边全权。将右半盒权积分掉严格在右侧的顶点变量，在 $\Pi$ 上保留振幅并取符号 Walsh 系数。把整个向量除以单副本全盒配分函数，记为 $Z$。类似地，在右半盒先插入 $D$ 得向量 $[D]$，故 $[1]=Z$。向量的坐标 $\xi$ 包含面上全部振幅和每点的一个符号子集。以 $d\lambda$ 表示振幅的乘积基准概率乘子集的计数测度。由 Parseval 和反射 $\vartheta$，
$$
 \langle [D],[F]\rangle_\lambda
 =\mathbb E_{\Lambda_N}^{\otimes2}[D\,\vartheta F],
 \qquad \|Z\|_2^2=1                                                   \tag{3}
$$
对实测试成立。右式用原来的两份物理自旋，测试取它们的函数。

逐边展开指数，四种基本因子为 $\cos\alpha\cos\gamma$、$\cos\alpha\sin\gamma$、$\sin\alpha\cos\gamma$、$\sin\alpha\sin\gamma$ 在两端的乘积。去掉符号后各项非负，内部符号积分要求每种奇偶都为零，界面要求等于所选子集。因此 $Z\ge0$。取 $d\nu_N=Z^2d\lambda$，在 $Z>0$ 的坐标，将这个非负展开除以 $Z$ 就给出右半盒全部振幅和边次数的条件概率律。展开及积分可交换，因有限图上取绝对值后的指数级数有界。

特别地 $Q_v=2\cos(2\alpha_v)\cos(2\gamma_v)$ 只读振幅。对任何只读振幅的 $D$ 有
$$
 [D]=Z\,\mathbb E_\xi D .
$$
在 $Z=0$ 处两端都取零，这由 $|[D]|\le\|D\|_\infty Z$ 得到。置
$$
 T=[Q_x]/b=Zt,\qquad U=[q'_x-q_x]/b.
$$
式 (3) 给 $\|T\|_2^2=\|U\|_2^2=K_{\Lambda_N}(x,\vartheta x)/b^2\to1$。而
$q'_x-q_x=2\sin(2\alpha_x)\sin(2\gamma_x)$ 为正系数乘四符号的积，故 $U\ge0$。

## 任意磁多项式乘以 $U$ 后与真空的重叠

取[界面磁窗](shellprobe.md)的非负光滑紧支撑测试 $f$。写
$$
 a=|[-R,R]^3\cap\mathbb Z^3|^{-1}\sum_{v\in[-R,R]^3\cap\mathbb Z^3}
       \langle z_v\bar z_0\rangle,\qquad
 M=\sum_{(0,p)\in\Pi}\frac{f(p/R)}{R^2\sqrt a}\,z_{(0,p)}=X+iY ,
$$
对 $M'$ 同样定义。固定 $R$ 后取 $N$ 足够大以包含支撑。任意界面多项式 $P$ 的乘法在 Walsh 基底中记为 $\mathcal M_P$。对 $X,Y,X',Y'$ 的任意固定实多项式 $P$，
$$
 \lim_R\limsup_N\int Z\,|\mathcal M_P U|\,d\lambda=0 .                \tag{4}
$$

事实上四个实线性式
$$
 X+X',\quad X'-X,\quad Y+Y',\quad Y-Y'
$$
的乘算子在 Walsh 基底中逐项非负。它们逐点分别是
$2\cos\alpha\cos\gamma,\ 2\sin\alpha\sin\gamma,\ 2\sin\alpha\cos\gamma,\ 2\cos\alpha\sin\gamma$
的非负加权和，符号单项式的乘法只是子集作对称差。把 $P$ 改用这四个线性式表达，将系数取绝对值得 $P_*$，则
$$
 |\mathcal M_P U|\le \mathcal M_{P_*}U .
$$
同 $Z$ 作内积，右端给 $b^{-1}\mathbb E^{\otimes2}_{\Lambda_N}[(q'_x-q_x)P_*]$。先取自由极限。[平坦磁谱的三点估计](projectionlimit.md)在所选半径上给出 $\langle z_x^2\bar M^2\rangle=o(b)$，因为窗点距 $x$ 均为固定倍数的 $R$，逐点三点为 $o(ab)$。对任意固定单副本磁多项式 $D$ 都有 $\langle q_xD\rangle=o(b)$。逐项只留总荷匹配的项，用[开迹交换](isolation.md)和真空交换抽取双荷的两个伙伴，其余用复 Wick 上界，正如[界面磁测试 (9)](shellprobe.md)。两副本独立，普通磁矩有界，得到 (4)。

## 确定逃向小概率集合的比例

取任意固定 $L>0$。由 (4)，
$$
 \lim_R\limsup_N
  \left|\int_{|t|\le L}T\,\mathcal M_P U\,d\lambda\right|=0 .         \tag{5}
$$
此处在 $Z=0$ 的坐标令 $t=0$。以下在任意子列中再取子列，使[界面磁矩公式 (4)–(6)](shellprobe.md)成立。具体地，普通磁极限是中心圆对称复高斯 $Z_0$，$\mathbb E|Z_0|^2=v>0$；由 $q_xq_{\vartheta x}/b^2$ 加权的单份磁矩极限是同一高斯按
$$
 \frac12(1-\rho+\rho |Z_0|^2/v)
$$
加权的矩，其中 $0\le\rho\le1$。若体积协方差核是 $C_0/|u-w|_2$，则
$$
 v=C_0\iint\frac{f(s)f(t)}{|s-t|_2}\,ds\,dt,\qquad
 \rho=\frac{2 C_0}{v}\left(\int\frac{f(s)}{\sqrt{1+|s|_2^2}}\,ds\right)^2 .
$$
这里用到临界自由态的红外比较与平坦尺度的无质量自由场极限。一般有序相没有这组输入。

取 $P=p(|M|^2/v,|M'|^2/v)$，令 $r,s$ 是两个独立均值一的指数变量。由 (3)、副本独立和上述磁矩公式，先 $N$ 后 $R$ 时，
$$
 \begin{aligned}
 \langle T,\mathcal M_P U\rangle
   &\longrightarrow \mathbb E\big[p(r,s)\rho(s-r)/2\big],\\
 \|\mathcal M_P U\|_2^2
   &\longrightarrow \mathbb E\big[p(r,s)^2(1-\rho+\rho(r+s)/2)\big].
 \end{aligned}                                                       \tag{6}
$$
展开中含两份各一枚 $q$ 的项由整体旋转为零。特别注意第二式是把 $P^2$ 乘在物理界面上，Parseval 后才读范数。

在 $|t|>L$ 上作 Cauchy–Schwarz，代入 (5)、(6)，故该集合上的 $t^2$ 积分下极限至少为
$$
 \frac{\big(\mathbb E[p(r,s)\rho(s-r)/2]\big)^2}
      {\mathbb E[p(r,s)^2(1-\rho+\rho(r+s)/2)]} .                      \tag{7}
$$
让 $f$ 由光滑紧支撑截断逼近 $P_1(s)=(2\pi)^{-1}(1+|s|_2^2)^{-3/2}$。按[界面磁窗末节](shellprobe.md)，$\rho\to1$。左端集合不依赖磁窗，故可在每个固定多项式的右端取 $\rho=1$。在测度 $(r+s)e^{-r-s}dr\,ds/2$ 下多项式稠密，因为正交于全部多项式的平方可积函数乘此测度后有原点邻域的指数矩，Laplace 变换所有 Taylor 系数为零，故为零测度。用多项式逼近 $(s-r)/(s+r)$，(7) 给出
$$
 \mathbb E\frac{(s-r)^2}{2(r+s)}=\frac13 .
$$
这里 $s/(r+s)$ 在 $[0,1]$ 均匀且与 $r+s$ 独立。每条子列都能作以上抽取，故 (1) 成立。对真空概率本身，$\limsup_N\nu_N(|t|>L)\le L^{-2}$。

## 条件协方差所需的负贡献

置 $t'=\mathbb E_\xi Q_{x'}/b$。由 (3)、位置比较和 $k$ 的轴向凸性，
$$
 \lim_N\|t-t'\|_{L^2(\nu_N)}^2
 =2\frac{k(2R)-K(2Re_1+\lfloor\delta R\rfloor e_2)}{k(2R)}
 \le C\delta .
$$
最后一步用所选半径上 $k(R)\le Ck(2R)$。另一方面，
$$
 \limsup_N\|\mathbb E_\xi[Q_xQ_{x'}]\|_{L^2(\nu_N)}
 \le C_\delta b^2
$$
对充分大的所选半径成立。平方后用 (3)，得到四个分离的 $Q$ 的矩。按副本展开，单独一枚 $q$ 的项为零，两个二点的乘积由位置上界和 $k(\lfloor\delta R/16\rfloor)\le C_\delta k(2R)$ 控制。四枚同副本的项由[界面预测 (4) 的四点比较](interfaceprediction.md)控制。故在 $E=\{|t|>L\}$ 上
$$
 \limsup_N\left|
 b^{-2}\int_E\operatorname{Cov}_\xi(Q_x,Q_{x'})\,d\nu_N
        +\int_E t^2\,d\nu_N\right|
 \le C\sqrt\delta+C_\delta/L .
$$
代入 (1)，先固定 $\delta$，最后让 $L\to\infty$，得到 (2)。

这里的正概率律来自给定界面奇偶的展开。它并非只给定自旋振幅的物理条件律。尚无条件负协方差的足够上界，也没有把这些平坦分支的必要条件转成一般临界模型的荷二增长或非高斯性。
