# 切去两点的普通桥与原图线性预测

**研究推导，待复核。** 本页迁移 [Huang，2612.02399v2，定理 3.1](https://hexagonmath.org/pdf/2612.02399v2#page=17) 的分隔面估计。对任意有限图、任意固定整数 $N\ge3$，证明在切去至多两点时，普通桥的硬命中矩阵受原图线性预测支配，常数为一。关键是第二次消元时，未命中第一点的图已经带场。这里用[两端角核](../../../longitudinal-zero/terminal.md)的复向量代换，同时保留一个带符号源，积分掉角度后仍有矩阵不等式。最后给出多点时的条件版本。

## 结论

有限图无外场，各点先验为单位球面均匀概率，边作用 $J_{ij}s_i\cdot s_j$，$J_{ij}\ge0$ 有限。置
$$
 G_{ij}=\langle s_i\cdot s_j\rangle,\qquad
 K^A_{ij}=G_{ij}\Pr_{ij}(\gamma\cap A=\varnothing),\qquad K^\varnothing=G .
$$
采用[实色标记普通桥](../../../continuity/noisy-path.md#一条带削弱参数的路)，两枚实色端腿的质量乘 $N$，零质量时取零。路径含两端。$K^A$ 保留原图真空中的全部圈，**不同于**在诱导子图重算二点。矩阵不等式均指实对称二次型。用 $M(f,h)=f^{\mathsf T}Mh$，点名也代表坐标向量。若 $|A|\le1$、$y\notin A$，
$$
 \boxed{\quad K^{A\cup\{y\}}\succeq
 K^A-\frac{K^A_{\cdot y}K^A_{y\cdot}}{K^A_{yy}} .\quad}                \tag{1}
$$
从而对任意 $|S|\le2$，任意**实** $f$，
$$
 \boxed{\quad (G-K^S)(f,f)
   \le (Gf)_S^{\mathsf T}G_{SS}^{-1}(Gf)_S .\quad}                       \tag{2}
$$
这里左边对带号源可以是负数。$G$ 正定由满支撑得出。对 (1) 用
$\inf_c K^A(f-cy,f-cy)$，再对第一点取下确界，便是 (2)。

若 $f\ge0$，右边恰为
$$
 p_S(f)^2=\sup_{\lambda\ge0,\ \operatorname{supp}\lambda\subseteq S,\ \lambda\ne0}
          G(f,\lambda)^2/G(\lambda,\lambda)
$$
（空集取零）。确实，两点时 $G_{SS}^{-1}(Gf)_S$ 的分子分别是
$G(x,f)-G_{xy}G(y,f)$ 及交换式，由[单点传递 (1)](../../../dimer-hit/pin.md)均非负。
若 $S$ 分隔 $a,b\ge0$ 的支撑，即没有避开 $S$ 的路径连接两者，交叉项 $K^S(a,b)=0$。两个同侧硬命中质量非负，对 $a+b$ 及 $ta+t^{-1}b$ 用 (2) 得
$$
  2G(a,b)\le p_S(a+b)^2,\qquad G(a,b)\le2p_S(a)p_S(b).                  \tag{3}
$$
这给该文 (3.3) 及分隔时的 (3.2)。不要求同图增边单调，也未声称对所有 $N$ 可以再用 $K^S$ 控制自由子图二点。

## 固定方向后留下的空轴

记 $A$ 上给定的单位方向为 $a=(a_j)_{j\in A}$。其余点在删去 $A$ 的图上，另带实场 $b_i=\sum_{j\in A}J_{ij}a_j$。对垂直于给定方向张成空间的一根单位轴 $e$，记
$$
 K_a(i,j)=N\mathbb E[(e\cdot s_i)(e\cdot s_j)\mid s_A=a]
$$
并在 $A$ 补零。若 $|A|<N$，则 $K^A=\mathbb E K_a$。事实上在条件图上作实色配对，两个 $e$ 标签不能接任何场腿，必互连。按 $a$ 的真实边缘平均，条件配分相消，正好恢复未访问 $A$ 的原图桥，见[空轴路径公式](../../../continuity/predict-ward.md#一任意共同的观测集)。即使 $e$ 随 $a$ 选择，剩余真空不含 $e$，故结论不变。特别地，$K^A_{yy}>0$ 于 $y\notin A$。第一点 $x$ 固定后，$K_a$ 与 $a_x$ 无关。此时若 $W=\sum f_i s_i$，以 $a_x$ 为第一轴，其垂直方向为第二轴，则
$$
 G(f,f)-K^{\{x\}}(f,f)=\mathbb E[(W^1)^2-(W^2)^2\mid s_x=a_x]
    \le \mathbb E[W^1\mid s_x=a_x]^2=G(f,x)^2.
$$
不等式是[单侧荷源的对数凹性](../../../phase-diagram/charge.md)在正场处的 Hessian，取第一轴正场拆为两类相同的非负荷源，再沿正荷变量作带号变化。固定点自身只给线性指数。

## 条件图上的一步消元

更一般地，固定 $a$，记其张成空间为 $E$，维数 $k\ge1$，$d=N-k\ge2$。令 $y\notin A$，$K_{a,s_y}$ 是再给定 $s_y$ 后、用垂直于所有已给方向的轴测量的核。假定有以下两种情况之一。

* $d\ge3$。
* $d=2$ 且存在单位向量 $b\in E$，使 $b\cdot a_j\le0$ 对所有 $j\in A$ 成立。特别地，线性无关的 $a_j$ 满足这条。

则
$$
  \boxed{\qquad
  \mathbb E[K_{a,s_y}\mid a]\succeq
      K_a-K_a(\cdot,y)K_a(y,\cdot)/K_a(y,y).
       \qquad}                                                       \tag{4}
$$
取 $A=\{x\}$，右侧是确定的，这就证明 (1)。一般 $|A|\le N-2$ 时方向几乎处处线性无关，所以 (4) 可用于每一步的条件图。

### 同时保留角度和一个带号源

先取 $f$ 在 $A\cup\{y\}$ 上为零。置 $W=\sum_i f_i s_i$。固定 $s_y$，令 $t$ 为它在 $E$ 上的投影，$|t|<1$。在其余自旋的未归一积分中插入 $\exp(h\cdot W)$，其中 $h\perp E$，记结果为
$$
        P(t,v,w),\qquad v=h\cdot s_y,\quad w=h\cdot h.
$$
保留 $y$ 与 $A$ 的直边。正交对称和逐阶球面偶矩配对说明结果只通过所列内积依赖这些向量，且可双线性复延拓。具体地，每项都是内积的多项式。在内积有界集上绝对一致收敛，因把每个配对改为绝对值上界时，可把外向量同向并放大到内积全被支配。下文 $P,P_v,P_{vv},P_w$ 等在 $(t,0,0)$ 计算。

取 $V,U$ 为 $E^\perp$ 中两个正交实单位向量，$\zeta=V+\mathrm iU$。对任意固定 $t_0$ 在开单位球中，选择单位向量 $c\perp V,U$ 满足
$$
             a_j\cdot(t_0-c)\ge0\qquad(j\in A).
$$
当 $d\ge3$，令 $c=t_0+\sqrt{1-|t_0|^2}\,e_0$，其中 $e_0\perp E,V,U$ 为单位向量。当 $d=2$，从 $t_0$ 沿 $b$ 射线到达单位球面，即得 $c$。把 $c$ 固定，在 $t_0$ 处对以下代换求导，
$$
  a'_j=a_j+\tfrac12 a_j\cdot(t-c)\,\zeta,\qquad
  s'_y=c+\bar\zeta,\qquad h'=\tfrac v2\zeta .
$$
各 $a'_j$ 的 Gram 矩阵不变，$s'_y$ 的平方为一，$a'_j\cdot s'_y=a_j\cdot t$，$a'_j\cdot h'=0$，$h'\cdot s'_y=v$，$h'\cdot h'=0$。故计算的是 $P(t,v,0)$。除直接边给出的仿射指数外，内图只有垂直于 $V,U$ 的固定实场 $\sum_j J_{ij}a_j+J_{iy}c$，与作用在 $\zeta\cdot s_i,\bar\zeta\cdot s_i$ 上的两列荷源
$$
       p_i=\tfrac12\sum_{j\in A}J_{ij}a_j\cdot(t-c)+\tfrac v2 f_i,
               \qquad q_i=J_{iy}.
$$
在 $t=t_0,v=0$，这两列都非负。固定 $q$，由[单侧定理 (1)](../../../phase-diagram/charge.md)对 $p$ 的对数 Hessian 半负定。即使有些 $p_i=0$，也能从正象限内取极限。$v$ 方向可带号，**只在 $v=0$ 求导**。因此
$$
       \nabla^2_{t,v}\log P(t,v,0)|_{v=0}\preceq0\qquad(|t|<1).          \tag{5}
$$
这里 $c$ 只在选取求导基点时使用。若把它当作自变量的函数去微分，便得不到上述仿射代换。

### 剩余半径的权

令 $d\mu$ 为给定 $a$ 时 $t$ 的概率律，密度正比于
$(1-|t|^2)^{(d-2)/2}P(t)$。记 $r^2=1-|t|^2$。条件于 $t$ 时，$s_y=t+r n$，$n$ 在 $E^\perp$ 的单位球面均匀。沿固定空轴 $e\perp E$，$(e\cdot s_y)^2$ 的平均是 $r^2/d$。对实 $h$ 沿 $e$ 微分两次得到 $2P_w+(e\cdot s_y)^2P_{vv}$。再避开 $y$ 时可取同时垂直于所有给定方向的轴，只剩 $2P_w$。一次微分和零次微分同理，于是
$$
 \begin{aligned}
 (K_a-\mathbb E[K_{a,s_y}\mid a])(f,f)&=\tfrac N d\int r^2 P_{vv}/P\,d\mu,\\
 K_a(f,y)&=\tfrac N d\int r^2 P_v/P\,d\mu,\\
 K_a(y,y)&=\tfrac N d\int r^2\,d\mu .
 \end{aligned}                                                        \tag{6}
$$
令 $d\pi=r^2 d\mu/\int r^2 d\mu$，$m=P_v/P$，$L=-\log(d\pi/dt)$。则
$L''=-(\log P)''+\frac d2[-\log(1-|t|^2)]''\succ0$，双撇号指 $t$ 的 Hessian。由 (5) 的 Schur 补
$$
      \nabla m^{\mathsf T}(L'')^{-1}\nabla m\le m^2-P_{vv}/P .
$$
Brascamp–Lieb 方差界给出
$$
       \operatorname{Var}_\pi m
          \le\int\nabla m^{\mathsf T}(L'')^{-1}\nabla m\,d\pi
          \le\int (m^2-P_{vv}/P)\,d\pi .                              \tag{7}
$$
可先在半径 $1-\epsilon$ 的闭球上用截断概率，再令 $\epsilon\downarrow0$，所有比值的分母 $P$ 在闭单位球有正下界。具体地，在截断球上解
$\Delta g-\nabla L\cdot\nabla g=m-\pi m$，边界为零法向导数。光滑正密度下标准 Neumann 可解性适用，右端均值为零。分部得 $\operatorname{Var}m=-\int\nabla g\cdot\nabla m\,d\pi$，同时将方程左端平方积分，逐坐标分部得
$$
 \operatorname{Var}m=\int(\|g''\|_{\rm HS}^2+\nabla g^{\mathsf T}L''\nabla g)d\pi
        +\int_{\partial B}\frac{|\nabla g|^2}{1-\epsilon}
                              e^{-L}\,dS .
$$
此处 $L$ 含截断归一化，边界项来自沿切向微分零法向条件。再用矩阵 Cauchy 得 (7) 首步。一维只须用积分因子 $e^{-L}$ 解出 $g'$，端点项为零。

由 (7)，$\pi(P_{vv}/P)\le(\pi m)^2$，代回 (6) 得 (4)。补回 $f_y$ 只在两边增加同一组交叉项及平方项，$A$ 上的系数没有贡献。

## 第三点以后需付的方差

写 $y$ 为下一个点，$D_a=K_a(y,y)$，$\ell_a=K_a(f,y)/D_a$，$d\eta=D_a\,d\mathbb P(a)/\mathbb E D_a$。令
$$
 B_a(f)=K_a(f,y)^2/D_a-
   \big(K_a-\mathbb E[K_{a,s_y}\mid a]\big)(f,f)\ge0 .
$$
则直接配方得到
$$
 \boxed{\quad
 \frac{K^A(f,y)^2}{K^A(y,y)}-(K^A-K^{A\cup y})(f,f)
       =\mathbb E B_a(f)-K^A(y,y)\operatorname{Var}_\eta\ell_a .
 \quad}                                                              \tag{8}
$$
这里 $A\cup y$ 指添点 $y$。在条件律内由 (6)–(7) 已吸收新角度 $t$ 的涨落。余下是旧点 Gram 矩阵改变时的方差。一个旧点时它为零。两个旧点时它是一个相对角的方差，需要对之前已积分的函数再用一次估计。即使能处理这份方差，直接选空轴仍需限制给定方向的秩。

以下把 (8) 换成可用于任意大 $A$ 的精确公式。对[根闭迹删圈](../../interior/damping.md)采用复坐标 $z=s^1+\mathrm i s^2$ 和 $\alpha=N/2$。初始平方半径为一，在 $i$ 处以当前速率 $\alpha v_i \langle z_i\bar z_i\rangle_q=v_i q_i$ 读一条归一根闭迹（这里 $z$ 含半径）。按实际时间减少 $q$。生成元作用在任一指定普通桥读数上，相当于在被积函数乘 $-\sum v_i T_i$。这是因为先读指定桥，根闭迹的剩余质量是 $(q_i-T_i)/\alpha$，两种读序由[共同时间密度](../../traceaxis/active.md#时间衰减)相同。有限图速率有界，指数化即得 $e^{-v\cdot T}$。令 $v=\mathbf1_A$ 且时间趋于无穷，单调有界的半径有极限 $q$。二点和避开 $y$ 的二点都连续到零半径（可用有限图绝对收敛的配对展开）。故
$$
     K^A=\mathbb E F_q,\qquad K^{A\cup y}=\mathbb E F_q^{\{y\}},
$$
其中 $F_q$ 是这份随机图的点积核，腿含半径。由于 $F_q(y,y)=q_y$，(8) 中改为
$$
 D_q=q_y,\qquad \ell_q=F_q(f,y)/q_y,\qquad
 B_q(f)=q_y\ell_q^2-(F_q-F_q^{\{y\}})(f,f)
$$
就对任意 $A$ 成立，$q_y=0$ 时取零。$B_q\ge0$ 由第一点情形，二阶可积由 $q_y\ell_q^2\le F_q(f,f)$。这把第三点以后的问题写为一份零场删圈律的比较，完全消去空轴的维数限制。两点定理已证明这份比较在 $A$ 为单点时成立，对任意 $N$ 和任意实 $f$ 都如此。

## 可以反复使用的特殊情形

若旧点 $A$ 与保留侧只有一个旧点 $x$ 相连，$K_a$ 不依赖 $a$，即使旧点很多也能只用 $x$ 作条件方向。在点集 $S$ 的每一个前缀均有这一性质时，可以一直迭代 (1) 得到 (2) 的有符号版本。另见[任意大小的秩一割](rank.md)，该文处理许多旧点同时相接且相对角有真实涨落的情形。
