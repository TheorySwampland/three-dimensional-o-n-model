# 角度梯度比较的压缩

本页给出一个解析化约。它把层次块内任意有符号测试的增广上界变成单一自伴算子的比较。常数 $2/N$ 的普通有符号比较见[层次块的两端测试](../../infrared/sharpness/hierarchy-test.md)。这里只把更强的增广条件化约，不断言全部算子比较已经成立。

## 一个外积压缩

设 $\nu$ 为区间 $[0,2]$ 上具有正的内部密度的概率，$m=\mathbb E_\nu x$。记
$$
   W(t)=\int_{y<t<x}(x-y)\,d\nu(x)d\nu(y),\qquad
   \Pi f=f-\mathbb E_\nu f,\qquad \delta=x-m.
$$
令 $A=\Pi x\Pi$ 为乘以 $x$ 在常数正交补上的压缩，$0\preceq A\preceq2I$。给定
$$
     h(x)=c+\sum_k\frac{c_k}{x+r_k},\quad
     D(t)=\sum_k\frac{c_k}{t+r_k}\mathbb E_\nu\frac1{x+r_k},
$$
其中 $c\ge0,\ c_k>0,\ r_k\ge\epsilon>0$，级数非空且在零处收敛。对每个实 $C^1$ 函数 $f$，有
$$
       \boxed{\quad
       \int_0^2 W(x)\frac{f'(x)^2}{-h'(x)}\,dx
          \ge \langle\Pi f,D(A)^{-1}\Pi f\rangle_\nu .
       \quad}                                                         \tag{1}
$$
等号包括 $f=h$。连续的正测度积分也可用同样论证。

事实上，定义
$$
           M(x,y)=\frac{h(x)-h(y)}{y-x}
                =\sum_k\frac{c_k}{(x+r_k)(y+r_k)} .
$$
按连续性定义对角值。这个函数有正的上、下界。在 $x,y$ 之间对 $f'$ 用带权 Cauchy 不等式，再交换积分，给出
$$
    \int W f'^2/(-h')\ge
       \frac12\iint\frac{(f(x)-f(y))^2}{M(x,y)}\,d\nu(x)d\nu(y).
$$
定义等距映射 $J u=(u(x)-u(y))/\sqrt2$，其定义域为常数正交补。若 $M$ 也记作对应的乘法算子，右侧就是
$\langle J\Pi f,M^{-1}J\Pi f\rangle$。在正算子逆的极值式中只用 $J$ 像内的测试，得
$J^* M^{-1}J\succeq(J^* M J)^{-1}$。

对其中第 $k$ 项，略去正系数并记 $w=1/(x+r_k)$。直接展开得
$$
   \left\langle Ju,(w\otimes w)Ju\right\rangle
       =\mathbb E w\inf_{b\in\mathbb R}\mathbb E[w(u+b)^2]
       =\mathbb E w\,\langle u,(A+r_k)^{-1}u\rangle .
$$
最后一步是将常数方向取 Schur 补，逆即为乘法算子 $x+r_k$ 的压缩。相加得到 (1)。若 $f=h$，第一步 Cauchy 等号，且 $M^{-1}J\Pi h=-J\delta$，第二步也取等。


## 增广条件的两个算子

回到[角权拆分](slope.md)中的 $N=d+1\ge3$、端点 $p,q$、$x=1+s_p\cdot s_q$、$m=1+g$ 与实际角律 $\nu$。设两端正强度连通，置
$$
 \begin{gathered}
     n=2-m,\quad \alpha=n/(d+m),\quad \beta=m/(d+n),\quad
     v=\mathbb E_\nu(x-m)^2,\qquad
     B_+=\alpha m^2-v>0,\quad B_-=v-\beta n^2>0 .
 \end{gathered}
$$
两个严格符号见[端点标量](slope.md#差通道的拆分)。写 $u^{\otimes2}$ 为秩一算子 $f\mapsto\langle u,f\rangle u$。在常数正交补上定义
$$
 \begin{aligned}
      T_+&=A(A-m)+(1-\alpha)\delta^{\otimes2}
                          +\frac{[(A-\alpha m)\delta]^{\otimes2}}{B_+},\\
      T_-&=(2-A)(A-m)-(1-\beta)\delta^{\otimes2}
                          +\frac{[(2-A-\beta n)\delta]^{\otimes2}}{B_-}.
 \end{aligned}                                                       \tag{2}
$$
它们的二次型分别等于 $mD(f,f)$ 和 $-n\tilde D(f,f)$，其中 $D,\tilde D$ 是角权拆分中的双线性型，区别于本页的单变量函数 $D(t)$。例如 $\mathbb E_\nu f=0$ 时，第一式的二次型为
$$
    \mathbb E_\nu[x(x-m)f^2]
       -\alpha(\mathbb E_\nu x f)^2
       +\frac{(\mathbb E_\nu[x(x-m-\alpha m) f])^2}{B_+}.
$$
因为 $\Pi x^2\Pi=A^2+\delta^{\otimes2}$，得到 $T_+$ 的式子。镜像变量 $2-x$ 给出第二式。

## 带测试的层次块

采用[多个层次块](hierarchy.md#以整块为中间读数)的设定。第 $i$ 块两臂为 $a_i,b_i>0$，窗口 $U_i$，但现在允许在每块内部取任意实列 $V_i$，总读数为 $S=\sum_i S_{V_i}$ 加端点任意实组合。置
$$
 \begin{gathered}
   r_i=\frac{(a_i-b_i)^2}{2a_i b_i},\qquad
   z_i=a_i b_i(x+r_i),\qquad
   e_i=\operatorname{sgn}(a_i-b_i),\\
   h_i(x)=a_i b_i f_i(z_i),\qquad
   u_i(x)=\sqrt{a_i b_i}\,g_{V_i}(z_i).
 \end{gathered}
$$
$f_i$ 是该块对数配分对 $z_i$ 的导数，$g_{V_i}$ 是条件均值相对外场向量的标量系数。条件方差迹 $R_i$ 由[迹方差下界 (1)](hierarchy.md#构造与结论)有
$$
                    -R_i'(x)\ge d\,\frac{u_i'(x)^2}{-h_i'(x)} .
$$
$h_i$ 是该块角权的对数导数，满足 (1) 的极点条件。以 $D_i$ 表示从 $h_i$ 得到的单变量函数。条件均值在 $V_\pm=(s_p\pm s_q)/\sqrt2$ 上的两个标量系数，模去常数后分别是
$$
                U_+=\sum_i\sqrt{r_i+2}\,\Pi u_i,\qquad
                U_-=\sum_i e_i\sqrt{r_i}\,\Pi u_i.
$$
因此 (1)、(2) 与[条件方差公式 (3)](balance.md#条件方差的一般准则)给出如下充分条件，
$$
           d\sum_i\langle u_i,D_i(A)^{-1}u_i\rangle
                 \ge \langle U_+,T_+ U_+\rangle+\langle U_-,T_- U_-\rangle
                                                                         \tag{3}
$$
此式中的 $u_i$ 取在常数正交补。若 (3) 对上述实际函数成立，足以证明这个测试的增广不等式。对任意函数要求 (3) 是进一步加强，未必必要。$T_\pm$ 各自只含一个关于 $A$ 的二次多项式和两个秩一项。故也可先逐谱处理多项式部分，再检验至多四维的 Schur 补。
