# Q1　单边的严格正热响应

用[单红环图](gas.md)。$k_e=r_e+b_e$ 为一条边的红蓝副本总数。这里 $b_e$ 表示蓝数。允许各边各有正强度 $\beta_e$，红边再乘 $e^t$。常数可对 $N$ 固定、$\log\beta_e,t$ 在给定紧区间统一选取，不依赖体积或无限访问密度。

固定 $e=xy$。$\mathcal E_e$ 记录其它边的红蓝副本数和除 $x,y$ 外所有点的配对，采用分色标号。写 $r,b,k$ 表示该边的三个数。证明
$$
 \boxed{\quad
 e^{-\beta_e}\operatorname{Var}(r\mid\mathcal E_e)
       \le\operatorname{Cov}(k,r\mid\mathcal E_e)
       \le\operatorname{Var}(r\mid\mathcal E_e),\qquad
 \mathbb E\operatorname{Var}(r\mid\mathcal E_e)\ge c\mathbb E r .
 \quad}                                                            \tag{1}
$$
所以固定外部时该键强度的增加会使自身的条件平均红数不减，平均后的导数下界正比于自身红密度。

## 一　红数给定时蓝数的精确赔率

拆掉待测边及 $x,y$ 的配对后，在两个点分别有 $a,c_0$ 个外部蓝半边。它们由同端的返回段以及 $A$ 条异端的桥连接，$a,c_0\ge A$ 且同奇偶。另有 $a',c'$ 个外部红半边。总蓝配对权记为 $B_b$，包括补完后新闭合蓝环的 $N$ 因子。红配对权记为 $R_r$，其中只取补完后红色恰有一条环的配对。固定外部后的联合质量正比于
$$
  \frac{\beta_e^{r+b} e^{tr}}{
  D_N((a+a'+r+b)/2)D_N((c_0+c'+r+b)/2)}
                      \frac{R_r}{r!}\frac{B_b}{b!}.                \tag{2}
$$
只考虑 $R_r>0$ 的 $r$。所有可行红数同奇偶，蓝数独立地取值于 $b_0,b_0+2,\ldots$，其中 $b_0=A\bmod 2$。

由球面积分，同端返回给一，桥和新边都给两端点积，因此
$$
 B_b=D_N((a+b)/2)D_N((c_0+b)/2)\,\mu_{A+b}
$$
其中 $\mu_j$ 为球面单坐标矩。定义
$$
 H(b)=\frac{B_{b+2}/(b+2)!}{B_b/b!}
   =\frac{(N+a+b)(N+c_0+b)(A+b+1)}
          {(b+1)(b+2)(A+b+N)} .
$$
此函数在 $b\ge0$ 上严格下降。其对数导数至多
$$
 \frac1{N+A+b}+\frac1{1+A+b}-\frac1{1+b}-\frac1{2+b}<0 .
$$
故固定红数 $r$ 后，蓝数增加二的条件概率比为
$$
    \frac{\beta_e^2 H(b)}
      {(N+a+a'+r+b)(N+c_0+c'+r+b)}
              \le\frac{\beta_e^2}{(b+1)(b+2)} .                     \tag{3}
$$
特别地，最小蓝数的条件概率至少为 $e^{-\beta_e}$，因为从该项起逐项比较阶乘级数。

## 二　红数每增二，总数至少增加多少

以 $b(r)$ 表示按 (3) 取样的蓝数。若两个可行红数之间有空档，也用 (3) 定义中间的辅助律。由 (3) 的分母随 $r$ 增大，$b(r+2)$ 按似然比序不超过 $b(r)$。另一方面，比较 $r+2+b(r+2)$ 与 $r+b(r)$，在共同的总数 $k$ 处增加二的赔率分母相同，分子分别用 $H(k-r-2)$ 和 $H(k-r)$。因此前者按似然比序较大，且其最小可能值也大二。这里使用的事实是两概率的质量比不减时，各上尾概率也按同样次序排列，由质量差至多变号一次可知。

令 $M(r)=r+\mathbb E b(r)$。把总数均值差按尾概率求和，只保留最低的两格，得
$$
     2e^{-\beta_e}\le 2\Pr(b(r)=b_0)
                 \le M(r+2)-M(r)\le 2 .                              \tag{4}
$$
由两份条件独立红数写出 $\operatorname{Cov}(M(r),r\mid\mathcal E_e)$，用 (4) 的割线界即得 (1) 的协方差两侧。

## 三　去掉低度限制时保住红密度

由[单边阶乘尾](gas.md#二任意点集的度数尾)的 (4)，固定其余副本数有
$\mathbb E[r^2\mid\text{其余数}]\le C\mathbb E[r\mid\text{其余数}]$。
确实分别从 $r=1,2$ 两项迭代即可。对任意另一种副本数 $u$（包括本边蓝数或其它边的任一色），固定 $r$ 和其它所有数后 $\mathbb E[u\mid\text{其余数}]\le C$，故 $\mathbb E(ru)\le C\mathbb E r$。因而取充分大的固定 $D$，
$$
      \mathbb E[r\mathbf1_{\{a+c_0+a'+c'>D\}}]\le\tfrac12\mathbb E r .
$$
外度至多 $D$ 时，除去外部公共因子只有有限种条件配对问题。外部每色只须记录两个点上的半边及其外部连接关系，红色另记录是否已在外部闭合。若 $r>0$ 有正概率，沿某一红副本出发前加二份新红副本在该边上立即往返，接回原路，则 $r+2$ 也有正概率。故 $\operatorname{Var}(r\mid\mathcal E_e)/\mathbb E[r\mid\mathcal E_e]$ 在这几种非平凡问题中严格正。各质量和矩随局部强度连续，因为配对总数至多为两端各自的全配对数之积，每个全配对数都被该点的 $D_N$ 分母控制，闭环数随副本数至多线性增长，余下两边色数都有阶乘分母。紧性给出统一正常数。结合前式证明 (1)。

## 四　排除重入还须控制外部条件均值

回到齐次强度 $e^s$。记 $K=\sum k_e,\ L=\sum r_e$。给定 $\mathcal E_e$ 后只有本边的副本数可变。因此
$$
 \operatorname{Cov}(K,L)=
  \underbrace{\sum_e\mathbb E\operatorname{Cov}(k_e,r_e\mid\mathcal E_e)}
             _{\displaystyle A_n(s,t)\ \ge\ c\mathbb E L}
 +\underbrace{\sum_e\operatorname{Cov}
    \big(\mathbb E[K\mid\mathcal E_e],\mathbb E[r_e\mid\mathcal E_e]\big)}
             _{\displaystyle B_n(s,t)} .                              \tag{5}
$$
这里先把 $L$ 分解，逐项只对 $\operatorname{Cov}(K,r_e)$ 作全协方差。第一项的正下界来自 (1)，包括 $t=0$。

设 $s_1<s_2$，$d_{s_1}>0=d_{s_2}$。则
$$
 \limsup_{t\downarrow0}\limsup_{n\to\infty}
 \frac1{tV}\int_{s_1}^{s_2}\!\int_0^t B_n(s,v)\,dv\,ds
         \le -d_{s_1}-c\int_{s_1}^{s_2}d_s\,ds .                     \tag{6}
$$
事实上 $\partial_s\partial_t\log Z_n^r=\operatorname{Cov}(K,L)$。$\log Z_n^r(s,t)/V$ 在 $t\ge0$ 均收敛于 $\Psi(s,t)$。当压强增量为正已由[单红环公式 (1)](gas.md)得到。增量为零时上界照用相同的截断，下界只须证 $Z_n^r(s,0)\ge c Z_{e^s,n}$。给原图在一条固定边添加两份自成闭环的末标号副本并指定这一环为红，限制原图两端度数有界，便有固定正的概率和权比下界。于是对协方差作矩形积分再取极限，左边若换为 $A_n+B_n$，则极限为 $-d_{s_1}$。对 $A_n$ 则用 (5) 和 $\mathbb E L=\partial_t\log Z_n^r$，先用 Fatou 再用[右导数公式 (9)](variational.md#三严格损失与趋零的正源)，得到 (6)。

因此在原点远近不分的整体温度比较里，单边重配产生严格正的贡献。外部条件均值之间的联合变化仍须估计，不能把固定外部的符号用于整个图。
