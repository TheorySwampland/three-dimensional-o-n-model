# 三分量自旋在任意实平面场下的横向支配

## 结论

任意有限图上取 $s_i=(X_i,Y_i,Z_i)\in S^2$，以独立均匀球面概率为先验，加权
$$
 \exp\left(\sum_{i<j} J_{ij}s_i\cdot s_j+\sum_i(h_i X_i+k_i Z_i)\right),
 \qquad J_{ij}\ge0,\quad h_i,k_i\in\mathbb R .
$$
场可逐点任意取向，只须都在同一平面。令 $K_{ij}=\langle Y_iY_j\rangle$。对任意两个点，包括同一点，有
$$
 \boxed{\qquad \|\operatorname{Cov}(s_i,s_j)\|_{\rm op}=K_{ij}.\qquad}     \tag{1}
$$
由于 $Y$ 共同反号对称，只需证明对 $X,Z$ 平面内任意两个单位方向 $l,m$，
$$
           |\operatorname{Cov}(l\cdot s_i,m\cdot s_j)|\le K_{ij}.       \tag{2}
$$
这里两个方向不必相同。该模型只有一个未受场分量，因而没有直接应用[两个未受场分量的证明](../../ising-ii/lorentz.md)。

## 两种半平面

取 Pauli 矩阵
$$
 \sigma^1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 \sigma^2=\begin{pmatrix}0&-\mathrm i\\ \mathrm i&0\end{pmatrix},\quad
 \sigma^3=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$
将两态矩阵 $M$ 写成多重仿射核
$$
 \mathcal K_M(x,y)=\sum_{\alpha,\delta}M_{\alpha\delta}x^\alpha y^\delta ,
$$
其中 $\alpha,\delta$ 为位串。要求的稳定性是
$$
 \Im x_j>0,\quad \Im y_j<0\quad\Longrightarrow\quad
 \mathcal K_M(x,y)\ne0 .                                               \tag{3}
$$
输出在上半平面，输入在下半平面。以 $x=\mathrm i u,y=-\mathrm i v$ 化为全体变量的右半平面稳定。这一步允许复系数。

单个实矩阵 $\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ 只要 $ad-bc>0$ 就满足 (3)。事实上 $a+cx+by+dxy=0$ 时 $y=-(a+cx)/(b+dx)$，这是正行列式的实分式线性变换，将上半平面映到上半平面。特别是任意实平面场 $e^{h\sigma^1+k\sigma^3}$ 都满足 (3)，无须矩阵元为正。

张量积、矩阵乘积、部分迹以及交换凸组合的规则可用[三分量二态矩阵拼接](../../continuity/heisenberg.md#二态矩阵的拼接)。确切地，转到右半平面后，中间位的输入与输出系数相乘时，两相位 $-\mathrm i,\mathrm i$ 抵消，所以仍用
$$
                 (1+\partial_u\partial_v)\big|_{u=v=0}
$$
作收缩，保留稳定性或给零。$I+tP$ 在 $t\ge0$ 时稳定，其中 $P$ 交换两位。其核是恒等核对输出变量作部分对称化再乘 $1+t$，用 [Borcea–Brändén–Liggett，定理 4.20](https://arxiv.org/pdf/0707.2340#page=29)。因此各向同性边的指数满足 (3)，因为 $\sum_{a=1}^3 \sigma^a\otimes\sigma^a=2P-I$。逐点的全对称投影同样稳定，可由交换指数的乘积极限得到。

令 $D(s)=(I+s\cdot\sigma)/2$。上述运算给出
$$
              R=\langle D(s_i)\otimes D(s_j)\rangle
              \quad\text{满足 (3)}.                                  \tag{4}
$$
为说明这一步，每点取 $n$ 位，以 $S_i^a=n^{-1}\sum_r\sigma_{i,r}^a$ 替代经典坐标，将指数记作 $H_n$，各点全对称投影的乘积记作 $Q_n$。对 $Q_n e^{H_n}$ 使用 Lie 乘积和刚才的运算。$Q_n$ 与 $H_n$ 交换，故该矩阵半正定且迹为正。保留目标位置的两位，其余作部分迹，在 $i=j$ 时也选两个不同的位。归一化后矩阵是实对称的，核满足 (3)。各闭包步骤允许恒零极限，最后迹为一将恒零排除。由[外腿矩阵的经典极限](../../os/vector/qubit.md#对外腿取二态矩阵)，这两位的极限正是 (4)。该极限论证仅用每点各位置换对称、固定阶词中重复标签的贡献为 $O(1/n)$ 及指数的有界范数，不需要场同轴。

还可以在这两位独立作实 $SO(2)$ 基变换。矩阵左右乘上各位的实旋转或其转置，均由正行列式规则保持 (3)。对应于 Bloch 球上各自独立地绕 $Y$ 轴旋转，角度为实二态旋转角的两倍。故可假定 (2) 中的两个读数分别为各自基中的 $X$，而 $Y$ 不变。

## 两个二阶子式

记这两位的局部读数为 $X_i,Z_i,X_j,Z_j$，坐标系可以不同。令 $m_U=\langle U_i\rangle,n_V=\langle V_j\rangle,M_{UV}=\langle U_i V_j\rangle$，其中 $U,V\in\{X,Z\}$。再分别将两位的 $X,Z$ 同时乘 $s=\pm1,t=\pm1$，每一位的 $Y$ 不改，这仍是绕 $Y$ 旋转。旋转后的矩阵记作 $R'$，置
$$
 \begin{aligned}
 A&=4R'_{00,00}=1+s m_Z+t n_Z+st M_{ZZ},\\
 B&=4R'_{10,00}=s m_X+st M_{XZ},\qquad
 C=4R'_{01,00}=t n_X+st M_{ZX},\\
 4R'_{11,00}&=st M_{XX}-K_{ij},\qquad
 4R'_{10,01}=st M_{XX}+K_{ij}.
 \end{aligned}
$$
这些式子直接由 (4) 与 $Y$ 反号得到。实对称性给 $R'_{00,01}=R'_{01,00}$。

若 $a+bz+cw+dzw$ 为实系数二元多重仿射式，两变量均在上半平面时无零点，则 $ad-bc\le0$。若一上、一下，则 $ad-bc\ge0$。两条都由解出 $w$ 的实分式线性变换得到，恒零时行列式也为零。将 (3) 中其余变量置零，用 Hurwitz 传递。只保留两个输出，再只保留第一输出和第二输入，分别得到
$$
            A(st M_{XX}-K_{ij})\le BC\le A(st M_{XX}+K_{ij}).
$$
因为 $A\ge0$，这等价于
$$
 \left|A M_{XX}-(m_X+tM_{XZ})(n_X+sM_{ZX})\right|\le A K_{ij}.
$$
对独立等概率的 $s,t$ 平均，$A$ 的平均为一，交叉项恰好消失，即证 (2)。

## 应用到两点钉扎

原图无场，给定 $s_b=e,s_d=f$，删除两点后的场都在 $e,f$ 的平面上。$a,c$ 不在这两点中。记 $D_i=\sum_j J_{ij}$，则
$$
 \big|\operatorname{Cov}(s_a\cdot e,s_c\cdot f\mid e,f)\big|
 \le \frac{e^{D_b+D_d}}3\,g_{ac}^{\setminus\{b,d\}}.                 \tag{5}
$$
确实将 (1) 的横向二点与删点自由图相比，两钉产生的场权至多 $e^{D_b+D_d}$，分母由零场 Jensen 至少为一。给定其余投影，横向符号为零场 Ising，条件二点非负，故可将上界直接用于分子。

另一方面，[共端点传递的式 (8)](passage.md#删点二点的定量比较)和两条件均值的符号比较不要求分离。将 (5) 用于余下的条件协方差，得到任意四个不同点上的下界
$$
 \boxed{
 \operatorname{Cov}(C_{ab},C_{cd})\ge
 \frac{e^{-2(D_b+D_d)}}{3}g_{ad}^{\setminus b}g_{bc}^{\setminus d}
 -\frac{e^{D_b+D_d}}3 g_{ac}^{\setminus\{b,d\}} .
 }                                                                     \tag{6}
$$
分离时正好恢复删点乘积下界。一般图上允许交换两对中各自的端点取最好的界。此式尚不能在任意位置排除负协方差。

## 允许不同的平面耦合和单点权

写 $u_i=(X_i,Z_i)$。式 (1) 仍适用于权重
$$
 \exp\left\{\sum_{i<j}[A_{ij}Y_iY_j+u_i^{\mathsf T}L_{ij}u_j]
       +\sum_i [H_i\cdot u_i-u_i^{\mathsf T}B_i u_i]\right\}
       \prod_{i,r}(a_{ir}+d_{ir}\cdot u_i),                              \tag{7}
$$
其中 $A_{ij}\ge\|L_{ij}\|_{\rm op}$，$L_{ij}$ 为任意实 $2\times2$ 矩阵，$B_i$ 为实对称半正定矩阵，$a_{ir}\ge|d_{ir}|$，仿射因子有限且无恒零因子。

**边作用。** 每条边分别作有符号奇异值分解。左右可选为两个 $SO(2)$ 旋转，将符号收到两个对角数内。与 (4) 后的局部基变换相同，这两个旋转不改稳定性。两个对角数分别在 $[-A_{ij},A_{ij}]$ 内，因此边生成元是以下四种生成元的非负线性组合，
$$
 \sigma^2\otimes\sigma^2
     \ \pm\ \sigma^1\otimes\sigma^1
     \ \pm\ \sigma^3\otimes\sigma^3.
$$
两号均正时为 $2P-I$。第一正第二负时为 $2|\omega\rangle\langle\omega|-I$，其中 $\omega=|01\rangle+|10\rangle$。后者的正时间指数为正数乘 $I+t|\omega\rangle\langle\omega|$，$t\ge0$。其核转到右半平面时不变，因为每项输入和输出次数相同；其稳定性见[二态拼接中对交换核的倒数变换](../../continuity/heisenberg.md#二态矩阵的拼接)。余下两种在一端绕 $Y$ 轴转半圈即可。故所有边指数都可经 Lie 乘积实现。

**单点二次权。** 取 $c\ge\|B_i\|_{\rm op}$，则
$$
 -u_i^{\mathsf T}B_i u_i
 = c Y_i^2+u_i^{\mathsf T}(c I-B_i)u_i-c .
$$
二次项可在同一格点的各对不同量子位间用上面的边作用实现。具体取全部有序异位对按 $1/n^2$ 求和，遗漏同位的算子范数为 $O(1/n)$。该和对各位置换不变，仍与对称投影交换，故经典极限给出所需二次权。

**仿射权。** 对每次出现选一条额外外腿，插入实半正定单态矩阵
$a I+d_1\sigma^1+d_2\sigma^3$ 后将该位迹掉。其核由正行列式和系数极限保持 (3)。对所有额外外腿和两测量腿一起使用 (4) 的无放回矩阵极限，额外外腿的收缩恰给
$\operatorname{Tr}[D(s)(a I+d_1\sigma^1+d_2\sigma^3)]=a+d\cdot u$。
这一步可在取经典极限后对外腿矩阵直接做，所得两位矩阵仍是加权后的经典平均，实对称半正定且归一化前迹严格为正。于是两个子式的证明不变。

(7) 中没有包括任意区间的硬截断或一般对数凹单点权。将维数更高的模型只保留一个未受场坐标时，[逐点定位](../../ising-ii/annulus/chord.md)会产生此类额外权，不能直接引用 (7)。

## 虚横场与三点微分

令 $W_i=\mathrm iY_i$。在 (7) 中允许再乘有限个 $1+tW_k$，$t$ 任意实数，格点可重复。对新权归一化，要求总配分函数不为零。用下标 $w$ 表示这样得到的线性泛函，而非正概率。令
$$
 K^w_{ij}=-\operatorname{Cov}_w(W_i,W_j).
$$
取 $F_i$ 为平面单位投影或 $W_i$，$F_j$ 也可独立选择。则
$$
 \boxed{\qquad |\operatorname{Cov}_w(F_i,F_j)|\le K^w_{ij},\qquad
 K^w_{ij}\ge0.\qquad}                                                 \tag{8}
$$
事实上两位外腿矩阵仍为实矩阵，额外因子对应在额外一位插入
$I+t\,\mathrm i\sigma^2$，实行列式 $1+t^2>0$。因而 (3) 保留，但一般不再对称。所有 $X,Z,W$ 的矩是实数，共同反射 $Y$ 等于复共轭。

记 $\mathcal B(F,G)=\langle F_iG_j\rangle_w$。局部坐标可各自旋转。固定 $s,t=\pm1$，令 $P=1+s Z_i$、$Q=1+t Z_j$，定义
$$
 D(F,G)=\mathcal B(P,Q)\mathcal B(F,G)-\mathcal B(F,Q)\mathcal B(P,G).
$$
在两位的每一位任选保留一个输出或一个输入变量，余下两变量取零。第一位若保留输出，非对角矩阵元对应 $sX_i+W_i$，若保留输入则对应 $sX_i-W_i$。第二位同理。二元稳定性的行列式符号给
$$
    ab\ D(sX_i+aW_i,tX_j+bW_j)\le0,\qquad a,b\in\{-1,1\}.
$$
这四个量的均值是 $D(W_i,W_j)$，且分别乘 $a,b,ab$ 再取均值就抽出 $s D(X_i,W_j),tD(W_i,X_j),stD(X_i,X_j)$。各量同号，故
$|D(F_i,F_j)|\le-D(W_i,W_j)$。现在对 $s,t$ 独立平均，利用 $D$ 对 $P,Q$ 各自线性即得 (8)。

由此得到原实平面场下的三点微分界。记 $H_i$ 为 $i$ 点的二维场，$K$ 如 (1)，则
$$
 \boxed{\quad
 \|\nabla_{H_i}K_{jk}\|\le2\sqrt{K_{ij}K_{ik}K_{jk}},\qquad
 \left|\operatorname{Cov}(X_i,Y_jY_k)\right|\le2\sqrt{K_{ij}K_{ik}K_{jk}} .
 \quad}                                                              \tag{9}
$$
确实，只乘一个 $1+tW_k$ 时，归一化因子等于一。混合协方差由 (8) 给出
$$
 |t|\,|\operatorname{Cov}(X_i,Y_jY_k)|
   =|\operatorname{Cov}_w(X_i,W_j)|
   \le K^w_{ij}=K_{ij}+t^2 K_{ik}K_{jk}.
$$
对任意 $t>0$ 取下确界即得，零因子可由极限处理。旋转 $X_i$ 到任意平面方向，便得到梯度版本。所有指标都允许重合。特别沿可微平面场 $H(t)$ 有
$$
 \big|\sqrt{K_{jk}(t_1)}-\sqrt{K_{jk}(t_0)}\big|
 \le \int_{t_0}^{t_1}\sum_i |H_i'(t)|\sqrt{K_{ij}(t)K_{ik}(t)}\,dt.
$$
可先在左边的两个根号内加上正小量，积分后取极限。

还有一个复权下的版本。给当前泛函再乘 $1+tW_k$，记 $m=\langle W_k\rangle_w$、$u=t/(1+tm)$。归一化后，相对于旧泛函的乘子为 $1+u(W_k-m)$。新横向核的 $ij$ 元恰为
$$
 K^w_{ij}-u\,\kappa_w(W_i,W_j,W_k)+u^2 K^w_{ik}K^w_{jk},
$$
其中 $\kappa_w$ 为三阶连通矩。由 (8)，此二次式对所有实 $u$ 非负，至多遗漏的一点按连续性补上。因此
$$
 |\kappa_w(W_i,W_j,W_k)|\le
 2\sqrt{K^w_{ij}K^w_{ik}K^w_{jk}} .
$$

## 一个共同的实稳定多项式

上述双位子式和三点估计可统一并加强。取任意有限标签列，允许格点重复。给每个标签 $i$ 选一个二维实向量 $l_i$，$|l_i|\le1$。定义
$$
 U_i=W_i+l_i\cdot u_i,\qquad
 P(t)=\left\langle\prod_i(1+t_i U_i)\right\rangle_w .
$$
下标 $w$ 可以取 (7)，也可以再带入上一节实参数的虚横场因子，且总配分函数非零。则
$$
        \boxed{\quad P(t)\ne0\quad\text{若所有 }\Im t_i>0.\quad}      \tag{10}
$$
这是实系数多重仿射多项式。因 $Y$ 的共同反射相当于复共轭，系数是实数。证明无零性时，按外腿矩阵公式插入单态矩阵
$$
 I+t_i(\mathrm i\sigma^2+l_{i,1}\sigma^1+l_{i,2}\sigma^3).
$$
以实旋转化到 $l_i=(a,0)$，$0\le a\le1$。其核为
$$
 1+xy+t_i[(1+a)y-(1-a)x].
$$
当 $\Im x>0,\Im y<0$ 时，关于 $t_i$ 的根
$(1+xy)/[(1-a)x-(1+a)y]$ 严格在下半平面。分子乘分母共轭的虚部为
$$
 (1-a)(-\Im x+|x|^2\Im y)+(1+a)(\Im y-|y|^2\Im x)<0.
$$
因此上述收缩可在保留全部 $t_i$ 为上半平面变量时进行。归一化后 $P(0)=1$ 排除恒零。这里要求每个插入单独占一条外腿，故允许标签在同一格点重复。这不需要不同的 $l_i$ 共线。

两变量特化给 $D_{ij}=-\operatorname{Cov}_w(U_i,U_j)\ge0$。再对第三个实变量作任意非零归一化特化，前节的二次判别式同样给出
$$
       \boxed{\quad |\kappa_w(U_i,U_j,U_k)|
                 \le 2\sqrt{D_{ij}D_{ik}D_{jk}} .\quad}                \tag{11}
$$
在原实权下，$D_{ij}=K_{ij}-\operatorname{Cov}(l_i\cdot u_i,l_j\cdot u_j)$。这重新给出 (1)，并在 $l_j=l_k=0$ 时给出 (9)。取 $l_i=0$、其余两点的读数为 $L_j=l_j\cdot u_j,L_k=l_k\cdot u_k$，还得到
$$
 |\operatorname{Cov}(Y_i Y_j,L_k)+\operatorname{Cov}(Y_i Y_k,L_j)|
 \le 2\sqrt{K_{ij}K_{ik}\big[K_{jk}-\operatorname{Cov}(L_j,L_k)\big]}.
$$
这里两项之和由纵横向差控制。换 $L_k$ 的符号可同时得到差的版本。

也可直接对有限个线性读数 $U_i$ 的指数矩使用 (10)，将每个标签重复 $m$ 次并给每次参数 $t_i/m$。在复紧集上一致收敛，故 Hurwitz 给
$\langle\exp(\sum_i t_i U_i)\rangle_w\ne0$
于相同的上半平面乘积内。

## 任意平面场下的两窗多项式

取 (7) 的实权，两个非空窗 $A,B$ 上的坐标单项式为 $F,G$，总次数为 $k\ge2$。令 $\delta=\max_{i\in A,j\in B}K_{ij}$。允许点重复、两窗相交。则
$$
                |\operatorname{Cov}(F,G)|\le (Ck)^k\delta               \tag{12}
$$
其中 $C$ 为数值常数。与[同轴场的两窗界](../../os/vector/qubit.md)相比，这里允许平面内任意取向以及 (7) 中的非各向同性项，次数常数未作优化。

每个坐标是 (10) 的 $U$ 的复线性组合，系数绝对值之和至多一。平面投影用 $l$ 和 $-l$ 的差除以二，$Y$ 用 $l=0$ 即可。故只需证明两窗各为若干个 $U$ 的乘积。每个 $U$ 的模至多一。

允许在任意至多 $k$ 条腿上各乘一个 $1+t_i U_i$，其中 $|t_i|\le\eta=1/(10k)$ 为实数。总乘子距一的模至多 $e^{1/10}-1$，故归一化分母为正且至少 $1/2$，所有 $U$ 乘积的归一化均值模至多三。对如此得到的泛函，(10)、(11) 仍成立。只需先给新插入安排额外标签，最后对给定乘子作实特化，归一化分母不为零。

以 $D_{ij}$ 表示当前任意两标签的负协方差，$0\le D_{ij}\le12$。初始两窗间的 $D_{ij}$ 至多 $2\delta$，用 (1) 即知。再乘一条 $1+tU_l$，记 $u=t/(1+t\langle U_l\rangle_{\rm current})$，则 $|u|\le2|t|$。由 (11) 得
$$
 D'_{ij}=D_{ij}-u\,\kappa(U_i,U_j,U_l)+u^2D_{il}D_{jl}
      \le\left(\sqrt{D_{ij}}+|u|\sqrt{D_{il}D_{jl}}\right)^2 .
$$
设当前跨窗上界为 $M$。对任意跨窗的 $i,j$，因 $l$ 属于其中一窗，$D_{il},D_{jl}$ 至少一个仍为跨窗量，所以 $D'_{ij}\le M(1+2\sqrt{12}|t|)^2$。迭代后，所有前缀下跨窗量仍至多 $C_0\delta$，常数与 $k$ 无关。

记 $Z_{rs}$ 为第一窗取前 $r$ 个乘子、第二窗取前 $s$ 个乘子后相对原律的配分函数。增加一对标签 $i,j$ 时，
$$
 \frac{Z_{r+1,s+1} Z_{rs}}{Z_{r+1,s} Z_{r,s+1}}
   =1-\frac{t_i t_j D_{ij}}
       {(1+t_i\langle U_i\rangle_{rs})(1+t_j\langle U_j\rangle_{rs})}.
$$
故其对数模至多 $C_1\eta^2\delta$。对全部前缀矩形求和，$k^2\eta^2$ 有界，且各配分函数一致有界，便得两个窗完整乘子的协方差至多 $C_2\delta$。该协方差对每个 $t_i$ 多重仿射，在 $t_i=\pm\eta$ 上作带全部符号乘积的平均，再除以 $\eta^k$ 就提取出所求的单项式协方差。这证明了 (12)。

## 降到圆周和 Ising

在 (7) 中加上 $-b\sum_i Z_i^2$，令 $b\to\infty$。将这一单点权并入归一化先验，逐点弱收敛到 $X,Y$ 圆周均匀律，全部有限矩随之收敛，(10) 用 Hurwitz。因此 (8) 至 (12) 也适用于纵向 $X$ 的任意实场、任意实边系数 $L_{ij}$ 及满足 $A_{ij}\ge |L_{ij}|$ 的横向 $Y$ 耦合的圆周图，取 $U_i=\mathrm iY_i+l_i X_i$，$l_i\in[-1,1]$。此处不需要纵向场同号。

若再将 $X$ 也用负二次项压到零，得到 $Y_i=\pm1$ 的零场铁磁 Ising 图。(10) 此时给出
$\langle\prod_i(1+\mathrm i t_iY_i)\rangle\ne0$
于上半平面乘积内。直接看每点两种自旋的权之比 $(1+\mathrm i t_i)/(1-\mathrm i t_i)$，它在 $\Im t_i>0$ 时模小于一，正是圆盘变量的 Lee–Yang 区域。这也说明 (10) 中每次插入对应一位的约定与 Ising 的单点线性因子相容。
