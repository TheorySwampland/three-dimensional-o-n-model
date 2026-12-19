# 自由 XY 梯图上标记边的热力学反例

这里使用真实的双副本 Gibbs 展开重数律。取任意固定 $\beta\in(0,\infty)$，包括三维全格的临界逆温度。下述图是三维最近邻格的有限诱导子图，所有边耦合相等，边界自由。结论限制在这类图，未给出三维全格热力学极限中的反例。

## 结论

令 $a,b$ 为源汇，$e=cd$ 为指定底边，正方向从 $c$ 到 $d$。按[标号副本读数](../../infrared/sharpness/edge.md)取 $p_f,j_f$，$f$ 遍历这条底边的副本。对每个 $q>2$，存在平面镜像对称的梯图列使
$$
\frac{\left|\mathbb E_{ab}\sum_{f\in e} j_f\right|}
     {\mathbb E_{ab}\sum_{f\in e}p_f^q}\longrightarrow\infty .
\tag{1}
$$
因而即使先对重数平均再取绝对值，在任意自由子图上也不能一致提高[定向偏差的平方控制](../../os/direction.md)的指数。只读第一个副本、没有副本时记零，结论仍成立。下文还处理底边被开迹使用至少一次的条件概率。

写 $z_x=e^{i\theta_x}$，$G_{xy}=\langle z_x\bar z_y\rangle$，定义
$$
\begin{aligned}
I&=\langle\sin(\theta_a-\theta_b)\sin(\theta_c-\theta_d)\rangle,\qquad
F=\langle z_a z_b\bar z_c\bar z_d\rangle,\\
K_+&=G_{ac}G_{bd},\qquad K_-=G_{ad}G_{bc},\qquad D=K_+-K_- .
\end{aligned}
$$
同一列可使 $I,D>0$ 且
$$
\frac{I^2}{FD}\longrightarrow\infty,\qquad
\frac{I^2}{D(K_++K_-)}\longrightarrow0 .
\tag{2}
$$
这排除了带 $F$ 的一致估计，仍留下以 $K_++K_-$ 代替 $F$ 的问题。

## 图和参数

取奇数 $n=2h+1\ge3$、整数 $k\ge1$、$L\ge3$。两条水平轨道从横坐标 $0$ 至 $kL$，纵坐标为 $-h,h+1$。左边两个端点依次为 $a,b$。在 $iL$ 处加入长度 $n$ 的完整竖档，$0\le i<k$。在横坐标 $kL$ 处，下轨末端再向上弯 $h$ 步到 $c=(kL,0)$，上轨向下弯 $h$ 步到 $d=(kL,1)$，另加标记边 $cd$。末端两个弯折段分别属于最后一级轨道。以上顶点放在第三坐标为零的平面上，诱导边没有额外捷径。镜面为纵坐标 $1/2$，交换 $a,b$ 和 $c,d$。各层两条轨道的长度相等，前 $k-1$ 层为 $L$，最后一层为 $L+h$。单轨总长记为 $T=kL+h$。

记
$$
I_m(\beta)=\int e^{\beta\cos\theta}e^{im\theta}\frac{d\theta}{2\pi},
\qquad b_m=I_m/I_0,\qquad t=b_1,\quad u=b_2 .
$$
有 $0<u<t^2<1$ 且 $b_m\le t^{|m|}$。确实 $I_m>0$ 由正级数可见，$t<1$ 由积分可见。用双角变量代换可得
$$
I_j^2-I_{j-1}I_{j+1}
=\int I_{2j}(2\beta\cos\phi)(1-\cos2\phi)\frac{d\phi}{2\pi}>0
\quad(j\ge1).
$$
因此相邻比严格递减。

## 三种扇区与标记边偏置

给定整张图的一套非负重数 $m$，各边副本按标号区分。记 $N_P$ 为散度 $P$ 的定向数，
$$
A=N_{a+b-c-d},\qquad B=N_{a+d-b-c},\qquad C=N_{a+c-b-d}.
$$
记单层真空配分函数为 $Z$，取正泛函
$$
[H]=Z^{-2}\sum_m\prod_g\frac{(\beta/2)^{m_g}}{m_g!}\ H(m).
$$
由[双定向恒等式](../../switch/identity.md)，
$$
[A^2]=F,\qquad[B^2-C^2]=2I,\qquad [A(B-C)]=D,\qquad[A(B+C)]=K_++K_-.
$$
下文令 $\mathbb E_A$ 指概率期望 $[A^2\,\cdot]/F$。这等价于合并一份带电荷 $a+b-c-d$ 的普通流与一份独立的普通真空流。按[平方三角不等式](../../os/direction.md)，$|B^2-C^2|\le A^2$，而 $|B-C|\le A\le B+C$。在 $A>0$ 上定义
$$
p=\frac A{B+C},\qquad j=\frac{B-C}{B+C}.
$$
因此
$$
\frac{2I}F=\mathbb E_A\frac{j}{p^2},\qquad
\frac DF=\mathbb E_A\frac jp,\qquad
\frac{K_++K_-}F=\mathbb E_A\frac1p .
\tag{3}
$$
前两个被积量的绝对值均至多 $1$，而最后一个不享受这个界。

给定 $ab$ 源图中的一个标号副本，将其删除后余下的重数就是这里的 $m$。在删边前该副本的读数等于余图的 $j,p$。利用副本数消去边阶乘的一个因子，得
$$
\begin{aligned}
\mathbb E_{ab}\sum_{f\in e} j_f
 &=\frac{\beta F}{2G_{ab}}\ \mathbb E_A[j/p^2],\\
\mathbb E_{ab}\sum_{f\in e}p_f^q
 &=\frac{\beta F}{2G_{ab}}\ \mathbb E_A[p^{q-2}].
\end{aligned}
\tag{4}
$$
$A=0$ 的部分没有遗漏，因为此时 $B=C$。若只读第一个副本，右侧两个期望都再插入 $1/(m_e+1)$。

## 长轨极限

固定 $n,k$，令 $L\to\infty$。对普通流，先按每条边的有符号净箭头数求和，配分比中每条边的权为 $b_m$，其中 $m$ 是该边净箭头数，已除去 $I_0$。轨道和竖档的内部点度为二，因此每段的净流恒定。

在 $a+b-c-d$ 扇区，每层上下轨的净流为 $r,2-r$，竖档净流由相邻层轨道净流唯一确定。$r=1$ 权 $t^2$ 最大，所有其他整数组合的单步权至多为 $u<t^2$。在真空扇区中两轨净流为 $r,-r$，唯一最大项是 $r=0$。竖档和末边的归一化权均至多为一，两个最大项配置都取全部竖档和末边净流为零。因此带荷配分函数在除以全图的 $I_0$ 因子后为 $(1+o(1))t^{2T}$，真空为 $1+o(1)$。尾和可直接按各层独立放宽，利用 $\sum_r b_r b_{m-r}<\infty$ 和非最大项与最大项的严格比值界。特别地
$$
F=(1+o(1))t^{2T}.
\tag{5}
$$

在 $\mathbb E_A$ 所对应的两普通流中，以概率趋于一，第一份的每条轨道净流都为一，第二份均为零。条件于这些净流，各微观边的箭头数相互独立，每个方向组合按原来的阶乘权取样。在每条轨道的每一步，合并后恰有一份副本的概率为固定正数 $\beta/(2I_1 I_0)$。故以概率趋于一，每层的两条轨道分别至少有一个单副本位置。称上述全部条件为好事件。

在好事件下，每条轨道各处均为奇重数，且任何合法定向的沿轨净流只能是 $+1$ 或 $-1$。两种方向的计数完全相同。所有竖档及末边按两份独立零净流取样，且与轨道的单副本条件独立。

## 竖档的精确因子

对一个长度为 $s$ 的竖档，包括 $s=1$ 的末边，逐边重数 $m$ 都为偶数。净流为零的定向数与净流为二的定向数之比按后者除以前者记为
$$
\varepsilon_s=\prod_{g\text{ 在该档}} \frac{m_g}{m_g+2}.
$$
若某条边重数为零，乘积为零。净流为负二的计数与正二相等。

在 $A$ 扇区上下两轨都须向前，每档净流为零。$B,C$ 扇区每层两轨反向，前进者是哪条轨道给出两个状态。竖档保持状态需净流零，交换状态需净流正二或负二。去掉各档零流因子后，转移矩阵为
$$
\begin{pmatrix}1&\varepsilon_s\\ \varepsilon_s&1\end{pmatrix}.
$$
左端输入下轨向前，右端按 $B,C$ 分别读取保持和交换。于是好事件上有
$$
\frac{B+C}A=\prod_{i=0}^k(1+\varepsilon_i),\qquad
\frac{B-C}A=\prod_{i=0}^k(1-\varepsilon_i).
\tag{6}
$$
前 $k$ 个参数独立同分布为 $\varepsilon_n$，末个为 $\varepsilon_1$，并与前面独立。

对一条零净流双副本边，重数 $m$ 权正比于 $(\beta/2)^m\binom{m}{m/2}^2/m!$，只取偶数。用 $m/(m+2)$ 将其中一个二项系数换到净流二的计数，两个都换则出现平方。按同向和反向边还原两份普通流，分别得到净流 $(1,1)$ 和 $(2,0)$。因此
$$
\mathbb E\varepsilon_s=t^{2s},\qquad \mathbb E\varepsilon_s^2=u^s .
\tag{7}
$$

## 读数与发散

记 $\delta=q-2>0$，$d_s=\mathbb E(1+\varepsilon_s)^{-\delta}$。由 (3)、(6)、(7) 和有界收敛的上述好事件估计，
$$
\begin{aligned}
\lim_{L\to\infty}2I/F &=(1-u)(1-u^n)^k,\\
\lim_{L\to\infty}D/F &=(1-t^2)(1-t^{2n})^k,\\
\lim_{L\to\infty}\mathbb E_A p^{q-2}&=d_1d_n^k .
\end{aligned}
\tag{8}
$$
取 $c_\delta=1-2^{-\delta}$。在 $0\le x\le1$ 上，凸函数 $(1+x)^{-\delta}$ 不高于连接端点的弦，故 $d_n\le1-c_\delta t^{2n}$。选定足够大的奇数 $n$，使 $u^n<\min(c_\delta,1/2)t^{2n}$。则 $d_n<1-u^n$ 且 $(1-u^n)^2>1-t^{2n}$。所以 (4) 的比值在长轨极限为
$$
\frac{1-u}{d_1}\left(\frac{1-u^n}{d_n}\right)^k,
$$
而 $I^2/(FD)$ 的极限为
$$
\frac{(1-u)^2}{4(1-t^2)}
\left(\frac{(1-u^n)^2}{1-t^{2n}}\right)^k .
$$
二者均随 $k$ 指数增长。只读第一副本时，末边的两个常数分别变为
$\mathbb E[(1-\varepsilon_1^2)/(m_e+1)]$ 和
$\mathbb E[(1+\varepsilon_1)^{-\delta}/(m_e+1)]$，仍为正数。

若 $p_e^{\rm any}$ 表示条件于重数后开迹至少使用一次底边 $e$ 的概率，逐样本有 $(p_e^{\rm any})^q\le k_e^{q-1}\sum_{f\in e} p_f^q$，其中 $k_e$ 是删边前重数。因而分母至多在 (4) 的期望中多出 $(m_e+1)^{q-1}$，长轨极限中仅改变末边常数。为确认一致可积性，对任意固定 $l>0$，$\mathbb E_A e^{l m_e}$ 是把末边耦合乘 $e^l$ 后带荷和真空的配分函数乘积与原乘积之比。上述长轨展开给其极限为 $(I_0(\beta e^l)/I_0(\beta))^2$。这说明把分子取底边净流条件均值之绝对值后再平均、分母取 $\mathbb E_{ab}(p_e^{\rm any})^q$，比值仍发散。

## 两点配对积之和

不能把 (8) 的有界收敛直接套到 $1/p$。改用单份普通流。对从 $a$ 至 $c$ 或 $d$ 的单源对，每层两轨总流为一，主项是 $(1,0)$ 和 $(0,1)$，其余项与主项有严格间隔。转移矩阵保持状态的权为一，换轨权为 $t^s$。同 (5) 的余项估计给
$$
\begin{aligned}
\lim_{L\to\infty}G_{ac}/t^T&=\tfrac12\big[(1+t)(1+t^n)^k+(1-t)(1-t^n)^k\big],\\
\lim_{L\to\infty}G_{ad}/t^T&=\tfrac12\big[(1+t)(1+t^n)^k-(1-t)(1-t^n)^k\big].
\end{aligned}
$$
镜面对称给 $G_{bd}=G_{ac},G_{bc}=G_{ad}$。所以
$$
\lim_{L\to\infty}\frac{K_++K_-}F
=\tfrac12\big[(1+t)^2(1+t^n)^{2k}+(1-t)^2(1-t^n)^{2k}\big].
$$
将 $n$ 再增大使 $0<t^n<1/2$。记 $s=t^n$，则 $(1-s^2)(1+s)^2>1$。从而 $I^2/[D(K_++K_-)]$ 的长轨极限随 $k$ 趋零。对各 $k$ 依次选足够大且趋于无穷的 $L$，可同时保留全部正量的相对误差至多 $1/k$，得到 (1)、(2)。

这里的长轨极限服务于稀疏图族上的反例。稀疏梯图没有三维全格上的其余横向边，单边读数也未对整个截面求和，因而不能直接推断同类比较在全格临界态或柱体总和上失效。
