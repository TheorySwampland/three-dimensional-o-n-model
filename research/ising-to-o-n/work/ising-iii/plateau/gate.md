# 单点散射和 Ising 角度因子

[有界变换](modular.md) 用连续切边和 Hilbert–Schmidt 范数得到一个准局域性范围。这里改成一次切点的精确公式。对 Ising 的单点转移，它把横向传播的代价乘以一个严格小于一的**竖向传播因子**。结果适用于对角自旋乘子和单点横场生成元。在本节中只得到归一化 Hilbert–Schmidt 估计。

## 一次切点

沿用 [modular](modular.md) 的 $T,\mathbf T,M_s,H$，另设
$$
V_x=\exp(\gamma X_x),\qquad
D_{\{x,y\}}=Z_xZ_y,\qquad
X_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
Z_x=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$
每点无关标量省略，$\gamma>0$。竖向 Ising 耦合 $\beta_{\rm v}$ 对应
$\tanh\gamma=e^{-2\beta_{\rm v}}$。删掉第 $x$ 点的关联边，得 $T_0=V_x\otimes T_{\rm r}$，在算子空间上相应地记作 $\mathbf T_0,M_{0,s}$。置
$$
D=Z_xB_x,\qquad B_x=\sum_{y\sim x}J_{\{x,y\}} Z_y,\qquad
C=\cosh(\operatorname{ad} D/2),\qquad
S=\sinh(\operatorname{ad} D/2).
$$
这里 $\operatorname{ad}D$ 表示 $A\mapsto[D,A]$，$B_x$ 只作用于其余点。取远处算子 $W$，在 $x$ 和所有邻点上为恒等，令 $Y=M_s W$。则
$$
\boxed{\qquad CY=M_{0,s}(W+SY).\qquad}
\tag{1}
$$
事实上
$$
e^s\mathbf T(W+Y)=W-Y,\qquad
\mathbf T=e^{\operatorname{ad} D/2}\mathbf T_0e^{\operatorname{ad} D/2}.
$$
用 $[D,W]=0$，立刻得到
$e^s\mathbf T_0(W+SY+CY)=W+SY-CY$，即 (1)。此节目前只用 $[D,W]=0$ 和 $W$ 在 $x$ 上平凡。若 $W$ 是全体 $Z$ 的函数，只需 $x$ 不在其支撑。

## 两个非对角分量

写
$$
Y=I_x a+Z_x b+X_x c+R_x d,\qquad
R_x=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
记 $C_-,S_-$ 是 $\cosh,\sinh$ 作用于 $\operatorname{ad}B_x/2$，$C_+,S_+$ 是它们作用于
$(L_{B_x}+R_{B_x})/2$，其中 $L_{B_x},R_{B_x}$ 分别表示其余点上的左乘和右乘。直接乘二阶矩阵得
$$
\begin{aligned}
CY&=I_x C_-a+Z_x C_-b+X_x C_+c+R_x C_+d,\\
SY&=I_x S_-b+Z_x S_-a+X_x S_+d+R_x S_+c.
\end{aligned}
$$

把其余算子空间分解到 $u=s+\operatorname{ad}\log T_{\rm r}$ 的谱上，记
$$
m(u)=-\tanh(u/2),\quad
\bar m(u)=-\frac{\sinh u}{\cosh u+\cosh 2\gamma},\quad
p(u)=\frac{\sinh 2\gamma}{\cosh u+\cosh 2\gamma}.
$$
$M_{0,s}$ 在 $I_x,X_x$ 上按 $m$ 作用，在 $(Z_x,R_x)$ 上按
$\begin{psmallmatrix}\bar m&p\\p&\bar m\end{psmallmatrix}$ 作用。因为 $\operatorname{ad}X_x$ 交换 $Z_x,R_x$ 并乘 $-2$。因此 (1) 两个非对角分量恰为
$$
 C_+c=m S_+d,\qquad
 C_+d=\bar m S_+c+p S_-a .
\tag{2}
$$
尤其方程里没有 $b$。这些等式是有次序的算子乘积，未把 $T_{\rm r}$ 的能量乘子和 $B_x$ 的左、右乘交换。

由于
$$
1-\bar m(u)^2
=\frac{1+2\cosh u\,\cosh2\gamma+\cosh^2 2\gamma}
       {(\cosh u+\cosh 2\gamma)^2}
\ \ge\ p(u)^2/\tanh^2\gamma ,
$$
逐谱点 Cauchy–Schwarz 给
$$
\|C_+c\|_2^2\le\|S_+d\|_2^2,\qquad
\|C_+d\|_2^2\le\|S_+c\|_2^2+\tanh^2\gamma\,\|S_-a\|_2^2 .
$$
$C_+,S_+$ 是 Hilbert–Schmidt 空间上对易的自伴算子。相加并用 $C_+^2-S_+^2=I$，有
$$
 \left\|\tfrac12[Z_x,Y]\right\|_2^2
 =\|c\|_2^2+\|d\|_2^2
 \le \tanh^2\gamma\, \|S_-a\|_2^2 .
\tag{3}
$$

## 横向传播的阈值

令 $f_y=\tfrac12\|[Z_y,Y]\|_2$，$b_x=\sum_{y\sim x}|J_{\{x,y\}}|$。$a$ 是 $Y$ 的 $x$ 点部分迹，故
$\|(\operatorname{ad} B_x/2)a\|_2\le\sum_{y\sim x}|J_{\{x,y\}}| f_y$。用 $\sinh z/z$ 的谱上界，(3) 给
$$
 f_x\le \tanh\gamma\,
  \frac{\sinh b_x}{b_x}\sum_{y\sim x}|J_{\{x,y\}}| f_y .
\tag{4}
$$
$b_x=0$ 时按连续值解释。这里所有 $f_y$ 都在同一个原始耦合中计算。若
$$
 q=\tanh\gamma\,\sinh\big(\sup_x b_x\big)<1 ,
\tag{5}
$$
距 $W$ 支撑至少两步时反复代入 (4)，得
$f_x\le q^{\operatorname{dist}(x,\operatorname{supp}W)-1}\|W\|_2$。
$W$ 为对角时还可将指数提高一。Ising 各向同性立方格取 $q=e^{-2\beta}\sinh(4\beta)$，例如 $0<\beta\le0.35$ 时 $q<1$，因为该函数递增且在 $0.35$ 时小于 $0.95$。该范围来自单点散射中的真实竖向因子。

控制全部 $Q_xY$ 也不需要新的递推。由 (1) 的 $Z_x$ 分量，
$$
 C_-b=\bar m S_-a+p S_+c .
$$
用 $\|(C_-)^{-1}\|\le1$，$\|S_+\|\le\sinh b_x$，再用 (3) 和 $S_-a$ 的同一估计，便得
$$
 \|Q_xY\|_2\le C\max_{y\sim x} f_y .
\tag{6}
$$
因此 (5) 下，[modular](modular.md) 式 (1) 和 (2) 都成立，常数可依赖 $\gamma$ 和 $q$。若所有横键为零时，局部性直接来自单点分解。

## 可移植的部分

(1) 仅依赖 $D$ 与保留的横向相互作用对易。对于其他单点转移，(2) 用到的有限维特征是，单点对角代数的无迹部分与其余非对角分量之间只有一个 $2\times2$ 的混合。一般单点空间可改作矩阵块估计。令 $P$ 投影到单点对角算子，$Q=I-P$。若对其单点 $M_{0,s}$ 的谱纤维有
$$
 \|Q M_{0,s} (U+V)\|_2^2
 \le \|U\|_2^2+\alpha^2\|V\|_2^2,\qquad QU=U,\quad PV=V,
$$
且 $Q M_{0,s} W=0$ 对单点平凡的 $W$ 成立，则以该不等式代替 (2) 的平方和给出类似 (3) 的界，右侧为 $\alpha^2\|P S Y\|_2^2$。后一步还需控制对角但无迹分量在各邻点的变化。连续角度空间中不存在此处的有限单点归一化迹。即使在 Ising 中，转换到真实磁矩仍需克服 [modular](modular.md) 末尾说明的困难。
