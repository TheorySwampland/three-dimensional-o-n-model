# 由指定导数的递推得到多项式误差

研究推导，待复核。沿用[读数及粗界](rough.md#读数)。$\alpha$ 充分大，$s\le K\alpha$，$1\le K\le\alpha^\epsilon$，其中绝对常数 $\epsilon>0$ 可以缩小。下文把来自距离的 $\exp(C K^C)$ 改成多项式 $C K^C$，包括对任意远端仍保留交叉格林乘积。

## 结论

按[对称响应](symmetric.md)的记号，有绝对常数 $C<\infty$ 使
$$
 \boxed{\begin{aligned}
  |\alpha^{-1}\nabla_{ab}\log Z_S-G_{ab}|
        &\le (C K^C/\alpha) G_{ab},\\
  |\alpha^{-1}\nabla_{ab}\nabla_{kl}\log Z_S-\nabla_{kl}G_{ab}|
        &\le (C K^C/\alpha)\,(G_{ak}G_{bl}+G_{al}G_{bk}).
 \end{aligned}}                                                      \tag{1}
$$
$G$ 是该页 (1) 的鞍点。由其末节的下界，取 $K\le c\log\alpha$、$c>0$ 充分小，即得任意两条对称边的正关联，相对误差可取 $O(\alpha^{-1/2})$。特别地，
$$
    \boxed{\quad
     n\le c\alpha\log\alpha\quad\Longrightarrow\quad
        S\longmapsto\operatorname{per}_\alpha(A_{S,S})
                     \ \text{对数超模}
     \quad}                                                          \tag{2}
$$
适用于任意 $n$ 阶对称逆 $M$ 矩阵 $A$，$\alpha$ 是实数。等价地，这个类的充分阈值可取 $C n/\log(2+n)$，小阶可放大 $C$ 用[全阶的线性条件](scale.md)。

## 两个精确方程

在基点按正对角合同令 $G_{xx}=1$，其余记号均见[粗界](rough.md#读数)。写
$$
  M_{ab,U}=G_{ab}L_U+\eta P_{ab,U},\qquad
          J_U=\eta\dot L_U,\qquad T_{ab,U}=\eta\dot P_{ab,U},
          \qquad \eta=\alpha^{-1/2}.
$$
定义 $P$ 后再微分，右边的 $G$ 也随基准协方差变动，因此 $\dot G_{ab}=w_{ab}$。这里的点仍用固定 $F(Y)$。待证 (1) 左边两个原始响应恰是 $M_{ab,\varnothing}$ 及 $\dot M_{ab,\varnothing}$。确实在鞍点归一化单位下，将 $D$ 改成 $D-tE^{kl}$ 等于将基准协方差改为 $(G^{-1}-tE^{kl})^{-1}$ 而保持 $F$ 不动，这可由[中心化恒等式 (4)](symmetric.md#鞍点与中心化)的行列式求导方式直接看出。对数一阶读数给插入 $Q^+_{ab}$，由转置对称即为 $M_{ab,\varnothing}$。

对于 $U\subseteq S$ 及 $i\in S\setminus U$，有
$$
 \begin{aligned}
 P_{ab,U}
   &=\frac1\alpha\sum_{x\in S\setminus U}G_{ax} M_{xb,U+x}
         -\sum_{x\in U}G_{ax}\big(M_{xb,U-x}+2\eta M_{xb,U}\big),   \tag{3}\\
 L_{U+i}
   &=-P_{ii,U}-\eta P_{ii,U+i},                                    \tag{4}\\
 J_{U+i}
   &=-T_{ii,U}-\eta T_{ii,U+i}-z_i(L_U+\eta L_{U+i}).               \tag{5}
 \end{aligned}
$$
为见 (3)，对任意对角指数乘多项式 $R(Y)$ 有
$$
 \mathcal E_G[Q_{ab}R]=G_{ab}\mathcal E_G R
                  +\alpha^{-1}\sum_x G_{ax}
                            \mathcal E_G[Q_{xb}\partial_{Y_x}R].
$$
只带指数时是加对角后的格林核方程，再对指数参数求导。代入 $D_U F$ 并用 $f''=-f-2f'$ 即得 (3)，这对一般的基准协方差也成立。又因 $y(f(y)+f'(y))=f(y)$，有
$$
                     M_{ii,U}+\eta M_{ii,U+i}=L_U.
$$
代入 $M$ 和其点导数，在基点 $G_{ii}=1,\dot G_{ii}=z_i$ 即得 (4)、(5)。

## 按指定点数控制代价

先设 $G$ 逐项正。令 $a_p,b_p$ 分别为下列界所需的最小非负常数，$p=|U|$，
$$
   |L_U|\le a_p,\quad |J_U|\le a_p Z_U,\qquad
   |P_{ab,U}|\le b_p G_{ab},\quad
   |T_{ab,U}|\le b_p(w_{ab}+G_{ab}Z_U).
$$
不可能的阶数取零，$a_0=1$。[粗界 (1)](rough.md#读数)在扩大其中的绝对常数后同时控制 $a_p,b_p$。下述只用
$$
 \begin{gathered}
      G_{ax}G_{xb}\le G_{ab},\qquad
        w_{ax}G_{xb},\ G_{ax}w_{xb},\ G_{ax}G_{xb} z_x\le w_{ab},\\
         V_{ix} z_x\le z_i,\qquad V=G^{\circ2}.
 \end{gathered}                                                       \tag{6}
$$
均由格林核的三点比较。令 $H_p=C(1+K+p)^C$。则
$$
 \begin{aligned}
 b_p&\le H_p \sum_{r=p-1}^{p+1}(a_r+\eta b_r),                      \tag{7}\\
 a_{p+1}&\le H_p\left(a_{p-1}+a_p+
                 \eta \left[a_{p+1}+\sum_{r=p-1}^{p+1}b_r\right]\right).
                                                                        \tag{8}
 \end{aligned}
$$
(7) 直接将 $M=G L+\eta P$ 代入 (3)，并对 (3) 作 $\eta\,d/dt$。在点导数中，出现 $Z_{U+x}$ 时多出的一项 $z_x$ 由 (6) 处理。

为看清 (8)，记 $I=S\setminus U$，在 (4) 的第一项代入 (3)，再把带 $L_{U+x}$ 的和移至左侧，得到
$$
  L_{U+i}+\alpha^{-1}\sum_{x\in I} V_{ix} L_{U+x}
       =\sum_{x\in U} V_{ix} L_{U-x}+\mathcal R_i ,
$$
其中
$$
  \mathcal R_i=
     -\eta\alpha^{-1}\sum_{x\in I} G_{ix} P_{xi,U+x}
       +\eta\sum_{x\in U} G_{ix}(P_{xi,U-x}+2M_{xi,U})
       -\eta P_{ii,U+i}.                                             \tag{9}
$$
对 (5) 相应地得到
$$
  J_{U+i}+\alpha^{-1}\sum_{x\in I} V_{ix} J_{U+x}
       =\sum_{x\in U} V_{ix} J_{U-x}-z_i L_U+\mathcal S_i ,
$$
其中 $\mathcal S_i$ 由 (9) 作 $\eta\,d/dt$ 再加上
$$
    -\eta z_i L_{U+i}
     -\eta\alpha^{-1}\sum_{x\in I}2G_{ix}w_{ix}L_{U+x}
     +\eta\sum_{x\in U}2G_{ix}w_{ix} L_{U-x}.                         \tag{10}
$$
注意 (9) 最后一项的导数是 $-\eta T_{ii,U+i}$。这些写法只在基点调用 $G_{ii}=1$，没有把 (4) 当作对一般协方差成立的恒等式来求导。

两式用同一个逆
$$
      (I_I+V_{I,I}/\alpha)^{-1}
         =I_I-\alpha^{-1}\big(V_{I,I}^{-1}+I_I/\alpha\big)^{-1}.
$$
第二项中括号取逆后在 $0$ 与 $V_{I,I}$ 之间，逐项成立，因为 $V_{I,I}$ 仍为逆 $M$ 矩阵。故此算子在最大值范数及权 $z_i+Z_U$ 的最大值范数中均至多为 $1+K$，用 (6)。据此在 (9)、(10) 中逐项取界即得 (8)。

## 在高阶截断

由 (7)–(8) 与粗界，有
$$
                 a_p\le d_p,\qquad b_p\le d_{p+2},
   \qquad d_p=\prod_{j=1}^p [C_1(1+K+j)]^{C_1}                       \tag{11}
$$
对所有 $p\le \lfloor\alpha^\tau\rfloor$ 成立，其中 $C_1$ 充分大，$\tau$ 足够小，最后再缩小 $K\le\alpha^\epsilon$ 中的 $\epsilon$。验证如下。令 $h=\lfloor\alpha^\tau\rfloor$，先保证 $h$ 在粗界的许可范围。取 $C_1$ 大于粗界和 $H_p$ 中常数的充分大倍，取 $\tau$ 小到
$$
          \eta [C_1(2+2\alpha^\tau)]^{6C_1}=o(1),
$$
再取 $\epsilon$ 小到 $K^C\le h^{1/2}$，这里 $C$ 是粗界中的常数。于是粗界给 $a_h,b_h\le d_h$，也包括 $h>s$ 时的零界。将 $a_p/d_p,b_p/d_{p+2}$ 在 $p\le h$ 取最大，在 (7) 中取 $p<h$，(8) 中取 $p+1<h$。每个右边除以相应权后，所有不带 $\eta$ 的系数之和至多 $1/4$，因为至少少一个 $d$ 的因子。含 $\eta$ 的最多多出三个连续因子，系数和也至多 $1/4$。故最大值不超过一，得到 (11)。

## 最低两阶

以下省略至多 $CK^C$ 的乘子，所有 $O$ 都允许这个乘子。对 $p\le4$，已得各项在其权下 $O(1)$。在 (9) 取 $U=\varnothing$ 得 $L_{\{i\}}=O(\eta)$。再在 (5) 展开后的 $J$ 方程中取 $p=1$，由 $J_\varnothing=0$ 得
$$
              J_{\{i,x\}}=O(\eta)(z_i+z_x)\qquad(x\ne i).
$$
因此由 (3) 及其点导数，
$$
    P_{ab,\varnothing}=O(\eta)G_{ab},\qquad
     T_{ab,\{x\}}=O(\eta)(w_{ab}+G_{ab}z_x).
$$
第二式用到 $J_{\{x,y\}}$ 和 $J_\varnothing$，其余项自带 $\eta$。回到 (9)–(10)，$U=\varnothing$ 时 $\mathcal S_i=O(\eta^2)z_i$。于是
$$
    J_{\{i\}}=-[(I_S+V_{S,S}/\alpha)^{-1} z_S]_i
                                   +O(\eta^2)z_i.
$$
最后 $\dot M_{ab,\varnothing}=w_{ab}+T_{ab,\varnothing}$，由 (3) 第一项的点导数得到
$$
   \dot M_{ab,\varnothing}
       =w_{ab}-\alpha^{-1}\sum_{x\in S}G_{ax}G_{xb}
                [(I_S+V_{S,S}/\alpha)^{-1}z_S]_x
                          +O(\eta^2) w_{ab}.
$$
前两项即[逐步加入对角约束](symmetric.md#逐步加入对角约束)中 $\nabla_{kl}G_{ab}$。同时 $M_{ab,\varnothing}=G_{ab}+\eta P_{ab,\varnothing}$，得到 (1)。零元、一般对角及复制位置按[极限说明](symmetric.md#极限说明)处理。
