# 贯穿轨道占用的逐边变分界

在三维最近邻 $XY$ 取任意固定 $0<b<\infty$。记 $P_b(h)$ 为全空间齐次实场 $h$ 的单位体积压强增量，$\Pi_b(t)$ 为两份独立全空间副本在对应点间加入 $t\,s_i\cdot s_i'$ 后的增压。$\Pi_b$ 以单份格点总数作分母。无穷体积均可用有限自由盒定义。以下不要求 $b$ 为临界点。

取任意非空有限连通自由横截面 $B\subset\mathbb Z^2$，允许各横边和时间边有不同的铁磁耦合 $0<J_e\le b$，沿时间平移重复。记 $\mathscr E_B$ 为每类边各取一次，即一层内横边及通往下一层的时间边。记 $\lambda_p,\psi_p,E_p=\log(\lambda_0/\lambda_p)$ 为[各电荷首值、向量和能量](spectrum.md)。对于整数 $p\ge1$，定义
$$
 a_p(x)=\langle\psi_p,z_x\psi_{p-1}\rangle,\qquad
 \ell_e(p)=\mathbb E_{p,0}
       \#\{e\text{ 的带标号副本在贯穿差迹中}\}.
$$
两流分别为荷 $p$、荷零，第二份箭头反向后独立均匀配对，恰有 $p$ 条双向无限贯穿差迹，见[多荷轨道](../large-charge/trajectory.md)。$\ell_e$ 计重数。另记 $b_e(p)=-\partial_{\log J_e}E_p$，此导数同时改变沿时间重复的整类边。

## 两个逐点不等式

任取横截面测试 $f_x\ge0$ 和边测试 $v_e\ge0$。有
$$
 \boxed{\quad
 \sum_{x\in B}\left[\tfrac12 f_x a_p(x)-P_b(f_x)\right]
 \le\tfrac12(E_p+E_{p-1}).
 \quad}                                                               \tag{1}
$$
还可直接约束整个 $p,0$ 差迹的密度，
$$
 \boxed{\quad
 0\le b_e(p)\le\ell_e(p),\qquad
 \sum_{e\in\mathscr E_B}
 \left[\ell_e(p)\log(1+v_e)-\tfrac13\Pi_b(6b v_e)\right]\le E_p .
 \quad}                                                               \tag{2}
$$
参数在每个点或每条边独立选择。因此 (1) 左侧的上确界为齐次压强的 Legendre 变换在 $a_p(x)/2$ 处的和。(2) 可同样逐边优化。与[轨道指数矩](../large-charge/trajectory.md)的比较，(2) 把加权窗口放到整根长柱，单位长度上不再有 $p\log 2$ 的标记损失。不由此给出长度 $R$ 的有限窗口指数尾。

## 两类压强的棋盘估计

在原柱任一有限自由子图上加点场 $f_i\ge0$，其对数配分比不超过 $\sum_i P_b(f_i)$。双份时，对应点间加 $t_i\ge0$ 的对数配分比同样不超过 $\sum_i \Pi_b(t_i)$。两式也允许两份有限子图稍有错位，只要求添加的边的两个点最终对应。

事实上，先把有限图补到大周期立方体，缺失的普通边添至 $b$。原有边也可增到 $b$。Ginibre 对新场或层间作用和普通边给出的非负协方差保证**增压**不减。对于任一坐标方向，记横越一层的卷积为 $C$，第 $j$ 层所有层内因子含场或副本间相互作用为乘算子 $V_j$。$C$ 正且迹类，$A_j=C^{1/2}V_j C^{1/2}$ 仍正且迹类。对边长 $n$ 的周期立方体，
$$
 \operatorname{Tr}\prod_j A_j \le
      \prod_j(\operatorname{Tr} A_j^n)^{1/n}.
$$
这是 Schatten Hölder，零场无附加边的分母相应取等号。逐坐标应用并取对数，得到每点各自强度的均匀周期增压之和。令立方体增大即得。齐次周期与自由极限相同，因为删切口的对数代价是面积级。

## 相邻扇区

写 $A=\sum_x f_x X_x$ 为单层乘算子，
$\lambda(f)=\|e^{A/2}K e^{A/2}\|$。层场下的能量变化满足
$$
 \log\big(\lambda(f)/\lambda_0\big)\le\sum_x P_b(f_x)
$$
由上节在有限柱上按时间长度归一再取极限。端层半权的有限代价在极限消失。另一方面 $K\le \lambda(f)e^{-A}$，两边加 $\epsilon I$ 后用对数的算子单调性，再在 $u=(\psi_p+\psi_{p-1})/\sqrt2$ 上读出，令 $\epsilon\downarrow0$。此处 $u$ 只含两个正特征值，故无零谱的定义域问题。于是
$$
 \tfrac12(\log\lambda_p+\log\lambda_{p-1})
 \le \log\lambda(f)-\langle u,A u\rangle,\qquad
 \langle u,A u\rangle=\tfrac12\sum_x f_x a_p(x).
$$
末式由角动量选择及 Fourier 系数实非负得到，证明 (1)。

## 贯穿轨道

在长 $N$ 的有限柱两端各取同一横向位置，第一份加相反的 $p$ 单位荷、第二份无荷。对两副本中每条相同底边 $XY$，在指数中再加
$$
 v_e J_e\big(s_X\cdot s'_Y+s_Y\cdot s'_X\big).
$$
端层的横边保留半权。记带荷配分函数与原带荷配分函数之比为 $\mathcal R_N(v)$，$L_e$ 为 $N$ 段中该类边全部贯穿副本数。先设 $0\le v_e\le1$，逐边使用[开迹偶标记单射](../large-charge/trajectory.md#双流和标记)得
$$
 2^{-p}\mathbb E_{p,0}^{(N)}
    \exp\left(\sum_e L_e\log(1+v_e)\right)\le\mathcal R_N(v).             \tag{3}
$$
这里先取 $0\le v_e\le1$ 时，每条迹上的偶标记和为
$\tfrac12(\prod_c(1+v_{e(c)})+\prod_c(1-v_{e(c)}))$，至少为首项。若某些 $v_e>1$，这个逐迹下界不能直接使用。对本节固定的有限参数，置
$$
 \alpha=\max_e\frac{|1-v_e|}{1+v_e}<1
$$
其中最大仅取 $v_e>0$ 的边，空集时取零。每条迹若经过正标记强度的副本，偶标记和仍至少为 $\tfrac12(1-\alpha)\prod_c(1+v_{e(c)})$。若没有则偶标记和为一。因此对一般 $v$，(3) 的因子只须改为 $[(1-\alpha)/2]^p$，与 $N$ 无关。

对 $\mathcal R_N(v)$ 的分子取自旋积分的绝对值，丢去模为一的两端荷。设单份无荷、带荷原配分为 $Z_0(N),Z_p(N)$，则
$$
 \mathcal R_N(v)
 \le \frac{Z_0(N)}{Z_p(N)}
 \left\langle\exp\left(\sum_{XY}v_eJ_e
                  (s_X\cdot s'_Y+s_Y\cdot s'_X)\right)\right\rangle_{0,0}.
$$
把有向边按六个单位位移分组，对六项用指数 $6$ 的 Hölder。每项移平第二副本后是对应点层间耦合 $6v_eJ_e$，用棋盘比较，取对数得
$$
 \log\mathcal R_N(v)\le \log(Z_0(N)/Z_p(N))
       +\tfrac{N+1}3\sum_{e\in\mathscr E_B}\Pi_b(6b v_e).                \tag{4}
$$
这里 $1/3$ 来自每条边出现两个方向。带荷分母的单位长度对数差趋于 $E_p$，由两端向量在相应首态的非零投影。

对 (3) 用 Jensen，除以 $N$，固定 $B,p,v$ 后取 $N\to\infty$。任一类边内部每步的贯穿重数平均下极限至少为 $\ell_e(p)$。确实可先只计入两侧固定距离内都遇到再生割，且重数不超过固定常数的情形。这是局部事件，有限柱到平稳链的局部收敛对离两端足够深的步骤一致成立。再放开距离和重数截断即可。故 (3)、(4) 给出 (2) 的变分式。

为得到 $b_e\le\ell_e$，还可以直接在无限柱的一个局部窗口读出。给定有限柱的无向重数 $m$，令 $j_c$ 为一个副本的条件定向均值。和、差两种定向独立同律，故该副本的红蓝计数差平均为 $j_c^2$。差圈可独立反向，因此 $j_c^2\le |j_c|\le\Pr(c\text{ 在贯穿迹}\mid m)$。柱中央各色重数趋向平稳律且一致可积，例如由相邻时间割的正传递谱，对单类边增幅 $e^s$ 的一层矩阵元夹在两归一首向量之间给一致指数矩。贯穿事件再用两侧再生割作局部逼近即得比较。红、蓝的平稳期望差等于 $-\partial_{\log J_e}E_p$，为首特征值微分公式。

## 一种可用的密度标度

若在零附近有 $P_b(h)\lesssim h^{6/5}$ 和 $\Pi_b(t)\lesssim t^{3/2}$，则对每个固定 $D<\infty$，$E_p\le D$ 时
$$
 \sum_x a_p(x)^6+\sum_{e\in\mathscr E_B}\ell_e(p)^3\le C_D E_p .           \tag{5}
$$
第一项在 (1) 取 $f_x=c\,a_p(x)^5$，第二项先在 (2) 逐边取固定正参数得到 $\sup_e\ell_e(p)\le C_D'$，再取 $v_e=c_D\,\ell_e(p)^2$，常数足够小即可。当 $R E_p=O(p)$ 且 $p=O(R)$ 时，(5) 对标准自由柱给
$$
 \sum_{e\in\mathscr E_{B_R}}\ell_e(p)\lesssim R p^{1/3},
 \qquad
 \sum_{e\in F}\ell_e(p)\lesssim R^{1/3}p^{1/3}
$$
其中 $F$ 为一层的单条横缝。第一项改进大荷的全体积依赖，第二项在小荷时仍弱于[专门的缝比较](../large-charge/seam.md)。

上面两个压强输入在本文末节的应用中还需判定。对 $b=\beta_\chi$，[正场体积有界](volume.md)蕴含 $M(h)\lesssim h^{1/5}$，因此给出第一个输入，第二个也由[双层压强估计](overlap.md)推出。若另有某个 $c>0$ 使 $\sum_e\ell_e(p)\ge c p R$ 对所有上述低能荷和大截面成立，则 (5) 会排除大荷近线性窗口。这种长度下界尚未证明，在自旋有正异常指数时也不宜预设裸 $R$ 出现在长度下界中。
