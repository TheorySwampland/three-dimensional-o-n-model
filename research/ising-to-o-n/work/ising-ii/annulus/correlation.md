# 任意向量外场中的圆自旋协方差

## 结论

令有限铁磁 XY 图的边强矩阵为 $J$，允许各点有任意方向、任意大小的外场。平行边先合并，取 $J_{ii}=0$。假设
$$
0\le J_{ij}\le0.235,\qquad R=0.53 J,\qquad
\|R\|_{2\to2}<1 .
$$
令 $D_i f=f-\mathbb E[f\mid x_{V\setminus\{i\}}]$。对一切实平方可积函数，
$$
|\operatorname{Cov}(f,g)|\le
\sum_{i,j}[(I-R)^{-1}]_{ij}\|D_i f\|_2\|D_j g\|_2.\tag{1}
$$
特别地，对任意向量列表 $u_i,v_i$，
$$
\left|\operatorname{Cov}\left(\sum_i u_i\cdot x_i,\sum_j v_j\cdot x_j\right)\right|
\le\frac12\sum_{i,j}[(I-R)^{-1}]_{ij}|u_i||v_j| .\tag{2}
$$
此处外场可随顶点独立变化，常数无需依赖外场。最后一步来自给定其余点的单点协方差矩阵至多 $I/2$。证明先给出两点的极大相关系数，再通过逐点重采样算子传递。这里并未证明每条边强约 $0.46$ 的三维原图也有这类估计。

## 两点的极大相关系数

取两个单位圆自旋 $x,y$，耦合 $0\le t\le0.235$，外场分别为 $h,k$。定义
$$
\rho=\sup\left\{\mathbb E[f(x)g(y)]\colon
\mathbb E f=\mathbb E g=0,\quad \mathbb E f^2=\mathbb E g^2=1\right\}.
$$
下面证明 $\rho\le0.53t$。

### 中心化的核

对单自旋记 $m(v)=\nabla\log I_0(|v|)$。由[单点协方差](temperature.md)，$m$ 是 $1/2$-Lipschitz 的。因而
$$
a=m(h+tb),\qquad b=m(k+ta)
$$
有唯一不动点。取两份独立圆自旋律 $\nu,\nu'$，场分别为 $h+tb,k+ta$。写 $X=x-a,Y=y-b$，则二者各自中心化，原二点联合律对 $\nu\otimes\nu'$ 的密度正比于 $e^{t X\cdot Y}$。令
$$
d(x)=\int e^{tX\cdot Y}d\nu'(y),\qquad
d'(y)=\int e^{tX\cdot Y}d\nu(x).
$$
两者都至少为一。将联合律两侧边缘的 $L^2$ 空间分别等距变到 $L^2(\nu),L^2(\nu')$ 后，条件均值算子的核为
$$
\frac{e^{tX\cdot Y}}{\sqrt{d(x)d'(y)}} .
$$
其第一奇异值是一，第二奇异值就是 $\rho$。减去分子为一的秩一算子后，剩余算子范数给出 $\rho$ 的上界。分母对应的两个乘法算子均为压缩。以 Hilbert 张量积和通常的欧氏内积定义
$$
\Phi(X)=\bigoplus_{n\ge1}\frac{t^{n/2}}{\sqrt{n!}}X^{\otimes n}.
$$
剩下的分子为 $\langle\Phi(X),\Phi(Y)\rangle$。因此只需对任意单点外场证明
$$
\left\|\mathbb E_\nu\,\Phi(X)\Phi(X)^{\mathsf T}\right\|\le0.53t.\tag{3}
$$

### 前两阶

写 $v=h+tb$，$u=|v|$，$l=\lambda(u^2)$，其中 $\lambda(s)=I_1(\sqrt s)/(\sqrt s I_0(\sqrt s))$。令
$$
K=\mathbb E XX^{\mathsf T},\quad
T=\mathbb E X(X\otimes X)^{\mathsf T},\quad
M=\mathbb E(X\otimes X)(X\otimes X)^{\mathsf T}.
$$
则
$$
K\preceq l I,\qquad \|M\|\le1,\qquad \|T\|^2\le\tfrac52(1/2-l).\tag{4}
$$
第一式由单点协方差给出。记 $b_0=|a|$，条件场方向的方差为 $r'(u)$，$r(u)=I_1(u)/I_0(u)$。这是协方差的较小特征值，故至多 $(1-b_0^2)/2$。于是
$$
\mathbb E|X|^4=(1-b_0^2)^2+4b_0^2r'(u)\le1-b_0^4.
$$
这也给出第二式。

第三矩是 $\log I_0(|v|)$ 的三阶导数。在 $v=(u,0)$ 的坐标系中，只有 $111$ 和 $122$ 及其排列非零，分别为
$$
2u\lambda'(u^2)\left(3+2u^2\frac{\lambda''(u^2)}{\lambda'(u^2)}\right),
\qquad 2u\lambda'(u^2).
$$
括号在 $[-1,3]$，而矩阵 $T$ 的两行正交，故 $\|T\|^2\le10(2u\lambda'(u^2))^2$。以 $b_n$ 表示 $J_0$ 的正零点，由 [Bessel 乘积](https://dlmf.nist.gov/10.21.E15) 所得的 $\lambda(s)=\sum_{n\ge1}2/(b_n^2+s)$ 及 Cauchy–Schwarz，
$$
(2u\lambda'(u^2))^2\le
8(1/2-l)\sum_{n\ge1}\frac{b_n^2}{(b_n^2+u^2)^3}
\le\tfrac14(1/2-l).
$$
最后用了 $\sum b_n^{-4}=1/32$，见[单点公式](temperature.md)。这证明 (4)。

(3) 左侧算子的前两阶主块除以 $t>0$ 后是
$$
\begin{pmatrix}K&\sqrt{t/2}\,T\\ \sqrt{t/2}\,T^{\mathsf T}&(t/2)M\end{pmatrix}.
$$
由 Schur 补，它至多 $I/2$。事实上
$$
K+\frac{t}{1-t}TT^{\mathsf T}
\preceq\left(l+\frac{5t}{2(1-t)}(1/2-l)\right)I\preceq I/2.
$$

### 其余阶

取从 $L^2(\nu)$ 到特征空间的算子 $f\mapsto\mathbb E_\nu[f\Phi(X)]$。其范数平方为 (3) 左侧。按目标空间的正交分解，该平方至多前两阶算子范数平方与其余部分范数平方的和。由
$$
\mathbb E|X|^6\le(1+b_0)^2(1-b_0^4)<2.3
$$
可得其余部分的范数平方至多
$$
\sum_{n\ge3}\frac{t^n}{n!}\mathbb E|X|^{2n}
\le\frac{2.3}{64}\left(e^{4t}-1-4t-8t^2\right)
\le0.028t.
$$
前述六阶界中函数的最大值在 $1-2b_0^3-3b_0^4=0$，其根在 $(0.63,0.64)$，用 $1.64^2(1-0.63^4)<2.3$ 即可。余项除以 $t$ 后递增，代入 $0.235$ 即得。故总和至多 $0.528t$，足够证明 (3)。$t=0$ 时两点独立。

## 从二点到任意有限图

固定除 $i,j$ 外的自旋后，二点条件律正有上述形式。因此
$$
\langle D_i f,D_j f\rangle\ge
-R_{ij}\|D_i f\|_2\|D_j f\|_2\qquad(i\ne j).\tag{5}
$$
给出具体的 Hilbert 空间论证。先在二点条件律内扣除常数。两个单变量零均值空间的内积算子范数是 $\rho<1$，故二者之和闭。将 $f$ 分成这两个空间的和及正交余量，后者在两个 $D$ 下保持不变，只增加内积。在前两个空间取条件期望算子的奇异向量对 $u(x_i),v(x_j)$，单位化且 $\langle u,v\rangle=s\le\rho$。不同对彼此正交，零奇异空间也可单独处理。在该对内
$$
D_i(au+bv)=a(u-sv),\qquad D_j(au+bv)=b(v-su).
$$
两者内积为 $-ab s(1-s^2)$，范数乘积为 $|ab|(1-s^2)$。逐对求和后再平均条件数据，均用 Cauchy–Schwarz 即得 (5)。二点的连续核紧，故这里可用奇异值展开。

令 $\mathcal L=\sum_i D_i$。它在零均值空间可逆。事实上有限图联合密度在某两个正常数之间，与乘积参考测度的方差张量化比较即可得到正的谱隙，暂时无需常数一致。具体地，方差是到常数的平方距离，每个 $\|D_i f\|_2^2$ 是到不依赖 $x_i$ 的函数空间的平方距离，故两种度量可同时比较。取 $\mathcal L u=g-\mathbb E g$，以 $D_i u$ 作内积，由 (5)
$$
\|D_i u\|_2\le \|D_i g\|_2+\sum_{j\ne i}R_{ij}\|D_j u\|_2 .
$$
若左侧为零直接成立。$R$ 非负且谱半径小于一，可取逆并用
$\operatorname{Cov}(f,g)=\sum_i\langle D_i f,D_i u\rangle$
即得 (1)。
