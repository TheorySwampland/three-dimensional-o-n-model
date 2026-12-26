# 根闭迹过程中的累计半径与单轴钉扎

**研究推导，待复核。** 有限零场铁磁 XY，当前平方半径 $q_i$，自旋 $z_i=X_i+\mathrm iY_i$，$|z_i|^2=q_i$。记 $\langle\cdot\rangle_q$ 为边能量 $\sum_{i<j}J_{ij}\operatorname{Re}(z_i\bar z_j)$ 的期望。由平方半径 $r$ 出发，以确定速率表 $V\ge0$ 运行[普通根闭迹](../../non-gaussianity/interior/damping.md)，即在 $i$ 以 $V_i q_i$ 的速率删除一枚按时间抽到的圈。定义
$$
             R_t=\int_0^t V\cdot q(s)\,ds.
$$
此处考察负指数改权，另见[正指数与整点回线](../../non-gaussianity/cascade/flow.md)。

## 精确的单轴公式

对任意有界 Borel 函数 $B$，
$$
   \boxed{\quad
     \mathbb E_r\!\left[e^{-R_t}\langle B(X)\rangle_{q(t)}\right]
          =\left\langle B(X)
               \exp\left(-2t\sum_i V_i X_i^2\right)\right\rangle_r .
   \quad}                                                          \tag{1}
$$
因此经单轴二次势削弱的整组 $X$ 的律是零场 XY 的随机半径混合。对另一轴的联合律没有这样的断言。

写 $\mathcal A_i$ 为只在 $i$ 按单位表运行时的生成元。对 $P(q)=\langle B(X)\rangle_q$，有
$$
 (\mathcal A_i P)(q)=2\langle Y_i^2 B(X)\rangle_q-q_i P(q).
$$
先取单项式，沿两枚 $Y_i$ 腿读出普通根闭迹。因 $B$ 只含另一色，两腿必须配到一起，读完后余图正是去掉该闭迹时间的图。选择单个实色给 $1/2$ 的腿因子，零步迹也在内。这也可直接用[共同时间密度](../../non-gaussianity/interior/damping.md#生成元)。再扣去 $q_i P$，右侧成为 $-2\langle X_i^2 B(X)\rangle_q$。于是逐次作用 $\sum_i V_i(\mathcal A_i-q_i)$ 给 (1) 的各阶幂级数。有限半径盒上生成元及势有界，Feynman–Kac 公式成立，单项式的恒等式确定紧支撑有限测度，得 (1)。

## 连续改变改权指数

在[径向 Laplace 变换](../../non-gaussianity/cascade/erosion.md#点与回线)中取 $F(r)=2^{-|V_{\rm g}|} Z(r)$，$V_{\rm g}$ 表图的点集，$Z$ 为角配分，变换核为 $e^{-m\cdot r/2}$。记 $L=\operatorname{diag}(m)-J$，$m$ 取充分大，$\det L^{-1}$ 表 $(\det L)^{-1}$。对 $c\ge0$，置
$$
 \kappa=(1+c)^{-1},\qquad L_t=L+2(1+c)t\operatorname{diag}V .
$$
则对实表 $h$，
$$
 \boxed{\quad
  \mathscr L_r\!\left[
     F(r)\,\mathbb E_r\!\left[e^{-cR_t}\langle e^{h\cdot X}\rangle_{q(t)}
                      \right]\right](m)
   =(\det L)^{-\kappa}(\det L_t)^{\kappa-1}
                            \exp(\tfrac12 h^{\mathsf T}L_t^{-1}h).
 \quad}                                                            \tag{2}
$$
确实对读数 $P$ 写 $\bar P=\mathscr L(FP)$。根闭迹的裸乘子为 $2(L^{-1})_{ii}$，乘 $q_i$ 的变换算子为 $-2\partial_{m_i}$，故
$$
  \overline{(\mathcal A_i-c q_i)P}
         =2(L^{-1})_{ii}\bar P+2(1+c)\partial_{m_i}\bar P .
$$
这里 $\mathcal A_i$ 已含一次离开速率。按特征线 $m+2(1+c)s V$ 积分，增长因子是 $(\det L_t/\det L)^\kappa$，初值用高斯积分，便得 (2)。任意固定实 $h$ 的读数由 $\exp(\sum_i |h_i|\sqrt{r_i})$ 控制，生成元另乘至多线性的半径因子，故变换及微分可交换。

## 硬极限的门槛

取 $S=\{i:V_i>0\}$，$D=S^c$，$r_i=1$，并以
$$
 M_{S,c}(f,f)=\lim_{t\to\infty}
          \frac{\mathbb E[e^{-cR_t}\langle |W_f|^2\rangle_{q(t)}]}
               {\mathbb E[e^{-cR_t}]},\qquad
                    W_f=\sum_{i\in D} f_i z_i
$$
记硬极限。$c=0$ 正是[实际避开核](hard.md) $M_S$，$c=1$ 由 (1) 得 $2\langle(f\cdot X)^2\mid X_S=0\rangle$，钉住的另一轴符号仍参与积分。

一般地写 $L_D=L_{DD}$，$[P]$ 为 $P$ 的径向逆变换在 $r=\mathbf1$ 的值，则
$$
       M_{S,c}(f,f)=
          \frac{[\,B_\kappa\,2f^{\mathsf T}L_D^{-1} f\,]}
               {[\,B_\kappa\,]},\qquad
                 B_\kappa=(\det L)^{-\kappa}(\det L_D)^{\kappa-1}.    \tag{3}
$$
可在 (2) 取 $h=s f$ 后取零阶与二阶导数，再用 $2\langle (f\cdot X)^2\rangle_q=\langle|W_f|^2\rangle_q$。详细地，当 $0<\kappa<1$ 时，两份行列式负幂逆变换在每点分别带幂密度 $r_i^{\alpha-1}/(2^\alpha\Gamma(\alpha))$，$\alpha=\kappa,1-\kappa$。除去幂密度后的余因子在闭半径盒上连续，且在任一坐标为零时直接删点。由迹对数展开及每个 $m_i^{-k}$ 逆变换后多出的 $r_i^k/(2^k(\alpha)_k)$ 可见，$(\alpha)_k$ 为上升阶乘。取充分大的固定 $m$ 作逐项支配，半径盒上绝对一致收敛。插入第二份的 $L_t^{-1}$ 一项亦然，按普通步列展开即可。于是两份卷积按各点第二份的占比作独立 $\operatorname{Beta}(1-\kappa,\kappa)$ 积分，第二份另乘 $e^{-(1+c)t V\cdot r^{(2)}}$。将此权与各点 Beta 律一起归一，在 $S$ 上各占比都趋于零。连续因子取极限后，第二份只读 $D$，归一化时与从第一份在 $S$ 单独取幂密度相差的公共常数抵消，得到 (3)。

**任意固定 $c>0$ 都不能把 (3) 用作普遍 Schur 上界。** 甚至只保留星图的中心 $0$，$S$ 为 $m$ 个叶子，各边强度 $\lambda=2\sqrt{x/m}$，$x>0$。写 $g=I_1(\lambda)/I_0(\lambda)$，则中心与叶的二点为 $g$，两异叶的二点为 $g^2$。故
$$
     (G/G_{SS})_{00}=\frac{1-g^2}{1+(m-1)g^2}
                              \ \longrightarrow\ \frac1{1+x}.
$$
对 (3) 的计算，用 $a_0,a_1,\dots,a_m$ 记变换变量，得
$$
    B_\kappa=\frac{1}{a_0}\prod_{j=1}^m a_j^{-\kappa}
                       \left(1-\sum_{j=1}^m
                        \frac{\lambda^2}{a_0 a_j}\right)^{-\kappa}.
$$
按 $n=\sum_j d_j$ 展开，在分母除去零步项后的第 $n$ 项是
$$
      b_{n,m}=\frac{(\kappa)_n}{n!}
                 \sum_{\sum d_j=n}\prod_j
                      \frac{(x/m)^{d_j}}{d_j!\,(\kappa)_{d_j}} .
$$
分子同项再除以 $n+1$。由 $(\kappa)_d\ge\kappa^d$，有 $b_{n,m}\le(\kappa)_n(x/\kappa)^n/(n!)^2$，且对固定 $n$，只留互异叶的项就趋近这一上界。因此令 $B$ 服从 $\operatorname{Beta}(\kappa,1-\kappa)$，有
$$
       \lim_{m\to\infty} M_{S,c}(0,0)
                =\frac{\int_0^1 A(sx/\kappa)\,ds}{A(x/\kappa)},
          \qquad A(y)=\mathbb E e^{yB}.
$$
这里 $M_{S,c}(0,0)$ 读中心矩阵元。$A'(y)/A(y)\to1$，因为倾斜后 $B$ 集中到一。故 $\int_0^y A(t)\,dt\sim A(y)$，上式在 $x\to\infty$ 时等价于 $\kappa/x$。每个 $\kappa<1$ 先取充分大 $x$ 再取充分大 $m$ 就严格低于 Schur 补。$c=0$ 的极限常数是一，由[秩一割比较](hard.md)可知任何有限星图都满足未改权比较。
