# 稀疏铁磁改动的方差比较

固定三维最近邻球面铁磁，分量数 $3\le N<\infty$，$\beta>0$，齐次场 $h X$，$0<h\le1$，$Y$ 为任一横向坐标。在彼此不交、直径一致有界的有限窗 $D_a$ 中预置[局部铁磁改动](../embedding/defect.md)，权比记为 $W_a$。可有有限多种形状与方向，$0<b\le W_a\le B<\infty$。辅助点没有外场，先把它们逐个积分，只保留原格点。考虑退火权
$$
 d\bar\mu=\frac1{\mathcal Z}\prod_a(1+s W_a)\,d\mu_0 .
$$
$\mu_0$ 是未加窗的正场态，先在有限图上工作。允许自由边界、周期边界和只保留部分预置窗。记 $\mu_S$ 为只加入 $S$ 中改动的自旋律，$\pi(S)\propto s^{|S|}\mu_0(\prod_{a\in S}W_a)$。于是 $\bar\mu=\mathbb E_\pi\mu_S$。常数允许依赖固定改动与 $\beta$。

**定理。** 存在 $\delta>0$，对 $s/h\le\delta$，任意平方可积自旋读数 $H$ 都有
$$
 \boxed{\qquad
 \mathbb E_\pi\operatorname{Var}_S H
 \le\operatorname{Var}_{\bar\mu}H
 \le (1+C s/h)\,\mathbb E_\pi\operatorname{Var}_S H .
 \qquad}                                                        \tag{1}
$$
固定 $h,s$ 于此范围，退火律在任意自由穷竭及周期穷竭上有相同的局部极限，假设预置图案在固定内窗最终一致。证明中给出指数小的远处误差。此处不对任意固定自旋边界作断言。

## 条件图

写 $K_S(x,y)=\mu_S(Y_xY_y)$，$d$ 为原格点的格距离，周期盒用周期距离。下文有时省略 $S$。只在原点集上求和。条件于除 $Y$ 外所有分量，其符号是零场铁磁 Ising。实际上，积分掉两段路径后所得因子为 $\Phi(\sqrt{2\epsilon(1+C_{ij})})$，$C_{ij}=s_i\cdot s_j$。该因子的对数关于 $C_{ij}$ 单调不减，导数有界。故积分后的势仍只含有界、单调不减的点积函数，每点涉及的边数和长度有固定上界。全局旋转与[纵横支配](../ising-ii/lorentz.md)在未积分图上使用，得到
$$
 K_S\ge0\ \text{逐项},\qquad
 h\sum_y K_S(x,y)=\mu_S(X_x)\le1,\qquad
 |\operatorname{Cov}_S(X_x,X_y)|\le K_S(x,y).                         \tag{2}
$$
对 $h$ 给定的正小常数倍 $\alpha=c h$，还有
$$
 \sum_y e^{\alpha d(x,y)}K_S(x,y)\le 2/h .                            \tag{3}
$$
确实，用[加权旋转](../ising-ii/positive.md)式 (1) 对积分后的图取 $f_y=e^{\alpha d(x,y)}$。含导数的流项中，$\partial_{C_{ij}}\log W$ 可能依赖两端 $Y$ 的符号。为避免直接对该项去绝对值，以下给出在未积分图上的论证。令辅助点的 $f$ 值等于一个端点的 $f$。若辅助点为 $u$，两端为 $i,j$，给定原自旋后
$$
 \mathbb E(s_u\mid s_i,s_j)=b(C_{ij})(s_i+s_j),\qquad 0\le b\le C .
$$
也可直接在符号 Ising 图上条件于除 $Y$ 外全部分量及其余符号。此时
$$
 \mathbb E(\sigma_u\mid \sigma_i,\sigma_j)
       =b_i\sigma_i+b_j\sigma_j,\quad
 0\le b_i\le J_{ui}|Y_i|,\quad 0\le b_j\le J_{uj}|Y_j|.
$$
后式由双曲正切的单调性与 Lipschitz 界给出。故 $K(x,u)\le C(K(x,i)+K(x,j))$。将未积分图所有边的误差相加至多为 $C\alpha\sum_y f_y K(x,y)$，取小 $c$ 即得 (3)。新点不计入外场和。

对空窗 $a,b\notin S$，记
$$
 k_S(a,b)=\sum_{x\in D_a,y\in D_b}K_S(x,y).
$$
由[三分量量子位的两窗比较](../os/vector/qubit.md)及[更高分量的两窗能量比较](../os/vector/energy.md#带辅助点的两窗改动)，
$$
 |\operatorname{Cov}_S(W_a,W_b)|\le C k_S(a,b)\quad(a\ne b),\qquad
 |\operatorname{Cov}_S(F,W_a)|\le C_F\sum_{x\in D,y\in D_a}K_S(x,y)      \tag{4}
$$
其中 $F$ 是邻域 $D$ 中的纵轴分量或点积。三分量时可以是任一固定坐标单项式。这些估计也允许其余窗已激活。窗重合时用 $K_S(x,x)\ge c>0$，这是单点条件密度一致下界的推论。另一用法是把一项换成原格普通键 $C_{ij}$。在逐步删除外边界键时，图中原键强度可在 $[0,\beta]$ 变化，不在活动窗内的键即可。窗内的激活全过程保持铁磁。

## 逐个重抽

对激活集作单窗热浴，每窗的钟率为一。给定其余集合 $T$ 时，重抽为活动的概率是
$$
 q_a(T)=\frac{s\mu_T(W_a)}{1+s\mu_T(W_a)}\le sB.
$$
固定两配置 $S,S\cup\{a\}$，用同一随机数重抽 $b\ne a$。两种重抽在 $b$ 处不同的概率至多
$$
 \frac{s}{b_0}\left|\operatorname{Cov}_{S\setminus\{b\}}(W_a,W_b)\right|,
 \qquad b_0=\inf W_a>0 .
$$
这是删去第 $b$ 窗后对 $W_a$ 的单次倾斜公式。要把 (4) 相加，须把不同的 $K_{S\setminus\{b\}}$ 都换回 $K_S$。具体地，对 $x\in D_a$、$y\in D_b$，
$$
 K_{S\setminus\{b\}}(x,y)\le C K_S(x,y).                                \tag{5}
$$
在给定除 $Y$ 外的投影后，积分辅助点，得到符号 Ising 模型。每条旧边的符号耦合处处至少为基准耦合的一个固定正倍数，新增边非负，未动的边相同。把被减弱的有限条符号耦合逐条降低，在高温展开的分子每个 $\tanh$ 比有固定正下界，分母不增，故二点至多损失常数倍。投影边缘密度比也有固定上下界。这就证明了 (5)。若设置时允许旧边降至零，可限制到[分离定理](../embedding/defect.md)使用的严格正小改动，本页仅需这一类。

以每窗的固定代表点度量距离，调整 $\alpha$ 的绝对常数，(3)–(5) 给出
$$
 \sum_{b\ne a}e^{\alpha d(a,b)}
 |q_b(S\setminus\{b\})-q_b((S\cup\{a\})\setminus\{b\})|
 \le C s/h\le1/2.                                                      \tag{6}
$$
这里先在同一个 $S$ 上求和，再取上确界。未要求逐项取最坏配置后仍可求和。

令 $P_t$ 为重抽半群，$\nabla_a G(S)=G(S\cup\{a\})-G(S)$，$a\notin S$。对任一固定原点 $o$，用
$$
 \|G\|_{\alpha,o}=\max_{a,S:\,a\notin S}e^{\alpha d(o,a)}|\nabla_a G(S)|.
$$
有
$$
 \|P_t G\|_{\alpha,o}\le e^{-t/2}\|G\|_{\alpha,o}.                       \tag{7}
$$
事实上，以每条翻转边长度 $e^{-\alpha d(o,a)}$ 定义配置路径距离，以上半范数正是 Lipschitz 常数。相邻配置在 $a$ 处重抽时合并，在 $b\ne a$ 处的新增距离由 (6) 控制。故单步均匀选窗时常数乘至多 $1-1/(2n)$，$n$ 为窗数，对一般两配置沿最短路径相加即可。按均值 $nt$ 的 Poisson 步数求和得到 (7)。

## 方差

取 $\alpha=0$，有限可逆链的非常数本征函数在该半范数下非零，故谱隙至少 $1/2$。于是
$$
 \operatorname{Var}_\pi G
 \le 2\sum_a\mathbb E_\pi\operatorname{Var}(G\mid S\setminus\{a\})
 \le C s\ \mathbb E_\pi\sum_{a\notin S}|\nabla_a G(S)|^2 .
$$
最后一步用二值方差 $q_a(1-q_a)$，把 $(1-q_a)$ 吸收入空窗指示。取 $G(S)=\mu_S(H)$，则 $\nabla_aG=\operatorname{Cov}_S(H,W_a)/\mu_S(W_a)$。由 (4)、(2) 及不交性，在同一 $S$ 下空窗的协方差矩阵的算子范数至多 $C/h$，含对角。对任一欧氏单位向量 $v$，
$$
 \left|\operatorname{Cov}_S\left(H,\sum_{a\notin S}v_aW_a\right)\right|^2
 \le (C/h)\operatorname{Var}_S H .
$$
取上确界和全方差分解，得到 (1)。这一步保留了真实条件方差，若先用横向行和代替它，就无法利用纵向振幅的消失。

## 公共内窗与空间极限

以下固定 $s,h$，常数可依赖两者。设两图在 $Q_R$ 内一致，观察原点附近上式允许的固定 $F$。周期盒取内嵌的 $Q_R$。用两图窗标号的并，在某图没有的窗取 $q_a=0$，忽略该坐标对自旋的作用。公共窗以实际位置标识，外部标号可分开。对第一图用 $G(S)=\mu_S(F)$，由 (4)、(3) 得 $\|G\|_{\alpha,0}\le C_{F,h}$。多余坐标可先不计，或取距离至少 $R/2$，影响为零。

设 $\mathcal L,\mathcal L'$ 为两重抽生成元，$\pi,\pi'$ 为平衡分布。由 (7) 及
$\pi'\mathcal L'P_tG=0$，积分 $\pi'\mathcal L P_tG$，有
$$
 |(\pi-\pi')G|\le 2 C_{F,h}
   \sum_a e^{-\alpha d(0,a)}\sup_T|q_a(T)-q'_a(T)| .                  \tag{8}
$$
只须对第一图标号求和。对中心距离超过 $R/4$ 的标号直接求指数尾，半径 $r$ 的球含 $O((1+r)^3)$ 个标号。对更近的 $a$，固定 $T$ 后，先在两图分别撤去与 $Q_{\lfloor R/2\rfloor}$ 边界相交的全部活动窗，再删去跨过该边界的普通键。每步读 $W_a$ 的变化用 (4) 的双窗式或对普通键强度积分。去掉活动窗时分母至少为 $b$，每步均在尚未改动或已撤去一窗的条件图上估计。由 (3)，变化之和为 $O_h(R^2 e^{-c h R})$，最后两内图相同，故该界也控制 $q_a-q_a'$。在这一步可把共同区域略缩，以使旧键切口不穿过保留的窗。外部已不影响内部。完全相同的比较给 $\sup_S|G(S)-G'(S)|\to0$。

因此 (8) 的右边趋零，且 $\pi G-\pi'G'\to0$。三分量时对任意局部连续函数用多项式逼近，证明全部局部律收敛。这里从来没有将 (6) 中的上确界移入求和。式 (8) 逐项取上确界只用于相距很远的一道切口，其中 $h$ 已固定。

## 只用纵轴与点积的版本

若 (4) 的第二式只对 $X_i$ 和 $C_{ij}$ 已知，仍能比较固定纵向正场和固定非负点积扰动后的局部期望。在原点附近的固定窗口任加
$$
 V=\sum t_i X_i+\sum v_{ij} C_{ij},\qquad t_i,v_{ij}\ge0 .
$$
保持 $s/h$ 的一个共同小上界时，(8) 只需对 $F=X_i,C_{ij}$ 应用。这里若允许的扰动系数范围随窗而变，只须在一个非空开集上比较 $\bar\mu(e^V)$，因为其为整函数。对 (6) 的常数需独立于试验窗大小，具体做法是让每点新场、增加的总键强都至多为一。对非负新场 (2) 的行和等式改为 $\le1$，(3) 的指数率可随新边最大长度缩小。(5) 保持不变，(4) 的双窗常数只用预置窗和统一局部强度。沿参数积分得到全部 Laplace 变换相同。$X_i,C_{ij}$ 决定保纵轴的正交群轨道，各态均在该群下不变，故仍有同一局部极限。
