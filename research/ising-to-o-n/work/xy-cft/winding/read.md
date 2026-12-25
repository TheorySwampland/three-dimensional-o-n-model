# 只用真实报告判定周期热迹

**研究推导，待复核。** 仍取[周期消边](seam.md)的有限柱 $G=L\times B$，$L\ge4$ 偶。这里两道割相距 $L/2$，在**原柱**上用两份独立高斯噪声。沿用
$$
       D(L;B)=2H(L;B)-H(2L;B),\qquad
       H(L;B)=\log\operatorname{Tr}(K/\|K\|)^L.
$$
以下推导适用于各个单位球面自旋维数，含 Ising。三维自由 XY 的 $\beta_\chi$ 所需的尺度估计还没有证明。

## 消边报告与压强

写
$$
  X_i=\sqrt\beta(s_{0,i}+s_{1,i}),\qquad
  Z_i=\sqrt\beta(s_{L/2,i}+s_{L/2+1,i}),\qquad i\in B.
$$
对 $0\le t,u\le1$，取两条独立标准 Brownian 运动 $W,W'$，独立于同一份真实柱样本，报告
$$
               Y_t=tX+W_t,\qquad U_u=u Z+W'_u .
$$
给定 $Y_t,U_u$ 后两道割的强度分别降为 $(1-t)\beta,(1-u)\beta$，同时给相应割上两端各加 $\sqrt\beta Y_t,\sqrt\beta U_u$ 的分量场。令
$$
  x_{t,u}=\mathbb E[X\mid Y_t,U_u],\quad
  z_{t,u}=\mathbb E[Z\mid Y_t,U_u],\quad
  C_{t,u}=\operatorname{Cov}(X,Z\mid Y_t,U_u),
$$
$$
 V=\int_0^1|x_{t,1}-x_{t,0}|^2dt,\qquad
 B_* =\int_0^1\int_0^1\|C_{t,u}\|_{\rm HS}^2du\,dt,\qquad
 J=-\log\mathbb E e^{-V/8}.
$$
则
$$
 \boxed{\begin{aligned}
   J/3&\le D(L;B)\le 12J ,\\
   D(L;B)&\le\mathbb E V=\mathbb E B_*=2I(Y_1:U_1)
                              \le 2D(L/2;B).
 \end{aligned}}                                                       \tag{1}
$$
因此[周期压强超额的二进前缀平均有界](../entropy/mean.md)等价于三种形状上的 $J$ 分别有这样的上界，也可用 $\mathbb E V$ 或 $\mathbb E B_*$。确实 $D(L/2;B)\le2H(L/2;B)$，该热迹至多为 $|B|(L/2)(p_{L/2}-p_\infty)$，其中 $p_r$ 为立方周期压强。再用[三形状求和](seam.md#三种形状与平均条件)。若要求一致有界，只检验立方体上的 $J$ 或 $\mathbb E B_*$ 就够。

还有一个只需单个分位数的版本。在三维周期 XY 上，
$$
 \boxed{\quad
 \inf_{k\ge2}\Pr(W_{2^k}^{\rm wind}=0)>0
 \quad\Longleftrightarrow\quad
 \exists b<\infty,\ \epsilon>0,\quad
 \inf_{k\ge2}\Pr(B_*\le b)\ge\epsilon .
 \quad}                                                              \tag{2}
$$
$W_L^{\rm wind}$ 是立方体一个方向的净绕数，右侧使用边长 $L=2^k$ 的立方体。也可用 $V$ 替代 $B_*$。这里并未把单个精度的条件协方差替换成在两条报告路径上同时成立的结论。

## 两个报告的联合密度

取标准高斯参考测度 $\gamma$，写 $p(y,z)$ 为 $(Y_1,U_1)$ 对 $\gamma\otimes\gamma$ 的密度，相同的单边密度写作 $p_0$。时间层内相互作用记作 $A(s)$，定义以单层先验及 $\gamma$ 为参考的核
$$
   M(s,y)=\exp\{A(s)/2+\sqrt\beta\,y\cdot s-\beta |B|\}.
$$
直接作高斯积分有 $K=MM^*$。因 $|s|^2=|B|$，每道所测的层间核即 $M(s,y)M(s',y)$。所以 $p$ 的正平方根恰为
$$
     \Psi(y,z)=\frac{(M^*M)^{L/2}(y,z)}{\sqrt{\operatorname{Tr} K^L}}.
$$
该式的分子核指 $(M^*M)^{L/2}$ 的积分核。两种顺序乘积的非零谱相同，于是
$$
         Q=\operatorname{Tr}\Psi^4=e^{-D(L;B)} .
$$
写 $A_* =\int\sqrt{p(y,z)p_0(y)p_0(z)}\,d\gamma(y)d\gamma(z)$ 为联合律同边缘乘积的亲和。则
$$
                         A_*^4\le Q\le A_* .                           \tag{3}
$$
第一式因 $A_*=\langle\sqrt{p_0},\Psi\sqrt{p_0}\rangle\le\|\Psi\|$。第二式把 $Q$ 写成由两份独立 $y,y'$ 边缘所取的两份条件 $z$ 律的亲和平方均值。平方先放为一次，再对 $y'$ 用平方根的凹性，条件律平均还原 $p_0$。

Jensen 给 $-2\log A_*\le I(Y_1:U_1)$。反向用 $\Psi(y,z)^2\le\Psi(y,y)\Psi(z,z)$，将 $\Psi$ 对角线按其积分归一成参考概率 $q$，得 $p\le e^{D(L/2;B)}q\otimes q$。故
$$
  I(Y_1:U_1)\le \mathrm{KL}(p\Vert q\otimes q)\le D(L/2;B).
$$
这一步与[真实角层的对角线估计](../../continuity/overlap.md#整层信息与相对角信息)相同。上面 (3) 也直接适用于真实角度层，只需以 $K$ 替换 $M^*M$。

## 比值过程

两道报告的终点读数已含全部有关信号的信息，因为其余 Brownian 桥独立。令 $\ell=\log[p(Y_1,U_1)/(p_0(Y_1)p_0(U_1))]$。用[真实报告比值过程](../pressure/response.md#比值过程)，在先给出全部 $U$ 的事件域中有
$$
   \ell=N+V/2,\qquad N=\int_0^1(x_{t,1}-x_{t,0})\cdot dF_t,\qquad
   dF_t=dY_t-x_{t,1}dt ,
$$
$F$ 为创新 Brownian 运动。各固定柱信号有界，因此 $\mathbb E e^{a N-a^2V/2}=1$ 对所有实 $a$ 成立。取均值并用[单参数鞅等距](../pressure/covariance.md#各给出对侧的整条路径)即得 $2I=\mathbb E V=\mathbb E B_*$。

又 $\mathbb E e^{-\ell}=1$。由 Cauchy 得
$$
   \mathbb E e^{-\ell/4}
   =\mathbb E\big[(e^{-N/2-V/8})^{1/2}e^{-V/16}\big]
   \le e^{-J/2}.
$$
在参数 $1/4,1$ 之间作 Hölder 插值，$A_*=\mathbb E e^{-\ell/2}\le e^{-J/3}$。反向因 $V\ge0$，
$$
   e^{-J}\le\mathbb E e^{-5V/48}
       =\mathbb E\left[(e^{-\ell/2})^{1/3}(e^{N/4-V/32})^{2/3}\right]
       \le A_*^{1/3}.
$$
与 (3) 合并得到 (1)。因而 $D$ 只需 $V$ 的分位数，极少数报告的高成本可以留在截断之外。

## 两参数积分的大常数

证明 (2) 所余的方向。以下估计还可用于任意两个有限有界信号 $X,Z$。对 $b,v>0$ 有
$$
          \Pr(V>v, B_*\le b)
               \le C b (1+b)^2 e^{2b}/v.                             \tag{4}
$$
用[成对创新公式 (3)](../pressure/covariance.md#各给出对侧的整条路径)，设 $G$ 是在先给出全部 $Y$ 时的另一份创新。记
$$
  D_{t,u}=x_{t,1}-x_{t,u},\qquad E_{t,u}=z_{1,u}-z_{t,u},\qquad
  b_t=\int_0^1\|C_{t,w}\|_{\rm HS}^2dw .
$$
令 $n_{1,t}=\sup_u|\int_u^1 C_{t,w}\,dG_w|$，
$n_1=\|n_{1,t}\|_{L^2(dt)}$，
$n_2=\|\sup_t|\int_t^1 C_{w,u}^{\mathsf T}dF_w|\|_{L^2(du)}$。
对 $d_t=\sup_u|D_{t,u}|$、$e_t=\|E_{t,u}\|_{L^2(du)}$ 分别用 Cauchy 和积分三角不等式，有
$$
  d_t\le n_{1,t}+\sqrt{b_t}\,e_t,\qquad
  e_t\le n_2+\int_t^1\sqrt{b_w}\,d_w\,dw.
$$
把第一式代入第二式，沿时间倒向用 Gronwall，
$$
   e_t\le e^{B_*}(n_2+\sqrt{B_*}\,n_1),\qquad
   \sqrt V\le(1+B_*e^{B_*})n_1+\sqrt{B_*}\,e^{B_*}n_2 .
$$
在 $G$ 的事件域中，按 $\int_0^u\int_0^1\|C_{t,w}\|_{\rm HS}^2dt\,dw$ 首次到达 $b$ 停止，未达到时取一。在 $F$ 的事件域中交换两个方向作对应停止。对停止的正向积分使用 Doob 二次不等式，反向差每次至多付正向上确界的两倍，得到 $\mathbb E[\mathbf1_{B_*\le b}(n_1^2+n_2^2)]\le32b$。若正好在 $b$ 上停止，剩余二次变差为零的区间上过程不变，也可先在 $b+\delta$ 停止再令 $\delta\downarrow0$。由此得 (4)。

设 (2) 右端成立。取 $v$ 足够大使 (4) 上界至多 $\epsilon/2$，于是 $\Pr(V\le v)\ge\epsilon/2$。由 (1) 得全列 $D(L;B)$ 一致有界，再用[零绕数质量](../../ising-ii/winding.md)。逆向由该文的矩形热迹及 (1) 得 $\mathbb E B_*$ 一致有界。取 $b$ 足够大即证。
