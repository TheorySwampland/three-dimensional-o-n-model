# 按合计奇偶分组的球谐比较

研究推导，待复核。对任意有限整数 $N\ge2$，给出[单键配准 Ising 比较](../erosion/ising.md)在两端串并联图上的球面版本。这里得到每一组合计奇偶未归一化权的比较。并联时所用的谱序不要求边核逐点非负，因而不必把各组加回成物理两端核。

## 配准和分组

在两端为 $u,v$ 的有限零场铁磁图上，取 $J_e\ge0$，令
$$
        t_e=\frac{I_{N/2}(J_e)}{I_{N/2-1}(J_e)},\qquad
        K_e=\operatorname{arctanh}t_e .
$$
记 $P_l$ 为在一处取值为一的归一带状球谐。若图从单边经两端串联和并联生成，则对 $l\ge0$，
$$
 \boxed{\quad
   0\le \langle P_l(s_u\cdot s_v)\rangle_J
       \le
   \begin{cases}
      1,& l\text{ 偶},\\
      \langle\epsilon_u\epsilon_v\rangle_{\mathrm{Ising},K},&
                                      l\text{ 奇}.
   \end{cases}
 \quad}                                                              \tag{1}
$$
只求归一化后的 (1) 另有短证。对物理两端核用[球谐次序 (2)](../../../ising-to-o-n/work/longitudinal-zero/terminal.md#任意两端图的角核与球谐次序)，各相邻谱比不超过该图的一次点积。若两块的谱为 $f_j,g_j$，并联的一次点积由三项递推等于
$$
          \frac{\sum_j b_j(f_{j+1}g_j+f_jg_{j+1})}
               {\sum_j b_j(f_jg_j+f_{j+1}g_{j+1})},
\qquad b_j=d_j A_j ,
$$
其中 $d_j$ 为球谐维数，$A_j$ 是下文的递推系数。故并联服从 Ising 的并联上界 $(t_1+t_2)/(1+t_1t_2)$，串联的一次点积正好相乘。

为了保留各组合计奇偶，将 (1) 交叉乘配分，按边的 Ising 高温图位与球面指数展开次数之和模二分组。合计位 $B_e\in\{0,1\}$ 的边界为 $l$ 奇时的 $\{u,v\}$ 或 $l$ 偶时的空集。略去共同的 Ising 常数后，两侧同用边核
$$
 F_{e,0}(c)=\cosh(J_ec)+t_e\sinh(J_ec),\qquad
 F_{e,1}(c)=t_e\cosh(J_ec)+\sinh(J_ec).
$$
左、右分别在端点插入 $P_l$ 和 $1$。下面实际证明，对**任意**位表 $B$，包括不满足上述边界的位表，积分后两端核 $H$ 的归一球谐特征值
$$
        h_j=\int H(c)P_j(c)\,d\omega_N(c),\qquad
        h_0\ge h_1\ge h_2\ge\cdots\ge0 ,                              \tag{2}
$$
这里 $d\omega_N$ 为独立两球面的点积律，特征值不除以 $h_0$。对单边成立，因为指数核的相邻谱比至多为 $t_e$，参见[单边比值](../inequality/bethe.md#单边比值的两个差分)，分组只给某一奇偶类额外乘 $t_e$。零强度边直接取极限。

## 递减谱锥对点乘封闭

令 $c=s\cdot t$，$\nu=(N-2)/2$，
$$
     A_l=\frac{l+2\nu}{2l+2\nu}\ (l>0),\quad A_0=1,\qquad
     b_l=d_l A_l,\qquad U_l(c)=\sum_{a=0}^l d_a P_a(c).
$$
$U_l$ 是保留 $0$ 至 $l$ 阶的投影核。三项递推给 $d_l=b_l+b_{l-1}$，$b_{-1}=0$，
$$
                  (1-c)U_l=b_l(P_l-P_{l+1}).
$$
因此只需证明
$$
           \int(1-c)U_l U_m U_k\,d\omega_N\ge0
                          \qquad(l,m,k\ge0).                          \tag{3}
$$
事实上，具有 (2) 的有限谱核都是 $U_j$ 的非负组合。上式就是两个投影核点乘后的相邻谱差乘以 $b_k$。因有限谱最终为零，故所有谱项非负。串联逐项乘谱自动保持 (2)。一般的单边核先按非负组合截断再取极限，指数核球谐展开绝对一致收敛，$|U_l|\le\sum_{a\le l}d_a$，故所有运算成立。$N=2$ 时 $U_l$ 的 Fourier 系数为区间 $[-l,l]$ 的指标，区间卷积直接给出 (3)。以下取 $\nu>0$。

## 三个投影核的初等计算

沿用[两种向量球谐](../inequality/bethe.md#二种向量球谐)，记 $W_l=W_l(s,t)$，$W_l^\top=W_l(t,s)$。该文各式给
$$
 \begin{aligned}
   W_l&=s P_l-\nabla_s P_l/(l+2\nu),\\
   W_l^\top&=s P_{l+1}+\nabla_s P_{l+1}/(l+1),\\
   W_l-W_l^\top&=(s-t)U_l/b_l .
 \end{aligned}
$$
最后一式由前两向量都在 $s,t$ 张成的平面、分别与 $s,t$ 作内积得到。定义
$$
 M_j=\int W_l\cdot W_m P_j\,d\omega_N,\qquad
 R_j=\int W_l^\top\cdot W_m P_j\,d\omega_N .
$$
内积都只依赖 $c$。于是 (3) 左侧是
$$
        b_l b_m\sum_{j\le k}d_j(M_j-R_j).                            \tag{4}
$$
当 $k$ 足够大，和为零，因为 $U_k$ 对多项式在 $c=1$ 再生取值，而 $(1-c)U_l U_m$ 在一处为零。

令 $I(l,m,j)=\int P_l P_m P_j\,d\omega_N$。球面正交性与奇偶性要求
$$
       l=x+z,\qquad m=x+y,\qquad j=y+z,\qquad T=x+y+z
$$
中 $x,y,z$ 均为非负整数，否则 $I$ 为零。用 $\lambda_l=l(l+2\nu)$，由球面 Laplace 算子乘积法则，
$$
 \int (\nabla_sP_l\cdot\nabla_sP_m)P_j\,d\omega_N
       =\tfrac12(\lambda_l+\lambda_m-\lambda_j)I(l,m,j).
$$
代入向量表达式，得
$$
 \begin{aligned}
 M_j&=\frac{2(\nu+x)(2\nu+T)}
              {(l+2\nu)(m+2\nu)} I(l,m,j),\\
 R_{j+1}&=\frac{2(\nu+y)(z+1)}
                {(l+1)(m+2\nu)} I(l+1,m,j+1).
 \end{aligned}                                                       \tag{5}
$$
非零的 $R$ 项确实都在这些 $j+1$ 上。若 $I(l+1,m,h)$ 的三角条件成立，令 $j=h-1$，则 $x,y$ 非负，$z$ 最小可为 $-1$，此时因子 $z+1$ 消掉该项。

再用交换 $s,t$ 前后 $\int W_l\cdot W_j P_m=\int W_l^\top\cdot W_j^\top P_m$，同样的梯度式给出
$$
 I(l+1,m,j+1)=I(l,m,j)
 \frac{(l+1)(j+1)(\nu+z)(2\nu+T)}
      {(l+2\nu)(j+2\nu)(z+1)(\nu+T+1)} .
$$
由三指标对称性反复降低一对指标，直至 $I(0,0,0)=1$，所列三角范围内 $I$ 严格正。结合
$d_{j+1}/d_j=(j+1+\nu)(j+2\nu)/((j+\nu)(j+1))$，
$$
       \frac{d_{j+1}R_{j+1}}{d_j M_j}
        = \frac{j+1+\nu}{j+\nu}
          \frac{(\nu+z)(\nu+y)}{(\nu+T+1)(\nu+x)} .                 \tag{6}
$$
固定 $l,m$，从 $j=|l-m|$ 到 $l+m$ 每步增二，$y,z,T$ 各加一而 $x$ 减一。第二分母乘积递减。第一分式虽下降，乘 $\nu+y$ 后却递增，因为
$$
        (\nu+y)\frac{j+1+\nu}{j+\nu}=\nu+y+1-\frac z{j+\nu}
$$
且 $0\le z/(j+\nu)<1$。故 (6) 递增。依次配对 $d_j M_j$ 与紧随的 $-d_{j+1}R_{j+1}$，每对和先非负后非正，所有对的和为零。每个部分和非负，在一对中间停止也一样。这证明 (4) 的所需符号。

本论证只在可通过两端串并联消去内点的图上推得 (2)。任意三维格图会出现须同时保留三个以上端点的步骤，单个角变量上的 (3) 尚不足以处理。
