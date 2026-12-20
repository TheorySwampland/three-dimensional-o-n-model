# Lorentzian 核的两窗分解

## 有限图结论

在[余维二模型](../ising-ii/lorentz.md#任意分量数的协方差支配)中，$N\ge3$，写 $s_i=(u_i,Z_i,U_i)$，其中 $u_i$ 有 $N-2$ 个分量。各点先验为单位球面均匀概率，权重为
$$
 \exp\left(\sum_{i<j}\left[u_i^{\mathsf T}L_{ij}u_j+
 A_{ij}(Z_i Z_j+U_i U_j)\right]+\sum_i H_i\cdot u_i\right)
 \prod_i f_i(u_i).
$$
要求 $\|L_{ij}\|_{\rm op}\le A_{ij}$，$H_i$ 为任意实向量，$f_i$ 为闭单位球上连续非负对数凹函数，配分函数非零。定义
$$
 K_{ij}=\langle Z_iZ_j\rangle=\langle U_iU_j\rangle\ge0.
$$
令 $F=\prod_{\ell\in I}(v_\ell\cdot s_{i_\ell})$，$G=\prod_{\ell\in J}(v_\ell\cdot s_{i_\ell})$，每个 $v_\ell$ 是任意单位向量。两组标号不交，实际格点可在组内或组间重复。设 $m=|I|\ge1,n=|J|\ge1,k=m+n$。有绝对常数 $C$ 使
$$
 \boxed{\qquad
 |\operatorname{Cov}(F,G)|\le C^k
           \sum_{\ell\in I,r\in J}K_{i_\ell i_r} .
 \qquad}                                                             \tag{1}
$$
轴向实场无需有界或同号。普通各向同性情形允许所有场张成至多 $N-2$ 维空间，观测方向完全自由。常数对图、维数及耦合强度一致。零场 $N=2$ 亦满足 (1)，可由下述三分量易面图压平一个分量得到。与[三分量的实稳定核](../os/vector/qubit.md)相比，证明只需 Lorentzian 核。这个区别允许在逐点定位时保留截断区间上的单点权。

## 齐次多项式引理

设 $P(u,v)$ 为 $k$ 次齐次多重仿射 Lorentzian 多项式，$u,v$ 分别有 $2m,2n$ 个变量。设 $P_{ab}$ 为双次数 $(a,b)$ 的部分，$H=P_{mn}$，并设
$$
 H(\mathbf1,\mathbf1)\ge1,\quad P(\mathbf1,\mathbf1)\le 2^k,\quad
 \max(P_{m+1,n-1},P_{m-1,n+1})(\mathbf1,\mathbf1)\le2^k\delta.
$$
则存在 $u,v$ 的两个多项式 $A(u),B(v)$ 使 $H-AB$ 的每个系数绝对值至多 $C^k\delta$。

**证明。** 取 $u,v$ 的各分量在 $[1/2,1]$ 内，在对应的两组变量上分别作 $m-1,n-1$ 次方向导数，方向分别为 $u,v$。把结果除以 $(m-1)!(n-1)!$。所得二次式仍是 Lorentzian，这是非负线性代换、偏导及置零的闭包性质，见[齐次核和二次判据](../ising-ii/lorentz.md#齐次核和二次判据)。它仍多重仿射。跨两组的项系数为
$$
 B_{ij}=\partial_{u_i}\partial_{v_j}H(u,v)
$$
且在 $[0,2^k]$ 内。两个纯组的二次项系数分别来自 $P_{m+1,n-1},P_{m-1,n+1}$ 的对应二阶偏导，均至多 $2^k\delta$。这几个系数公式也可直接对单项式求导，每次留出指定的两个变量。

取第一组的任意两个不同变量 $i,i'$ 及第二组的任意两个不同变量 $j,j'$，其余置零，记纯组的两个系数为 $c,d$。四阶 Hessian 矩阵对角为零，至多有一个正特征值，行列式非正。按[同一行列式公式](../ising-ii/lorentz.md#齐次核和二次判据)，
$$
 \left|\sqrt{B_{ij}B_{i'j'}}-\sqrt{B_{ij'}B_{i'j}}\right|
       \le\sqrt{cd}\le 2^k\delta .
$$
故 $B$ 的每个二阶子式绝对值至多 $2^{2k+1}\delta$。将子式乘以 $u_{i'}v_{j'}$ 并求和，由双齐次性，
$$
 mn\left(H B_{ij}-(\partial_{u_i}H)(\partial_{v_j}H)\right)
 =\sum_{i',j'}u_{i'}v_{j'}
 (B_{ij}B_{i'j'}-B_{ij'}B_{i'j}).
$$
因 $H(u,v)\ge2^{-k}$，有 $|\partial_{u_i}\partial_{v_j}\log H|\le C^k\delta$。从 $(\mathbf1,\mathbf1)$ 到 $(u,v)$ 沿两条线段积分，得到
$$
 \left|\log\frac{H(u,v)H(\mathbf1,\mathbf1)}
                   {H(u,\mathbf1)H(\mathbf1,v)}\right|
 \le C^k\delta .
$$
用 $|x-y|\le\max(x,y)|\log x-\log y|$，可取
$$
 A(u)=H(u,\mathbf1),\qquad B(v)=H(\mathbf1,v)/H(\mathbf1,\mathbf1)
$$
使 $|H-AB|\le C^k\delta$ 于该立方体。对每个变量分别用 $1/2,1$ 这两点的仿射插值，提取任意系数至多再付 $4^{2k}$。这证明了引理。只用到双次数偏离一的项，无需对更大的偏离作对数凹外推。

## 三分量易面核

先令 $N=3$，写 $s_i=(T_i,V_i,W_i)$，横向核为 $K_{ij}=\langle V_i V_j\rangle$。这里也允许[易面定理](../ising-ii/lorentz.md#三分量易面定理)中的有界非负对数凹单点权 $w_i(T_i)$，可带区间截断。用 Pauli 矩阵写
$$
 D(s)=\tfrac12(1+T\sigma^3+V\sigma^1+W\sigma^2),\qquad
 R=\left\langle\bigotimes_{\ell\in I\sqcup J} D(s_{i_\ell})\right\rangle .
$$
则 $R$ 迹为一、半正定、逐项非负，且 $R_{\sigma\tau}=0$ 除非 $|\sigma|=|\tau|$。位串标号下的核
$$
 P(x,y)=\sum_{\sigma,\tau}R_{\sigma\tau}x^\sigma y^{\mathbf1-\tau}
$$
为 Lorentzian 多项式。这里将 $I$ 的输入输出变量合写成上一节的 $u$，把 $J$ 的合写成 $v$。

具体地，用[有限矩阵和经典极限](../ising-ii/lorentz.md#有限矩阵和经典极限)中的 $e^{H_b/2}Q_b e^{H_b/2}$，每点 $b$ 位。留下与所需标号对应的 $k$ 位，每个重复格点用互异的位。其余作部分迹并归一化，得到上述各性质，核的闭包性用齐次收缩。各点独立的位排列不改变状态，故任一外腿 Pauli 词的期望与相应平均自旋词的期望之差为 $O(k^2/b)$，即有放回与无放回的差。平均自旋词的极限由同一经典极限给出，单点权的 $L^1$ 逼近仍可用，因为所插入矩阵的范数至多一。这些词确定全部矩阵元，故极限恰为 $R$。最后由闭性传递 Lorentzian 性质。

$\operatorname{Tr}R=1$ 给 $H(\mathbf1,\mathbf1)\ge1$，而 $R\preceq1$ 给 $P(\mathbf1,\mathbf1)\le2^k$。记
$$
 \delta=\sum_{\ell\in I,r\in J}K_{i_\ell i_r}.
$$
在 $I$ 组次数为 $m\pm1$ 的项中，翻转标号集合 $D_0=\{\ell:\sigma_\ell\ne\tau_\ell\}$ 在两组内分别有奇数个标号。对这样的任一固定集合，全部翻转集合恰为它的矩阵元之和为
$$
 \operatorname{Tr}\left(R\prod_{\ell\in D_0}\sigma_\ell^1\right)
       =\left\langle\prod_{\ell\in D_0}V_{i_\ell}\right\rangle\le\delta .
$$
给定每点 $T_i,W_i$ 后，$V$ 的符号为零场铁磁 Ising。在其 FK 表示中各簇须含偶数个所取标号，故必有来自两组的一对同簇。对标号对作并集界，振幅乘积只保留该对的振幅，再平均即可，亦见[两组占数的失衡](../os/vector/qubit.md#两组占数的失衡)。所有矩阵元非负，故上一节引理适用。

对 $I,J$ 两组各自沿对角块取迹，记约化矩阵为 $R_I,R_J$。每个保持组内总数的矩阵元均为 $H$ 的对应系数。由引理，这些矩阵元同时与一个张量积矩阵的对应元相差至多 $C^k\delta$。该张量积可用 $A,B$ 的系数矩阵，均在各自组内保总数，不保总数处取零。对 $H$ 的系数作部分迹或全迹只涉及组内保总数的矩阵元，因此
$$
 \left|R_{\sigma\tau}-(R_I\otimes R_J)_{\sigma\tau}\right|\le C^k\delta
 \quad\text{若}\quad |\sigma_I|=|\tau_I|,\quad |\sigma_J|=|\tau_J| .
$$
详细地，对张量积，原矩阵乘全迹等于两部分迹的张量积。两边分别换回 $H$ 的系数矩阵，所有系数、迹和求和项数均至多常数的 $k$ 次幂，换回后的全迹为一。

尚需控制组内不保总数的项。令 $p_d$ 为 $P$ 在第一组全取 $z$、第二组全取一时的 $z^{m+d}$ 系数。由非负代换得到的二元齐次核为 Lorentzian，故系数对数凹且无内零。$R$ 实对称给 $p_d=p_{-d}$，故 $p_d\le p_1\le2^k\delta$ 对 $|d|\ge1$。这控制了上述每个遗漏的矩阵元，两部分迹在该处的乘积为零。现在对任意两词取 Pauli 张量积迹，至多 $4^k$ 个矩阵元且所乘系数模至多一，证得 (1)。

## 定位到三分量

对于 $N\ge4$，若 (1) 有严格反例，换 $F$ 的符号使协方差为正。按[逐点定位](../ising-ii/annulus/chord.md#逐点定位)，当前律下置 $d=\mathbb E F$，对未归一化积分中的两个函数
$$
 (F-d)G-C^k\sum_{\ell\in I,r\in J}Z_{i_\ell}Z_{i_r}
       \ \pm\ (F-d)
$$
逐点作弦定位。因 $|G|\le1$，两积分的严格正性保证换成新均值后仍为严格反例。权重、弦的参数化和定位定理的条件与[任意分量的协方差支配](../ising-ii/lorentz.md#任意分量数的协方差支配)相同。全部定位后
$$
 u_i=p_i+R_i q_i T_i,\qquad (Z_i,U_i)=R_i(V_i,W_i),
$$
$0<R_i\le1$，$p_i\perp q_i$，$|q_i|=1$，得到允许截断权的三分量易面图。

每个原读数成为一个模至多一的常数加 $R_i$ 乘三分量的线性读数，后者方向的范数至多一。展开两词，对两边各至少取一个线性项的项用已证三分量结论。对每一对被保留的标号 $\ell,r$，系数中有 $R_{i_\ell}R_{i_r}$，恰将 $\langle V_{i_\ell}V_{i_r}\rangle$ 恢复为定位后 $\langle Z_{i_\ell}Z_{i_r}\rangle$。展开项数至多 $2^k$，故只需一开始把三分量的常数加倍，就得到矛盾。这证明了 (1)。$N=2$ 零场情形可取三分量易面图的纵向权为 $\mathbf1_{\{|T_i|\le\epsilon\}}$ 后令 $\epsilon\downarrow0$，横向耦合不变。

## 两窗联合密度

在普通各向同性图上保留 $\dim\operatorname{span}\{H_i\}\le N-2$，取 $f_i=1$。若不交窗 $A,B$ 所接触的全部边强及窗内场模之和至多 $D$，则其联合密度与边缘密度满足
$$
 \boxed{\qquad
 \left\|\frac{p_{AB}}{p_A p_B}-1\right\|_\infty
 \le C_{N,D}\sum_{i\in A,j\in B}K_{ij}.
 \qquad}                                                             \tag{2}
$$
这里 $K$ 可取任意共同未受场轴。按[删窗与恢复端点](../os/vector/qubit.md#任意两窗的联合密度)，在余图上记核为 $K^\circ$。对来自两窗固定读数 $v_i,w_j$ 的两个指数
$$
 \exp\left(\sum_{i\in A,x\notin A\cup B}J_{ix}v_i\cdot s_x\right),
 \qquad
 \exp\left(\sum_{j\in B,y\notin A\cup B}J_{jy}w_j\cdot s_y\right)
$$
展开并直接用 (1)。在 $m,n$ 阶中选出一对标号，付 $mn$ 后对应的两条边给出权 $J_{ix}J_{jy}$，其余系数总和至多 $D^{m+n-2}$。故把联合期望换成乘积及去掉直接跨窗边的总相对误差至多
$$
 C_D\sum_{i\in A,j\in B}\left(J_{ij}
       +\sum_{x,y\notin A\cup B}J_{ix}J_{jy}K^\circ_{xy}\right).
$$
两窗先作无场孤立点，再恢复所删边。给定除 $Z$ 以外的坐标，用 $Z$ 符号的零场 FK 表示。只开新增边 $ij$，或只开新增边 $ix,jy$ 且余图中 $x$ 已接到 $y$，这些事件不交。投影边缘密度比至少 $e^{-2D}$，新增边全闭的独立 Bernoulli 概率至少 $e^{-2D}$，开指定边 $ix$ 的赔率至少 $2J_{ix}|Z_iZ_x|$，簇权改动的因子至少 $1/4$，归一化分母至多一。乘 $|Z_iZ_j|$ 后孤立端点的平方幅度均值各为 $1/N$，故括号至多 $C_{N,D}K_{ij}$。将上述乘积分解归一化、再取实际边缘，以一致正的密度下界相除即得 (2)。

式 (2) 消去了固定窗解耦时对两点函数的幂次损失，但 $C_{N,D}$ 随总局部作用增长。它本身没有给出面积增长的整层混合界。
